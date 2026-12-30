"""Every frame: does his body touch the left or right edge of the crop? python3 work/check_edges.py"""
import sys; sys.path.insert(0, 'work'); import cv2, numpy as np, multiprocessing as mp; from build_v1 import mask, C; from build import SHOTS
def f(i):
    c, t0, x, y, w = SHOTS[i]; cap = cv2.VideoCapture(f'raw/{c}.mp4'); n = C[i + 1] - C[i]; bad = []; mn = 99
    cap.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000)
    for k in range(n):
        im = cap.read()[1]; a = max(0, x - 40); p = mask(im[:, a:x + w + 40])[..., 1] > .5; ys, xs = np.where(p); l, r = xs.min() + a - x, x + w - (xs.max() + a); mn = min(mn, l, r, ys.min() - y)
        if min(l, r) < 2 or ys.min() - y < 2: bad.append((k, int(l), int(r)))
    return i, 'smallest gap px', int(mn), 'touching', bad
if __name__ == '__main__':
    with mp.get_context('spawn').Pool(4) as p:
        for r in p.imap(f, range(7)): print(*r)
