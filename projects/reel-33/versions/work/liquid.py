"""Two glasses and the pipe with a valve, for any Codex photo set (geometry passed in). Photos are divided by their own background, so they multiply onto the paper."""
import cv2, numpy as np
es = lambda x: (lambda c: c * c * (3 - 2 * c))(np.clip(x, 0, 1))
def load(p, gain=None, lo=.02):
    a = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype(np.float32); h, w = a.shape[:2]
    c = np.float32([[np.median(a[y0:y1, x0:x1].reshape(-1, 3), 0) for x0, x1 in ((0, 40), (w - 40, w))] for y0, y1 in ((0, 60), (h - 60, h))])   # soft grey changes from corner to corner
    bg = cv2.resize(c, (w, h), interpolation=cv2.INTER_LINEAR); r = a / bg; d = np.abs(1 - r).max(2); k = np.clip((cv2.GaussianBlur(d, (0, 0), 2) - lo) / .03, 0, 1)[..., None]
    return 1 + (r - 1) * k if gain is None else 1 + (r * gain - 1) * k
class Glass:
    def __init__(s, d, cx, half, front, bot, up, dn, col, puddle, crown):
        s.E, s.F, s.O = (load(f"{d}/{n}.png") for n in ("empty", "full", "over")); s.cx, s.half, s.front, s.bot, s.up, s.dn, s.col = cx, half, front, bot, up, dn, np.float32(col) / 230
        z = np.s_[int(front + (bot - front) * .5):int(front + (bot - front) * .8), cx - half + 40:cx + half - 40]; g = np.median(s.F[z].reshape(-1, 3), 0) / np.median(s.O[z].reshape(-1, 3), 0)
        w = np.clip((s.O.max(2) - s.O.min(2)) / .2, 0, 1)[..., None]; s.O = s.O * (1 + w * (g - 1)); H, W = s.E.shape[:2]; s.yy, s.xx = np.mgrid[:H, :W].astype(np.float32); s.need = (front + bot) / 2
        yy, xx = s.yy, s.xx; fall = .12 + np.clip((yy - crown) / (bot - crown), 0, 1) * .5 + .05 * np.sin(xx / 23); pool = .6 + np.hypot((xx - cx) / puddle, (yy - bot - 60) / 165) * .6
        s.arr = np.where(yy < front, np.clip((front + 10 - yy) / 160, 0, 1) * .3, np.where((yy > bot - 30) & ((np.abs(xx - cx) > half + 12) | (yy > bot + 40)), np.maximum(fall, pool), fall)).astype(np.float32)
        s.T0, s.V = .40, (bot - s.need) / .8; s.Ts, s.Tr = s.T0 + .8, s.T0 + (bot - front) / s.V; s.Te = s.Tr + 1.3
    def spread(s):                                                   # puddle grows outward from under the glass, no straight edges
        d = s.yy - s.bot; pool = .6 + np.hypot((s.xx - s.cx) / 420, (d - 60) / 165) * .6; out = np.clip((np.abs(s.xx - s.cx) - s.half + 6) / 24, 0, 1) * (d > -60); k = np.maximum(out, np.clip(d / 30, 0, 1)); f = np.minimum(s.arr, .67); s.arr = np.where(s.yy < s.front, s.arr, f + (np.maximum(f, pool) - f) * k).astype(np.float32)
    def body(s, L):
        o = s.E.copy()
        if L >= s.bot - 1: return o
        if getattr(s, "synth", None):                                # a neck above the liquid: the surface is drawn as a soft ellipse instead of taken from the full photo
            e = np.clip(1 - np.abs((s.xx - s.cx) / (s.half - 12)), 0, 1); ry = 13 * np.sqrt(np.clip(1 - ((s.xx - s.cx) / (s.half - 10)) ** 2, 0, 1)); o = np.where((s.yy > L)[..., None], s.F, s.E); m = np.clip((ry - np.abs(s.yy - L)) / 2, 0, 1)[..., None] * (ry > 1)[..., None]; return o * (1 - m) + np.minimum(s.col * 1.10, 1.05) * m
        L = int(round(L)); u, d = s.up, s.dn; o[L + d:] = s.F[L + d:]; st = s.F[s.front - u:s.front + d]; r = np.arange(L - u, L + d)
        m = (np.clip((r - (L - u)) / 10, 0, 1) * np.clip((L + d - r) / 10, 0, 1) ** .5)[:, None, None]; b = np.where(r[:, None, None] > L, s.F[L - u:L + d], s.E[L - u:L + d]); x0, x1 = s.cx - s.half + 6, s.cx + s.half - 6
        o[L - u:L + d] = b; o[L - u:L + d, x0:x1] = b[:, x0:x1] * (1 - m) + st[:, x0:x1] * m; return o
    def draw(s, u, small, top):
        L = max(s.need if small else s.front, s.bot - s.V * max(0, u - s.T0)); r = s.body(L)
        if not small and u > s.Tr: m = np.clip((u - s.Tr - s.arr) / .07, 0, 1)[..., None]; r = r * (1 - m) + s.O * m
        end = s.Ts if small else s.Te; a = top + max(0, u - (end - .1)) * 5600; b = min(top + max(0, u - (s.T0 - .16)) * 5600, (L if small or u < s.Tr + .3 else s.front - 95) + 4)
        if u <= s.T0 - .16 or b - a < 4: return r
        y = np.arange(len(r), dtype=np.float32); w = 24 + 2.5 * np.sin(y / 60 - u * 13); d = (s.xx - s.cx - 1.8 * np.sin(y / 95 - u * 9)[:, None]) / w[:, None]
        m = (np.clip((1 - np.abs(d)) * 9, 0, 1) * np.clip((y - a) / 30, 0, 1)[:, None] * np.clip((b - y) / 6, 0, 1)[:, None])[..., None]; sh = 1.02 - .24 * d ** 2 + .16 * np.exp(-((d + .35) / .16) ** 2)
        return r * (1 - m) + np.minimum(s.col * sh[..., None], 1.1) * m
