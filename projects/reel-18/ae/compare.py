# Compare After Effects test frames (ae/check/*.png) with the Python compositor at the same times.
# Run from projects/reel-18: python3 ae/compare.py  -> ae/check/compare.jpg (python | AE | difference x4) + numbers
import os, sys, glob
import numpy as np, cv2
sys.path.insert(0, "work")
import render2 as R, style as S, showcase as SC

rows = []
for p in sorted(glob.glob("ae/check/*_*.png")):
    kind, tag = os.path.basename(p)[:-4].split("_")
    if not tag.isdigit(): continue
    t = int(tag) / 10
    n, st = R.src_at(t)
    ref = (SC.compose if kind == "showcase" else S.compose)(t, R.grab(st), n)
    ae = cv2.imread(p)
    if ae.shape != ref.shape: ae = cv2.resize(ae, (ref.shape[1], ref.shape[0]))
    d = np.abs(ae.astype(np.int16) - ref.astype(np.int16))
    print(f"{kind:9s} t={t:5.1f}  mean diff {d.mean():5.2f}  >24: {(d.max(axis=2) > 24).mean() * 100:5.1f}%  "
          f"mean BGR ref {ref.reshape(-1, 3).mean(0).round(1)} ae {ae.reshape(-1, 3).mean(0).round(1)}")
    sm = lambda im: cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA)
    row = np.hstack([sm(ref), sm(ae), sm(np.clip(d * 4, 0, 255).astype(np.uint8))])
    cv2.putText(row, f"{kind} {t:.1f}s  python | AE | diff x4", (8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    rows.append(row)
    cv2.imwrite(f"ae/check/ref_{kind}_{tag}.png", ref)
cv2.imwrite("ae/check/compare.jpg", np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
print("wrote ae/check/compare.jpg")
