"""reel-27 running outline (his ask, 2026-12-10): the three things and their sub-points on the left, inside the
safe zone, transparent (text + soft shadow, no box). Each line slides in from the right with an eased fade on its
spoken word; the section he is on is bright, the others dimmed. Leaves after "Panvel nikalna hai." (84.6 s).
Times are edit seconds (voice starts at 341/30 s): see work/transcripts/voice_clean/words_roman.json."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, W, H = 30, 1080, 1920
VER = "2"
V = 341 / FPS
T_END, OUT_DUR = 84.97, 0.35                 # gone by "Lekin" after "Panvel nikalna hai."
X0, Y0 = 64, 470                             # left edge, top of the list (inside the safe zone)
# (kind, text, appears at, section) ; kind "h" = numbered point, "s" = sub-point
LINES = [
    ("h", "1. Exercise selection", 19.03, 1),
    ("h", "2. Training experience", 19.93, 2),
    ("h", "3. Personal preference", 20.83, 3),
    ("s", "Bench press: low-medium reps", 25.69, 1),
    ("s", "Lateral raises: medium-high reps", 41.07, 1),
    ("s", "Beginner: no low reps", 54.65, 2),
    ("s", "Not a beginner: any reps", 68.95, 2),
    ("s", "Me: low-medium reps", 75.45, 3),
    ("s", "Short, intense sessions", 79.91, 3),
]
SECTION_AT = [(22.33, 1), (52.37, 2), (73.67, 3)]   # "Exercise selection yaani ki" / "Second is" / "Third is"
F_IN, F_OUT = round(LINES[0][2] * FPS), round(T_END * FPS)
H_SIZE, S_SIZE, H_GAP, S_GAP = 46, 33, 70, 48
IN_DUR, SLIDE = 0.4, 36
_fonts = {}


def font(kind):
    if kind not in _fonts:
        _fonts[kind] = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf" if kind == "h" else
                                          "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", H_SIZE if kind == "h" else S_SIZE)
    return _fonts[kind]


def layout():
    """y of each line: points in order 1, its subs, 2, its subs, 3, its subs (the slot is kept even before a sub appears)"""
    order = []
    for sec in (1, 2, 3):
        order += [i for i, l in enumerate(LINES) if l[3] == sec and l[0] == "h"]
        order += [i for i, l in enumerate(LINES) if l[3] == sec and l[0] == "s"]
    y, ys = Y0, {}
    for k, i in enumerate(order):
        if k and LINES[i][0] == "h": y += 16                     # a little air before each new point
        ys[i] = y; y += H_GAP if LINES[i][0] == "h" else S_GAP
    return ys


_sprites = {}


def sprite(i):
    """RGBA float sprite of line i with its soft shadow"""
    if i not in _sprites:
        kind, text = LINES[i][0], LINES[i][1]
        f = font(kind); txt = ("–  " if kind == "s" else "") + text
        w = int(f.getlength(txt)) + 40; h = (H_SIZE if kind == "h" else S_SIZE) + 40
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((13, 13), txt, font=f, fill=(0, 0, 0, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255))
        im = im.filter(ImageFilter.GaussianBlur(7))                      # soft shadow (strong: busy gym footage)
        d = ImageDraw.Draw(im); d.text((12, 11), txt, font=f, fill=(255, 255, 255, 255))
        _sprites[i] = np.asarray(im).astype(np.float32) / 255
    return _sprites[i]


def section(t):
    s = 0
    for at, k in SECTION_AT:
        if t >= at: s = k
    return s


def ease(x): return 1 - (1 - x) ** 3


def active(fe): return F_IN <= fe < F_OUT


def bottom():
    """y just under the full list (captions sit here while it is up; in the compact flexing beats they go below
    his hands instead, see captions.y_at)"""
    ys = layout(); i = max(ys, key=ys.get); return ys[i] + (H_GAP if LINES[i][0] == "h" else S_GAP)


FLEX = (1, 3, 4, 2)          # mirror flexing clips: his physique fills the frame, so the list goes compact


def compact(fe):
    """True in the flexing beats: only the current point and its sub-points, small, above his head"""
    import broll
    return any(c in FLEX and f0 <= fe < f0 + n for c, sin, f0, n in broll.plan())


COMPACT_Y = 190          # below the Reels top bar, above his head


def apply(img, fe):
    if not active(fe): return img
    t = fe / FPS; out = img.astype(np.float32); ys = layout(); cur = section(t)
    if compact(fe):          # stack the current section only, from COMPACT_Y
        y = COMPACT_Y; ys = {}
        for i, l in enumerate(LINES):
            if l[3] == cur and l[0] == "h": ys[i] = y; y += H_GAP
        for i, l in enumerate(LINES):
            if l[3] == cur and l[0] == "s": ys[i] = y; y += S_GAP
    q = min(1, max(0, (T_END - t) / OUT_DUR))
    for i, (kind, text, at, sec) in enumerate(LINES):
        if t < at or i not in ys: continue
        p = ease(min(1, (t - at) / IN_DUR))
        dim = 1.0 if cur == 0 or sec == cur else 0.62
        sp = sprite(i); h, w = sp.shape[:2]
        x = X0 + (30 if kind == "s" else 0) + SLIDE * (1 - p); y = ys[i]
        M = np.float32([[1, 0, x], [0, 1, y]])                          # sub-pixel slide
        a = cv2.warpAffine(sp[..., 3], M, (W, H)) * p * q
        rgb = cv2.warpAffine(sp[..., :3] * sp[..., 3:4], M, (W, H))     # premultiplied
        out = out * (1 - a[..., None]) + (rgb[..., ::-1] * 255 * dim) * p * q
    return np.clip(out, 0, 255).astype(np.uint8)