class Pipe:
    def __init__(s, d, hx, nut, lev, arm0, left, right, flip, handle=40):
        s.L, s.R = load(f"{d}/left.png"), load(f"{d}/right.png"); H, W = s.L.shape[:2]; s.H, s.W, s.hx, s.flip, s.arm0 = H, W, hx, flip, arm0; s.yy, s.xx = yy, xx = np.mgrid[:H, :W].astype(np.float32)
        s.B = s.L.copy(); lo = yy > arm0; s.side = {-1: lo & (xx < hx - nut), 1: lo & (xx > hx + nut)}; s.B[s.side[-1]] = s.R[s.side[-1]]
        lv = (yy > lev[0]) & (yy < lev[1]); far = lv & (np.abs(xx - hx) > handle); s.B[far & (xx < hx)] = s.R[far & (xx < hx)]; s.lev = {}
        for k, a, b in ((-1, s.L, s.R), (1, s.R, s.L)):
            m = np.clip((cv2.GaussianBlur(np.abs(a - b).max(2), (0, 0), 1.2) - .04) / .06, 0, 1) * lv * ((xx < hx) if k < 0 else (xx >= hx)); s.lev[k] = (a, m.astype(np.float32))
        s.hub = (lv & (np.abs(xx - hx) <= handle)); s.S = {-1: s.arc(left), 1: s.arc(right)}
    def arc(s, p):
        p = np.float32(p); best = np.full((s.H, s.W), 1e9, np.float32); o = np.zeros_like(best); acc = 0
        for q, r in zip(p[:-1], p[1:]):
            v = r - q; n = float(np.hypot(*v)); k = np.clip(((s.xx - q[0]) * v[0] + (s.yy - q[1]) * v[1]) / n ** 2, 0, 1); d = np.hypot(s.xx - q[0] - k * v[0], s.yy - q[1] - k * v[1]); m = d < best; best[m] = d[m]; o[m] = (acc + k * n)[m]; acc += n
        return o / acc
    def draw(s, u):
        r = s.B.copy()
        for k, src, t0, t1 in ((-1, s.L, .35, s.flip + .10), (1, s.R, s.flip + .22, 99)):
            T = .75; m = np.clip((u - t0 - s.S[k] * T) / .05, 0, 1) * (1 - np.clip((u - t1 - s.S[k] * T) / .05, 0, 1)) * s.side[k]
            if m.max() <= 0: continue
            w = np.clip((s.yy - 880) / 140, 0, 1) * 3; f = cv2.remap(src, s.xx + w * np.sin(s.yy / 26 - u * 11), s.yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            f = f * (1 + .05 * np.clip((f.max(2) - f.min(2) - .1) / .2, 0, 1) * np.sin(s.S[k] * 34 - u * 13))[..., None]; r = r * (1 - m[..., None]) + f * m[..., None]
        c = np.cos(np.pi * es((u - s.flip + .05) / .4)); k = -1 if c > 0 else 1; c = max(abs(c), .04); a, m = s.lev[k]
        if k > 0: r[s.hub] = s.R[s.hub]
        M = np.float32([[c, 0, s.hx * (1 - c)], [0, 1, 0]]); f = cv2.warpAffine(a, M, (s.W, s.H), borderValue=(1, 1, 1)); m = cv2.warpAffine(m, M, (s.W, s.H))[..., None]; return r * (1 - m) + f * m
def mult(o, r, s, X, Y, y1, a=1.):                                    # photo ratio r, scale s, its (0, 0) at X, Y, onto the paper above row y1; the liquid hides the paper dots
    g = cv2.warpAffine(r, np.float32([[s, 0, X], [0, s, Y]]), (1080, y1), flags=cv2.INTER_AREA, borderValue=(1, 1, 1)); q = o[:y1].astype(np.float32)
    w = np.clip((g.max(2) - g.min(2) - .10) / .2, 0, 1)[..., None] * a; dot = ((q.max(2) - q.min(2) < 12) & (q.min(2) > 150))[..., None]; q = np.where(dot, q * (1 - w) + np.float32([226, 226, 225]) * w, q)
    o[:y1] = (q * (1 + (g - 1) * a)).clip(0, 255).astype(np.uint8)
