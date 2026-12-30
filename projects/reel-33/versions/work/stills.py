"""python3 versions/work/stills.py v2 [t t ...]: full-size stills at original times + a contact sheet"""
import sys, importlib, os, cv2, numpy as np; sys.path.insert(0, "versions/work")
from multiprocessing import get_context
v = sys.argv[1]; T = [float(x) for x in sys.argv[2:]]
def job(ts):
    M = importlib.import_module(v); c = cv2.VideoCapture("work/final/base.mp4"); r = []
    for t in ts:
        n = int(t * 30 + 1e-6); c.set(1, n); f = cv2.cvtColor(c.read()[1], cv2.COLOR_BGR2RGB); o = M.compose(f, n, t); cv2.imwrite(f"versions/out/stills/{v}_{t:06.2f}.png", o[..., ::-1]); r.append((t, cv2.resize(o, (360, 640), interpolation=cv2.INTER_AREA)))
    return r
if __name__ == "__main__":
    os.makedirs("versions/out/stills", exist_ok=True)
    with get_context("spawn").Pool(4) as p: R = sorted(sum(p.map(job, [T[i::4] for i in range(4) if T[i::4]]), []), key=lambda x: x[0])
    C = [cv2.putText(im[..., ::-1].copy(), f"{t:.2f}", (6, 30), 0, .9, (0, 0, 255), 2) for t, im in R]; k = 7; C += [C[0] * 0] * (-len(C) % k)
    cv2.imwrite(f"versions/out/{v}_sheet.jpg", np.vstack([np.hstack(C[i:i + k]) for i in range(0, len(C), k)]))
