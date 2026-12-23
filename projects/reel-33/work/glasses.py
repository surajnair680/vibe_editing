"""0:46 to 0:52 (his idea): two glasses of mango shake. Small surplus stops at the line, huge surplus passes it and leaks.
Three photos of the same glass (empty, full, overflowing) on light grey. Each is divided by its own background, so it multiplies
onto the panel with its real shadow. glass(u, side) = level + pour + overflow at u seconds into the scene."""
import cv2, numpy as np
A = "assets/glass/"; SH, SW = 1536, 1024
S_FRONT, BOT, HALF = 362, 1040, 669                       # photo rows: full surface, inside bottom, the "need" line
SC, YO, CX = .703, 235, {"small": 277, "huge": 750}       # photo -> panel
T0, V = .40, (BOT - HALF) / .8                            # pour lands, rise speed (photo px per s), same for both
T_SMALL, T_RIM = T0 + .8, T0 + (BOT - S_FRONT) / V        # 1.20 and 1.86 s
T_END = T_RIM + 1.45                                      # last pour of the huge one
Y = np.float32([40, 196, 253]) / 230
def load(n):
    a = cv2.imread(A + n + ".jpg").astype(np.float32); bg = np.median(np.r_[a[:60].reshape(-1, 3), a[-60:].reshape(-1, 3)], 0)
    if n == "over":                                       # same yellow as the full glass
        w = np.clip((a[..., 2] - a[..., 0]) / 160, 0, 1)[..., None]; a = a * (1 + w * (np.float32([1.35, 1.17, 1.085]) - 1))
    r = a / bg; d = np.abs(1 - r).max(2); k = np.clip((cv2.GaussianBlur(d, (0, 0), 2) - .012) / .025, 0, 1)[..., None]
    return 1 + (r - 1) * k
EMPTY, FULL, OVER = load("empty"), load("full"), load("over")
yy, xx = np.mgrid[:SH, :SW].astype(np.float32)
crown = np.clip((372 - yy) / 150, 0, 1) * .3
fall = .12 + np.clip((yy - 330) / 760, 0, 1) * .55 + .05 * np.sin(xx / 23)
pool = .62 + np.hypot((xx - 511) / 440, (yy - 1110) / 165) * .62
ARR = np.where(yy < 330, crown, np.where((yy > 990) & ((np.abs(xx - 511) > 186) | (yy > 1085)), np.maximum(fall, pool), fall)).astype(np.float32)
def half_w(y): return 186 - 9 * (y - 324) / 816           # the glass gets a little narrower downwards
def body(L):                                              # glass filled up to row L
    if L >= BOT - 1: return EMPTY.copy()
    out = EMPTY.copy(); L = int(round(L)); k = half_w(L) / half_w(S_FRONT); up, dn = 24, 10
    out[L + dn:] = FULL[L + dn:]
    M = np.float32([[1 / k, 0, 511 * (1 - 1 / k)], [0, 1, S_FRONT - L]])
    st = cv2.warpAffine(FULL, M, (SW, SH), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    m = (np.clip((np.arange(L - up, L + dn) - (L - up)) / 8, 0, 1) * np.clip((L + dn - np.arange(L - up, L + dn)) / 8, 0, 1) ** .5)[:, None, None]
    base = np.where(np.arange(L - up, L + dn)[:, None, None] > L, FULL[L - up:L + dn], EMPTY[L - up:L + dn])
    x0, x1 = 511 - 176, 511 + 176
    out[L - up:L + dn] = base; out[L - up:L + dn, x0:x1] = base[:, x0:x1] * (1 - m) + st[L - up:L + dn, x0:x1] * m
    return out
def pour(r, a, b, u):                                     # shake falling from row a to row b
    if b - a < 4: return r
    y = np.arange(SH, dtype=np.float32); w = 19 + 2.2 * np.sin(y / 60 - u * 13) + 5 * np.clip((230 - y) / 200, 0, 1)
    d = (xx - 511 - 1.6 * np.sin(y / 95 - u * 9)[:, None]) / w[:, None]
    m = np.clip((1 - np.abs(d)) * 9, 0, 1) * np.clip((y - a) / 40, 0, 1)[:, None] * np.clip((b - y) / 6, 0, 1)[:, None]
    sh = 1.04 - .22 * d ** 2 + .16 * np.exp(-((d + .35) / .16) ** 2)
    c = np.minimum(Y * sh[..., None], 1.12); m = m[..., None]
    return r * (1 - m) + c * m
def glass(u, side):
    small = side == "small"; stop = HALF if small else S_FRONT; t1 = T_SMALL if small else T_RIM
    L = max(stop, BOT - V * max(0, u - T0)); r = body(L)
    if not small and u > T_RIM:
        m = np.clip((u - T_RIM - ARR) / .07, 0, 1)[..., None]; r = r * (1 - m) + OVER * m
    end = t1 if small else T_END; top = 165               # row where the pour starts, just under the title
    head = top + max(0, u - (T0 - .16)) * 5600; tail = top + max(0, u - (end - .1)) * 5600
    hit = L if small or u < T_RIM + .3 else 262
    return pour(r, tail, min(head, hit + 4), u) if u > T0 - .16 and tail < hit else r
def draw(panel, u):                                       # panel rgb with title, line and labels -> with both glasses
    out = panel.astype(np.float32)
    for side in ("small", "huge"):
        M = np.float32([[SC, 0, CX[side] - 511 * SC], [0, SC, YO]])
        r = cv2.warpAffine(glass(u, side), M, (1080, 1250), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=(1, 1, 1))
        a = np.clip(u / .35, 0, 1); a = a * a * (3 - 2 * a)                  # glasses fade in with the title
        w = np.clip((r[..., 2] - r[..., 0] - .12) / .3, 0, 1)[..., None] * a; o = out[:1250]      # shake is solid: no ground dots through it
        dots = ((o.max(2) - o.min(2) < 12) & (o.min(2) > 150))[..., None]; o[:] = np.where(dots, o * (1 - w) + np.float32([226, 226, 225]) * w, o)
        out[:1250] *= (1 + (r[..., ::-1] - 1) * a)
    return out.clip(0, 255).astype(np.uint8)
