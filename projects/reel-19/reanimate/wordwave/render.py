"""Word-wave clone renderer.

  python3 render.py stills out_dir t1,t2,...  [--color yellow|blue] [--scale 2]
  python3 render.py video out.mp4             [--color ...] [--scale 2] [--fps 60] [--dur 9.967]

Everything is measured from the reference (track.json, thread_track.json, grid.json, wave_params.json)
in its 726x396 pixel space, and drawn at --scale.
"""
import sys, json, argparse, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator
import model as M, states as ST

HERE = __file__.rsplit('/', 1)[0]
FONT = HERE + '/../../assets/fonts/GoogleSans-Regular.ttf'
W0, H0 = 726, 396
BG = (245, 245, 247)
COLORS = {'yellow': (246, 180, 15), 'blue': (66, 133, 244)}
GREY = (201, 201, 201)
INK = (24, 24, 24)
LINE = (66, 66, 70)
LINE_W = 1.25
GRID_TS = 18.75

KEYS, _ = ST.load()
WP = json.load(open(HERE + '/wave_params.json'))
TT = json.load(open(HERE + '/thread_track.json'))
GJ = json.load(open(HERE + '/grid.json'))
LEAD = np.array([[20.0, WP['start'][1]]])
P = ST.PERIOD

def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


# --- release times (pill disappears) -------------------------------------------------------------
RT = {}
for w, ks in KEYS.items():
    on = [k for k in ks if 0.3 < k['t'] < ST.T_GRID]
    RT[w] = next((k['t'] for k in on if not k['on']), 99)


def anchors(t):
    return np.array([ST.interp(KEYS, min(t, RT[w] - 0.02))[w]['pill'][:2] for w in M.WORDS], float)


def wave_poly(t, n=120):
    return np.vstack([LEAD, M.join(M.wave_segments(anchors(t), WP, n))])


# --- erase head along the wave thread (arc length from LEAD) -------------------------------------
def _erase_fn():
    pts = [(0.0, 61), (0.60, 61), (0.68, 107.8), (0.80, 155.9), (1.03, 284.2), (1.10, 303.4), (1.18, 317.9),
           (1.25, 331.0), (1.33, 342.2), (1.43, 354.8), (1.48, 372.3), (1.58, 384.3), (1.65, 410.5),
           (1.82, 505.8), (1.90, 527.3), (1.98, 543.0), (2.05, 556.9), (2.13, 569.2), (2.22, 583.9),
           (2.30, 598.0), (2.38, 618.7)]
    for w in ('remove', 'fruit'):
        poly = wave_poly(RT[w])
        c = anchors(RT[w])[M.WORDS.index(w)]
        i = int(np.argmin(np.hypot(*(poly - c).T)))
        pts.append((RT[w], float(M.arclen(poly)[i])))
    pts.sort()
    t, s = np.array(pts).T
    s = np.maximum.accumulate(s)
    return PchipInterpolator(t, s, extrapolate=True)


ERASE = _erase_fn()
END_ARC = 1380.0
T_B = 2.80   # from here the thread is the measured pieces around "flies"


def model_pieces(t):
    poly = M.clip_arc(wave_poly(t), float(ERASE(t)), END_ARC)
    F = anchors(t)[4]
    i = int(np.argmin(np.hypot(*(poly - F).T)))
    return F, poly[:i + 1][::-1], poly[i:]


NP = 120   # samples per thread piece


def _clean_piece(F, pts, pill):
    """Traced pixels -> smooth curve that runs into the pill centre without a corner."""
    from scipy.interpolate import splprep, splev
    q = np.asarray(pts, float)
    if pill is not None:
        _, _, pw, ph = pill
        inside = (np.abs(q[:, 0] - F[0]) < pw / 2 + 1) & (np.abs(q[:, 1] - F[1]) < ph / 2 + 1)
        q = q[~inside] if (~inside).sum() >= 6 else q
    q = M.resample(q, max(8, int(M.arclen(q)[-1] / 3)))
    tck, _ = splprep(q.T, s=len(q) * 0.6 ** 2, k=3)
    q = np.array(splev(np.linspace(0, 1, max(12, len(q))), tck)).T
    q0 = q[0]
    t0 = q[min(4, len(q) - 1)] - q0
    t0 = t0 / (np.hypot(*t0) or 1)
    L = np.hypot(*(q0 - F))
    c2 = q0 - t0 * L * 0.5
    c1 = F + (c2 - F) * 0.35
    join = M.bez(F, c1, c2, q0, 20)
    return np.vstack([join, q[1:]])


