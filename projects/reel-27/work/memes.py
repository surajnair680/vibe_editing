"""reel-27 meme cards (his timeline notes on list-v1, 2026-12-10): his own images in a white rounded card with a soft
shadow, centred over the B-roll, rising in with an eased fade on the spoken word (same motion as the lateral raise
card, work/overlay.py). Files in assets/memes/ (sent by him in chat). Times are edit seconds."""
import os, cv2, numpy as np
from PIL import Image, ImageSequence, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, W, H = 30, 1080, 1920
VER = "2"
IN_DUR, OUT_DUR, RISE, PAD, RAD = 0.40, 0.25, 60, 0, 30     # v2: no white border (his note)
# (file, in, out, picture width, why)
CARDS = [
    ("spongebob_scream.gif", 36.65, 39.67, 660, "'a cardio exercise and not a muscle building exercise'"),
    ("fish_bored.jpg",       78.49, 80.57, 520, "'high reps because it is so boring'"),
    ("panvel_meme.jpg",      83.33, 84.97, 400, "'phataak se Panvel nikalna hai' (in a hurry)"),
    ("sisyphus.jpg",         91.29, 93.63, 620, "'that is effort'"),
]
# out times sit on the next caption phrase start, so the caption never jumps mid-phrase
FR = [(round(a * FPS), round(b * FPS)) for _, a, b, _, _ in CARDS]
_c = {}


def card(k):
    """(frames [BGR], ms per frame, alpha, shadow) for card k, card size = picture + white border"""
    if k not in _c:
        f, a, b, w, _ = CARDS[k]; im = Image.open(f"{ROOT}/assets/memes/{f}")
        fr = [x.convert("RGB") for x in ImageSequence.Iterator(im)]          # copy each frame (iterator reuses one)
        dur = im.info.get("duration", 100) or 100
        h = round(w * fr[0].height / fr[0].width); cw, ch = w + 2 * PAD, h + 2 * PAD
        pics = []
        for x in fr:
            base = Image.new("RGB", (cw, ch), (255, 255, 255))
            pm = Image.new("L", (w, h), 0); ImageDraw.Draw(pm).rounded_rectangle((0, 0, w - 1, h - 1), max(1, RAD - PAD), fill=255)
            base.paste(x.resize((w, h), Image.LANCZOS), (PAD, PAD), pm)
            pics.append(cv2.cvtColor(np.array(base), cv2.COLOR_RGB2BGR).astype(np.float32))
        m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), RAD, fill=255)
        sh = Image.new("L", (cw + 120, ch + 120), 0)
        ImageDraw.Draw(sh).rounded_rectangle((66, 74, 66 + cw, 74 + ch), RAD, fill=120)
        _c[k] = (pics, dur, np.array(m, np.float32) / 255, np.array(sh.filter(ImageFilter.GaussianBlur(18)), np.float32) / 255)
    return _c[k]


def at(fe):
    for k, (a, b) in enumerate(FR):
        if a <= fe < b: return k
    return None


def size(k):
    pics = card(k)[0]; return pics[0].shape[1], pics[0].shape[0]


def pos(k):
    """centred, a little above the middle so the caption fits under it"""
    cw, ch = size(k); return (W - cw) / 2, (H - ch) / 2 - 90


def bottom(k): return pos(k)[1] + size(k)[1]


def apply(img, fe):
    k = at(fe)
    if k is None: return img
    t = fe / FPS; _, a, b, _, _ = CARDS[k]
    p = 1 - (1 - min(1, (t - a) / IN_DUR)) ** 3; q = min(1, max(0, (b - t) / OUT_DUR)); op = p * q
    pics, dur, m, sh = card(k); pic = pics[int((t - a) * 1000 / dur) % len(pics)]
    x, y = pos(k); y += RISE * (1 - p)
    M = np.float32([[1, 0, x], [0, 1, y]]); Ms = np.float32([[1, 0, x - 66], [0, 1, y - 74]])   # sub-pixel rise
    shf = cv2.warpAffine(sh, Ms, (W, H)); cw = cv2.warpAffine(pic * m[..., None], M, (W, H)); mw = cv2.warpAffine(m, M, (W, H))
    out = img.astype(np.float32) * (1 - shf[..., None] * op)
    out = out * (1 - mw[..., None] * op) + cw * op
    return np.clip(out, 0, 255).astype(np.uint8)
