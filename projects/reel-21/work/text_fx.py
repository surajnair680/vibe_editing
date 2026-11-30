"""reel-21 text layer, in the look of the Pinterest reference (refs/ref1.mp4).

Measured from the reference (23.976 fps, 720x1280, scaled to 1080x1920 here):
- every word appears on the frame it is spoken: blur-in about 7 frames (0.29 s), gaussian blur
  from heavy to sharp, opacity 0 -> 1, slight scale down (1.10 -> 1.00), small upward drift
- exit: blur-out about 5 frames (blur up, opacity down), shortly before the next phrase lands
- hierarchy: one big white neo-grotesk word (Helvetica Neue Medium, tight tracking) with small
  supporting words in amber light italic (#E9A440), or a light white line
- punch words: heavy condensed caps (Anton) with a bigger blur-in and 3 outlined "ghost" copies
  stacked under it that fade down (ISTALGAN, KAMPUS!, HAMYONBOP in the reference)
- text sits in the empty space on the chest, never on the face
"""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/seraphae/Desktop/vibe_editing"
HN = "/System/Library/Fonts/HelveticaNeue.ttc"
FONTS = {
    "medium": (HN, 10), "light": (HN, 7), "light_it": (HN, 8), "thin": (HN, 12),
    "anton": (f"{ROOT}/.claude/skills/vox-explainer/example/fonts/Anton-400.ttf", 0),
}
WHITE = (255, 255, 255)
AMBER = (233, 164, 64)
FPS = 24000 / 1001


def font(name, size):
    p, i = FONTS[name]
    return ImageFont.truetype(p, size, index=i)


def sprite(text, fname, size, color, tracking=0.0, stroke=0):
    """RGBA sprite of one word, padded so blur has room. Returns (img, (ax, ay)) where ax/ay is the
    left edge / baseline offset inside the sprite."""
    f = font(fname, size)
    pad = int(size * 0.6)
    asc, desc = f.getmetrics()
    w = int(sum(f.getlength(ch) + tracking * size for ch in text)) + 2 * pad
    h = asc + desc + 2 * pad
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = pad
    for ch in text:
        if stroke:
            d.text((x, pad), ch, font=f, fill=(0, 0, 0, 0), stroke_width=stroke, stroke_fill=color + (255,))
        else:
            d.text((x, pad), ch, font=f, fill=color + (255,))
        x += f.getlength(ch) + tracking * size
    return np.array(im), (pad, pad + asc)


def text_width(text, fname, size, tracking=0.0):
    f = font(fname, size)
    return sum(f.getlength(ch) + tracking * size for ch in text)


def ease_out(u):
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** 3


class El:
    """One word on screen. x = left edge, y = baseline (1080x1920 frame)."""

    def __init__(self, text, fname, size, color, x, y, t_in, t_out, tracking=0.0, punch=False,
                 stroke=0, alpha=1.0, dur_in=None, dur_out=0.21, blur=None, drift=None, shadow=False):
        self.img, (self.ax, self.ay) = sprite(text, fname, size, color, tracking, stroke)
        self.x, self.y, self.t_in, self.t_out, self.alpha = x, y, t_in, t_out, alpha
        self.dur_in = dur_in or (0.38 if punch else 0.29)
        self.dur_out = dur_out
        self.blur = blur or (size * (0.28 if punch else 0.22))
        self.scale0 = 1.18 if punch else 1.10
        self.drift = size * 0.12 if drift is None else drift
        self.shadow = None
        if shadow:  # soft dark glow behind the word so it reads over busy areas (ghost copies, hands)
            sh = self.img.copy(); sh[..., :3] = 0
            sh[..., 3] = cv2.GaussianBlur(sh[..., 3], (0, 0), size * 0.18)
            self.shadow = sh

    def state(self, t):
        if t < self.t_in or t > self.t_out:
            return None
        u = ease_out((t - self.t_in) / self.dur_in)
        op, bl, sc, dy = u, (1 - u) * self.blur, self.scale0 + (1 - self.scale0) * u, (1 - u) * self.drift
        if t > self.t_out - self.dur_out:
            v = (t - (self.t_out - self.dur_out)) / self.dur_out
            v = v * v
            op *= 1 - v
            bl += v * self.blur * 0.7
        return op * self.alpha, bl, sc, dy

    def draw(self, frame, t):
        s = self.state(t)
        if s is None or s[0] <= 0.003:
            return
        op, bl, sc, dy = s
        im = self.img
        if abs(sc - 1) > 1e-3:
            im = cv2.resize(im, None, fx=sc, fy=sc, interpolation=cv2.INTER_LINEAR)
        if bl > 0.4:
            im = cv2.GaussianBlur(im, (0, 0), bl)
        if self.shadow is not None:
            shd = cv2.resize(self.shadow, (im.shape[1], im.shape[0]))
            cx_ = self.x + (self.img.shape[1] - 2 * self.ax) / 2
            composite(frame, shd, int(round(cx_ - im.shape[1] / 2)), int(round(self.y - self.ay * sc + dy)), op * 0.75)
        ax, ay = self.ax * sc, self.ay * sc
        # scale around the word's centre so it settles in place
        cx = self.x + (self.img.shape[1] - 2 * self.ax) / 2
        x0 = int(round(cx - (im.shape[1] / 2)))
        y0 = int(round(self.y - ay + dy - (self.img.shape[0] * (sc - 1)) * 0.0))
        composite(frame, im, x0, y0, op)


def composite(frame, im, x0, y0, op):
    H, W = frame.shape[:2]
    h, w = im.shape[:2]
    xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if xa >= xb or ya >= yb:
        return
    s = im[ya - y0:yb - y0, xa - x0:xb - x0].astype(np.float32)
    a = s[..., 3:4] / 255.0 * op
    rgb = s[..., 2::-1]  # RGBA -> BGR
    roi = frame[ya:yb, xa:xb].astype(np.float32)
    frame[ya:yb, xa:xb] = (roi * (1 - a) + rgb * a).astype(np.uint8)


def punch(text, size, cx, y, t_in, t_out, ghosts=3):
    """Anton caps word centred on cx with outlined ghost copies stacked beneath (reference ISTALGAN)."""
    w = text_width(text, "anton", size, 0.0)
    x = cx - w / 2
    els = [El(text, "anton", size, WHITE, x, y, t_in, t_out, punch=True)]
    for k in range(1, ghosts + 1):
        els.append(El(text, "anton", size, WHITE, x, y + k * size * 0.86, t_in + 0.10 + 0.06 * k, t_out,
                      punch=True, stroke=2, alpha=[0.34, 0.18, 0.08][k - 1], drift=0))
    return els

