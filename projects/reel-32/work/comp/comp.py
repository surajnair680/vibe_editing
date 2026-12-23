"""reel-32 graphics pass over out/reel-32-rough.mp4 -> out/reel-32-v1.mp4 (or stills).
0:00-22.30 is a split screen: the card on top (on a blurred, darkened copy of the shot), him in the bottom half framed
from hair to chest. From 22.30 the shot is full screen again (the split ends on a cut).
  DM, their first message from frame 1; second bubble as he says "I think" (3.03)
  Reddit post card 6.15-18.60 (on "r/fitnessIndia"; was 5.17, too soon after the DM), highlights as he reads: quote 9.37, "Turns out" 12.53, TOTAL row on "1250" 16.13
  DM again 18.60 with both messages; his reply arrives on "par actually" (20.75)
Cards glide in (ease-out, 0.35 s, 40 px rise + fade), drawn at sub-pixel positions (warpAffine, premultiplied).
  python3 work/comp/comp.py stills 0 2.5 5 ...   -> work/comp/stills/t*.png
  python3 work/comp/comp.py render               -> out/reel-32-v1.mp4
  python3 work/comp/comp.py draft                -> out/reel-32-v1-draft.mp4 (720p, for the timeline)"""
import sys, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
SPLIT_END = 22.30
R_IN = 6.15                     # Reddit card glides in on "r/fitnessIndia" (word at 6.25); his note: DM needs time to register
TOP = 960                       # top panel height; him below
CROP_Y = 440                    # which band of the full frame shows in the bottom half (hair to chest)

def rgba(path):                 # -> float32 premultiplied RGBA
    a = np.asarray(Image.open(path).convert("RGBA")).astype(np.float32) / 255
    a[..., :3] *= a[..., 3:]; return a

def rounded(img, r):
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, img.width - 1, img.height - 1), r, fill=255)
    img = img.convert("RGBA"); img.putalpha(m); return img

def card_from(path, width):     # scale a card PNG to a width, as premultiplied float; transparent corners filled black (square)
    im = Image.open(path).convert("RGBA"); sq = Image.new("RGBA", im.size, (0, 0, 0, 255)); sq.alpha_composite(im); im = sq; h = round(im.height * width / im.width)
    p = f"work/comp/_c_{path.split('/')[-1]}"; im.resize((width, h), Image.LANCZOS).save(p); return rgba(p)

# Reddit card: post only, padded in its own background colour, rounded, thin grey edge
SC = 0.93
red = Image.open("assets/img/reddit_screenshot.webp").convert("RGB").crop((425, 275, 1475, 900))
pad = 26; bg = red.getpixel((5, 5))
canvas = Image.new("RGB", (red.width + 2 * pad, red.height + 2 * pad), bg); canvas.paste(red, (pad, pad))
canvas = canvas.convert("RGBA")     # square corners, no frame: images stay as they are (his note)
canvas = canvas.resize((round(canvas.width * SC), round(canvas.height * SC)), Image.LANCZOS); canvas.save("work/comp/reddit_card.png")
REDDIT = rgba("work/comp/reddit_card.png")
# highlight boxes in card pixels (crop coords + pad, then scale)
HL = {"quote": (16, 530, 574, 566, 9.37), "turns": (16, 581, 326, 615, 12.53), "total": (30, 456, 1012, 510, 16.13)}
HL = {k: ([round((v + pad) * SC) for v in box[:4]], box[4]) for k, box in HL.items()}
DM1, DMA, DMB = (card_from(f"work/dm/bubbles_{k}.png", 1010) for k in "1ab")

DMN1, DMN2 = (card_from(f"work/dm/bubbles_{k}.png", 580) for k in ("n1", "n2"))      # narrow DM, same text size, for the opening

# The Machinist photo, whole and uncropped, beside the DM from frame 1 until the Reddit card (v4 note: from the start, not
# on his face, long enough to register)
SK_BOX = (672, 230, 680)        # x, y, height in the top half
_sk = Image.open("assets/reactions/skinny.jpg").convert("RGBA")
_sk.resize((round(_sk.width * SK_BOX[2] / _sk.height), SK_BOX[2]), Image.LANCZOS).save("work/comp/_c_skinny.png"); SKINNY = rgba("work/comp/_c_skinny.png")

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

