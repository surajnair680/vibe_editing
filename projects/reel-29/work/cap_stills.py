import sys, os, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import scene as S, reactions as R, captions as C
def frame(t):
    if S.is_scene(t): im = S.compose(t)
    else:
        im = S.src_frame(int(round(S.edit_to_src(t) * S.FPS)))
        if R.active(t): im = R.overlay(im, t)
    return C.draw(im, t)
ts = [float(x) for x in sys.argv[1:]] if len(sys.argv) > 1 else [i * 2.5 for i in range(20)]
ims = []
for t in ts:
    im = frame(t)
    if len(sys.argv) > 1: cv2.imwrite(f"out/stills/cap_{t:.2f}.png", im)
    sm = cv2.resize(im, (270, 480)); cv2.putText(sm, f"{t:.1f}", (8, 470), 0, 0.9, (0, 220, 255), 2); ims.append(sm)
rows = [np.hstack(ims[i:i + 10] + [np.zeros_like(ims[0])] * (10 - len(ims[i:i + 10]))) for i in range(0, len(ims), 10)]
cv2.imwrite("out/stills/cap_contact.jpg" if len(sys.argv) == 1 else "out/stills/cap_detail.jpg", np.vstack(rows))
