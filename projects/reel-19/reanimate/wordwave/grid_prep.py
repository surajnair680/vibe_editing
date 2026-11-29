"""Grid pill boxes (all 35) and when each grey pill shrinks away. -> grid.json"""
import json, sys, glob, numpy as np, cv2
S = sys.argv[1]
from extract import GRID
fs = sorted(glob.glob(S + '/f60/*.png'))
img = cv2.imread(fs[391]).astype(np.int16)
grey = np.abs(img - 201).max(2) < 16
hsv = cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_BGR2HSV)
yel = (hsv[..., 0] > 12) & (hsv[..., 0] < 35) & (hsv[..., 1] > 120)
pill = grey | yel
rows_y = [63.5 + 47 * r for r in range(7)]
slots = {}
for r, y in enumerate(rows_y):
    band = np.vstack([pill[int(y) - 12:int(y) - 9, :], pill[int(y) + 10:int(y) + 13, :]]).mean(0) > 0.5
    xs = np.nonzero(band)[0]
    runs = np.split(xs, np.nonzero(np.diff(xs) > 3)[0] + 1)
    runs = [q for q in runs if len(q) > 25]
    assert len(runs) == 5, (r, [(q[0], q[-1]) for q in runs])
    col = pill[:, int(runs[0][0] + 6)]
    ys = np.nonzero(col[int(y) - 25:int(y) + 25])[0]
    for c, q in enumerate(runs):
        ins = 18 - np.sqrt(18 ** 2 - 10.5 ** 2)   # rounded corners are narrower at this height
        x0, x1 = q[0] - ins - 0.5, q[-1] + ins + 1.5
        slots[GRID[r][c]] = [float((x0 + x1) / 2), float(y), float(x1 - x0), 36.0]
# vanish: pill coverage inside each slot over 6.3 .. 7.1 s
vanish = {}
for name, (cx, cy, w, h) in slots.items():
    seq = []
    for i in range(375, 430):
        im = cv2.imread(fs[i]).astype(np.int16)
        g = np.abs(im - 201).max(2) < 16
        sub = g[int(cy - h/2):int(cy + h/2), int(cx - w/2):int(cx + w/2)]
        seq.append((i / 60, float(sub.mean())))
    full = max(s for _, s in seq[:5]) or 1
    vanish[name] = [(t, min(1, s / full)) for t, s in seq]
json.dump({'slots': slots, 'vanish': vanish}, open('grid.json', 'w'))
for name in ['for', 'water', 'where', 'cancel', 'building', 'foreign', 'clouds']:
    v = vanish[name]
    t50 = next((t for t, s in v if s < 0.5), None); t05 = next((t for t, s in v if s < 0.05), None)
    print(name, slots[name], 't50', t50, 't05', t05)
