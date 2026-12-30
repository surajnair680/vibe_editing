"""How wide his body gets (x of leftmost / rightmost body pixel, y top) over a time window. python3 work/extents.py"""
import sys; sys.path.insert(0, 'work'); import cv2, numpy as np, multiprocessing as mp; from build_v1 import mask
Q = [('A', 42.30, 2.43), ('B', 41.70, 1.87), ('B', 42.0, 1.87), ('A', 33.60, 3.0), ('A', 12.35, 2.43), ('A', 58.60, 2.4), ('A', 37.50, 1.8), ('B', 33.45, 1.83), ('B', 49.2, 1.83), ('B', 16.6, 1.83), ('B', 38.3, 1.0), ('A', 53.72, 1.83), ('A', 45.0, 2.43), ('A',42.45,2.43)]
def f(q):
    c, t, d = q; cap = cv2.VideoCapture(f'raw/{c}.mp4'); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); R = []
    lo, hi = (330, 900) if c == 'A' else (560, 1030)
    if t == 53.72: lo = 150
    for k in range(int(d * 30)):
        ok, im = cap.read()
        if k % 3: continue
        p = mask(im[:, lo:hi])[..., 1] > .5; ys, xs = np.where(p); R.append((xs.min() + lo, xs.max() + lo, ys.min()))
    R = np.array(R); return q, 'x', R[:, 0].min(), R[:, 1].max(), 'width', R[:, 1].max() - R[:, 0].min(), 'top', R[:, 2].min(), 'left', R[::4, 0].tolist(), 'right', R[::4, 1].tolist()
if __name__ == '__main__':
    with mp.get_context('spawn').Pool(4) as p:
        for r in p.imap(f, Q): print(*r)
