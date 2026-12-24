"""reel-37 study scenes: Codex picture + the real paper on top (0 to 960; 1060 before the band), him below, caption on the divider.
The marker sweeps over the words of the paper's own title. Boxes were read off the header sheet (disp px), tile = its place there."""
import numpy as np, cv2
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter
SEAM = 960; HIM = 455; K = 1.06                                       # him: his frame from y 425 down (hair starts about 490)
# name: edit in, out, study file, sheet column, row, crop y0, y1, marker: line top, line bottom, first word, last word
S = {
 "die":       (7.6667, 10.8,    "01-die-earlier-momma-2022",           0, 0,   36, 242, [(107, 134, 3, 7), (138, 165, 0, 0)]),
 "conf1":     (10.8,   13.5667, None),                                # invented man, no paper: no study is about confidence
 "conf2":     (13.5667, 15.0,  None),
 "sugar":     (15.0,   17.2333, "03-high-blood-sugar-su-2023",         1, 0,   36, 212, [(107, 134, 3, 8), (138, 165, 0, 0)]),
 "pressure":  (17.2333, 19.9333, "04-high-blood-pressure-edwards-2023", 0, 1,  566, 834, [(645, 676, 3, 5)]),
 "skinnyfat": (19.9333, 21.1,   "05-skinny-fat-romero-corral-2010",    1, 1,  582, 778, [(648, 674, 0, 2)]),
 "sleep":     (21.1,   22.3667, "07-sleep-badly-kovacevic-2018",       0, 2, 1094, 1272, [(1148, 1179, 3, 6)]),
 "brain":     (22.3667, 23.6333, "08-slow-brain-landrigan-2020",       1, 2, 1094, 1302, [(1218, 1249, 0, 3)]),
 "bones":     (23.6333, 25.0333, "09-weak-bones-watson-2018",          0, 3, 1634, 1866, [(1718, 1748, 0, 3)]),
 "fall":      (25.0333, 26.8667, "10-fall-when-old-sherrington-2019",  1, 3, 1618, 1857, [(1708, 1739, 2, 6)]),
}
PIC = {"die": (-15, 0, 1.12), "skinnyfat": (0, 0, 1.5)}                                                               # name: (shift x, shift y, zoom) for the picture
W = 980
def mark(c, y0, y1, a, b):                                               # whole words only: ink columns of the line, a gap wider than .2 of the line height splits words
    g = np.asarray(c.convert("L"))[int(y0):int(y1)]; k = np.flatnonzero((g < 150).any(0)); w = np.split(k, np.flatnonzero(np.diff(k) > .17 * (y1 - y0)) + 1)
    w = [x for x in w if len(x) > 3]; return w[a][0] - 7, y0, w[b][-1] + 8, y1
@lru_cache(None)
def paper(n):
    a, b, f, cx, r, y0, y1, H = S[n]; im = Image.open(f"assets/studies/{f}.png").convert("RGB"); q = im.width / 910
    Y = lambda v: (v * K - r * 560) * q
    c = im.crop((int(18 * q), int(Y(y0)), int(im.width - 18 * q), int(Y(y1)))); z = W / c.width
    return np.asarray(c.resize((W, int(c.height * z)), Image.LANCZOS)), [tuple(v * z for v in mark(c, Y(h[0]) - Y(y0), Y(h[1]) - Y(y0), h[2], h[3])) for h in H]
def card(n, p):                                                        # p 0..1 marker sweep, box after box
    c, H = paper(n); m = np.full_like(c, 255); tot = sum(h[2] - h[0] for h in H); d = p * tot
    for x0, y0, x1, y1 in H:
        w = min(max(d, 0), x1 - x0); d -= x1 - x0
        if w > 0: m[int(y0):int(y1), int(x0):int(x0 + w)] = (255, 226, 70)
    return (c.astype(np.uint16) * m // 255).astype(np.uint8)
@lru_cache(None)
def pic(n):
    im = Image.open(f"assets/codex/{n}.png").convert("RGB"); dx, dy, z = PIC.get(n, (0, 0, 1)); s = max(1080 / im.width, SEAM / im.height) * z * 1.05   # 5 % spare for the slow push
    return np.asarray(im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)), dx, dy
@lru_cache(None)
def shade(h):
    g = Image.new("L", (1080, SEAM), 0); ImageDraw.Draw(g).rectangle((50, SEAM - 74 - h + 14, 50 + W, SEAM - 74 + 14), fill=150); return np.asarray(g.filter(ImageFilter.GaussianBlur(24)), np.float32)[..., None] / 255
def scene(f, t):                                                       # f = his 1080x1920 frame -> split, or None when no scene is on
    n = next((k for k, v in S.items() if v[0] - 1e-3 <= t < v[1] - 1e-3), None)
    if n is None: return None
    a, b = S[n][:2]; u = (t - a) / (b - a); im, dx, dy = pic(n); z = (1 + .04 * u) / 1.05
    x = (im.shape[1] * z - 1080) / 2 + dx; y = np.clip(dy, 0, im.shape[0] * z - SEAM)
    top = cv2.warpAffine(im, np.float32([[z, 0, -x], [0, z, -y]]), (1080, SEAM), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if S[n][2]:
     c = card(n, np.clip((t - a - .1) / .55, 0, 1)); h = c.shape[0]
     top = (top * (1 - shade(h))).astype(np.uint8); top[SEAM - 74 - h:SEAM - 74, 50:50 + W] = c
    out = np.empty((1920, 1080, 3), np.uint8); out[:SEAM] = top; out[SEAM:] = f[HIM:HIM + 1920 - SEAM]; return out
