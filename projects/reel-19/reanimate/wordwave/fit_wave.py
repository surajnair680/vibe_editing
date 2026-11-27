"""Fit the wave thread model (handles, start, end) to a reference frame. -> wave_params.json"""
import json, sys, numpy as np, cv2
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import model as M

S = sys.argv[1]
tr = json.load(open('track.json'))['frames']
fits = []
TT = json.load(open('thread_track.json'))['erase']
FIT_T = [0.42, 0.83, 1.48, 2.05, 2.30]
for t_fit in FIT_T:
    r = min(tr, key=lambda r: abs(r['t'] - t_fit))
    img = cv2.imread(f"{S}/f60/{r['i']+1:04d}.png")
    import states as ST
    keys, _ = ST.load()
    rt = {w: next((k['t'] for k in ks if 0.3 < k['t'] < ST.T_GRID and not k['on']), 99) for w, ks in keys.items()}
    P = np.array([ST.interp(keys, min(r['t'], rt[w] - 0.02))[w]['pill'][:2] for w in M.WORDS])
    lo = min(TT, key=lambda e: abs(e[0] - r['t']))[1] or 0
    f = img.astype(np.int16); gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.int16)
    line = (gray < 200) & ((f.max(2) - f.min(2)) < 30)
    excl = np.zeros(gray.shape, bool)
    oo = ST.interp(keys, r['t'])
    for w in M.WORDS:
        if oo[w]['pill'] is None:
            continue
        x, y, ww, hh = oo[w]['pill']
        excl[int(y - hh/2 - 3):int(y + hh/2 + 3), int(x - ww/2 - 3):int(x + ww/2 + 3)] = True
    line &= ~excl; line[:88, :260] = False; line[384:] = False
    ys, xs = np.nonzero(line); lp = np.stack([xs, ys], 1).astype(float)
    dt = cv2.distanceTransform((~line).astype(np.uint8), cv2.DIST_L2, 5)
    fits.append((P, lp, dt, excl, lo))

d0 = M.WAVE_DEFAULT
def unpack(v):
    return {'start': [v[0], v[1]], 'start_h': 0, 'end': [v[2], v[3]], 'end_ang': v[4],
            'ang': list(v[5:10]), 'h1': list(v[10:16]), 'h2': list(v[16:22])}
d0 = json.load(open('wave_params.json'))
x0 = np.r_[d0['start'], d0['end'], d0['end_ang'], d0['ang'], d0['h1'], d0['h2']]

def cost(v):
    prm = unpack(v); c = 0
    for P, lp, dt, excl, lo in fits:
        poly = M.join(M.wave_segments(P, prm, 120))
        arc = M.arclen(np.vstack([[[20, prm['start'][1]]], poly]))[1:]
        poly = poly[arc > lo + 5]
        xi = np.clip(poly[:, 0].round().astype(int), 0, 725); yi = np.clip(poly[:, 1].round().astype(int), 0, 395)
        vis = ~excl[yi, xi]
        c1 = np.minimum(dt[yi, xi][vis], 15).mean()
        c2 = np.minimum(cKDTree(poly).query(lp)[0], 15).mean()
        c += c1 + c2
    return c

print('start cost', cost(x0))
best = x0
for _ in range(3):
    res = minimize(cost, best, method='Powell', options={'maxiter': 20000, 'xtol': 1e-2, 'ftol': 1e-4})
    best = res.x; print('cost', res.fun)
prm = unpack(best)
json.dump({k: (list(map(float, v)) if isinstance(v, list) else float(v)) for k, v in prm.items()}, open('wave_params.json', 'w'), indent=1)
print(json.dumps(prm, default=float))
# overlay
for k, (P, lp, dt, excl, lo) in enumerate(fits):
    r = min(tr, key=lambda r: abs(r['t'] - FIT_T[k]))
    img = cv2.imread(f"{S}/f60/{r['i']+1:04d}.png")
    img = cv2.resize(img, None, fx=2, fy=2)
    poly = M.join(M.wave_segments(P, prm, 120)) * 2
    cv2.polylines(img, [poly.round().astype(np.int32)], False, (255, 0, 0), 1, cv2.LINE_AA)
    cv2.imwrite(f"{S}/fitwave{k}.png", img)
