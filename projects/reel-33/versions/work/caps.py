"""Captions of the versions: same words, times, font and word-by-word look as the original (work/captions.py). Only the place and the accent colour change.
draw(im, t, spots, accent). spots = [(shot start, key)], SPOT[key] = x, y, px, widest line, stack in two, dark text on paper"""
import sys; sys.path.insert(0, "work"); import captions as C, cv2, numpy as np
RED = (224, 16, 42)
KEEP_RED = {"galti", "fat,", "fat", "fat.", "fat?", "too", "much."}          # these words need red to make sense
def draw(im, t, spots, SPOT, accent):
    key = next(k for s, k in reversed(spots) if t >= s - 1e-3); i = next((i for i, c in enumerate(C.CAPS) if c["s"][0] - 1e-3 <= t < c["e"] - 1e-3), None)
    if i is None or key is None: return im
    c = C.CAPS[i]; *sp, dark = SPOT[key]; C.SPOT["v_" + key] = tuple(sp); im = im.copy()
    Z = list(zip(C.layout(i, "v_" + key), c["w"], c["hot"], c["s"])); P = [1 - (1 - float(np.clip((t - s + 1 / 30) / .18, 0, 1))) ** 3 for *_, s in Z]
    col = lambda w: RED if w in KEEP_RED else accent
    fw = lambda w, px: sum(C.font(px).getlength(ch) - .03 * px for ch in w)
    if not dark:
        for j, ((x, y, px), w, hot, s) in enumerate(Z):
            if not hot or P[j] <= 0: continue
            r = x + fw(w, px) + px * .14 + 26 * (1 - P[j]); l = x - px * .16 + 26 * (1 - P[j]); q = im[int(y - px * .60):int(y + px * .62), int(l):int(r)]
            q[:] = (q * (1 - P[j]) + np.float32(col(w)) * P[j] + .5).astype(np.uint8)
    for (((x, y, px), w, hot, s), p) in zip(Z, P):
        if p <= 0: continue
        a, _ = C.sprite(w, px, col(w) if hot and dark else (17, 17, 17) if dark else (255, 255, 255), dark or hot)
        X = x - 40 + 26 * (1 - p); Y = y - a.shape[0] / 2; x0, y0 = int(np.floor(X)), int(np.floor(Y)); h, wd = a.shape[0] + 1, a.shape[1] + 1
        g = cv2.warpAffine(a, np.float32([[1, 0, X - x0], [0, 1, Y - y0]]), (wd, h), flags=cv2.INTER_LINEAR) * p
        u0, v0 = max(0, -x0), max(0, -y0); u1, v1 = min(wd, 1080 - x0), min(h, 1920 - y0); q = im[y0 + v0:y0 + v1, x0 + u0:x0 + u1]; g = g[v0:v1, u0:u1]
        q[:] = (q * (1 - g[..., 3:] / 255) + g[..., :3] + .5).clip(0, 255).astype(np.uint8)
    return im
