"""Run track.py on the reference's text animations. The settled box is found automatically as the
near-white pixels inside REGION on the settled frame."""
import cv2, numpy as np, subprocess, sys, json
V = sys.argv[1] if len(sys.argv) > 1 else "refs/ref1.mp4"
EV = [  # name, t0, t1, settled, clean, region (fractions)
    ("bu_drop", 0.0, 1.6, 0.7, 1.7, (0.15, 0.0, 0.9, 0.125)),
    ("allaqachon", 4.3, 5.1, 4.75, 4.3, (0.3, 0.6, 1, 0.7)),
    ("hujjatini", 4.85, 6.0, 5.5, 4.85, (0, 0.1, 1, 0.215)),
    ("ushbu", 8.5, 9.7, 9.2, 8.55, (0.5, 0.24, 1, 0.31)),
    ("n90", 9.45, 11.2, 10.3, 9.4, (0, 0.56, 0.33, 0.72)),
    ("istalgan", 11.15, 13.3, 12.6, 11.1, (0, 0.08, 1, 0.215)),
    ("hamyonbop", 25.6, 26.8, 26.1, 25.6, (0, 0.56, 1, 0.72)),
    ("yiroqda", 28.1, 29.3, 28.7, 28.1, (0.1, 0.52, 0.9, 0.615)),
    ("lekinbu", 29.45, 30.75, 30.2, 29.4, (0.1, 0.56, 0.9, 0.655)),
    ("four", 39.3, 40.7, 40.3, 39.3, (0.25, 0.64, 0.75, 0.84)),
]
cap = cv2.VideoCapture(V); fps = cap.get(5); W, H = int(cap.get(3)), int(cap.get(4))
only = sys.argv[2:] 
for name, t0, t1, ts, tc, (x0, y0, x1, y1) in EV:
    if only and name not in only: continue
    cap.set(1, int(round(ts * fps))); ok, f = cap.read()
    X0, Y0, X1, Y1 = int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)
    m = (f[Y0:Y1, X0:X1] > 230).all(2).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    ys, xs = np.nonzero(m)
    p = 0.15 * (ys.max() - ys.min())
    box = ((X0 + xs.min() - p) / W, (Y0 + ys.min() - p) / H, (X0 + xs.max() + p) / W, (Y0 + ys.max() + p) / H)
    box = ",".join(f"{max(0, min(1, v)):.4f}" for v in box)
    subprocess.run(["python3", "reanimate/text/track.py", V, "--name", name, "--t0", str(t0), "--t1", str(t1),
                    "--settled", str(ts), "--clean", str(tc), "--box", box])
