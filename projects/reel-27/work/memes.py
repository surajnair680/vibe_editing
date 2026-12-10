"""reel-27 meme cards (his timeline notes on list-v1, 2026-12-10): his own images (v3: square, no border) with a soft
shadow, centred over the B-roll, rising in with an eased fade on the spoken word (same motion as the lateral raise
card, work/overlay.py). Files in assets/memes/ (sent by him in chat). Times are edit seconds."""
import os, cv2, numpy as np
from PIL import Image, ImageSequence, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, W, H = 30, 1080, 1920
VER = "5"
IN_DUR, OUT_DUR, RISE, PAD, RAD = 0.40, 0.25, 60, 0, 0      # v3: no white border, square corners (his notes)
# (file, in, out, picture width, place, why); place "tr" = small, top right (first quadrant, clear of him), "c" = centred
CARDS = [
    ("spongebob_scream.gif", 36.65, 39.67, 440, "tr", "'a cardio exercise and not a muscle building exercise'"),
    ("fish_bored.jpg",       78.49, 80.57, 330, "tr", "'high reps because it is so boring' (over his back flex)"),
    ("panvel_meme.jpg",      83.33, 84.97, 400, "c",  "'phataak se Panvel nikalna hai' (in a hurry)"),
    ("sisyphus.jpg",         91.29, 93.63, 620, "c",  "'that is effort'"),
    ("VIDEO",                97.47, 101.43, 540, "c", "'The last rep should look like a struggling rep' (his preacher curl, HDR)"),
]
VIDEO, V_IN, V_ROWS = "raw/extra/struggle_rep.mp4", 0.8, (161, 1759)   # the file has black bars outside these rows
# out times sit on the next caption phrase start, so the caption never jumps mid-phrase
FR = [(round(a * FPS), round(b * FPS)) for _, a, b, _, _, _ in CARDS]
_c = {}


def card(k):
    """(frames [BGR], ms per frame, alpha, shadow) for card k, card size = picture + white border"""
    if k not in _c:
        f, a, b, w, _, _ = CARDS[k]
        if f == "VIDEO":                                                     # his clip, frame for frame at 30 fps
            import broll
            cap = cv2.VideoCapture(f"{ROOT}/{VIDEO}"); cap.set(cv2.CAP_PROP_POS_FRAMES, round(V_IN * FPS)); fr = []
            for _ in range(round((b - a) * FPS) + 1):
                ok, x = cap.read()
                if not ok: break
                x = broll.hdr(x[V_ROWS[0]:V_ROWS[1]]); fr.append(Image.fromarray(cv2.cvtColor(x, cv2.COLOR_BGR2RGB)))
            dur = 1000 / FPS
        else:
            im = Image.open(f"{ROOT}/assets/memes/{f}")
            fr = [x.convert("RGB") for x in ImageSequence.Iterator(im)]      # copy each frame (iterator reuses one)
            dur = im.info.get("duration", 100) or 100
        h = round(w * fr[0].height / fr[0].width); cw, ch = w + 2 * PAD, h + 2 * PAD
        pics = []
        for x in fr:
            base = Image.new("RGB", (cw, ch), (255, 255, 255))
            pm = Image.new("L", (w, h), 0); ImageDraw.Draw(pm).rectangle((0, 0, w - 1, h - 1), fill=255)
            base.paste(x.resize((w, h), Image.LANCZOS), (PAD, PAD), pm)
            pics.append(cv2.cvtColor(np.array(base), cv2.COLOR_RGB2BGR).astype(np.float32))
        m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rectangle((0, 0, cw - 1, ch - 1), fill=255)
        sh = Image.new("L", (cw + 120, ch + 120), 0)
        ImageDraw.Draw(sh).rectangle((66, 74, 66 + cw, 74 + ch), fill=120)
        _c[k] = (pics, dur, np.array(m, np.float32) / 255, np.array(sh.filter(ImageFilter.GaussianBlur(18)), np.float32) / 255)
    return _c[k]


def at(fe):
    for k, (a, b) in enumerate(FR):
        if a <= fe < b: return k
    return None


def size(k):
    pics = card(k)[0]; return pics[0].shape[1], pics[0].shape[0]


def pos(k):
    """"c": centred, a little above the middle so the caption fits under it; "tr": top right, under the Reels top bar"""
    cw, ch = size(k)
    if CARDS[k][4] == "tr": return W - cw - 56, (360 if k == 0 else 200)   # SpongeBob under the list's bench line
    return (W - cw) / 2, (H - ch) / 2 - 90


def centred(fe):
    k = at(fe); return k is not None and CARDS[k][4] == "c"


def bottom(k): return pos(k)[1] + size(k)[1]


def apply(img, fe):
    k = at(fe)
    if k is None: return img
    t = fe / FPS; _, a, b, _, _, _ = CARDS[k]
    p = op = 1.0                                     # v5 (his note): straight cut in and out, no rise or fade
    pics, dur, m, sh = card(k); pic = pics[min(fe - FR[k][0], len(pics) - 1)] if CARDS[k][0] == "VIDEO" else pics[int((t - a) * 1000 / dur) % len(pics)]
    x, y = pos(k); y += RISE * (1 - p)
    M = np.float32([[1, 0, x], [0, 1, y]]); Ms = np.float32([[1, 0, x - 66], [0, 1, y - 74]])   # sub-pixel rise
    shf = cv2.warpAffine(sh, Ms, (W, H)); cw = cv2.warpAffine(pic * m[..., None], M, (W, H)); mw = cv2.warpAffine(m, M, (W, H))
    out = img.astype(np.float32) * (1 - shf[..., None] * op)
    out = out * (1 - mw[..., None] * op) + cw * op
    return np.clip(out, 0, 255).astype(np.uint8)