def _piece_keys():
    ks = {'in': [], 'out': []}
    F, a, b = model_pieces(T_B - 0.02)
    ks['in'].append([T_B - 0.02, M.resample(a, NP) - F, False])
    ks['out'].append([T_B - 0.02, M.resample(b, NP) - F, False])
    for r in TT['flies']:
        F = np.array(r['F'])
        pill = ST.interp(KEYS, r['t'])['flies']['pill']
        for k in ('in', 'out'):
            if r.get(k):
                poly = _clean_piece(F, r[k]['pts'], pill)
                ks[k].append([r['t'], M.resample(poly, NP) - F, True])
    # light smoothing over time of the traced shapes (each one is a noisy trace of a 12 fps frame)
    for k in ks:
        arr = [x[1] for x in ks[k]]
        sm = []
        for i in range(len(arr)):
            if not ks[k][i][2] or i == 0 or i == len(arr) - 1:
                sm.append(arr[i]); continue
            sm.append(0.25 * arr[i - 1] + 0.5 * arr[i] + 0.25 * arr[i + 1])
        for i in range(len(arr)):
            ks[k][i][1] = sm[i]
    return ks


PIECES = _piece_keys()


def pieces_at(t):
    """Each piece: points relative to the flies pill, Catmull-Rom between the measured frames."""
    Fn = np.array(ST.interp(KEYS, t)['flies']['pill'][:2])
    out = []
    for k in ('in', 'out'):
        ks = PIECES[k]
        ts = [x[0] for x in ks]
        if t <= ts[0]:
            out.append(ks[0][1] + Fn); continue
        if t >= ts[-1]:
            out.append(ks[-1][1] + Fn); continue
        i = int(np.searchsorted(ts, t)) - 1
        p0, p1 = ks[max(0, i - 1)][1], ks[i][1]
        p2, p3 = ks[i + 1][1], ks[min(len(ks) - 1, i + 2)][1]
        u = (t - ts[i]) / (ts[i + 1] - ts[i])
        poly = 0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u +
                      (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)
        out.append(poly + Fn)
    return out


# --- grid ------------------------------------------------------------------------------------------
SLOTS = {k: [v[0] + 0.8, v[1] + 0.3, v[2], v[3]] for k, v in GJ['slots'].items()}  # +0.8 px: measured offset


def _vanish():
    out = {}
    for name, seq in GJ['vanish'].items():
        t_full = max([t for t, c in seq if c > 0.9] or [99])
        t_zero = min([t for t, c in seq if c < 0.03 and t > t_full] or [99])
        if t_zero == 99:
            out[name] = None
            continue
        mid = (t_full + t_zero) / 2
        dur = max(t_zero - t_full, 0.15)
        out[name] = (mid - dur / 2, mid + dur / 2)
    return out


VANISH = _vanish()


def grid_points(t):
    o = ST.interp(KEYS, t)
    return np.array([o[w]['pill'][:2] if o[w]['pill'] is not None else SLOTS[w][:2] for w in M.WORDS], float)


def grid_poly(t, n=120):
    Pg = grid_points(t)
    segs = M.grid_segments(Pg, n)
    # the free start of the thread curls in from above and relaxes to a flat lead-in
    u = smoothstep((t - 5.95) / 0.4)
    s_curl, s_flat = np.array([98.0, 89.0]), np.array([88.0, 108.0])
    S0 = s_curl + (s_flat - s_curl) * u
    h_curl, h_flat = np.array([-30.0, 2.0]), np.array([20.0, 0.0])
    segs[0] = M.bez(S0, S0 + h_curl + (h_flat - h_curl) * u, Pg[0] - [30, 0], Pg[0], n)
    return segs


