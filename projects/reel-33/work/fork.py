"""0:55 to 1:02 (his pick, option 4): one surplus, two ways to go. The shake runs through a real glass pipe into his lean photo
("Train hard?"), then the valve turns and it runs into the orange T-shirt guy ("No hard training?"). u = seconds into the scene.
Two photos of the same pipe (assets/fork/pipe_left|right.jpg, pixel aligned) give an empty pipe, a fill per arm and the lever."""
import cv2, numpy as np
import fork_options as fo
FLIP = 3.20                                              # the valve turns, just before "aur woh surplus"
PW, PX, PY = 580, 250, 372                               # pipe on the panel: width, left, top; its bottom meets the photos
PH = round(1024 * PW / 1536); QY, QW, QH = PY + PH, 320, 380
QX = (212, 548)
GROUND = np.float32([226, 226, 225])                     # rgb
e = lambda x: (lambda c: c * c * (3 - 2 * c))(float(np.clip(x, 0, 1)))
L, R = fo.load("pipe_left"), fo.load("pipe_right")       # ratios to their background, bgr
H, W = L.shape[:2]; yy, xx = np.mgrid[:H, :W].astype(np.float32); HX = 760
A0, A1, LV0, LV1 = 505, H, 436, 505                      # rows of the arms and of the lever
BASE = L.copy(); BASE[LV0:, :HX] = R[LV0:, :HX]          # empty arms, no lever
def lever(side):
    a, b = (L, R) if side < 0 else (R, L); s = slice(LV0, LV1); m = np.zeros((H, W), np.float32)
    d = np.abs(a[s] - b[s]).max(2); half = (xx[s] < HX) if side < 0 else (xx[s] >= HX)
    m[s] = np.clip((cv2.GaussianBlur(d, (0, 0), 1.5) - .03) / .06, 0, 1) * half; return a, m
LEV = {-1: lever(-1), 1: lever(1)}
def arc(pts):                                            # distance travelled along the arm for every pixel, 0..1
    p = np.float32(pts) * 2.56; best = np.full((H, W), 1e9, np.float32); s = np.zeros((H, W), np.float32); acc = 0
    for q, r in zip(p[:-1], p[1:]):
        v = r - q; n = float(np.hypot(*v)); k = np.clip(((xx - q[0]) * v[0] + (yy - q[1]) * v[1]) / n ** 2, 0, 1)
        d = np.hypot(xx - q[0] - k * v[0], yy - q[1] - k * v[1]); m = d < best; best[m] = d[m]; s[m] = (acc + k * n)[m]; acc += n
    return s / acc
S = {-1: arc([(270, 222), (235, 232), (205, 250), (185, 275), (173, 305), (167, 345), (167, 400)]),
     1: arc([(331, 222), (365, 232), (395, 250), (412, 275), (422, 305), (427, 345), (427, 400)])}
SIDE = {-1: (yy > A0) & (xx < HX), 1: (yy > A0) & (xx >= HX)}
def pipe(u):
    r = BASE.copy()
    for side, src, t0, t1 in ((-1, L, .35, FLIP + .10), (1, R, FLIP + .22, 99)):       # shake enters at t0, supply stops at t1
        T = .75; m = np.clip((u - t0 - S[side] * T) / .05, 0, 1) * (1 - np.clip((u - t1 - S[side] * T) / .05, 0, 1)) * SIDE[side]
        if m.max() <= 0: continue
        w = np.clip((yy[A0:] - 925) / 99, 0, 1) * 3.2                                   # the free stream sways a little
        f = src.copy(); f[A0:] = cv2.remap(src, xx[A0:] + w * np.sin(yy[A0:] / 26 - u * 11), yy[A0:], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        yel = np.clip((f[..., 2] - f[..., 0] - .25) / .3, 0, 1)
        f *= (1 + .045 * yel * np.sin(S[side] * 34 - u * 13))[..., None]                 # light bands run with the flow
        r = r * (1 - m[..., None]) + f * m[..., None]
    c = np.cos(np.pi * e((u - FLIP + .05) / .4)); side = -1 if c > 0 else 1; c = max(abs(c), .04); src, m = LEV[side]
    M = np.float32([[c, 0, HX * (1 - c)], [0, 1, 0]]); f = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(1, 1, 1)); a = cv2.warpAffine(m, M, (W, H))[..., None]
    return r * (1 - a) + f * a
def pic(n, top, x=0, w=1080):
    a = cv2.imread(n if "/" in n else f"assets/img/{n}.jpg"); a = a[:, x:x + w]; h = int(w * QH / QW)
    return cv2.resize(a[top:top + h], (QW, QH), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32)
LEAN, FAT = pic("selfie_lean", 60), pic("assets/panels/orange.png", 480, 200, 700)      # his note: the orange T-shirt guy, not his own bulk photo
def label(o, box, rgb, k):                                # the grey label turns to its colour when the shake lands (white text stays)
    y0, y1, x0, x1 = box; p = o[y0:y1, x0:x1]; g = np.float32([169, 169, 169])
    t = np.clip((p.mean(2, keepdims=True) - 169) / (255 - 169), 0, 1); m = np.zeros(p.shape[:2] + (1,), np.float32)
    row = (np.abs(o[y0:y1, x0:x1] - g).max(2) < 6); ys, xs = np.where(row)
    if len(ys) < 50: return
    m[ys.min():ys.max() + 1, xs.min():xs.max() + 1] = 1; k = k * m
    p[:] = p * (1 - k) + (np.float32(rgb) * (1 - t) + 255 * t) * k
def draw(panel, u):                                      # panel rgb with titles and labels -> with pipe and photos
    out = panel.astype(np.float32); a = e(u / .35)
    on = (e((u - .95) / .3) * (1 - e((u - FLIP - .5) / .4)), e((u - FLIP - .95) / .3))
    for p, x, k in zip((LEAN, FAT), QX, on):
        v = a * (.28 + .72 * k); out[QY:QY + QH, x:x + QW] = out[QY:QY + QH, x:x + QW] * (1 - a) + (p * v / max(a, 1e-3) + GROUND * (1 - v / max(a, 1e-3))) * a
    label(out, (1140, 1225, 222, 522), (17, 17, 17), on[0]); label(out, (1140, 1225, 558, 858), (224, 16, 42), on[1])
    s = PW / W; r = cv2.warpAffine(pipe(u), np.float32([[s, 0, PX], [0, s, PY]]), (1080, QY), flags=cv2.INTER_AREA, borderValue=(1, 1, 1))
    y = np.clip((r[..., 2] - r[..., 0] - .12) / .3, 0, 1)[..., None] * a; o = out[:QY]
    dots = ((o.max(2) - o.min(2) < 12) & (o.min(2) > 150))[..., None]; o[:] = np.where(dots, o * (1 - y) + GROUND * y, o); o *= 1 + (r[..., ::-1] - 1) * a
    return out.clip(0, 255).astype(np.uint8)
