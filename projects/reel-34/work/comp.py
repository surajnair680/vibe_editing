# reel-34 compositor: background, Blender shapes, frosted pills, toggle, white end card.
#   python3 work/comp.py stills --at 0,0.5,1 --dir out/stills
#   python3 work/comp.py sheet --every 0.5 -o out/sheet.jpg
#   python3 work/comp.py video -o out/master.mp4 [--scale 0.5] [--audio work/mix.wav]
import sys, os, math, subprocess, argparse
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, DUR = 1080, 1920, 30, 5.0
CUT = 119 / FPS          # hard cut to the white end card (frame 119)
SS = 2                   # sprite supersampling
FONT = os.path.join(ROOT, "assets/fonts/Inter-Variable.ttf")
SHAPES = os.path.join(ROOT, "work/shapes")


def font(px, weight=700):
    f = ImageFont.truetype(FONT, px)
    f.set_variation_by_axes([28, weight])
    return f


def ease_out(a):
    a = min(1, max(0, a)); return 1 - (1 - a) ** 3


def ease_io(a):
    a = min(1, max(0, a)); return a * a * (3 - 2 * a)


def ramp(t, t0, t1):
    return min(1, max(0, (t - t0) / (t1 - t0)))


# ---------- sprites (premultiplied float RGBA) ----------
def to_premul(img):
    a = np.asarray(img).astype(np.float32) / 255
    a[..., :3] *= a[..., 3:4]
    return a


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def pill_sprite(text, px=58, padx=74, h=132):
    f = font(px * SS)
    tw = f.getlength(text)
    w = int(tw / SS + 2 * padx)
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rrect(d, (1, 1, w * SS - 2, h * SS - 2), h * SS // 2, fill=(150, 152, 190, 92))
    rrect(d, (1, 1, w * SS - 2, h * SS - 2), h * SS // 2, outline=(225, 228, 245, 190), width=2 * SS)
    d.text((w * SS / 2, h * SS / 2 + 2 * SS), text, font=f, fill=(255, 255, 255, 255), anchor="mm")
    im = im.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w * SS, h * SS), 0)
    ImageDraw.Draw(mask).rounded_rectangle((1, 1, w * SS - 2, h * SS - 2), h * SS // 2, fill=255)
    mask = np.asarray(mask.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255
    return to_premul(im), mask


def text_sprite(text, px, color, weight=700):
    f = font(px * SS, weight)
    l, t, r, b = f.getbbox(text)
    asc, desc = f.getmetrics()
    w = int((r - l) / SS) + 8; h = int((asc + desc) / SS) + 8
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 * SS - l, 4 * SS), text, font=f, fill=color)
    return to_premul(im.resize((w, h), Image.LANCZOS))


