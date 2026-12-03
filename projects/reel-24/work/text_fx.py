"""reel-24 copy of the reel-21 text kit (25 fps, Anton + Bodoni 72, white + yellow, glow).

reel-21 text layer v2: varied entrances measured from the Pinterest reference.

Spec and numbers: reanimate/text/spec.md. Distances are in word heights (h = cap height of the word).
Entrances (all with blur and opacity going 0 -> 1 while they move):
  rise    from 2.0 h below, 9 frames, ease-out (power 2.5: ~51/82/97 % at 25/50/75 %)        ref E1
  slide   from 1.6 h left or right, 7 frames, ease-out, then keeps drifting 0.5 h/s           ref E2 + H1
  punch   Anton caps, same move as rise: straight up from 2.0 h below, no sideways move, no
          scaling, 9 frames; outlined ghost copies 0.2 s after it lands. His note (2026-12-01):
          the diagonal-from-the-left + scale version of the reference punch felt wrong; big words
          come straight up like "first."                                                       ref E4 (changed)
  (opacity reaches full at about 60 % of the move, as in the reference: the word is seen travelling)
  (h = cap height; v2 round 1 used 0.9 / 1.2 / 0.8 h and failed the distance check, see check.py)
  letters each letter grows up from the baseline, tall and narrow then full width,
          1 frame stagger, 4 frames per letter                                                 ref E5
  fade    small word sharpens in place, 3 frames (word-by-word lines)                          ref E7
Holds: rise and punch words float up 0.12 h/s, slides keep drifting their way.                ref H1/H2
Exit: blur-fade in place over 3 frames (125 ms).                                               ref X1
"""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/seraphae/Desktop/vibe_editing"
HN = "/System/Library/Fonts/HelveticaNeue.ttc"
FONTS = {
    "medium": (HN, 10), "light": (HN, 7), "light_it": (HN, 8),
    "anton": (f"{ROOT}/.claude/skills/vox-explainer/example/fonts/Anton-400.ttf", 0),
    "bodoni_it": ("/System/Library/Fonts/Supplemental/Bodoni 72.ttc", 1),
    "bodoni_b": ("/System/Library/Fonts/Supplemental/Bodoni 72.ttc", 2),
}
WHITE = (255, 255, 255)
AMBER = (233, 164, 64)
YELLOW = (255, 212, 30)
FPS = 25
F = 1 / FPS


def font(name, size):
    p, i = FONTS[name]
    return ImageFont.truetype(p, size, index=i)


def text_width(text, fname, size, tracking=0.0):
    f = font(fname, size)
    return sum(f.getlength(ch) + tracking * size for ch in text)


def cap_height(fname, size):
    return font(fname, size).getbbox("H")[3] - font(fname, size).getbbox("H")[1]


