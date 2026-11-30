# Compare After Effects test frames (ae/check/main_<t*10>.png) with the delivered master at the same times.
# Run from projects/reel-21: python3 ae/compare.py -> ae/check/compare.jpg (video | AE | difference x4) + numbers
import os, glob
import numpy as np, cv2
FPS = 24000 / 1001
cap = cv2.VideoCapture("out/reel-21-final.mp4"); rows = []
for p in sorted(glob.glob("ae/check/main_*.png"), key=lambda s: int(s.split("_")[-1][:-4])):
    t = int(p.split("_")[-1][:-4]) / 10
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * FPS + 1e-6)); ok, ref = cap.read()  # AE check frames round the time down; ok, ref = cap.read()
    a = cv2.imread(p)
    if a.shape != ref.shape: a = cv2.resize(a, (ref.shape[1], ref.shape[0]))
    d = np.abs(a.astype(np.int16) - ref.astype(np.int16))
    print(f"t={t:5.1f}  mean diff {d.mean():5.2f}  >24: {(d.max(axis=2) > 24).mean() * 100:5.1f}%")
    sm = lambda im: cv2.resize(im, (300, 533), interpolation=cv2.INTER_AREA)
    row = np.hstack([sm(ref), sm(a), sm(np.clip(d * 4, 0, 255).astype(np.uint8))])
    cv2.putText(row, f"{t:.1f}s video | AE | diff x4", (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    rows.append(row)
cv2.imwrite("ae/check/compare.jpg", np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 82])
print("wrote ae/check/compare.jpg")
