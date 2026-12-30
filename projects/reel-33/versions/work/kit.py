"""Shared parts of the versions. All pictures rgb uint8, 1080x1920. Times t = edit time of the original (92.27 s); the speed is applied by render.py."""
import sys, cv2, json, numpy as np; sys.path[:0] = ["work", "versions/work"]
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import band
W, H, BAND = 1080, 1920, 200
INK, RED, GREY = (17, 17, 17), (224, 16, 42), (150, 150, 150)
PAPER = band._ground()
e3 = lambda x: 1 - (1 - float(np.clip(x, 0, 1))) ** 3
es = lambda x: (lambda c: c * c * (3 - 2 * c))(float(np.clip(x, 0, 1)))
rgb = lambda p: cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB)
def finish(im):                                                      # his series band, pixel for pixel like the original
    s = np.interp(np.arange(BAND, BAND + 26), [BAND, BAND + 26], [.12, 0])[:, None, None]
    im[BAND:BAND + 26] = (im[BAND:BAND + 26] * (1 - s)).astype(np.uint8); im[:BAND] = band.BG[:BAND]; return im
# --- him -----------------------------------------------------------------------------------------------------------------
HEAD = np.array(json.load(open("versions/work/head.json"))); CUTS = [round(g["edit_in"] * 30) for g in json.load(open("work/cut_plan.json"))["segments"]] + [2768]
@lru_cache(None)
def span(k):                                                         # hair top, beard bottom, middle of the head over one uncut piece
    q = HEAD[(HEAD[:, 0] >= CUTS[k]) & (HEAD[:, 0] < CUTS[k + 1])]; q = q if len(q) else HEAD[np.abs(HEAD[:, 0] - CUTS[k]).argmin()][None]
    return q[:, 2].min(), q[:, 4].max(), (q[:, 1].min() + q[:, 3].max()) / 2
def seg(n): return max(k for k in range(len(CUTS) - 1) if n >= CUTS[k])
def fit_s(n0, n1, h, s, pad=26):                                     # biggest scale up to s at which his whole head and beard fit in height h, over all frames n0 to n1
    q = [span(k) for k in range(seg(n0), seg(max(n0, n1 - 1)) + 1)]; return min(s, (h - pad - 10) / max(b - t for t, b, _ in q))
