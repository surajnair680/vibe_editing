"""Side by side: reference frame | clone (yellow, scale 1) | difference, at the given times."""
import sys, numpy as np, cv2
import render as R
S, out, times = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')]
rows, scores = [], []
for t in times:
    i = int(round(t * 60))
    ref = cv2.imread(f"{S}/f60/{i+1:04d}.png")
    cl = cv2.resize(cv2.cvtColor(np.asarray(R.frame(R.cycle(t), 'yellow', 2)), cv2.COLOR_RGB2BGR), (726, 396), interpolation=cv2.INTER_AREA)
    diff = np.abs(ref.astype(int) - cl.astype(int)).max(2)
    diff[:30] = 0; diff[384:] = 0
    mis = (diff > 40).mean() * 100
    scores.append(mis)
    dv = cv2.cvtColor(np.clip(diff * 2, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    row = np.hstack([ref, cl, dv])
    cv2.putText(row, f"t={t:.2f}  mismatch {mis:.1f}%", (8, 380), 0, 0.6, (0, 0, 255), 2)
    rows.append(cv2.resize(row, None, fx=0.6, fy=0.6, interpolation=cv2.INTER_AREA))
cv2.imwrite(out, np.vstack(rows))
print('mean mismatch %.2f%%' % np.mean(scores), ' '.join(f'{t:.2f}:{s:.1f}' for t, s in zip(times, scores)))
