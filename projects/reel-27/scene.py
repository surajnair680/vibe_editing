"""reel-27 reaction part: Salman's clip in a tilted card top right, him in front (cut-out), hook box on top.
frame(t) -> 1080x1920 BGR uint8.  Used by work/stills.py and the render."""
import cv2, numpy as np, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
CARD = f"{ROOT}/raw/salman_cut.mp4"
# edit list in frames: (clip, first source frame, length). Sync measured from his audio bleeding into the
# reaction mic (envelope correlation): his video starts at react1 9.34 s (frame 280); react2 frame 0 = his 2.66 s.
EDIT = [("react1", 0, 18),      # 0.0-0.6 s: camera pull-out (visual hook); v2: cut as the camera lands (his note: no delay)
        ("react1", 280, 80),    # 1.0-3.67 s: his video starts playing (turn to press play, 6.5-9.3 s, cut)
        ("react2", 0, 190)]     # 3.67-10.0 s: the stare, until "6 to 8 reps"
CONTEXT = (15, 53)              # "Bhai, context kaha hai?": raw/context.mp4 frames 15-67 (0.50-2.27 s; mic already up,
                                #  voice decayed before he lowers it)
CARD_START = 18                 # edit frame where his video (card frame 0) starts
TOTAL = sum(e[2] for e in EDIT)


def source(fe):
    """edit frame -> (clip, source frame)"""
    for clip, f0, n in EDIT:
        if fe < n: return clip, f0 + fe
        fe -= n
    clip, f0, n = EDIT[-1]; return clip, f0 + n - 1


# him: scaled 1.1 and pushed left so the card has room on the right (bottom edge stays on the frame bottom)
BG_SCALE, BG_X = 1.10, -150
# card corners TL, TR, BR, BL: right edge a bit taller = turned slightly toward camera on the right
QUAD = np.float32([[420, 255], [1050, 225], [1050, 1355], [420, 1320]])   # v2: bigger card (was 480 px wide), high enough that his hair clears the "12-15 REPS" label
HOOK = [("12-15 reps are ", "USELESS? "), ]


def _read(path, t):
    cap = cv2.VideoCapture(path)
    cap.set(cv2.CAP_PROP_POS_FRAMES, round(t * FPS))
    ok, img = cap.read(); cap.release()
    return img


def _bg_transform(img):
    m = np.float32([[BG_SCALE, 0, BG_X], [0, BG_SCALE, H - H * BG_SCALE]])
    return cv2.warpAffine(img, m, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)


def _card_layers(card):
    h, w = card.shape[:2]
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    M = cv2.getPerspectiveTransform(src, QUAD)
    rgb = cv2.warpPerspective(card, M, (W, H), flags=cv2.INTER_LANCZOS4)
    a = cv2.warpPerspective(np.full((h, w), 255, np.uint8), M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
    sh = cv2.GaussianBlur(np.roll(np.roll(a, 18, 0), -14, 1), (0, 0), 22) * 0.75
    return rgb, a, sh


def _hook_layer():
    """white rounded box, bold black text, red cross emoji; returns RGBA canvas"""
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 66)
    fb = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 66)
    emo = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    a, b = "12-15 reps are ", "USELESS?"
    wa, wb = d.textlength(a, font=f), d.textlength(b, font=fb)
    ew = 76
    tw = wa + wb + 14 + ew
    x0 = (W - tw) / 2; y0 = 120
    pad_x, pad_y = 34, 26
    d.rounded_rectangle([x0 - pad_x, y0 - pad_y, x0 + tw + pad_x, y0 + 80 + pad_y], 26, fill=(255, 255, 255, 255))
    d.text((x0, y0), a, font=f, fill=(12, 12, 12, 255))
    d.text((x0 + wa, y0), b, font=fb, fill=(12, 12, 12, 255))
    e = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
    ImageDraw.Draw(e).text((0, 0), "❌", font=emo, embedded_color=True)
    e = e.crop(e.getbbox()).resize((ew, ew), Image.LANCZOS)
    canvas.alpha_composite(e, (int(x0 + wa + wb + 14), int(y0 + 4)))
    arr = np.array(canvas).astype(np.float32) / 255
    return arr[..., [2, 1, 0]], arr[..., 3]


_HOOK = None


def _shift(z, dx):
    if dx <= 0: return z
    o = np.zeros_like(z); o[:, dx:] = z[:, :-dx]; return o


def _ease(x):
    x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def frame(t):
    global _HOOK
    fe = round(t * FPS)
    react_end = sum(e[2] for e in EDIT)
    if fe >= react_end + CONTEXT[1]:        # voiceover part: his day as a vlog (work/broll.py), no hook box
        import sys; sys.path.insert(0, f"{ROOT}/work"); import broll
        return broll.frame(fe)
    if fe >= react_end:                     # context clip: him full screen, no card
        if _HOOK is None: _HOOK = _hook_layer()
        f = CONTEXT[0] + min(fe - react_end, CONTEXT[1] - 1)
        out = _read(f"{ROOT}/raw/context.mp4", f / FPS).astype(np.float32)
        hr, ha = _HOOK
        out = out * (1 - ha[..., None]) + hr * 255 * ha[..., None]
        return np.clip(out, 0, 255).astype(np.uint8)
    clip, f = source(fe)
    me = _read(f"{ROOT}/raw/{clip}.mp4", f / FPS)
    alpha = cv2.imread(f"{ROOT}/work/matte/{clip}/{f:05d}.png", 0).astype(np.float32) / 255
    bg = _bg_transform(me).astype(np.float32)
    al = _bg_transform(cv2.merge([alpha] * 3))[..., 0]
    out = bg.copy()
    # v4 (his note): card is there from frame 0, paused on his first frame, and plays from CARD_START
    card = _read(CARD, max(0, fe - CARD_START) / FPS)
    crgb, ca, sh = _card_layers(card)
    out = out * (1 - sh[..., None])
    out = out * (1 - ca[..., None]) + crgb.astype(np.float32) * ca[..., None]
    out = out * (1 - al[..., None]) + bg * al[..., None]          # him in front of the card
    if _HOOK is None: _HOOK = _hook_layer()
    hr, ha = _HOOK
    out = out * (1 - ha[..., None]) + hr * 255 * ha[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)
