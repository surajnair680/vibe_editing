"""His cropping rule, for these layouts (idea from reel-36/versions/work/check_crop.py): his body is found in the FULL raw frame (first, middle, last frame of every scene), placed as in the edit, and we measure
how much of it is inside the screen, how much a picture / paper / chat / caption covers, and whether anything touches his face.  python3 versions/work/check.py"""
import sys, multiprocessing as mp; sys.path[:0] = ["work", "versions/work"]
import numpy as np, cv2, ver as X
def cap_rect(t):
    C = X.C; i = next((i for i, c in enumerate(C.CAPS) if c["s"][0] - 1e-3 <= t < c["e"] - 1e-3), None); k = C.where(t)
    if i is None or k is None: return []
    return [(x - 12, y - px * .6, x + sum(C.font(px).getlength(c) - .03 * px for c in w) + 12, y + px * .62) for (x, y, px), w in zip(C.layout(i, k), C.CAPS[i]["w"])]
SC = [("open", 0, X.HOOK)] + [(n, round(q[0] * 30), round(q[1] * 30)) for n, q in X.SC.S.items()] + [("full1", X.HOOK, 230), ("full2", 806, 962)]
def masks(j):
    import mediapipe as M; from mediapipe.tasks import python as t; from mediapipe.tasks.python import vision as v; import os
    s = v.ImageSegmenter.create_from_options(v.ImageSegmenterOptions(output_confidence_masks=True, base_options=t.BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite")))); o = []
    n, a, b = SC[j]
    for i in (a, (a + b) // 2, b - 1):
        f = next(X.frames(i, i + 1))[1]; m = [cv2.resize(x.numpy_view().squeeze(), (1080, 1920)) for x in s.segment(M.Image(image_format=M.ImageFormat.SRGB, data=np.ascontiguousarray(f))).confidence_masks]
        o.append((n, i, (m[1] + m[2] + m[3]) > .5, (m[1] + m[2] + m[3] + m[4]) > .5, m[3] > .5))   # skin+face+hair, whole body, face
    return o
if __name__ == "__main__":
    with mp.get_context("spawn").Pool(4) as P: Q = sum(P.map(masks, range(len(SC)), chunksize=1), [])
    import copy; S0 = list(X.C.SPOTS); bad = 0
    for v in X.V:
        X.C.SPOTS[:] = S0; X.setcap(v); L = X.V[v]; w = {}
        for n, i, sk, bd, fc in Q:
            s, bot = L["hook"] if n == "open" else L["fs"] if n.startswith("full") else L["hs"]; A = np.float32([[s, 0, 1080 - 1080 * s], [0, s, bot - 1920 * s]]); g = lambda m: cv2.warpAffine(m.astype(np.uint8), A, (1080, X.H)) > 0
            cov = np.zeros((X.H, 1080), bool)
            if n == "open": h = X.hooks(v); cov |= h[max(k for k in h if k <= i)][..., 3] > 128
            R = [] if n == "open" or n.startswith("full") else X.rects(v, n)
            CR = cap_rect(i / 30)
            for x0, y0, x1, y1 in R + CR: cov[max(0, int(y0)):int(y1), max(0, int(x0)):int(x1)] = True
            over = max([0] + [max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1])) for a in R for b in CR])
            out = 1 - g(sk).sum() / (sk.sum() * s * s); outb = 1 - g(bd).sum() / (bd.sum() * s * s); c = (g(bd) & cov).sum() / g(bd).sum(); f = (g(fc) & cov).sum()
            r = w.setdefault(n, [0, 0, 0, 0, 0]); w[n] = [max(p, q) for p, q in zip(r, (out, outb, c, f, over))]
        for n, r in w.items():
            ok = r[0] < .01 and r[1] < .01 and r[2] < .005 and r[3] == 0 and r[4] == 0; bad += not ok
            print(f"{v} {n:9s} off screen: skin+hair {100 * max(0, r[0]):.1f} % body {100 * max(0, r[1]):.1f} %   covered {100 * r[2]:.2f} %   face px covered {r[3]}   caption over picture {r[4]:.0f} px   {'ok' if ok else '<-- LOOK'}") if not ok or '-v' in sys.argv else None
    raw = {k: max((m[sl]).sum() for *_, m, _ in Q) for k, sl in dict(left=np.s_[:, :3], right=np.s_[:, -3:], top=np.s_[:3], bottom=np.s_[-3:]).items()}
    print(f"{len(X.V) * len(SC)} scenes checked, {bad} to look at. The phone frame itself cuts his body at:", {k: int(x) for k, x in raw.items() if x > 60})