def sprite(text, fname, size, color, tracking=0.0, stroke=0):
    """RGBA sprite, padded for blur. Returns img and (left, baseline) inside it."""
    f = font(fname, size)
    pad = int(size * 0.6)
    asc, desc = f.getmetrics()
    w = int(sum(f.getlength(ch) + tracking * size for ch in text)) + 2 * pad + 2 * stroke
    im = Image.new("RGBA", (w, asc + desc + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = pad
    for ch in text:
        if stroke:
            d.text((x, pad), ch, font=f, fill=(0, 0, 0, 0), stroke_width=stroke, stroke_fill=color + (255,))
        else:
            d.text((x, pad), ch, font=f, fill=color + (255,))
        x += f.getlength(ch) + tracking * size
    return np.array(im), (pad, pad + asc)


def ease(u, p):
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** p


def composite(frame, im, x0, y0, op):
    """Straight-alpha RGBA sprite onto the frame at an integer position (used for shadows)."""
    place(frame, premul(im), float(x0), float(y0), 1.0, 0.0, op)


def premul(im):
    """RGBA uint8 -> premultiplied float32 (so blur and sub-pixel resampling never make dark fringes)."""
    f = im.astype(np.float32) / 255.0
    f[..., :3] *= f[..., 3:4]
    return f


def place(frame, pm, x, y, sc, blur, op):
    """Draw a premultiplied sprite with its top-left at the exact (float) frame position x, y, scaled
    by sc and blurred by sigma `blur` (frame pixels). Positions and sizes are never rounded, so slow
    drifts and scale changes move smoothly instead of stepping a whole pixel at a time."""
    if op <= 0.003:
        return
    if blur > 0.05:
        pm = cv2.GaussianBlur(pm, (0, 0), blur / max(sc, 1e-3))
    H, W = frame.shape[:2]
    h, w = pm.shape[:2]
    pad = 2
    ix, iy = int(np.floor(x)) - pad, int(np.floor(y)) - pad
    ow, oh = int(np.ceil(w * sc)) + 2 * pad + 1, int(np.ceil(h * sc)) + 2 * pad + 1
    M = np.float32([[sc, 0, x - ix], [0, sc, y - iy]])
    out = cv2.warpAffine(pm, M, (ow, oh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    xa, ya, xb, yb = max(ix, 0), max(iy, 0), min(ix + ow, W), min(iy + oh, H)
    if xa >= xb or ya >= yb:
        return
    o = out[ya - iy:yb - iy, xa - ix:xb - ix]
    a = o[..., 3:4] * op
    roi = frame[ya:yb, xa:xb].astype(np.float32)
    frame[ya:yb, xa:xb] = np.clip(roi * (1 - a) + o[..., 2::-1] * 255.0 * op, 0, 255).astype(np.uint8)


ENTER = {  # frames, ease power, from (dx_h, dy_h), scale0, blur0 (in h)
    "rise":  dict(n=9, p=2.5, dx=0.0, dy=2.0, s0=1.0, b0=0.22),
    "slide": dict(n=7, p=2.5, dx=1.6, dy=0.0, s0=1.0, b0=0.22),
    "punch": dict(n=9, p=2.5, dx=0.0, dy=2.0, s0=1.0, b0=0.22),  # = rise (his note, 2026-12-01)
    "fade":  dict(n=3, p=2.0, dx=0.0, dy=0.0, s0=1.0, b0=0.15),
}
DRIFT = {"rise": (0.0, -0.12), "punch": (0.0, -0.12), "slide": (0.5, 0.0), "fade": (0.0, 0.0)}  # h per second


class Word:
    """One word. x = left edge, y = baseline, in the 1080x1920 frame.
    kind: rise | slide | punch | fade; side = +1 comes from the right, -1 from the left (slide)."""

    def __init__(self, text, fname, size, color, x, y, t_in, t_out, kind="rise", side=-1, alpha=1.0,
                 tracking=0.0, stroke=0, shadow=False, t_settle_extra=0.0, glow=None):
        self.img, (self.ax, self.ay) = sprite(text, fname, size, color, tracking, stroke)
        self.pm = premul(self.img)
        self.x, self.y, self.t_in, self.t_out, self.alpha = x, y, t_in, t_out, alpha
        self.h = cap_height(fname, size)
        self.k = ENTER[kind]
        self.kind, self.side = kind, side
        self.n_out = 3
        self.shadow = None
        if shadow:
            sh = self.img.copy(); sh[..., :3] = 0
            sh[..., 3] = cv2.GaussianBlur(sh[..., 3], (0, 0), size * 0.18)
            self.shadow = premul(sh)
        self.glow = None
        if glow:
            gl = self.img.copy(); gl[..., :3] = glow
            gl[..., 3] = cv2.GaussianBlur(gl[..., 3], (0, 0), size * 0.12)
            self.glow = premul(gl)

    def state(self, t):
        if t < self.t_in or t > self.t_out:
            return None
        k = self.k
        u = (t - self.t_in) / (k["n"] * F)
        e = ease(u, k["p"])
        sgn = self.side if self.kind == "slide" else 1
        dx = (1 - e) * k["dx"] * sgn * self.h
        dy = (1 - e) * k["dy"] * self.h
        sc = k["s0"] + (1 - k["s0"]) * e
        bl = (1 - ease(u, 2.0)) * k["b0"] * self.h
        op = ease(u * 1.6, 2.0)
        # hold drift, continuing the entrance direction
        ddx, ddy = DRIFT[self.kind]
        held = max(0.0, t - self.t_in)
        dx += -ddx * sgn * self.h * held if self.kind == "slide" else 0
        dy += ddy * self.h * held
        # exit: blur-fade in place
        v = (t - (self.t_out - self.n_out * F)) / (self.n_out * F)
        if v > 0:
            op *= 1 - min(v, 1)
            bl += min(v, 1) * 0.2 * self.h
        return op * self.alpha, bl, sc, dx, dy

    def draw(self, frame, t):
        s = self.state(t)
        if s is None:
            return
        op, bl, sc, dx, dy = s
        h, w = self.img.shape[:2]
        cx = self.x + (w - 2 * self.ax) / 2 + dx          # exact centre, never rounded
        x0 = cx - w * sc / 2
        y0 = self.y + dy - self.ay * sc
        if self.shadow is not None:
            place(frame, self.shadow, x0, y0, sc, bl, op * 0.75)
        if self.glow is not None:
            place(frame, self.glow, x0, y0, sc, bl, op * 0.9)
        place(frame, self.pm, x0, y0, sc, bl, op)


class Letters:
    """Word built letter by letter (ref KAMPUS!): each letter grows up from the baseline, starting tall
    and narrow, 1 frame stagger, 4 frames each. Holds with a slow float up, exits with a blur-fade."""

    def __init__(self, text, fname, size, color, cx, y, t_in, t_out, tracking=0.0, stagger=1, n=4):
        f = font(fname, size)
        total = text_width(text, fname, size, tracking)
        x = cx - total / 2
        self.parts = []
        for i, ch in enumerate(text):
            img, (ax, ay) = sprite(ch, fname, size, color)
            self.parts.append((premul(img), ax, ay, x, t_in + i * stagger * F))
            x += f.getlength(ch) + tracking * size
        self.y, self.t_out, self.n, self.h = y, t_out, n, cap_height(fname, size)
        self.t_in = t_in

    def draw(self, frame, t):
        if t < self.t_in or t > self.t_out:
            return
        drift = -0.12 * self.h * (t - self.t_in)
        vo = (t - (self.t_out - 3 * F)) / (3 * F)
        for img, ax, ay, x, t0 in self.parts:
            if t < t0:
                continue
            u = ease((t - t0) / (self.n * F), 2.2)
            sx, sy = 0.35 + 0.65 * u, 1.35 - 0.35 * u
            op = min(1.0, (t - t0) / (2 * F) + 0.15)
            bl = (1 - u) * 0.12 * self.h
            if vo > 0:
                op *= 1 - min(vo, 1)
                bl += min(vo, 1) * 0.2 * self.h
            pm = cv2.GaussianBlur(img, (0, 0), bl) if bl > 0.05 else img
            h, w = pm.shape[:2]
            cx = x + (w - 2 * ax) / 2
            M = np.float32([[sx, 0, 0], [0, sy, 0]])
            # stretch around the letter's baseline centre, then place at the exact float position
            x0, y0 = cx - w * sx / 2, self.y + drift - ay * sy
            ix, iy = int(np.floor(x0)) - 2, int(np.floor(y0)) - 2
            M[0, 2], M[1, 2] = x0 - ix, y0 - iy
            ow, oh = int(np.ceil(w * sx)) + 5, int(np.ceil(h * sy)) + 5
            out = cv2.warpAffine(pm, M, (ow, oh), flags=cv2.INTER_LINEAR, borderValue=0)
            place(frame, out, float(ix), float(iy), 1.0, 0.0, op)


def punch(text, size, cx, y, t_in, t_out, ghosts=3):
    """Anton caps word from below + outlined ghost copies stacked under it, 0.2 s after it lands."""
    w = text_width(text, "anton", size)
    x = cx - w / 2
    els = [Word(text, "anton", size, WHITE, x, y, t_in, t_out, kind="punch")]
    land = t_in + 9 * F
    for k in range(1, ghosts + 1):
        g = Word(text, "anton", size, WHITE, x, y + k * size * 0.86, land + 0.2 + 0.07 * (k - 1), t_out,
                 kind="rise", stroke=2, alpha=[0.34, 0.18, 0.08][k - 1])
        els.append(g)
    return els
