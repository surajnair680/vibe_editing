"""reel-27 running outline (v3: top left, current point only) (his ask, 2026-12-10): the three things and their sub-points on the left, inside the
safe zone, transparent (text + soft shadow, no box). Each line slides in from the right with an eased fade on its
spoken word; the section he is on is bright, the others dimmed. Leaves after "Panvel nikalna hai." (84.6 s).
Times are edit seconds (voice starts at 341/30 s): see work/transcripts/voice_clean/words_roman.json."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, W, H = 30, 1080, 1920
VER = "3"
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


FLEX = (1, 3, 4, 2)          # mirror flexing clips: captions go below his hands there (captions.y_at)


def compact(fe):
    """True in the flexing beats: only the current point and its sub-points, small, above his head"""
    import broll
    return any(c in FLEX and f0 <= fe < f0 + n for c, sin, f0, n in broll.plan())


COMPACT_Y = 190          # below the Reels top bar, above his head


SWAP = 0.3               # old point fades out while the next slides in (no hard swap)


def stack(cur):
    y = COMPACT_Y; ys = {}
    for i, l in enumerate(LINES):
        if l[0] == "h" and (cur == 0 or l[3] == cur): ys[i] = y; y += H_GAP
    for i, l in enumerate(LINES):
        if l[0] == "s" and l[3] == cur: ys[i] = y; y += S_GAP
    return ys


def sec_start(cur):
    return dict((k, at) for at, k in SECTION_AT).get(cur, LINES[0][2])


def draw(out, t, ys, start, fade):
    for i, (kind, text, at, sec) in enumerate(LINES):
        if t < at or i not in ys: continue
        p = ease(min(1, (t - max(at, start)) / IN_DUR)) if t >= start else 1.0
        sp = sprite(i)
        x = X0 + (30 if kind == "s" else 0) + SLIDE * (1 - p); y = ys[i]
        M = np.float32([[1, 0, x], [0, 1, y]])                          # sub-pixel slide
        a = cv2.warpAffine(sp[..., 3], M, (W, H)) * p * fade
        rgb = cv2.warpAffine(sp[..., :3] * sp[..., 3:4], M, (W, H))     # premultiplied
        out = out * (1 - a[..., None]) + (rgb[..., ::-1] * 255) * p * fade
    return out


def apply(img, fe):
    """v3 (his note): always compact, top left like the flexing beats. While he names the three things the three
    points stack; from "Exercise selection yaani ki" only the current point and its sub-points show."""
    if not active(fe): return img
    t = fe / FPS; out = img.astype(np.float32); cur = section(t); st = sec_start(cur)
    q = min(1, max(0, (T_END - t) / OUT_DUR))
    if cur and t - st < SWAP:                                          # previous point fading out
        prev = section(st - 0.01)
        out = draw(out, t, stack(prev), -1, q * (1 - (t - st) / SWAP))
    out = draw(out, t, stack(cur), st if cur else -1, q)
    return np.clip(out, 0, 255).astype(np.uint8)
