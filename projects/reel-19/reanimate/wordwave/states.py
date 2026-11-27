"""Per-word keyframes from track.json, cleaned, plus time interpolation."""
import json
import numpy as np

WORDS = ['how', 'to', 'remove', 'fruit', 'flies']
HERE = __file__.rsplit('/', 1)[0]
PERIOD = 431 / 60          # loop length measured on the reference
T_GRID = 5.60              # hard cut from the sentence to the word grid
GRID_TEXT = {'how': (154.0, 109.0)}  # template match fails on this one in the grid; measured by hand


def _runs(ks, same):
    runs, cur = [], [0]
    for i in range(1, len(ks)):
        if same(ks[i - 1], ks[i]):
            cur.append(i)
        else:
            runs.append(cur); cur = [i]
    runs.append(cur)
    return runs


def _smooth(ts, ys, sigma):
    """Smoothing spline through noisy samples; sigma = expected measurement noise (px)."""
    from scipy.interpolate import UnivariateSpline
    if len(ts) < 5:
        return ys
    ys = np.asarray(ys, float)
    return UnivariateSpline(ts, ys, k=3, s=len(ts) * sigma ** 2)(ts)


def denoise(ks):
    """The reference is a 12 fps screen recording: positions are measured to 0.5 px, pill boxes to whole
    pixels. Fit a smoothing spline per continuous stretch so that noise does not become a tremble."""
    ts = np.array([k['t'] for k in ks])
    # text centre: continuous everywhere except the hard cut into the grid
    for run in _runs(ks, lambda a, b: a['grid'] == b['grid'] and not (a['t'] < 5.6 <= b['t'])):
        for d in (0, 1):
            ys = _smooth(ts[run], [ks[i]['tc'][d] for i in run], 0.45)
            for i, y in zip(run, ys):
                ks[i]['tc'][d] = float(y)
    # pill box: per stretch where the pill is visible
    for run in _runs(ks, lambda a, b: (a['pill'] is not None) == (b['pill'] is not None) and a['grid'] == b['grid']
                     and not (a['t'] < 5.6 <= b['t'])):
        if ks[run[0]]['pill'] is None:
            continue
        for d, sg in ((0, 0.5), (1, 0.5), (2, 0.8), (3, 0.8)):
            ys = _smooth(ts[run], [ks[i]['pill'][d] for i in run], sg)
            for i, y in zip(run, ys):
                ks[i]['pill'] = list(ks[i]['pill']); ks[i]['pill'][d] = float(y)
    for run in _runs(ks, lambda a, b: a['on'] == b['on'] and a['grid'] == b['grid'] and not (a['t'] < 5.6 <= b['t'])):
        ys = _smooth(ts[run], [ks[i]['ts'] for i in run], 0.35)
        for i, y in zip(run, ys):
            ks[i]['ts'] = float(y)


def load(path=HERE + '/track.json'):
    d = json.load(open(path))
    fr = [r for r in d['frames'] if r['t'] < PERIOD + 0.01]
    keys = {w: [] for w in WORDS}
    for r in fr:
        t = r['t']
        grid = len(r['grey']) >= 5 or t >= T_GRID
        for w in WORDS:
            e = r['words'][w]
            if 'tc' not in e:
                continue
            tc = list(e['tc'])
            pill = None if e.get('pill') is None or e.get('merged') else e['pill']
            on = e.get('pill') is not None
            ts = e['ts']
            if grid and w in GRID_TEXT and t < 6.6:
                tc, pill, on, ts = list(GRID_TEXT[w]), [152.0, 110.0, 72.0, 36.0], True, 18.5
            keys[w].append({'t': t, 'tc': tc, 'ts': ts, 'pill': pill, 'on': on, 'grid': grid})
    for w in WORDS:
        denoise(keys[w])
    # loop closure: append the first keys again one period later
    for w in WORDS:
        k0 = [dict(k, t=k['t'] + PERIOD, grid=True) for k in keys[w] if k['t'] < 0.4]
        keys[w] += k0
    # fill pill geometry where pills were merged: offset + size from the nearest clean key
    for w in WORDS:
        ks = keys[w]
        clean = [k for k in ks if k['pill'] is not None]
        for k in ks:
            if k['on'] and k['pill'] is None:
                n = min(clean, key=lambda c: abs(c['t'] - k['t']))
                off = (n['pill'][0] - n['tc'][0], n['pill'][1] - n['tc'][1])
                k['pill'] = [k['tc'][0] + off[0], k['tc'][1] + off[1], n['pill'][2], n['pill'][3]]
        for k in ks:
            k['ts_s'] = k['ts']   # already spline-smoothed in denoise()
    return keys, d


def interp(keys, t):
    """Catmull-Rom (positions) / linear (sizes) between the reference's unique frames."""
    out = {}
    for w, ks in keys.items():
        ts = [k['t'] for k in ks]
        i = int(np.searchsorted(ts, t) - 1)
        i = max(0, min(i, len(ks) - 2))
        a, b = ks[i], ks[i + 1]
        u = 0 if b['t'] == a['t'] else np.clip((t - a['t']) / (b['t'] - a['t']), 0, 1)
        k0, k3 = ks[max(0, i - 1)], ks[min(len(ks) - 1, i + 2)]

        def cr(p0, p1, p2, p3):
            p0, p1, p2, p3 = map(np.asarray, (p0, p1, p2, p3))
            return 0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u +
                          (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)
        # no smoothing across the hard cut into the grid
        if a['grid'] != b['grid']:
            if t >= T_GRID:
                a = b
            out[w] = {'tc': np.asarray(a['tc'], float), 'ts': a['ts_s'],
                      'pill': None if a['pill'] is None else np.asarray(a['pill'], float),
                      'alpha': 1.0 if a['pill'] is not None else 0.0, 'grid': a['grid']}
            continue
        k0 = k0 if k0['grid'] == a['grid'] else a
        k3 = k3 if k3['grid'] == b['grid'] else b
        tc = cr(k0['tc'], a['tc'], b['tc'], k3['tc'])
        ts = a['ts_s'] + (b['ts_s'] - a['ts_s']) * u
        # pill: present in both -> interpolate; appears/disappears -> quick fade over the gap
        pa, pb = a['pill'], b['pill']
        if pa is not None and pb is not None:
            p0 = k0['pill'] if k0['pill'] is not None else pa
            p3 = k3['pill'] if k3['pill'] is not None else pb
            pill = cr(p0, pa, pb, p3)
            alpha = 1.0
        elif pa is not None:   # released: the pill goes in the last 60 ms before the next key
            pill, alpha = np.asarray(pa), float(np.clip((b['t'] - t) / 0.06, 0, 1))
        elif pb is not None:
            pill, alpha = np.asarray(pb), float(np.clip(1 - (b['t'] - t) / 0.06, 0, 1))
        else:
            pill, alpha = None, 0.0
        out[w] = {'tc': tc, 'ts': ts, 'pill': pill, 'alpha': alpha, 'grid': a['grid']}
    return out
