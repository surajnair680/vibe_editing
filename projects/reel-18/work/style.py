# reel-18 v2: the AFTER-side style of refs/ref-pinterest.mp4 (see refs/style-spec.md) on the v1 cut.
# Beat list, looks and the per-frame compositor. Render with work/render2.py.
import json, os, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__)); from cuts import PIECES, CROP_W, CROP_X

W, H, FPS = 1080, 1920, 30
VOICE_END = sum(e - s for _, s, e in PIECES)          # 63.0
TAIL = 0.6                                             # v3: fade to black after "Not once." (no hold, no zoom)
TOTAL = VOICE_END + TAIL

SUP = "/System/Library/Fonts/Supplemental/"
F_GOLD = (SUP + "Bodoni 72.ttc", 1)       # Book Italic, emboldened with a stroke
F_SERIF_BOLD = (SUP + "Bodoni 72.ttc", 2)
F_SANS = ("/System/Library/Fonts/HelveticaNeue.ttc", 10)   # Medium
F_SANS_B = ("/System/Library/Fonts/HelveticaNeue.ttc", 1)  # Bold
F_SANS_X = ("/System/Library/Fonts/HelveticaNeue.ttc", 9)  # Condensed Black
_fc = {}
def font(spec, size):
    k = (spec, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(spec[0], size, index=spec[1])
    return _fc[k]

GOLD_TOP, GOLD_BOT = (255, 236, 184), (226, 166, 74)
ORANGE = (242, 122, 26)
BROWN = (52, 30, 16)

# ---------------------------------------------------------------- beat list (edit seconds)
# picture: talking-head segments get a framing scale (punch-ins alternate like the reference).
ZOOM = [  # (start, end, scale)
    (0.0, 3.9, 1.00), (6.15, 9.95, 1.14), (12.7, 14.9, 1.00),
    (14.9, 17.55, 1.00), (22.05, 24.16, 1.15),
    (27.27, 31.5, 1.00), (31.5, 35.15, 1.13),
    (39.03, 43.03, 1.00), (43.03, 44.4, 1.00), (48.25, 50.0, 1.13), (50.0, 55.0, 1.00), (55.0, 57.87, 1.13),
    (57.87, 60.75, 1.00), (60.75, TOTAL, 1.10),
]
# full-screen cutaways: (start, end, kind, image, texts)
# texts: list of (appear_time, style, text); styles: small / gold / serif / osmall / orange
CARDS = [
    (3.90, 6.15, "halftone", "halftone_rep", [(3.90, "small", "Every time I try to dress it up or"), (5.55, "gold", "Cut a corner")]),
    (9.95, 12.70, "goldcard", "gold_atlas", [(9.95, "card_small", "The work doesn't care"), (11.75, "serif", "Who you are")]),
    (17.55, 22.05, "dark", "dark_couch", [(17.85, "small", "It's not going to matter."), (19.0, "small", "It's fine."), (20.65, "key", "Good enough")]),
    (24.16, 27.27, "goldcard", "gold_anvil", [(24.16, "card_small", "Rule no. 1"), (25.70, "serif", "I will do what is required")]),
    (35.15, 39.03, "halftone", "halftone_gym", [(35.15, "small", "smiling back at me like"), (36.60, "gold", "No one else"), (38.05, "small", "is going to do it.")]),
    (44.40, 48.25, "dark", "dark_applause", [(44.40, "small", "Even if it does go well,"), (46.10, "small", "and even if everyone else says"), (47.75, "key", "It's great")]),
]
# lower-third captions over the speaker: (start, end, [(appear_time, style, text), ...])
# styles: setup (small white sans), key (big gold serif), line_s / line_b (white sans two sizes)
CAPS = [
    (0.15, 1.75, [(0.15, "setup", "It just takes"), (0.70, "key", "Work")]),
    (1.75, 3.90, [(1.75, "setup", "Shit loads and shit loads of"), (3.25, "key", "Work")]),
    (6.15, 9.95, [(6.15, "line_s", "I get brutally reminded"), (7.30, "line_b", "The work just needs doing")]),
    (12.70, 14.45, [(12.70, "setup", "It just cares that it"), (14.30, "key", "Gets done")]),
    (15.00, 17.55, [(15.00, "line_s", "I hear the same thoughts"), (16.60, "line_b", "that everyone does")]),
    (22.05, 24.16, [(22.05, "setup", "I hate that. It makes me"), (23.15, "key", "Sick")]),
    (27.40, 31.50, [(27.40, "line_s", "This work needs doing."), (29.60, "line_b", "There's just no way around it")]),
    (31.50, 35.15, [(31.70, "setup", "It's just looking at the"), (34.20, "key", "Face of the work")]),
    (39.50, 43.03, [(39.50, "setup", "And the second one is"), (40.65, "key", "But I'll know")]),
    (43.03, 44.40, [(43.30, "line_s", "And so like,")]),
    (48.25, 50.00, [(48.25, "key", "But I'll know")]),
    (50.00, 55.00, [(50.00, "setup", "It'll rob me of all of the"), (53.35, "key", "Joy")]),
    (55.00, 57.87, [(55.00, "line_s", "Because I'll know that"), (56.85, "line_b", "I could have done better")]),
    (57.95, 60.75, [(57.95, "setup", "I've never regretted"), (59.25, "key", "Working harder")]),
    (60.75, 62.45, [(60.75, "key", "Ever.")]),
    (62.45, TOTAL, [(62.45, "key", "Not once.")]),
]
# white polaroid transitions: (start, end, direction) "out" shrinks the shot into a white frame, "in" grows it out
POLAROID = []   # v3: both polaroids removed (user note)

# ---------------------------------------------------------------- looks
def _grade_lut():
    x = np.arange(256) / 255.0
    s = x + 0.18 * (x - 0.5) * (1 - np.abs(2 * x - 1))          # gentle S contrast
    r = np.clip(s * 1.05 + 0.020 * (1 - s), 0, 1)                 # warm highlights, brown shadows
    g = np.clip(s * 1.00 + 0.008 * (1 - s), 0, 1)
    b = np.clip(s * 0.86 - 0.010 * (1 - s), 0, 1)
    return [(c * 255).astype(np.uint8) for c in (b, g, r)]       # OpenCV order
LUT = _grade_lut()
_yy, _xx = np.mgrid[0:H, 0:W]
_rad = np.sqrt(((_xx - W / 2) / (W * 0.62)) ** 2 + ((_yy - H * 0.45) / (H * 0.62)) ** 2)
VIGNETTE = (1 - 0.32 * np.clip(_rad - 0.35, 0, 1) ** 1.4)[..., None].astype(np.float32)

_yl = np.linspace(0, 1, H)
LOWER = (1 - 0.42 * np.clip((_yl - 0.52) / 0.20, 0, 1) * np.clip((0.97 - _yl) / 0.12, 0.35, 1))[:, None, None].astype(np.float32)

def grade(bgr):
    out = np.dstack([cv2.LUT(bgr[..., i], LUT[i]) for i in range(3)])
    return (out.astype(np.float32) * VIGNETTE).astype(np.uint8)

def ease(t): t = min(max(t, 0.0), 1.0); return 1 - (1 - t) ** 3

# ---------------------------------------------------------------- text sprites (RGBA, cached)
_sc = {}
def sprite(style, text):
    k = (style, text)
    if k in _sc: return _sc[k]
    f, size = STYLE_FONT[style], SIZE[style]
    fnt = font(f, size)
    maxw = 900
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if fnt.getlength(t) > maxw and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur)
    lh = int(size * (1.02 if style in ("key", "gold", "serif") else 1.18))
    pad = 40
    tw = int(max(fnt.getlength(l) for l in lines)) + 2 * pad
    th = lh * len(lines) + 2 * pad + int(size * 0.3)
    mask = Image.new("L", (tw, th), 0); d = ImageDraw.Draw(mask)
    stroke = 3 if style in ("key", "gold") else 0
    for i, l in enumerate(lines):
        lw = fnt.getlength(l)
        x = pad if style in ("serif", "card_small") else (tw - lw) / 2
        d.text((x, pad + i * lh), l, font=fnt, fill=255, stroke_width=stroke, stroke_fill=255)
    m = np.array(mask).astype(np.float32) / 255
    rgba = np.zeros((th, tw, 4), np.float32)
    if style in ("key", "gold"):
        ys = np.linspace(0, 1, th)[:, None]
        for c in range(3): rgba[..., c] = GOLD_TOP[c] * (1 - ys) + GOLD_BOT[c] * ys
        # layers bottom to top: dark drop shadow, warm glow, gold text
        sh = np.roll(cv2.GaussianBlur(m, (0, 0), 9), 5, axis=0) * 0.75
        glow = cv2.GaussianBlur(m, (0, 0), 16) * 0.40
        col = np.zeros((th, tw, 3), np.float32); a = np.zeros((th, tw), np.float32)
        for lay_a, lay_c in ((sh, np.array([20, 10, 4], np.float32)), (glow, np.array([240, 175, 85], np.float32)),
                             (m, rgba[..., :3].copy())):
            col = col * (1 - lay_a[..., None]) * a[..., None] + lay_c * lay_a[..., None]
            na = lay_a + a * (1 - lay_a)
            col = col / np.maximum(na[..., None], 1e-4); a = na
        rgba[..., :3] = col; rgba[..., 3] = a
    else:
        color = {"serif": BROWN, "card_small": BROWN, "osmall": ORANGE, "orange": ORANGE}.get(style, (255, 255, 255))
        rgba[..., :3] = color
        shadow = cv2.GaussianBlur(m, (0, 0), 6) * (0.0 if style in ("serif", "card_small") else 0.55)
        a = np.clip(m + shadow, 0, 1)
        rgba[..., :3] = rgba[..., :3] * (m[..., None] / np.maximum(a[..., None], 1e-4))
        rgba[..., 3] = a
    _sc[k] = rgba
    return rgba

