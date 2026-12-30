"""Check finished versions: size, one switch only, right pictures before and after. python3 versions/check.py v1 v3 ..."""
import cv2, numpy as np, os, sys
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../out/versions")
for n in sys.argv[1:]:
    c = cv2.VideoCapture(f"{O}/reel-40-{n}.mp4"); A, B = [cv2.resize(cv2.imread(f"{O}/{n}_{k}.png"), (270, 480), interpolation=cv2.INTER_AREA).astype(float) for k in ("before", "after")]
    size = (int(c.get(3)), int(c.get(4)), c.get(5)); s = []; worst = 0
    while True:
        ok, f = c.read()
        if not ok: break
        f = cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA); a, b = np.abs(f - A).mean(), np.abs(f - B).mean()
        s.append(b < a); worst = max(worst, min(a, b))
    k = s.index(True); print(n, size, len(s), "frames, switch at %.3f s" % (k / 30), "clean" if all(s[k:]) else "BAD", "worst frame difference %.1f" % worst)
