"""reel-31 on-screen text, v2 (his note: top-right "first quadrant", very clearly visible, black background).
Static (no animation: "the text should be there directly"). Each line is a solid box, centred,
in the upper area that is clear in every frame (wall in the flex shots, ceiling in the gym shots),
below Instagram's top bar. Frame size 1080x1920.
  STYLE "black": white Inter ExtraBold on black boxes (punchline in yellow on black)
  STYLE "yellow": black text on yellow boxes for the punchline, white on black for the hook
"""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
# v3 (his note): centred in the upper part, inside Instagram's safe zone (below the top bar ~250 px), ending
# above his biceps (flex close-ups: sleeve ends ~840) and above his upper arm in the gym (box ends by ~460)
HOOK = ["\u201cTraining forearms", "directly is a", "waste of time\u201d"]
PUNCH = ["is something only", "a fool would say."]
CUT = 8.4                       # edit time the gym clip starts
SIZE, CX, TOP = 64, 540, 270   # font px, centre x of the boxes, top of the first box
PADX, PADY, GAP, RAD = 26, 14, 8, 14
WHITE, BLACK, YELLOW = (255, 255, 255), (0, 0, 0), (255, 211, 77)
STYLE = "black"
_cache = {}


def block(lines, fg, bg):
    """one RGBA image of stacked right-aligned boxes; returns (premultiplied BGRA float, width)"""
    k = (tuple(lines), fg, bg)
    if k in _cache:
        return _cache[k]
    f = ImageFont.truetype(FONT, SIZE)
    asc, desc = f.getmetrics()
    lh = asc + desc // 2
    boxes = []
    for ln in lines:
        w = f.getlength(ln)
        boxes.append((w + 2 * PADX, lh + 2 * PADY, ln))
    W = int(max(b[0] for b in boxes)) + 2
    H = int(sum(b[1] for b in boxes) + GAP * (len(boxes) - 1)) + 2
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = 0
    for bw, bh, ln in boxes:
        x0 = (W - bw) / 2
        d.rounded_rectangle([x0, y, x0 + bw, y + bh], RAD, fill=bg + (240,))
        d.text((x0 + PADX, y + PADY - 2), ln, font=f, fill=fg + (255,))
        y += bh + GAP
    a = np.asarray(im, np.float32)
    rgb = a[..., :3][..., ::-1] * (a[..., 3:4] / 255)
    _cache[k] = (np.dstack([rgb, a[..., 3]]), W)
    return _cache[k]


def draw(frame, t, style=None):
    style = style or STYLE
    if t < CUT:
        img, W = block(HOOK, WHITE, BLACK)
    elif style == "yellow":
        img, W = block(PUNCH, BLACK, YELLOW)
    else:
        img, W = block(PUNCH, YELLOW, BLACK)
    out = frame.copy()
    h, w = img.shape[:2]
    x0, y0 = int(round(CX - w / 2)), TOP
    roi = out[y0:y0 + h, x0:x0 + w].astype(np.float32)
    a = img[..., 3:4] / 255
    out[y0:y0 + h, x0:x0 + w] = np.clip(roi * (1 - a) + img[..., :3], 0, 255).astype(np.uint8)
    return out
