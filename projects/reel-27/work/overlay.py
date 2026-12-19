"""Lateral raise card (reel-27): his GIF in a white card in the centre, over the B-roll (v2; v1 sat top left
behind him with the fg matte from work/fg_matte.py, he dropped that). Slides in from the left on "lateral" (41.07 s), fades out before "Second is training..." (52.37 s).
The GIF (two poses with a fade) is rebuilt at 30 fps (work/overlay/gif30/), logo painted out."""
import os, glob, cv2, numpy as np
from PIL import Image, ImageSequence, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30
T_IN, T_OUT = 41.07, 52.30           # card fully gone by T_OUT
IN_DUR, OUT_DUR, SLIDE = 0.45, 0.30, 140
SZ, LAB = 600, 84                     # animation size, label strip height (centred on screen, v2)
X, Y = (1080 - SZ) // 2, (1920 - SZ - LAB) // 2
VER = "2"                            # bump when the look changes (forces those beats to re-render)
F_IN, F_OUT = round(T_IN * FPS), round(T_OUT * FPS)


def gif_frames():
    """The GIF is two poses (arms down, arms up), each held 1 s, with a 0.5 s fade between (frame durations
    1000,100x5,1000,100x5 ms). Rebuilt at 30 fps from the two clean key poses: hold 30, fade 15, hold 30, fade 15."""
    d = f"{ROOT}/work/overlay/gif30"
    if not os.path.exists(f"{d}/89.png"):
        os.makedirs(d, exist_ok=True)
        # copy each frame while iterating: the iterator reuses one Image object (keeping references gave the
        # same pose twice, so v1 never moved)
        fr = [f.convert("RGB") for f in ImageSequence.Iterator(Image.open(f"{ROOT}/assets/overlay/lateral_raise.gif"))]
        key = []
        for i in (0, 6):
            f = fr[i].copy(); ImageDraw.Draw(f).rectangle((0, 0, 108, 50), fill=(255, 255, 255))   # logo out
            key.append(cv2.cvtColor(np.array(f.resize((SZ, SZ), Image.LANCZOS)), cv2.COLOR_RGB2BGR).astype(np.float32))
        down, up = key; seq = []
        for k in range(90):
            if k < 30: w = 0
            elif k < 45: w = (k - 30) / 15
            elif k < 75: w = 1
            else: w = 1 - (k - 75) / 15
            w = 0.5 - 0.5 * np.cos(np.pi * w)                         # eased fade
            cv2.imwrite(f"{d}/{k:02d}.png", (down * (1 - w) + up * w).astype(np.uint8))
    return [cv2.imread(p) for p in sorted(glob.glob(f"{d}/*.png"))]


_cache = {}


def _card(i):
    """BGR card image and its alpha (with soft shadow) as full-frame layers, gif frame i"""
    if "frames" not in _cache:
        _cache["frames"] = gif_frames()
        font = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 54)
        h = SZ + LAB
        base = Image.new("RGB", (SZ, h), (255, 255, 255)); dd = ImageDraw.Draw(base); t = "LATERAL RAISES"
        dd.text(((SZ - dd.textlength(t, font=font)) / 2, 26), t, font=font, fill=(18, 18, 18))
        m = Image.new("L", (SZ, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, SZ - 1, h - 1), 44, fill=255)
        sh = Image.new("L", (SZ + 120, h + 120), 0)
        ImageDraw.Draw(sh).rounded_rectangle((66, 74, 66 + SZ, 74 + h), 44, fill=120)
        _cache.update(base=cv2.cvtColor(np.array(base), cv2.COLOR_RGB2BGR), mask=np.array(m, np.float32) / 255,
                      shadow=np.array(sh.filter(ImageFilter.GaussianBlur(18)), np.float32) / 255)
    c = _cache["base"].copy(); fr = _cache["frames"][i % len(_cache["frames"])]
    c[LAB:LAB + SZ] = np.minimum(c[LAB:LAB + SZ], fr)   # white card: multiply-like paste keeps the white clean
    return c, _cache["mask"], _cache["shadow"]


def ease(x): return 1 - (1 - x) ** 3


def apply(img, fe, fg=None):
    """img: 1080x1920 BGR edit frame fe. fg: foreground matte 0..1 (him + his bench), or None"""
    if not (F_IN <= fe < F_OUT): return img
    t = fe / FPS
    p = ease(min(1, (t - T_IN) / IN_DUR)); q = min(1, max(0, (T_OUT - t) / OUT_DUR))
    op = p * q; dx = 0; dy = 60 * (1 - p)
    c, m, sh = _card(fe - F_IN)
    H, W = img.shape[:2]; h = SZ + LAB
    layer = np.zeros((H, W, 3), np.float32); a = np.zeros((H, W), np.float32)
    M = np.float32([[1, 0, X + dx], [0, 1, Y + dy]])                   # sub-pixel rise
    Ms = np.float32([[1, 0, X + dx - 66], [0, 1, Y + dy - 74]])
    shf = cv2.warpAffine(sh, Ms, (W, H)); cw = cv2.warpAffine(c.astype(np.float32) * m[..., None], M, (W, H))
    mw = cv2.warpAffine(m, M, (W, H))
    out = img.astype(np.float32) * (1 - shf[..., None] * op)                   # shadow
    out = out * (1 - mw[..., None] * op) + cw * op                             # card (premultiplied)
    if fg is not None:
        f = fg[..., None]; out = out * (1 - f) + img.astype(np.float32) * f    # him and his bench in front
    return np.clip(out, 0, 255).astype(np.uint8)
