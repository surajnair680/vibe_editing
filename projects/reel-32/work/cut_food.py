"""Codex food photos on flat light blue -> transparent cut-outs, blue removed from soft edges and glass, trimmed."""
import numpy as np, cv2
for n in ("peanut_butter", "oats"):
    a = cv2.imread(f"assets/food/codex/{n}.png")[..., :3].astype(np.float32); bg = np.median(np.r_[a[:30].reshape(-1, 3), a[-30:].reshape(-1, 3)], 0)
    # blueness above the subject's own neutral colour: the food, wood and clay are never blue, so blue = background showing through
    blue = (a[..., 0] - a[..., 2]) / (bg[0] - bg[2]); al = np.clip(1.06 - blue * 1.12, 0, 1); al[al < .06] = 0
    k = cv2.morphologyEx((al > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    _, lab, st, _ = cv2.connectedComponentsWithStats(k); keep = np.isin(lab, [i for i in range(1, len(st)) if st[i, 4] > 150])
    al *= cv2.dilate(keep.astype(np.uint8), np.ones((7, 7), np.uint8))
    c = np.clip((a - bg * (1 - al[..., None])) / np.maximum(al[..., None], .05), 0, 255); m = np.minimum(c[..., 1], c[..., 0]); c[..., 0] = np.where(c[..., 0] > c[..., 1], m, c[..., 0])
    y, x = np.where(al > .1); o = np.dstack([c, al * 255]).astype(np.uint8)[y.min():y.max() + 1, x.min():x.max() + 1]
    cv2.imwrite(f"assets/food/codex/{n}_cut.png", o); print(n, o.shape)
