"""Measure thread timing/shape on the reference with the models in model.py. -> thread_track.json"""
import json, sys, numpy as np, cv2
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import model as M, states as ST, extract as EX

S = sys.argv[1]
keys, d = ST.load()
frames = [r for r in d['frames'] if r['t'] < ST.PERIOD]
WP = json.load(open('wave_params.json'))
LEAD = np.array([[20.0, WP['start'][1]]])

def release_times():
    rt = {}
    for w, ks in keys.items():
        on = [k for k in ks if 0.3 < k['t'] < ST.T_GRID]
        rt[w] = next((k['t'] for k in on if not k['on']), 99)
    return rt
RT = release_times()

def anchors(t):
    """Pill centres the wave thread runs through (frozen at their release)."""
    P = []
    for w in M.WORDS:
        o = ST.interp(keys, min(t, RT[w] - 0.02))
        P.append(o[w]['pill'][:2])
    return np.array(P, float)

def wave_poly(t):
    segs = M.wave_segments(anchors(t), WP, 120)
    return np.vstack([LEAD, M.join(segs)])

def line_pixels(r):
    img = cv2.imread(f"{S}/f60/{r['i']+1:04d}.png")
    f = img.astype(np.int16); gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.int16)
    m = (gray < 200) & ((f.max(2) - f.min(2)) < 30)
    o = ST.interp(keys, r['t'])
    for w in M.WORDS:
        e = o[w]
        if e['pill'] is not None and e['alpha'] > 0.3:
            x, y, ww, hh = e['pill']
            m[int(y - hh/2 - 3):int(y + hh/2 + 3), int(x - ww/2 - 3):int(x + ww/2 + 3)] = False
        x, y = e['tc']; s = e['ts']; tw = s * 0.55 * len(w) + 4
        m[int(y - s*0.6):int(y + s*0.6), int(x - tw/2):int(x + tw/2)] = False
    for name, (x, y, ww, hh) in r['grey'].items():
        m[int(y - hh/2 - 3):int(y + hh/2 + 3), int(x - ww/2 - 3):int(x + ww/2 + 3)] = False
    m[:88, :260] = False; m[384:] = False; m[:40] = False
    ys, xs = np.nonzero(m)
    return np.stack([xs, ys], 1).astype(float), m

def arc_extent(poly, px, tol=3.0):
    if len(px) == 0:
        return None, None
    dist, idx = cKDTree(poly).query(px)
    near = idx[dist < tol]
    if len(near) < 5:
        return None, None
    arc = M.arclen(poly)
    a = np.sort(arc[near])
    return float(a[2]), float(a[-3])   # robust min / max

out = {'erase': [], 'flies': [], 'grid': []}
prev = None
for r in frames:
    t = r['t']
    px, m = line_pixels(r)
    if t < 2.80:
        lo, hi = arc_extent(wave_poly(t), px)
        out['erase'].append([t, lo, hi])
    elif t < ST.T_GRID:
        F = np.array(ST.interp(keys, t)['flies']['pill'][:2], float)
        n, lab = cv2.connectedComponents(m.astype(np.uint8), connectivity=8)
        pieces = []
        for i in range(1, n):
            ys, xs = np.nonzero(lab == i)
            if len(xs) < 12:
                continue
            q = np.array(EX.order_component(set(zip(xs.tolist(), ys.tolist()))), float)
            if np.hypot(*(q[0] - F)) < np.hypot(*(q[-1] - F)):
                q = q[::-1]                      # far end first, ends next to the pill
            if np.hypot(*(q[-1] - F)) > 60:
                continue
            q = EX.smooth(q, 5)[::-1]           # from the pill outwards
            q = M.resample(q, max(4, int(M.arclen(q)[-1] / 2)))
            pieces.append({'pts': np.round(q, 2).tolist(), 'near': q[0].tolist(), 'far': q[-1].tolist(), 'n': len(q)})
        pieces = sorted(pieces, key=lambda p: -p['n'])[:2]
        if len(pieces) == 2:
            pieces = sorted(pieces, key=lambda p: p['near'][0])
            lab = {'in': pieces[0], 'out': pieces[1]}
        elif len(pieces) == 1:
            lastf = {k: out['flies'][-1][k]['far'] for k in ('in', 'out') if out['flies'] and out['flies'][-1].get(k)}
            k = min(lastf, key=lambda k: np.hypot(*(np.array(lastf[k]) - pieces[0]['far']))) if lastf else 'out'
            lab = {k: pieces[0]}
        else:
            lab = {}
        out['flies'].append(dict({'t': t, 'F': F.tolist()}, **lab))
        print(f"flies {t:.2f} " + ' | '.join(f"{k} n{p['n']} far{np.round(p['far'])}" for k, p in lab.items()))
    elif t < 6.6:
        P = np.array([ST.interp(keys, t)[w]['pill'][:2] if ST.interp(keys, t)[w]['pill'] is not None
                      else (577.0, 252.0) for w in M.WORDS], float)
        poly = M.join(M.grid_segments(P, 120))
        lo, hi = arc_extent(poly, px, 4)
        out['grid'].append([t, lo, hi, float(M.arclen(poly)[-1])])
json.dump(out, open('thread_track.json', 'w'), indent=0)
for k in ('erase', 'grid'):
    for row in out[k]:
        print(k, ' '.join('None' if x is None else f'{x:.2f}' for x in row))