def toggle_sprite(on, k):
    """k = knob position 0 (left) .. 1 (right). on: blend 0 (dark off look) .. 1 (cyan)."""
    tw, th = 150, 82
    im = Image.new("RGBA", (tw * SS, th * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    off_fill = np.array([120, 124, 165, 120]); on_a = np.array([70, 205, 232, 255]); on_b = np.array([40, 150, 220, 255])
    # track: horizontal gradient when on
    for x in range(tw * SS):
        g = x / (tw * SS)
        c = (1 - on) * off_fill + on * (on_a * (1 - g) + on_b * g)
        d.line([(x, 0), (x, th * SS)], fill=tuple(int(v) for v in c))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, tw * SS - 1, th * SS - 1), th * SS // 2, fill=255)
    im.putalpha(Image.fromarray((np.asarray(m).astype(np.float32) * np.asarray(im.split()[3]).astype(np.float32) / 255).astype(np.uint8)))
    d = ImageDraw.Draw(im)
    rrect(d, (1, 1, tw * SS - 2, th * SS - 2), th * SS // 2, outline=(225, 230, 250, int(150 * (1 - on) + 90 * on)), width=2 * SS)
    kr = (th - 14) * SS // 2
    cx = int((7 * SS + kr) + k * (tw * SS - 2 * (7 * SS + kr))); cy = th * SS // 2
    kc_off = np.array([205, 210, 235, 200]); kc_on = np.array([120, 225, 245, 255])
    kc = tuple(int(v) for v in (1 - on) * kc_off + on * kc_on)
    # soft shadow under the knob
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((cx - kr, cy - kr + 3 * SS, cx + kr, cy + kr + 3 * SS), fill=(10, 40, 90, int(70 * on + 40)))
    sh = sh.filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(4 * SS))
    im = Image.alpha_composite(im, sh)
    d = ImageDraw.Draw(im)
    d.ellipse((cx - kr, cy - kr, cx + kr, cy + kr), fill=kc)
    d.ellipse((cx - kr, cy - kr, cx + kr, cy + kr), outline=(255, 255, 255, int(90 + 80 * on)), width=2 * SS)
    return to_premul(im.resize((tw, th), Image.LANCZOS))


def place(canvas, spr, cx, cy, s=1.0, alpha=1.0, left=False):
    """Composite a premultiplied sprite at a sub-pixel position (centre, or left-middle if left=True)."""
    if alpha <= 0.001:
        return
    h, w = spr.shape[:2]
    ox = cx if left else cx - s * w / 2
    M = np.float32([[s, 0, ox], [0, s, cy - s * h / 2]])
    out = cv2.warpAffine(spr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    out *= alpha
    canvas[..., :3] = canvas[..., :3] * (1 - out[..., 3:4]) + out[..., :3]


def place_mask(m, cx, cy, s=1.0):
    h, w = m.shape
    M = np.float32([[s, 0, cx - s * w / 2], [0, s, cy - s * h / 2]])
    return cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR)


# ---------- background ----------
_yy = np.linspace(0, 1, H // 4, dtype=np.float32)[:, None]
_xx = np.linspace(0, 1, W // 4, dtype=np.float32)[None, :]


def background(t):
    top = np.array([0.020, 0.035, 0.150]); bot = np.array([0.010, 0.020, 0.095])
    g = top * (1 - _yy[..., None]) + bot * _yy[..., None]
    img = np.broadcast_to(g, (H // 4, W // 4, 3)).copy()
    glows = [((0.88 + 0.02 * math.sin(t), 0.55 + 0.02 * t), 0.30, (0.03, 0.12, 0.45), 0.85),
             ((0.10, 0.22 + 0.015 * t), 0.24, (0.02, 0.07, 0.32), 0.6),
             ((0.35 - 0.01 * t, 0.92), 0.28, (0.02, 0.09, 0.38), 0.7)]
    for (gx, gy), r, col, a in glows:
        d2 = ((_xx - gx) * (W / H)) ** 2 + (_yy - gy) ** 2
        w_ = a * np.exp(-d2 / (2 * (r * 0.55) ** 2))
        img += w_[..., None] * np.array(col)
    img = cv2.resize(img.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    return np.clip(img, 0, 1)


def shapes_layer(f):
    p = os.path.join(SHAPES, f"{f:04d}.png")
    if not os.path.exists(p):
        return None
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    a = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
    a[..., :3] *= a[..., 3:4]
    return a


# ---------- the beats ----------
P_SAY = pill_sprite("Say goodbye")
P_INE = pill_sprite("Inefficient searches")
P_CON = pill_sprite("conflicted interests")
T_HELLO_W = text_sprite("Hello to", 80, (255, 255, 255, 255))
T_HELLO_N = text_sprite("Hello to", 80, (16, 26, 64, 255))
T_ERA = text_sprite("a new era", 80, (86, 206, 236, 255))
TOG_GAP = 26
TOG_CACHE = {}


def toggle(on, k):
    key = (round(on, 2), round(k, 2))
    if key not in TOG_CACHE:
        TOG_CACHE[key] = toggle_sprite(*key)
    return TOG_CACHE[key]


def pill_state(t, t_in, t_out, dx=0.0):
    """Entrance: rise 70 px + fade + scale 0.94 -> 1 over 0.4 s. Exit: up 170 px + fade over 0.28 s."""
    a_in = ease_out(ramp(t, t_in, t_in + 0.4))
    a_out = ease_io(ramp(t, t_out, t_out + 0.28))
    y = 70 * (1 - a_in) - 170 * a_out
    alpha = a_in * (1 - a_out)
    s = 0.94 + 0.06 * a_in
    return dx * t, y, s, alpha


def frosted(canvas, blurred, pill, cx, cy, s, alpha):
    spr, mask = pill
    if alpha <= 0.001:
        return
    m = place_mask(mask, cx, cy, s)[..., None] * alpha
    canvas[..., :3] = canvas[..., :3] * (1 - m) + blurred * m
    place(canvas, spr, cx, cy, s, alpha)


def frame(f):
    t = f / FPS
    if f < 119:
        canvas = np.zeros((H, W, 4), np.float32)
        canvas[..., :3] = background(t)
        sh = shapes_layer(f)
        if sh is not None:
            canvas[..., :3] = canvas[..., :3] * (1 - sh[..., 3:4]) + sh[..., :3]
        small = cv2.resize(canvas[..., :3], (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        blurred = cv2.resize(cv2.GaussianBlur(small, (0, 0), 5), (W, H), interpolation=cv2.INTER_LINEAR)
        blurred = blurred * 0.9 + 0.05
        # beat 1: Say goodbye
        dx, dy, s, a = pill_state(t, -0.2, 1.2, dx=-6)
        frosted(canvas, blurred, P_SAY, 540 + dx, 900 + dy - 10 * t, s, a)
        # beat 2: the two pills
        dx, dy, s, a = pill_state(t, 1.33, 2.82, dx=-5)
        frosted(canvas, blurred, P_INE, 430 + dx, 770 + dy, s, a)
        dx, dy, s, a = pill_state(t, 1.5, 2.95, dx=5)
        frosted(canvas, blurred, P_CON, 640 + dx, 1130 + dy, s, a)
        # beat 3: off toggle + "Hello to" rises in
        a_in = ease_out(ramp(t, 3.12, 3.6))
        gw = 150 + TOG_GAP + T_HELLO_W.shape[1]
        x0 = 540 - gw / 2; y = 1010 - 90 * a_in
        place(canvas, toggle(0, 0), x0, y, 1, a_in, left=True)
        place(canvas, T_HELLO_W, x0 + 150 + TOG_GAP, y, 1, a_in, left=True)
        out = canvas[..., :3]
    else:
        canvas = np.zeros((H, W, 4), np.float32)
        canvas[..., :3] = np.array([0.953, 0.961, 0.980])
        on = ease_io(ramp(t, CUT - 0.03, CUT + 0.14))
        k = ease_io(ramp(t, CUT - 0.03, CUT + 0.2))
        full = 150 + TOG_GAP + T_HELLO_N.shape[1] + 10 + T_ERA.shape[1]
        short = 150 + TOG_GAP + T_HELLO_N.shape[1]
        shift = ease_io(ramp(t, CUT + 0.08, CUT + 0.5))
        x0 = 540 - (short + (full - short) * shift) / 2
        y = 920
        place(canvas, toggle(on, k), x0, y, 1, 1, left=True)
        xh = x0 + 150 + TOG_GAP
        place(canvas, T_HELLO_N, xh, y, 1, 1, left=True)
        a = ease_out(ramp(t, CUT + 0.14, CUT + 0.6))
        place(canvas, T_ERA, xh + T_HELLO_N.shape[1] + 10 + 40 * (1 - a), y, 1, a, left=True)
        out = canvas[..., :3]
    return (np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["stills", "sheet", "video"])
    ap.add_argument("--at", default="0")
    ap.add_argument("--dir", default=os.path.join(ROOT, "out/stills"))
    ap.add_argument("--every", type=float, default=0.5)
    ap.add_argument("-o", default=None)
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--audio", default=None)
    a = ap.parse_args()
    if a.mode == "stills":
        os.makedirs(a.dir, exist_ok=True)
        for s in a.at.split(","):
            f = min(int(round(float(s) * FPS)), int(DUR * FPS) - 1)
            Image.fromarray(frame(f)).save(os.path.join(a.dir, f"t{float(s):05.2f}.png"))
    elif a.mode == "sheet":
        ts = np.arange(0, DUR - 1e-6, a.every)
        tw, th = 270, 480; cols = 5; rows = math.ceil(len(ts) / cols)
        sheet = Image.new("RGB", (cols * tw, rows * (th + 30)), (30, 30, 30))
        d = ImageDraw.Draw(sheet); lf = font(22, 600)
        for i, s in enumerate(ts):
            f = min(int(round(s * FPS)), int(DUR * FPS) - 1)
            im = Image.fromarray(frame(f)).resize((tw, th), Image.LANCZOS)
            x, y = (i % cols) * tw, (i // cols) * (th + 30)
            sheet.paste(im, (x, y + 30)); d.text((x + 8, y + 3), f"{s:.1f} s", font=lf, fill=(255, 255, 255))
        sheet.save(a.o, quality=92)
    else:
        ow, oh = int(W * a.scale) // 2 * 2, int(H * a.scale) // 2 * 2
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ow}x{oh}", "-r", str(FPS), "-i", "-"]
        if a.audio:
            cmd += ["-i", a.audio, "-c:a", "aac", "-b:a", "256k"]
        cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "14" if a.scale == 1 else "20", "-preset", "veryfast",
                "-movflags", "+faststart", a.o]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(int(DUR * FPS)):
            im = frame(f)
            if a.scale != 1:
                im = cv2.resize(im, (ow, oh), interpolation=cv2.INTER_AREA)
            p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait()


if __name__ == "__main__":
    main()