def him(f, n, box, s, pad=26, mid=None):
    """him in a box (x0, y0, x1, y1), his whole head always inside: the picture at scale s, the wall softly continued at the sides"""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; top, bot, cx = span(seg(n)); sy = min(max(0., top - pad / s), max(0., 1920 - h / s)); fw = round(1080 * s)
    ox = (w - fw) / 2 if fw <= w else float(np.clip(w / 2 - cx * s, w - fw, 0))
    if fw <= w and mid != "c": ox = float(np.clip(w / 2 - cx * s, 0, w - fw))
    a = cv2.warpAffine(f, np.float32([[s, 0, ox], [0, s, -sy * s]]), (w, h), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if fw >= w: return a
    L, R = int(np.ceil(ox)) + 44, w - int(ox + fw) + 44; E = 26; g = np.zeros((h, w, 3), np.float32)                  # only the outer edge of the picture (wall, curtain, sleeve) is stretched outwards and softened: never his head or hand twice
    for side, n in ((0, L), (1, R)):
        if n <= 44: continue
        c = f[:, 1070 - E:1070] if side else f[:, 10:10 + E]; c = cv2.warpAffine(c, np.float32([[1, 0, 0], [0, s, -sy * s]]), (E, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)[:, ::-1]
        z = np.median(c, 1).astype(np.float32); bad = np.where((z[:, 0] - z[:, 1] > 22) & (z[:, 0] - z[:, 2] > 40) & (np.arange(h) > h * .4) & (side == 0))[0]
        if len(bad): k = max(1, bad[0] - 40); c = c.copy(); c[k:] = np.median(c[max(0, k - 60):k], 0)                # his hand leaves the picture here: go on with the wall above it, no skin smear
        c = cv2.GaussianBlur(cv2.resize(c, (n, h), interpolation=cv2.INTER_LINEAR).astype(np.float32), (0, 0), 14, borderType=cv2.BORDER_REPLICATE); g[:, w - n:] = c if side else g[:, w - n:]; g[:, :n] = g[:, :n] if side else c
    b = g
    r = np.arange(w); m = np.clip(np.minimum(r - ox - 6, ox + fw - 7 - r) / 30, 0, 1)[None, :, None]; m = m * m * (3 - 2 * m)
    return (a * m + b * (1 - m) + .5).astype(np.uint8)
def round_mask(w, h, r, corners):                                    # corners: tl tr br bl
    m = Image.new("L", (w * 3, h * 3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), r * 3, fill=255, corners=corners); return np.asarray(m.resize((w, h), Image.LANCZOS), np.float32)[..., None] / 255
@lru_cache(None)
def _rm(*a): return round_mask(*a)
def put(o, im, x, y, r=0, corners=(True,) * 4, a=1.):                # paste a picture, optional round corners, opacity
    h, w = im.shape[:2]; y1, x1 = min(H, y + h), min(W, x + w); q = o[y:y1, x:x1]; im = im[:y1 - y, :x1 - x]
    if r == 0 and a >= 1: q[:] = im; return
    m = (_rm(w, h, r, corners)[:y1 - y, :x1 - x] if r else 1.) * a; q[:] = (q * (1 - m) + im * m + .5).astype(np.uint8)
def fit(im, w=None, h=None):
    s = w / im.shape[1] if w else h / im.shape[0]; return cv2.resize(im, (w or round(im.shape[1] * s), h or round(im.shape[0] * s)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4)
# --- text, fonts of the original --------------------------------------------------------------------------------------------
XB, BK, MK = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", "/usr/share/fonts/opentype/inter/Inter-Black.otf", None
import glob
MK = (glob.glob("mg/panel/fonts/*arker*") or glob.glob("mg/panel/**/*arker*.ttf", recursive=True))[0]
@lru_cache(None)
def fnt(p, px): return ImageFont.truetype(p, px)
@lru_cache(None)
def words(line, px):                                                 # line = ((text, color, marker?), ...) -> premultiplied rgba sprite, width
    P = 40; w = 0; X = []
    for t, c, m in line:
        f = fnt(MK if m else XB, round(px * (1.02 if m else 1))); tr = 0 if m else -.045 * px
        for ch in t: X.append((ch, w, f, c, m)); w += f.getlength(ch) + tr
    im = Image.new("RGBA", (int(w) + 2 * P, int(px * 1.7) + 2 * P), (255, 255, 255, 0)); d = ImageDraw.Draw(im); base = P + px * 1.12
    for ch, x, f, c, m in X:
        l = Image.new("L", im.size, 0); ImageDraw.Draw(l).text((P + x, base), ch, font=f, fill=255, anchor="ls"); im = Image.alpha_composite(im, Image.merge("RGBA", [Image.new("L", im.size, v) for v in c] + [l]))
    a = np.asarray(im).astype(np.float32).copy(); a[..., :3] *= a[..., 3:] / 255; return a, w, base
def over(o, a, X, Y, p=1.):                                          # premultiplied sprite at a sub-pixel place
    x0, y0 = int(np.floor(X)), int(np.floor(Y)); h, w = a.shape[0] + 1, a.shape[1] + 1
    g = cv2.warpAffine(a, np.float32([[1, 0, X - x0], [0, 1, Y - y0]]), (w, h), flags=cv2.INTER_LINEAR) * p
    u0, v0 = max(0, -x0), max(0, -y0); u1, v1 = min(w, W - x0), min(h, H - y0)
    if u1 <= u0 or v1 <= v0: return
    q = o[y0 + v0:y0 + v1, x0 + u0:x0 + u1]; g = g[v0:v1, u0:u1]; q[:] = (q * (1 - g[..., 3:] / 255) + g[..., :3] + .5).clip(0, 255).astype(np.uint8)
def text(o, line, x, y, px, t=9., t0=0., d=.5, align="m", move=(0, 30)):  # y = baseline; rises in like the original titles
    p = e3((t - t0) / d)
    if p <= 0: return
    if isinstance(line, str): line = ((line, INK, False),)
    a, w, base = words(tuple(line), px); X = x - (w / 2 if align == "m" else w if align == "r" else 0) - 40; over(o, a, X + move[0] * (1 - p), y - base + move[1] * (1 - p), p); return w
def shape(o, fn, box, a=1.):                                         # vector drawing at 3x in a box; fn(draw, S)
    x0, y0, x1, y1 = box; S = 3; im = Image.new("RGBA", ((x1 - x0) * S, (y1 - y0) * S), (0, 0, 0, 0)); fn(ImageDraw.Draw(im), S); im = np.asarray(im.resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32).copy()
    m = im[..., 3:] / 255 * a; q = o[y0:y1, x0:x1]; q[:] = (q * (1 - m) + im[..., :3] * m + .5).clip(0, 255).astype(np.uint8)
def backdrop(im, w, h):                                              # statue at full height, its plain dark backdrop continued to both sides
    im = fit(im, h=h).astype(np.float32); iw = im.shape[1]; l = (w - iw) // 2; col = lambda c: cv2.GaussianBlur(np.repeat(np.median(c, 1, keepdims=True), 3, 1), (1, 201), 60)[:, :1]
    cl, cr = np.minimum(col(im[:, :10]), col(im[:, -10:])), np.minimum(col(im[:, :10]), col(im[:, -10:])); o = np.concatenate([np.repeat(cl, l, 1), im, np.repeat(cr, w - iw - l, 1)], 1); k = 60; r = np.linspace(0, 1, k)[None, :, None]
    o[:, l:l + k] = o[:, l:l + k] * r + cl * (1 - r); o[:, l + iw - k:l + iw] = o[:, l + iw - k:l + iw] * r[:, ::-1] + cr * (1 - r[:, ::-1]); return o.clip(0, 255).astype(np.uint8)
def doraemon(statue, cx, neck, width):                               # Doraemon's own head (from his picture, not redrawn) on the statue: middle x, neck y, head width in statue px
    d = np.array(Image.open("assets/img/doraemon.png").convert("RGB")); K = 4; D = cv2.resize(d, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); ff = D.copy(); m = np.zeros((D.shape[0] + 2, D.shape[1] + 2), np.uint8)
    for p in [(2, 2), (D.shape[1] - 3, 2), (2, 300)]: cv2.floodFill(ff, m, p, 0, (40,) * 3, (40,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    al = 255 - m[1:-1, 1:-1]; keep = np.zeros_like(al)
    cv2.fillPoly(keep, [np.array([(40, 0), (286, 0), (286, 200), (227, 205), (222, 213), (200, 219), (172, 218), (145, 212), (120, 203), (100, 193), (86, 181), (77, 171), (40, 160)]) * K], 255)
    al = cv2.GaussianBlur(cv2.erode(cv2.bitwise_and(al, keep), np.ones((3, 3), np.uint8)), (0, 0), 1.5).astype(np.float32) / 255
    s = width / (225 * K); M = np.float32([[s, 0, cx - 170 * K * s], [0, s, neck - 219 * K * s]]); sz = statue.shape[1::-1]
    lay = cv2.warpAffine(D.astype(np.float32) * al[..., None], M, sz, flags=cv2.INTER_AREA); la = cv2.warpAffine(al, M, sz, flags=cv2.INTER_AREA); sh = cv2.GaussianBlur(np.roll(la, 18, 0), (0, 0), 14)[..., None] * .5
    g = statue * (1 - sh); return (g * (1 - la[..., None]) + lay).clip(0, 255).astype(np.uint8)
_c = {}
def clip(n, i):                                                      # frame i of a baked whole clip, in order
    c = _c.get(n)
    if c is None or i < c[1]: c = _c[n] = [cv2.VideoCapture(f"versions/work/clips/{n}.mp4"), -1, None]
    while c[1] < i:
        ok, f = c[0].read()
        if not ok: break
        c[1] += 1; c[2] = f
    return cv2.cvtColor(c[2], cv2.COLOR_BGR2RGB)
