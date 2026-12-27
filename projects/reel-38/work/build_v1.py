"""reel-38 posing edit to Killshot. python3 work/build.py draft|final|stills   (run from projects/reel-38)
Edit time 0 = song 53.63 s. Cuts sit on the song's snaps (every 1.2125 s) and on the drop (song 57.92)."""
import sys, os, cv2, numpy as np, subprocess, multiprocessing as mp
sys.path.insert(0, 'work'); import hdr_look as H
SONG0, FPS = 53.63, 30
f_ = lambda song: int(round((song - SONG0) * FPS))
# cut points (song time): start, bass drops out, DROP, bar, bar, bar, kick, end on a snap (loops)
C = [f_(t) for t in (53.63, 56.07, 57.92, 60.92, 63.35, 65.77, 67.59, 69.41)]
N, DROP = C[-1], C[2]
FACE, CLOTH = .4, .3
# view: clip, crop centre x/y at start and end, crop width (source px), time map [(seconds into shot, source s)]
SHOTS = [
 dict(v=[('A', (548, 360), 405, [(0, 41.95), (.55, 42.62), (1.24, 42.95), (2.5, 44.15)])], bw=1),
 dict(v=[('A', (540, 360), 405, [(0, 32.72), (1.0, 33.10), (1.85, 33.40)])], bw=1),
 dict(v=[('A', (566, 360), 405, [(0, 33.44), (.30, 33.98), (1.0, 34.5), (3.0, 35.75)])]),
 dict(v=[('A', (500, 360), 405, [(0, 8.62), (.55, 9.42), (1.21, 9.9), (2.43, 10.9)])]),
 dict(v=[('A', (522, 290), 640, [(0, 53.42), (.50, 54.16), (1.21, 54.65), (2.42, 55.32)]),
         ('B', (798, 222), 470, [(0, 33.05), (.95, 33.42), (1.32, 33.92), (2.42, 34.85)])]),
 dict(v=[('B', (806, 360), 405, [(0, 41.12), (.45, 41.85), (1.82, 43.0)])]),
 dict(v=[('A', (562, 360), 405, [(0, 38.55), (.9, 38.95), (1.82, 39.30)])]),
]
# punches: (song time, strength)
HITS = [(54.86, .5), (57.92, 1.6), (58.37, .7), (58.98, .7), (59.71, .8), (60.92, 1), (62.14, .7), (63.35, 1), (64.56, 1),
        (65.77, 1), (66.98, .7), (67.59, .8), (68.20, .7)]
HITS = [(f_(t), a) for t, a in HITS]

def tmap(pts, t):
    x, y = np.array(pts, float).T
    from scipy.interpolate import PchipInterpolator
    return float(PchipInterpolator(x, y)(np.clip(t, x[0], x[-1])))

