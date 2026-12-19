"""reel-31 on-screen text. White Inter Bold, soft drop shadow, no animation (his reel-31 note: "the text should be there directly")
, drawn at sub-pixel positions (warpAffine on premultiplied RGBA). Frame size 1080x1920.

Flex part (0 to CUT): the quoted hook, left-aligned over the t-shirt chest, clear of his face and his forearm.
Training part (CUT to end): only the punchline, in yellow, over the floor area under him (clear of his back and arms).
"""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
# "|" = line break. Flex lines are short (left column over the chest), gym lines are wide (floor area).
HOOKS_FLEX = {"A": "\u201cTraining|forearms|directly is|not required\u201d",
              "B": "\u201cTraining|forearms|directly is|a waste of|time\u201d"}
HOOKS_GYM = {"A": "\u201cTraining forearms directly|is not required\u201d",
             "B": "\u201cTraining forearms directly|is a waste of time\u201d"}
PUNCH = "is something only|a fool would say."
CUT = 8.4                      # edit time the training clip starts (make_cut.py: 5.2 + 3.2)
WHITE, YELLOW = (255, 255, 255), (255, 211, 77)
STAGGER, DUR, SLIDE = 0.0, 0.0, 0.0       # his note: no text animation, text is simply there

_cache = {}


def word_img(w, size, color):
    k = (w, size, color)
    if k not in _cache:
        f = ImageFont.truetype(FONT, size)
        x0, y0, x1, y1 = f.getbbox(w)
        pad = 24
        W, H = x1 - x0 + 2 * pad, int(size * 1.25) + 2 * pad
        txt = Image.new("L", (W, H), 0)
        ImageDraw.Draw(txt).text((pad - x0, pad), w, font=f, fill=255)
        sh = txt.filter(ImageFilter.GaussianBlur(7))
        a_t = np.asarray(txt, np.float32) / 255
        a_s = np.roll(np.roll(np.asarray(sh, np.float32) / 255 * 0.65, 3, 0), 2, 1)
        a = a_t + a_s * (1 - a_t)
        rgb = np.zeros((H, W, 3), np.float32)
        col = np.array(color[::-1], np.float32)            # BGR
        rgb[:] = col * a_t[..., None]                       # premultiplied (shadow is black)
        _cache[k] = (np.dstack([rgb, a * 255]).astype(np.float32), x1 - x0, pad)
    return _cache[k]


def wrap(words, size, maxw):
    f = ImageFont.truetype(FONT, size)
    sp = f.getlength(" ")
    lines, cur, w = [], [], 0
    for x in words:
        lw = f.getlength(x)
        if cur and w + sp + lw > maxw:
            lines.append(cur); cur, w = [], 0
        w = w + (sp if cur else 0) + lw
        cur.append(x)
    lines.append(cur)
    return lines, sp


def layout(text, size, maxw, x, y, align, color, t0, lh=1.12):
    """list of (word, size, color, x, y, start time); x is the left edge (align left) or the centre (align centre)"""
    f = ImageFont.truetype(FONT, size)
    sp = f.getlength(" ")
    lines = [ln.split() for ln in text.split("|")]
    out, k = [], 0
    for i, ln in enumerate(lines):
        widths = [f.getlength(w) for w in ln]
        total = sum(widths) + sp * (len(ln) - 1)
        cx = x if align == "left" else x - total / 2
        for w, ww in zip(ln, widths):
            out.append((w, size, color, cx, y + i * size * lh, t0 + k * STAGGER))
            cx += ww + sp; k += 1
    return out, y + len(lines) * size * lh


def ease(u):
    if u != u:                                  # nan from 0/0 when DUR is 0
        return 1.0
    u = min(max(u, 0.0), 1.0)
    return 1 - (1 - u) ** 3


def items(hook, t):
    if t < CUT:
        it, _ = layout(HOOKS_FLEX[hook], 68, 470, 64, 720, "left", WHITE, 0.0)
        return it, False
    # his note: the hook stays in the flex part only; the gym part carries only the punchline
    it2, _ = layout(PUNCH, 74, 980, 540, 1340, "centre", YELLOW, CUT)
    return it2, True


_bands = {}


def _band(H, W, top=1180, bottom=1720, depth=0.42):
    if (H, W) not in _bands:
        y = np.arange(H, dtype=np.float32)
        u = np.clip((y - top) / 160, 0, 1) * np.clip((bottom + 160 - y) / 160, 0, 1)
        _bands[(H, W)] = (1 - depth * u)[:, None, None]
    return _bands[(H, W)]


def draw(frame, t, hook="B"):
    """frame: BGR uint8 1080x1920, returns a new frame with the text"""
    out = frame.astype(np.float32)
    its, gym = items(hook, t)
    if gym:                                   # soft dark band behind the floor text so it reads over the bench bar
        out *= _band(out.shape[0], out.shape[1])
    for w, size, color, x, y, ts in its:
        u = ease((t - ts) / DUR) if DUR > 0 else float(t >= ts)
        if u <= 0:
            continue
        img, _, pad = word_img(w, size, color)
        dx = x - pad + SLIDE * (1 - u)
        dy = y - pad
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        lay = cv2.warpAffine(img, M, (out.shape[1], out.shape[0]), flags=cv2.INTER_LINEAR,
                             borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        a = lay[..., 3:4] / 255 * u
        out = out * (1 - a) + lay[..., :3] * u
    return np.clip(out, 0, 255).astype(np.uint8)
