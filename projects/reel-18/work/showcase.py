# reel-18 showcase: the reference's BEFORE / AFTER layout (refs/ref-pinterest.mp4, measured at 720x1280, x1.5).
# AFTER = the styled reel (style.compose) in the big front panel; BEFORE = the raw cut in black and white,
# smaller, behind its left edge. Orange paper background, labels type on letter by letter and erase at the end.
import numpy as np, cv2, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import style as S
from cuts import CROP_W, CROP_X
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
AFTER = (402, 425, 626, 1108)      # x, y, w, h
BEFORE = (52, 596, 456, 811)
RADIUS = 18
LABEL_COL = (5, 16, 90)            # sampled from the reference label ink (BGR)
F_LABEL = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 84, index=1)   # Bold
F_LABEL_S = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 62, index=1)

def _paper():
    """Matched to samples of the reference (BGR): top middle (43,139,223), edges (6..17, 60..81, 186..202),
    bottom (24,78,182); texture std about 1.5 (fine paper grain, no blotches)."""
    rng = np.random.default_rng(18)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W * 0.55) / (W * 0.72)) ** 2 + ((yy - H * 0.12) / (H * 1.00)) ** 2)
    k = np.clip(r, 0, 1.15)[..., None] ** 1.15
    c0 = np.array([48, 150, 232], np.float32); c1 = np.array([10, 64, 188], np.float32)
    img = c0 * (1 - k) + c1 * k
    n1 = cv2.resize(cv2.GaussianBlur(rng.standard_normal((H // 6, W // 6)).astype(np.float32), (0, 0), 3),
                    (W, H), interpolation=cv2.INTER_CUBIC)
    n1 /= np.abs(n1).max() + 1e-6
    fib = cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), 0.9)
    fib = cv2.GaussianBlur(fib, (9, 1), 0) * 0.6 + fib * 0.4                    # slight horizontal fibres
    img *= (1 + 0.025 * n1)[..., None]
    img += (fib * 2.2)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)
PAPER = _paper()

def _rounded_mask(w, h, r):
    m = np.zeros((h, w), np.uint8)
    cv2.rectangle(m, (r, 0), (w - r, h), 255, -1); cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
    for cx, cy in ((r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1)):
        cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    return cv2.GaussianBlur(m, (3, 3), 0).astype(np.float32)[..., None] / 255
MASK_A = _rounded_mask(AFTER[2], AFTER[3], RADIUS)
MASK_B = _rounded_mask(BEFORE[2], BEFORE[3], RADIUS)

def _shadow(rect, blur, alpha, dy):
    x, y, w, h = rect
    m = np.zeros((H, W), np.float32); cv2.rectangle(m, (x, y + dy), (x + w, y + h + dy), 1.0, -1)
    return (cv2.GaussianBlur(m, (0, 0), blur) * alpha)[..., None]
SH_A = _shadow(AFTER, 22, 0.55, 10)
SH_B = _shadow(BEFORE, 18, 0.45, 8)

def _label_sprites(text, fnt):
    out = []
    for ch in text:
        w = int(fnt.getlength(ch)) + 4
        im = Image.new("L", (w, 110), 0); ImageDraw.Draw(im).text((2, 0), ch, font=fnt, fill=255)
        out.append((np.array(im).astype(np.float32) / 255, fnt.getlength(ch)))
    return out
LAB_A = _label_sprites("AFTER", F_LABEL)
LAB_B = _label_sprites("BEFORE", F_LABEL_S)

def _draw_label(canvas, sprites, x, y_bottom, t, total, cap_h, start=0.10, stagger=0.07, fade=0.18, track=-3):
    """Letters fade in left to right from `start`; in the last 0.6 s they erase right to left (reference)."""
    n = len(sprites); cx = x
    for i, (m, adv) in enumerate(sprites):
        a = np.clip((t - (start + i * stagger)) / fade, 0, 1)
        out0 = total - 0.62 + (n - 1 - i) * stagger * 0.8
        a *= 1 - np.clip((t - out0) / fade, 0, 1)
        if a > 0:
            h, w = m.shape; y0 = int(y_bottom - cap_h - 0.17 * cap_h * 1.6)
            roi = canvas[y0:y0 + h, int(cx):int(cx) + w].astype(np.float32)
            aa = (m * a)[..., None][:roi.shape[0], :roi.shape[1]]
            canvas[y0:y0 + h, int(cx):int(cx) + w] = (roi * (1 - aa) + np.array(LABEL_COL) * aa).astype(np.uint8)
        cx += adv + track

def before_frame(src_bgr, piece):
    """Raw cut, plain 9:16 crop (no grade, no punch-in), black and white like the reference."""
    x = CROP_X[piece]
    fr = src_bgr[:, x:x + CROP_W]
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    g = cv2.convertScaleAbs(g, alpha=1.05, beta=-4)
    return cv2.resize(cv2.cvtColor(g, cv2.COLOR_GRAY2BGR), (BEFORE[2], BEFORE[3]), interpolation=cv2.INTER_AREA)

def compose(t, src_bgr, piece):
    after = S.compose(t, src_bgr, piece)                              # full styled 1080x1920 frame
    after = cv2.resize(after, (AFTER[2], AFTER[3]), interpolation=cv2.INTER_AREA)
    before = before_frame(src_bgr, piece)
    c = PAPER.astype(np.float32)
    c *= 1 - SH_B                                                     # shadows
    x, y, w, h = BEFORE
    c[y:y + h, x:x + w] = c[y:y + h, x:x + w] * (1 - MASK_B) + before * MASK_B
    c *= 1 - SH_A
    x, y, w, h = AFTER
    c[y:y + h, x:x + w] = c[y:y + h, x:x + w] * (1 - MASK_A) + after * MASK_A
    c = c.astype(np.uint8)
    _draw_label(c, LAB_A, AFTER[0] - 2, AFTER[1] - 18, t, S.TOTAL, 62)
    _draw_label(c, LAB_B, BEFORE[0] - 2, BEFORE[1] - 16, t, S.TOTAL, 46, start=0.16)
    if t >= S.VOICE_END:                                              # fade the whole frame to black
        c = (c.astype(np.float32) * (1 - S.ease((t - S.VOICE_END) / S.TAIL))).astype(np.uint8)
    return c