_seg = None
def mask(bgr):
    global _seg
    import mediapipe as M; from mediapipe.tasks import python as t; from mediapipe.tasks.python import vision as v
    if _seg is None: _seg = v.ImageSegmenter.create_from_options(v.ImageSegmenterOptions(output_confidence_masks=True,
        base_options=t.BaseOptions(model_asset_path=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite'))))
    m = [x.numpy_view().squeeze() for x in _seg.segment(M.Image(image_format=M.ImageFormat.SRGB, data=np.ascontiguousarray(bgr[..., ::-1]))).confidence_masks]
    h, w = bgr.shape[:2]; r = lambda x: cv2.resize(np.clip(x, 0, 1), (w, h))
    p = r(m[1] + m[2] + m[3] + m[4]); a = r(np.clip(m[2] * 2, 0, 1) + FACE * (m[1] + m[3]) + CLOTH * m[4])
    n, l, st, _ = cv2.connectedComponentsWithStats((p > .3).astype(np.uint8))      # him only, never people behind
    if n > 1:
        keep = (l == 1 + st[1:, 4].argmax()).astype(np.uint8); a = a * cv2.dilate(keep, np.ones((15, 15))); p = p * cv2.dilate(keep, np.ones((5, 5)))
    return np.dstack([a, p]).astype(np.float32)     # HDR strength, person matte

class View:
    """frames of one clip window, with skin masks, sampled at any time (optical flow in between = smooth slow motion)"""
    def __init__(s, clip, c, w, pts, asp):
        s.w, s.h = w, w * asp; s.c, s.pts = c, pts
        t0, t1 = pts[0][1] - .15, pts[-1][1] + .15
        cap = cv2.VideoCapture(f'raw/{clip}.mp4'); s.T, s.F = [], []
        while True:
            ok = cap.grab(); t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
            if not ok or t > t1: break
            if t >= t0: s.F.append(cap.retrieve()[1]); s.T.append(t)
        x0 = int(max(0, c[0] - w / 2 - 40)); x1 = int(min(1280, c[0] + w / 2 + 40)); s.x0 = x0
        s.F = [f[:, x0:x1] for f in s.F]; s.T = np.array(s.T)
        M = [mask(f) for f in s.F]; s.M = [np.mean(M[max(0, k - 2):k + 3], 0) for k in range(len(M))]
        s.dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); s.fl = {}
    def at(s, t):
        i = int(np.clip(np.searchsorted(s.T, t) - 1, 0, len(s.T) - 2)); a = float(np.clip((t - s.T[i]) / (s.T[i + 1] - s.T[i]), 0, 1))
        A, B = s.F[i], s.F[i + 1]; m = s.M[i] * (1 - a) + s.M[i + 1] * a
        if a < .04: f = A.copy()
        elif a > .96: f = B.copy()
        else:
            if i not in s.fl:
                g = [cv2.cvtColor(q, cv2.COLOR_BGR2GRAY) for q in (A, B)]; s.fl = {i: (s.dis.calc(g[0], g[1], None), s.dis.calc(g[1], g[0], None))}
            u, v = s.fl[i]; h, w = A.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
            wa = cv2.remap(A, X - a * u[..., 0], Y - a * u[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            wb = cv2.remap(B, X - (1 - a) * v[..., 0], Y - (1 - a) * v[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            f = cv2.addWeighted(wa, 1 - a, wb, a, 0)
        m = np.dstack([cv2.GaussianBlur(m[..., 0], (0, 0), 6), m[..., 1]])
        return f, m
    def frame(s, t, zoom, dx, dy, W, Hh, bw, dark):
        f, m = s.at(tmap(s.pts, t)); pm = m[..., 1:]; m = m[..., :1]; f = f.astype(np.float32)
        g = H.hdr(np.clip(f, 0, 255).astype(np.uint8), 1.15).astype(np.float32) * m + f * (1 - m)
        if bw:
            y = (g @ np.array([.114, .587, .299], np.float32))[..., None]; y = np.clip((y - 16) * 1.12, 0, 255)
            person = cv2.GaussianBlur(np.clip((pm - .55) * 3, 0, 1), (0, 0), 1.6)[..., None]; g = np.repeat(y * (person + (1 - person) * dark), 3, 2)
        k = W / s.w * zoom; h, w = g.shape[:2]
        cx = np.clip(s.c[0] - s.x0, W / 2 / k, w - W / 2 / k); cy = np.clip(s.c[1], Hh / 2 / k, h - Hh / 2 / k)
        A = np.float32([[k, 0, W / 2 - k * cx + dx], [0, k, Hh / 2 - k * cy + dy]])
        return cv2.warpAffine(g, A, (W, Hh), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)

def strobe(img, k, seed):
    """his picked flash: thin bright horizontal bands on frames 0, 2, 3"""
    if k not in (0, 2, 3): return img
    r = np.random.default_rng(seed * 10 + k); h = img.shape[0]; b = np.zeros(h, np.float32)
    for _ in range(4):
        c, w = r.uniform(.03, .97) * h, r.uniform(.006, .03) * h; b += np.exp(-((np.arange(h) - c) / w) ** 2)
    return img * 1.08 + (np.clip(b, 0, 1) * 95)[:, None, None]

def compose(n, views, W):
    Hh = W * 16 // 9; i = max(j for j in range(7) if C[j] <= n); sh = SHOTS[i]; t = (n - C[i]) / FPS; d = (C[i + 1] - C[i]) / FPS
    p = 0; sx = sy = 0; fl = 0
    for hf, a in HITS:
        k = n - hf
        if 0 <= k < 14:
            e = a * np.exp(-k / 3.4); p += .045 * e
            sh_ = 7 * W / 1080 * e * (1 if a > .9 else .5); sx += sh_ * np.sin(k * 2.4 + hf); sy += sh_ * np.cos(k * 2.9 + hf)
            if a >= 1: fl = max(fl, (.65 if hf == DROP else .30) * np.exp(-k / (2.0 if hf == DROP else 1.3)))
    zoom = 1.012 + p + .035 * t / d + (.05 * (t / d) ** 2 if i == 1 else 0)
    if i == 4:
        gap = max(2, round(W * 8 / 1080)); hh = (Hh - gap) // 2; out = np.zeros((Hh, W, 3), np.float32); kb = f_(64.56)
        ez = 1 - (1 - min(1, (n - C[4] + 1) / 7)) ** 3                 # panels slide in from both sides and lock
        for j, v in enumerate(views):
            z = 1.0 + .03 * t / d + (p if (j == 0) == (n < kb) else p * .25)
            im = v.frame(t, z, sx, sy, W, hh, 0, 1); off = int(round((1 - ez) * W * (1 if j else -1) * .55))
            y = j * (hh + gap); out[y:y + hh] = cv2.warpAffine(im, np.float32([[1, 0, off], [0, 1, 0]]), (W, hh))
        img = out
    else:
        dark = .62 if i == 0 else .62 - .37 * t / d
        img = views[0].frame(t, zoom, sx, sy, W, Hh, sh.get('bw'), dark)
    if i == 1 and n >= DROP - 2: img *= .03                             # the song's silence before the drop: black
    if 0 <= n - DROP < 5:
        k = n - DROP; s = round((9 - 2 * k) * W / 1080)                 # short colour split on the drop
        if s > 0: img = np.dstack([np.roll(img[..., 0], s, 1), img[..., 1], np.roll(img[..., 2], -s, 1)])
        img = strobe(img, k, 3)
    for hf in (f_(59.71), f_(64.56)): img = strobe(img, n - hf, hf)
    if fl > .01: img = img * (1 - fl) + 255 * fl
    return np.clip(img + .5, 0, 255).astype(np.uint8)

def job(a):
    i, W, frames, out = a; cv2.setNumThreads(1); sh = SHOTS[i]; asp = 16 / 9 if len(sh['v']) == 1 else 8 / 9
    V = [View(*v, asp) for v in sh['v']]
    for n in frames: cv2.imwrite(f'{out}/{n:04d}.png', compose(n, V, W), [cv2.IMWRITE_PNG_COMPRESSION, 1])
def run(W, frames, out):
    os.makedirs(out, exist_ok=True); jobs = []
    for i in range(7):
        fr = [n for n in frames if C[i] <= n < C[i + 1]]; h = len(fr) // 2
        jobs += [(i, W, q, out) for q in ((fr[:h], fr[h:]) if len(fr) > 40 else (fr,)) if q]
    with mp.get_context('spawn').Pool(4) as p: p.map(job, jobs, chunksize=1)
if __name__ == '__main__':
    m = sys.argv[1]; print('cuts', C, 'seconds', [round(c / 30, 2) for c in C])
    if m == 'stills': run(1080, [int(x) for x in sys.argv[2].split(',')], 'out/stills')
    else:
        W = 1080 if m == 'final' else 720; d = f'work/cache/{m}'; only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(7)   # optional shot numbers
        run(W, [n for i in only for n in range(C[i], C[i + 1])], d)
        q = ['-crf', '17', '-preset', 'slow'] if m == 'final' else ['-crf', '21', '-preset', 'fast']
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', d + '/%04d.png', '-i', 'work/mix.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', *q, '-g', '30', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(N / 30), f'out/reel-38-{m}.mp4'], check=True)