def _drawon():
    def arc_of(pt, t):
        poly = M.join(grid_poly(t))
        i = int(np.argmin(np.hypot(*(poly - np.array(pt)).T)))
        return float(M.arclen(poly)[i])
    pts = [(5.633, arc_of((350, 228), 5.633)), (5.733, arc_of((415, 232), 5.733)),
           (5.83, arc_of((543, 262), 5.83)), (5.98, arc_of((632, 245), 5.98))]
    total = float(M.arclen(M.join(grid_poly(6.1)))[-1])
    pts.append((6.05, total))
    t, s = np.array(pts).T
    v = (s[1] - s[0]) / (t[1] - t[0])
    t = np.r_[ST.T_GRID, t]; s = np.r_[s[0] - v * (5.633 - ST.T_GRID), s]
    return PchipInterpolator(t, s, extrapolate=True), total


DRAWON, GRID_LEN = _drawon()
T_MORPH = (6.70, 7.175)
# the thread morphs segment by segment, left to right; the long snake (fruit -> flies) takes longest
MORPH_SEG = [(6.72, 0.38), (6.74, 0.37), (6.76, 0.36), (6.78, 0.34), (6.84, 0.32), (6.90, 0.27)]


def _polar_lerp(g, w, ba, bl):
    ag, aw = np.arctan2(g[1], g[0]), np.arctan2(w[1], w[0])
    d = (aw - ag + np.pi) % (2 * np.pi) - np.pi
    ang = ag + d * ba
    ln = np.hypot(*g) * (1 - bl) + np.hypot(*w) * bl
    return ln * np.array([np.cos(ang), np.sin(ang)])


GRID_P0 = None


def morph_poly(t, n=120):
    """Grid thread -> wave thread. Each segment's handles first swing to the wave direction, then grow;
    the long snake rides along with fruit and flies and blends into the wave arc. Left to right."""
    global GRID_P0
    if GRID_P0 is None:
        GRID_P0 = grid_points(T_MORPH[0] - 0.05)
    o = ST.interp(KEYS, t)
    Pn = np.array([o[w]['pill'][:2] for w in M.WORDS], float)
    gc = M.grid_ctrl(Pn)
    wc = M.wave_ctrl(Pn, WP)
    wc[0][0] = np.array([81.0, WP['start'][1]])
    segs = []
    for i in range(6):
        t0, dur = MORPH_SEG[i]
        bl = smoothstep((t - t0) / dur)
        ba = smoothstep((t - t0) / 0.12)
        if gc[i] is None:
            sn = M.snake(GRID_P0, n)
            f = np.linspace(0, 1, n)[:, None]
            sn = sn + (Pn[3] - GRID_P0[3]) * (1 - f) + (Pn[4] - GRID_P0[4]) * f
            segs.append(sn * (1 - bl) + M.bez(*wc[i], n=n) * bl)
            continue
        g, w = gc[i], wc[i]
        p0 = g[0] * (1 - bl) + w[0] * bl
        p3 = g[3] * (1 - bl) + w[3] * bl
        c1 = p0 + _polar_lerp(g[1] - g[0], w[1] - w[0], ba, bl)
        c2 = p3 - _polar_lerp(g[3] - g[2], w[3] - w[2], ba, bl)
        segs.append(M.bez(p0, c1, c2, p3, n))
    poly = M.join(segs)
    full = M.arclen(poly)[-1]
    cut = M.arclen(M.bez(*wc[5], n=n))[-1] - (M.arclen(wave_poly(0))[-1] - END_ARC)
    b5 = smoothstep((t - MORPH_SEG[5][0]) / MORPH_SEG[5][1])
    return M.clip_arc(poly, 0, full - (M.arclen(segs[5])[-1] - cut) * b5)