def place(dst, src, x, y, alpha=1.0):          # premultiplied over, float position
    h, w = src.shape[:2]
    M = np.float32([[1, 0, x - int(np.floor(x))], [0, 1, y - int(np.floor(y))]])
    s = cv2.warpAffine(src, M, (w + 2, h + 2), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) * alpha
    x0, y0 = int(np.floor(x)), int(np.floor(y))
    ys, xs = max(0, y0), max(0, x0); ye, xe = min(dst.shape[0], y0 + h + 2), min(dst.shape[1], x0 + w + 2)
    if ye <= ys or xe <= xs: return
    s = s[ys - y0:ye - y0, xs - x0:xe - x0]
    dst[ys:ye, xs:xe] = s[..., :3] + dst[ys:ye, xs:xe] * (1 - s[..., 3:])

def shadow(dst, w, h, x, y, a):                # soft drop shadow under a card
    m = np.zeros((h + 120, w + 120), np.float32); cv2.rectangle(m, (60, 70), (60 + w, 70 + h), 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 22) * 0.55 * a
    place(dst, np.dstack([np.zeros((*m.shape, 3), np.float32), m]), x - 60, y - 60)

DM_BOTTOM = TOP - 55            # DM cards are bottom-anchored: new bubbles push the old ones up, as in Instagram

def dm(dst, old, new, t, t_change, t_in=None, dur=0.3, fade=1.0, x=None, bottom=None):
    """Bubble arrives at t_change: the new state (bottom-anchored) slides up from where the old one sat; only rows
    the old state did not have fade in, so nothing ghosts."""
    a_in = (ease((t - t_in) / 0.35) if t_in is not None else 1.0) * fade
    rise = 40 * (1 - a_in / fade if fade else 0)
    k = 1.0 if old is None else ease((t - t_change) / dur)
    h0 = new.shape[0] if old is None else old.shape[0]
    x = (W - new.shape[1]) / 2 if x is None else x
    y = (bottom or DM_BOTTOM) - new.shape[0] + (new.shape[0] - h0) * (1 - k) + rise
    img = new
    if k < 1:
        rows = np.ones((new.shape[0], 1, 1), np.float32); rows[h0:] = k; img = new * rows
    shadow(dst, new.shape[1], new.shape[0], x, y, a_in); place(dst, img, x, y, a_in)

# Reddit card: full view, then zoom onto the quote lines while he reads them, then back out for the TOTAL row
RH, RW = REDDIT.shape[:2]
FULL = ((W - RW) / 2, TOP / 2 + 100 - RH / 2, 1.0)
def focus(box, sc, cy=TOP / 2 + 100):          # view that puts a card box's centre at (W/2, cy) at scale sc
    x0, y0, x1, y1 = box; return (W / 2 - (x0 + x1) / 2 * sc, cy - (y0 + y1) / 2 * sc, sc)
qb, tb = HL["quote"][0], HL["turns"][0]
QUOTE = focus((qb[0], qb[1], max(qb[2], tb[2]), tb[3]), 1.8)
TOTAL = focus(HL["total"][0], 1.12, TOP / 2 + 280)   # whole post under the 200 px band
KEYS = [(0, FULL), (9.0, QUOTE), (15.6, TOTAL)]   # each move takes 0.5 s, eased
def reddit_xy(t):
    v = KEYS[0][1]
    for t0, nv in KEYS[1:]:
        if t >= t0:
            k = ease((t - t0) / 0.5); v = tuple(a + (b - a) * k for a, b in zip(v, nv))
    return v

def reddit(dst, t):
    img = REDDIT.copy()
    for name, (box, t0) in HL.items():
        k = ease((t - t0) / 0.3)
        if k <= 0: continue
        x0, y0, x1, y1 = box; xe = int(x0 + (x1 - x0) * k)
        reg = img[y0:y1, x0:xe]; a = reg[..., 3:]
        reg[..., :3] = reg[..., :3] * 0.66 + np.array([1.0, 0.83, 0.1], np.float32) * 0.34 * a
    x, y, sc = reddit_xy(t)
    a_in = ease((t - R_IN) / 0.35); y += 40 * (1 - a_in)
    if abs(sc - 1) > 1e-3:
        img = cv2.resize(img, (round(RW * sc), round(RH * sc)), interpolation=cv2.INTER_LINEAR)
    shadow(dst, img.shape[1], img.shape[0], x, y, a_in); place(dst, img, x, y, a_in)