def paste(canvas, rgba, cx, cy, alpha=1.0, blur=0.0, dy=0.0):
    """Alpha-composite an RGBA float sprite (RGB order) centred at (cx, cy) onto a BGR uint8 canvas."""
    if alpha <= 0.002: return
    spr = rgba
    if blur > 0.4: spr = cv2.GaussianBlur(spr, (0, 0), blur)
    h, w = spr.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2 + dy))
    xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if xa >= xb or ya >= yb: return
    s = spr[ya - y0:yb - y0, xa - x0:xb - x0]
    a = s[..., 3:4] * alpha
    roi = canvas[ya:yb, xa:xb].astype(np.float32)
    roi = roi * (1 - a) + s[..., [2, 1, 0]] * a
    canvas[ya:yb, xa:xb] = roi.astype(np.uint8)

def reveal(t, t0, dur=0.28):
    p = ease((t - t0) / dur)
    return p, (1 - p) * 7.0, (1 - p) * 22.0      # alpha, blur, rise

# ---------------------------------------------------------------- cutaway cards
_cards = {}
def card_base(kind, img):
    k = (kind, img)
    if k in _cards: return _cards[k]
    src = cv2.imread(f"assets/codex/{img}.png")
    if src is None:   # placeholder until Codex delivers
        src = np.full((H, W, 3), (60, 140, 200) if kind == "goldcard" else 20, np.uint8)
    h, w = src.shape[:2]; s = max(W / w, H / h) * 1.08
    src = cv2.resize(src, (int(w * s) + 1, int(h * s) + 1), interpolation=cv2.INTER_LANCZOS4)
    y0, x0 = (src.shape[0] - H) // 2, (src.shape[1] - W) // 2
    src = src[y0:y0 + H, x0:x0 + W]
    if kind == "halftone":
        g = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
        g = cv2.GaussianBlur(g, (0, 0), 3)
        g = np.clip((g - 0.06) / 0.80, 0, 1) ** 0.85
        cell = 10; out = np.zeros((H, W), np.float32)
        for yy in range(0, H, cell):
            for xx in range(0, W, cell):
                v = g[min(yy + cell // 2, H - 1), min(xx + cell // 2, W - 1)]
                r = cell * 0.62 * math.sqrt(v)
                if r > 0.6: cv2.circle(out, (xx + cell // 2, yy + cell // 2), int(round(r)), 1.0, -1, cv2.LINE_AA)
        out = cv2.GaussianBlur(out, (0, 0), 0.6)
        out = np.maximum(out, g * 0.38)                            # dimmed photo under the dots keeps it readable
        tone = np.array([200, 215, 230], np.float32)   # warm grey (BGR)
        src = (out[..., None] * tone).astype(np.uint8)
    elif kind == "goldcard":
        wash = np.clip(1 - _yy / (H * 0.44), 0, 1) ** 1.2 * np.clip(1.25 - _xx / (W * 1.05), 0, 1)
        wash = np.clip(wash * 1.15, 0, 0.88)[..., None]
        cream = np.array([150, 205, 238], np.float32)             # light gold (BGR)
        grad = cream * (1 - 0.18 * (_yy / H))[..., None]
        src = (src.astype(np.float32) * (1 - wash) + grad * wash).astype(np.uint8)
    elif kind == "dark":
        src = grade((src.astype(np.float32) * 0.85).astype(np.uint8))
    _cards[k] = src
    return src

# ---------------------------------------------------------------- word-by-word text (v3, user note)
# Every word slides in from the right with an eased fade as it is spoken; groups leave the same way, to the left.
SIZE = {"key": 150, "gold": 124, "setup": 50, "small": 46, "line_s": 50, "line_b": 64, "serif": 128, "card_small": 50}
LINE = {"key": 0.92, "gold": 0.92, "serif": 0.90}           # line height as a share of the font size (tight)
IN_DUR, IN_DX, OUT_DUR, OUT_DX = 0.38, 70, 0.25, 50

def layout(style, text, maxw=900):
    fnt = font(STYLE_FONT[style], SIZE[style])
    lines, cur = [], []
    for wd in text.split():
        if cur and fnt.getlength(" ".join(cur + [wd])) > maxw: lines.append(cur); cur = [wd]
        else: cur.append(wd)
    lines.append(cur)
    lh = SIZE[style] * LINE.get(style, 1.12)
    sp = fnt.getlength(" ")
    out = []
    for i, ws in enumerate(lines):
        lw = sum(fnt.getlength(w) for w in ws) + sp * (len(ws) - 1); x0 = 0.0
        for wd in ws:
            wl = fnt.getlength(wd)
            out.append((wd, x0 + wl / 2, lw, i * lh)); x0 += wl + sp
    return out, lh * len(lines)

STYLE_FONT = {"key": F_GOLD, "gold": F_GOLD, "serif": F_SERIF_BOLD, "card_small": F_SANS,
              "setup": F_SANS, "small": F_SANS, "line_s": F_SANS, "line_b": F_SANS_B}

import re as _re
ONSETS = json.load(open(os.path.join(os.path.dirname(__file__), "word_onsets.json")))
LEAD = 0.06          # a word starts its slide this much before it is heard, so it is readable as it is said
def _norm(w): return _re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))
_wt = {}
def word_times(items, end):
    """v4: each word appears at its measured spoken onset (work/word_onsets.json). Words that are not
    spoken (e.g. "Rule no. 1") or not found fall back to the item time."""
    key = tuple(items)
    if key in _wt: return _wt[key]
    res = []
    for ta, st, tx in items:
        toks = [_norm(w) for w in tx.split()]
        i = next((k for k, o in enumerate(ONSETS) if o["t"] >= ta - 0.6), len(ONSETS))
        times = []
        for tok in toks:
            hit = None
            for k in range(i, min(i + 6, len(ONSETS))):
                ow = _norm(ONSETS[k]["w"])
                if ow == tok or (len(ow) > 3 and len(tok) > 3 and (tok.startswith(ow) or ow.startswith(tok))):
                    hit = k; break
            if hit is None: times.append(None)
            else: times.append(ONSETS[hit]["t"] - LEAD); i = hit + 1
        if all(x is None for x in times): times = [ta + 0.12 * k for k in range(len(toks))]
        else:
            for k in range(len(times)):          # fill gaps from neighbours
                if times[k] is None: times[k] = times[k - 1] + 0.1 if k else next(x for x in times if x is not None)
        res.append(times)
    _wt[key] = res
    return res

def _word_times_old(items, end):
    res = []
    for j, (ta, st, tx) in enumerate(items):
        n = len(tx.split()); nxt = items[j + 1][0] if j + 1 < len(items) else min(end, ta + 1.6)
        step = min(0.16, max(0.05, (nxt - ta - 0.25) / max(n, 1)))
        res.append([ta + k * step for k in range(n)])
    return res

def draw_block(fr, t, items, t_end, cx, cy, align="center", left=80, gap=8, out=True, lo=None):
    """Lay out items (stacked, centred on cy) and animate them word by word."""
    lays = [layout(st, tx) for (_, st, tx) in items]
    total = sum(h for _, h in lays) + gap * (len(lays) - 1)
    y = cy - total / 2
    wts = [[max(lo, x) if lo is not None else x for x in ts] for ts in word_times(items, t_end)]
    q = ease((t - (t_end - OUT_DUR)) / OUT_DUR) if out else 0.0
    for (ta, st, tx), (words, h), times in zip(items, lays, wts):
        for (wd, wx, lw, ly), tw in zip(words, times):
            if t < tw: continue
            p = ease((t - tw) / IN_DUR)
            a = p * (1 - q)
            dx = (1 - p) * IN_DX - q * OUT_DX
            x = (left + wx) if align == "left" else (cx - lw / 2 + wx)
            spr = sprite(st, wd)
            paste(fr, spr, x + dx, y + ly + SIZE[st] * LINE.get(st, 1.12) / 2, a)
        y += h + gap

def draw_card(t, card):
    t0, t1, kind, img, texts = card
    base = card_base(kind, img)
    z = 1.0 + 0.05 * (t - t0) / (t1 - t0)                     # slow push
    fr = cv2.resize(base, None, fx=z, fy=z, interpolation=cv2.INTER_LINEAR)
    y0, x0 = (fr.shape[0] - H) // 2, (fr.shape[1] - W) // 2
    fr = fr[y0:y0 + H, x0:x0 + W].copy()
    if kind == "goldcard":                                      # diagonal light sweep
        p = (t - t0) / (t1 - t0)
        band = np.clip(1 - np.abs((_xx * 0.6 + _yy * 0.4) / 1800 - (p * 1.6 - 0.3)) / 0.10, 0, 1) * 0.22
        fr = np.clip(fr.astype(np.float32) + band[..., None] * 255, 0, 255).astype(np.uint8)
    if kind == "halftone":                                      # thin line drawing across the top
        p = ease((t - t0) / 0.6)
    if kind == "goldcard":
        draw_block(fr, t, texts, t1, 0, 360, align="left", left=80, gap=14, lo=t0)
    else:
        draw_block(fr, t, texts, t1, W / 2, (960 if img == "halftone_gym" else 470) if kind == "halftone" else 700, gap=10, lo=t0)
    return fr

# ---------------------------------------------------------------- captions
CAP_Y = 1420          # centre of the lower-third block (lowered, v3: keep clear of the face)
def _card_at(t): return any(c[0] <= t < c[1] for c in CARDS)
def _windows():
    """v4: a caption group starts at its first spoken word (never during a cutaway) and holds until the
    next group starts, or until the cutaway that follows it."""
    starts = []
    for c0, c1, items in CAPS:
        first = min(x for ts in word_times(items, c1) for x in ts)
        st = first
        for c in CARDS:                                   # not inside a card
            if c[0] <= st < c[1]: st = c[1]
        starts.append(st)
    win = []
    for i, (c0, c1, items) in enumerate(CAPS):
        nxt = starts[i + 1] if i + 1 < len(CAPS) else TOTAL
        card = min([c[0] for c in CARDS if c[0] > starts[i]] + [TOTAL])
        win.append((starts[i], min(nxt, card), items))
    return win
_WIN = None
def draw_caps(fr, t):
    global _WIN
    if _WIN is None: _WIN = _windows()
    for (c0, c1, items) in _WIN:
        if c0 <= t < c1:
            draw_block(fr, t, items, c1, W / 2, CAP_Y, gap=4, out=c1 < TOTAL - 0.01, lo=c0)

# ---------------------------------------------------------------- picture
def zoom_at(t):
    for a, b, s in ZOOM:
        if a <= t < b: return s
    return 1.0

def frame_crop(src_bgr, piece, scale):
    x = CROP_X[piece]; cw, ch = CROP_W / scale, 1080 / scale
    cx, cy = x + CROP_W / 2, 1080 / 2 - (1080 - ch) * 0.18     # punch-ins favour the face (upper part)
    M = np.array([[W / cw, 0, -(cx - cw / 2) * W / cw], [0, H / ch, -(cy - ch / 2) * H / ch]], np.float32)
    return cv2.warpAffine(src_bgr, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)

def polaroid(fr, t):
    for a, b, d in POLAROID:
        if a <= t < b:
            p = ease((t - a) / (b - a))
            s = 1 - 0.20 * (p if d == "out" else 1 - p)
            if s >= 0.999: return fr
            canvas = np.full_like(fr, 246)
            inner = cv2.resize(fr, (int(W * s * 0.90), int(H * s * 0.86)), interpolation=cv2.INTER_AREA)
            bw, bh = int(W * s), int(H * s)
            x0, y0 = (W - bw) // 2, (H - bh) // 2
            cv2.rectangle(canvas, (x0, y0), (x0 + bw, y0 + bh), (252, 252, 252), -1)
            ix, iy = x0 + (bw - inner.shape[1]) // 2, y0 + int(bh * 0.045)
            canvas[iy:iy + inner.shape[0], ix:ix + inner.shape[1]] = inner
            return canvas
    return fr

def compose(t, src_frame, piece):
    for card in CARDS:
        if card[0] <= t < card[1]:
            return draw_card(t, card)
    fr = grade(frame_crop(src_frame, piece, zoom_at(t)))
    fr = (fr.astype(np.float32) * LOWER).astype(np.uint8)        # darker lower third behind captions
    draw_caps(fr, t)
    if t >= VOICE_END:                                          # v3: static last frame fading to black
        fr = (fr.astype(np.float32) * (1 - ease((t - VOICE_END) / TAIL))).astype(np.uint8)
    return polaroid(fr, t)