def thread_at(t):
    """List of polylines to draw at cycle time t."""
    if t < T_B - 0.02:
        return [M.clip_arc(wave_poly(t), float(ERASE(t)), END_ARC)]
    if t < ST.T_GRID:
        return pieces_at(t)
    if t < T_MORPH[0]:
        return [M.clip_arc(M.join(grid_poly(t)), 0, float(DRAWON(t)))]
    return [morph_poly(t)]


# --- drawing ---------------------------------------------------------------------------------------
_fonts = {}


def font(px):
    k = int(round(px))
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(FONT, k)
    return _fonts[k]


def draw_text(d, word, cx, cy, size, K):
    f = font(size * K)
    b = f.getbbox(word)
    ox, oy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    sw = int(round(0.22 * K))   # the reference text is a touch heavier than Google Sans Regular
    d.text((cx * K - ox, cy * K - oy), word, font=f, fill=INK, stroke_width=sw, stroke_fill=INK)


def pill(d, cx, cy, w, h, K, fill):
    d.rounded_rectangle([(cx - w / 2) * K, (cy - h / 2) * K, (cx + w / 2) * K, (cy + h / 2) * K],
                        radius=h / 2 * K, fill=fill)


def blend(c, a):
    return tuple(int(round(bg + (x - bg) * a)) for x, bg in zip(c, BG))


def frame(t, color, scale, ss=2):
    K = scale * ss
    im = Image.new('RGB', (W0 * K, H0 * K), BG)
    d = ImageDraw.Draw(im)
    for poly in thread_at(t):
        if len(poly) > 1:
            d.line([tuple(p) for p in (poly * K)], fill=LINE, width=max(1, int(round(LINE_W * K))), joint='curve')
    o = ST.interp(KEYS, t)
    if ST.T_GRID <= t < T_MORPH[1] + 0.1:
        for name, (cx, cy, w, h) in SLOTS.items():
            if name in M.WORDS and name != 'flies':
                continue
            s = 1.0
            v = VANISH.get(name)
            if v is not None:
                s = 1 - smoothstep((t - v[0]) / (v[1] - v[0]))
            if name == 'flies' and t > 6.2:
                s = 0
            if s <= 0.02:
                continue
            pill(d, cx, cy, w * s, h * s, K, GREY)
            draw_text(d, name, cx, cy + 0.5, GRID_TS * s, K)
    col = COLORS[color]
    for w in M.WORDS:
        e = o[w]
        if e['pill'] is not None and e['alpha'] > 0.01:
            cx, cy, pw, ph = e['pill']
            pill(d, cx, cy, pw, ph, K, blend(col, e['alpha']))
    for w in M.WORDS:
        e = o[w]
        draw_text(d, w, e['tc'][0], e['tc'][1], e['ts'], K)
    return im.resize((W0 * scale, H0 * scale), Image.LANCZOS)


def cycle(t):
    return t % P


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode')
    ap.add_argument('out')
    ap.add_argument('times', nargs='?')
    ap.add_argument('--color', default='blue')
    ap.add_argument('--scale', type=int, default=2)
    ap.add_argument('--fps', type=float, default=60)
    ap.add_argument('--dur', type=float, default=598 / 60)
    ap.add_argument('--start', type=float, default=0)
    ap.add_argument('--ffmpeg', default='ffmpeg')
    a = ap.parse_args()
    if a.mode == 'stills':
        import os
        os.makedirs(a.out, exist_ok=True)
        for tt in a.times.split(','):
            frame(cycle(float(tt)), a.color, a.scale).save(f"{a.out}/{float(tt):06.3f}.png")
    else:
        n = int(round(a.dur * a.fps))
        W, H = W0 * a.scale, H0 * a.scale
        p = subprocess.Popen([a.ffmpeg, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                              '-r', str(a.fps), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast',
                              '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                              '-color_trc', 'bt709', '-movflags', '+faststart', a.out], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(np.asarray(frame(cycle(a.start + i / a.fps), a.color, a.scale)).tobytes())
            if i % 60 == 0:
                print(f'{i}/{n}', flush=True)
        p.stdin.close(); p.wait()