# Captions for the opening (work/opening_captions.json, *word* = accent): Inter Bold like the explaining part, bigger (70 px),
# white + the reel's red (his note: red throughout), in the empty wall between the split line and his hair.
CAP_Y, CAPS, _CAP = 1046, json.load(open("work/opening_captions.json")), {}
_F = ImageFont.truetype("../../.claude/skills/edit-like-kallawaymarketing/kit/example/fonts/Inter-Variable.ttf", 70); _F.set_variation_by_name("Bold")
RED = (255, 45, 62)            # the reel red #E0102A, one step brighter so it looks the same and reads on the dark wall
def caption(out, t):
    c = next((c for c in CAPS if c["s"] - 1e-3 <= t < c["e"] - 1e-3), None)
    if not c: return
    if c["t"] not in _CAP:
        tr = -0.03 * 70; run = [(ch, i % 2) for i, p in enumerate(c["t"].split("*")) for ch in p]
        im = Image.new("RGBA", (round(sum(_F.getlength(ch) + tr for ch, _ in run)) + 80, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 40
        for ch, hot in run: d.text((x, 80), ch, font=_F, fill=RED if hot else (255, 255, 255), anchor="lm"); x += _F.getlength(ch) + tr
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, int(v * 1.1))))
        sh.alpha_composite(im); a = np.asarray(sh).astype(np.float32) / 255; a = a.copy(); a[..., :3] *= a[..., 3:]; _CAP[c["t"]] = a
    a = _CAP[c["t"]]; assert a.shape[1] <= W; place(out, a, (W - a.shape[1]) // 2, CAP_Y - 80)

def compose(frame, t):                          # frame: HxWx3 uint8 RGB
    if t >= SPLIT_END: return frame
    f = frame.astype(np.float32) / 255
    out = np.empty_like(f)
    small = cv2.resize(f, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
    bg = cv2.resize(cv2.GaussianBlur(small, (0, 0), 6), (W, H), interpolation=cv2.INTER_LINEAR)
    out[:TOP] = bg[400:400 + TOP] * 0.32
    out[TOP:] = f[CROP_Y:CROP_Y + H - TOP]
    top = out[:TOP]
    if t < R_IN:
        kw = dict(x=22, bottom=SK_BOX[1] + SK_BOX[2], fade=1 - ease((t - R_IN + 0.15) / 0.15))
        shadow(top, SKINNY.shape[1], SKINNY.shape[0], SK_BOX[0], SK_BOX[1], kw['fade']); place(top, SKINNY, SK_BOX[0], SK_BOX[1], kw['fade'])
        dm(top, DMN1, DMN2, t, 3.03, **kw) if t >= 3.03 else dm(top, None, DMN1, t, None, **kw)
    elif t < 18.60:
        reddit(top, t)
    else:          dm(top, DMA, DMB, t, 20.75, t_in=18.60) if t >= 20.75 else dm(top, None, DMA, t, None, t_in=18.60)
    cv2.line(out, (0, TOP), (W, TOP), (0, 0, 0), 2)
    caption(out, t)
    return (np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)

def read_frame(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", "out/reel-32-rough.mp4", "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(H, W, 3)

if sys.argv[1] == "stills":
    import os; os.makedirs("work/comp/stills", exist_ok=True)
    for a in sys.argv[2:]:
        t = float(a); Image.fromarray(compose(read_frame(t), t)).save(f"work/comp/stills/t{t:05.2f}.png")
else:
    draft = sys.argv[1] == "draft"      # draft: 720x1280 crf 23 -> out/reel-32-v1-draft.mp4 (timeline preview)
    dst = sys.argv[2] if len(sys.argv) > 2 else ("out/reel-32-v1-draft.mp4" if draft else "out/reel-32-v1.mp4")
    stop = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9      # optional: stop after this many frames (video only, see assemble.py)
    venc = ["-vf", "scale=720:1280:flags=lanczos", "-crf", "23"] if draft else ["-crf", "14"]
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "out/reel-32-rough.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-i", "out/reel-32-rough.mp4", "-map", "0:v", *(["-map", "1:a"] if stop == 10 ** 9 else []), "-c:a", "copy", "-c:v", "libx264", *venc,
                            "-preset", "veryfast", "-pix_fmt", "yuv420p", "-g", "30", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    i = 0
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3 or i >= stop: break
        enc.stdin.write(compose(np.frombuffer(b, np.uint8).reshape(H, W, 3), i / FPS).tobytes()); i += 1
    enc.stdin.close(); enc.wait(); dec.kill(); print("frames", i)
