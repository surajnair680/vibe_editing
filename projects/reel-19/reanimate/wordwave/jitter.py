"""Jitter = mean |2nd difference| of positions/sizes at 60 fps (px per frame^2), per phase."""
import numpy as np, render as R, states as ST
t = np.arange(0, ST.PERIOD, 1/60)
def track(fn):
    return np.array([fn(x) for x in t])
o = [ST.interp(R.KEYS, x) for x in t]
Z = np.zeros(4)
def pl(e, w): return e[w]['pill'] if e[w]['pill'] is not None else Z
def acc(a, m):
    d = np.abs(np.diff(a, 2, axis=0)); d = d.reshape(len(d), -1).max(1)
    return d[m[1:-1]].mean()
wave = t < 0.9
flies_slow = (t > 1.0) & (t < 3.6)
r = {}
r['flies pill centre (1-3.6s)'] = acc(np.array([pl(e,'flies')[:2] for e in o]), flies_slow)
r['flies pill size (1-3.6s)'] = acc(np.array([pl(e,'flies')[2:] for e in o]), flies_slow)
r['flies text size (1-3.6s)'] = acc(np.array([[e['flies']['ts']] for e in o]), flies_slow)
r['all pills (0.3-0.9s)'] = acc(np.array([[pl(e,w)[:2] for w in R.M.WORDS] for e in o]), (t > 0.3) & (t < 0.9))
# thread: sample a point at fixed arc fraction of the 'out' piece during 3.0-4.0s
m = (t > 3.0) & (t < 4.2)
pts = []
for x in t:
    if 2.9 < x < 4.3:
        p = R.pieces_at(x)[1]; pts.append(np.array([R.M.resample(p, 50)[k] for k in (10, 25, 40)]))
    else:
        pts.append(np.zeros((3, 2)))
r['thread out piece (3-4.2s)'] = acc(np.array(pts), m)
for k, v in r.items():
    print(f'{k:32s} {v:.3f}')
