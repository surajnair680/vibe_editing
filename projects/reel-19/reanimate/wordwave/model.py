"""Thread shapes for the word-wave clone (reference pixel coordinates, 726x396)."""
import numpy as np

WORDS = ['how', 'to', 'remove', 'fruit', 'flies']


def bez(p0, c1, c2, p3, n=60):
    t = np.linspace(0, 1, n)[:, None]
    return ((1 - t) ** 3) * p0 + 3 * ((1 - t) ** 2) * t * c1 + 3 * (1 - t) * t * t * c2 + t ** 3 * p3


def unit(a):
    return np.array([np.sin(a), np.cos(a)])  # angle 0 = straight down


# --- wave: start -> 5 pills -> end, vertical tangents alternating down / up ---
WAVE_DEFAULT = {
    'start': [87, 94], 'start_h': 40,
    'end': [683, 288], 'end_ang': 2.0, 'end_h': 30,
    'ang': [0.0, np.pi, 0.0, np.pi, 0.0],        # tangent direction through each pill
    'h1': [60, 128, 150, 110, 108, 110],          # handle leaving the earlier point of each segment
    'h2': [60, 128, 150, 110, 108, 110],          # handle entering the later point
}


def wave_ctrl(P, prm):
    P = np.asarray(P, float)
    pts = [np.array(prm['start'], float)] + list(P) + [np.array(prm['end'], float)]
    tans = [np.array([1.0, 0.0])] + [unit(a) for a in prm['ang']] + [unit(prm['end_ang'])]
    return [np.array([pts[i], pts[i] + tans[i] * prm['h1'][i], pts[i + 1] - tans[i + 1] * prm['h2'][i], pts[i + 1]])
            for i in range(6)]


def grid_ctrl(P, start=(88.0, 108.0), start_h=(20.0, 0.0)):
    """Bezier control points of the grid thread (the snake segment 4 is returned as None)."""
    P = np.asarray(P, float)
    s = np.array(start, float)
    c = [np.array([s, s + start_h, P[0] - [30, 0], P[0]])]
    for i in range(3):
        a, b = P[i], P[i + 1]
        h = 0.5 * abs(b[0] - a[0])
        c.append(np.array([a, a + [h, 0], b - [h, 0], b]))
    c.append(None)
    end = np.array([637.0, 207.0])
    c.append(np.array([P[4], P[4] + [45, 0], end + [8, 40], end]))
    return c


def snake(P, n=60):
    sn = GRID_SNAKE.copy()
    sn[0] = P[3]
    sn[-1] = P[4]
    return resample(chaikin(sn, 4), n)


def wave_segments(P, prm, n=60):
    """P: 5x2 pill centres. Returns list of 6 point arrays (start->how, how->to, ..., flies->end)."""
    P = np.asarray(P, float)
    pts = [np.array(prm['start'], float)] + list(P) + [np.array(prm['end'], float)]
    tans = [np.array([1.0, 0.0])] + [unit(a) for a in prm['ang']] + [unit(prm['end_ang'])]
    segs = []
    for i in range(6):
        a, b = pts[i], pts[i + 1]
        segs.append(bez(a, a + tans[i] * prm['h1'][i], b - tans[i + 1] * prm['h2'][i], b, n))
    return segs


# --- grid: horizontal tangents, plus the snake from fruit round "building" to flies ---
GRID_SNAKE = np.array([[464, 158], [500, 158], [512, 160], [515, 170], [510, 179], [498, 181], [318, 181],
                       [303, 184], [299, 196], [299, 214], [303, 225], [316, 229], [418, 230], [428, 236],
                       [431, 248], [431, 262], [436, 272], [449, 274], [523, 274], [536, 270], [545, 260],
                       [553, 253], [577, 252]], float)


def chaikin(p, it=3):
    for _ in range(it):
        q = [p[0]]
        for a, b in zip(p[:-1], p[1:]):
            q.append(0.75 * a + 0.25 * b)
            q.append(0.25 * a + 0.75 * b)
        q.append(p[-1])
        p = np.array(q)
    return p


def resample(p, n):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    if d[-1] == 0:
        return np.repeat(p[:1], n, 0)
    s = np.linspace(0, d[-1], n)
    return np.stack([np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])], 1)


def grid_segments(P, n=60):
    P = np.asarray(P, float)
    segs = []
    start = np.array([88.0, 108.0])
    segs.append(bez(start, start + [20, 0], P[0] - [30, 0], P[0], n))
    for i in range(3):
        a, b = P[i], P[i + 1]
        h = 0.5 * abs(b[0] - a[0])
        segs.append(bez(a, a + [h, 0], b - [h, 0], b, n))
    snake = GRID_SNAKE.copy()
    snake[0] = P[3]
    snake[-1] = P[4]
    segs.append(resample(chaikin(snake, 4), n))
    end = np.array([637.0, 207.0])
    segs.append(bez(P[4], P[4] + [45, 0], end + [8, 40], end, n))
    return segs


def arclen(p):
    return np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]


def join(segs):
    return np.vstack([s if i == 0 else s[1:] for i, s in enumerate(segs)])


def clip_arc(poly, s0=None, s1=None):
    """Keep the part of poly between arc lengths s0 and s1."""
    d = arclen(poly)
    s0 = 0 if s0 is None else max(0, s0)
    s1 = d[-1] if s1 is None else min(d[-1], s1)
    if s1 <= s0:
        return poly[:0]
    keep = (d > s0) & (d < s1)
    a = np.array([np.interp(s0, d, poly[:, 0]), np.interp(s0, d, poly[:, 1])])
    b = np.array([np.interp(s1, d, poly[:, 0]), np.interp(s1, d, poly[:, 1])])
    return np.vstack([a, poly[keep], b])
