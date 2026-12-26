"""reel-39 Christmas at home. Plain cuts on the beat, warm grade, soft glow on the lights, music only, no text.
python3 work/build.py a|b draft|final [stills | from-to]     (from projects/reel-39)
Shot = name, clip, source start, speed, start crop (cx, cy, zoom), end crop, beats in version a, beats in version b."""
import sys, os, cv2, numpy as np, subprocess, multiprocessing as mp
FPS = 30
S = {'door':   ('door', 3.00, 1.35, (.5, .5, 1), (.5, .5, 1)),      'stair': ('door', 8.0, 1.0, (.5, .5, 1), (.5, .5, 1)),
     'snow':   ('tree', 0.05, .85, (.45, .42, 1.3), (.45, .42, 1.3)), 'bells': ('tree', 3.3, 1.0, (.70, .47, 1.6), (.38, .40, 1.6)),
     'mini':   ('walk', 66.6, .8, (.52, .40, 1.25), (.40, .40, 1.25)), 'tree': ('tree', 6.9, 1.0, (.5, .5, 1), (.5, .5, 1)),
     'santa':  ('tree', 8.2, 1.0, (.36, .72, 1.7), (.30, .66, 1.7)),  'top':   ('tree', 6.9, 1.0, (.5, .40, 1.6), (.5, .32, 1.6)),
     'star':   ('walk', 32.8, 1.0, (.42, .42, 1.2), (.42, .42, 1.2)), 'flowers': ('walk', 75.5, 1.0, (.5, .5, 1), (.5, .5, 1)),
     'sun':    ('walk', 80.1, 1.0, (.5, .5, 1), (.5, .5, 1)),          'crib':  ('crib', 0.9, 1.3, (.5, .5, 1), (.5, .5, 1)),
     'mary':   ('crib', 10.2, 1.0, (.5, .5, 1), (.5, .5, 1)),          'shep':  ('crib', 13.4, 1.0, (.5, .5, 1), (.5, .5, 1)),
     'baby':   ('crib', 6.1, 1.0, (.5, .40, 1.2), (.5, .40, 1.2)),    'wide':  ('crib', 14.95, .78, (.5, .5, 1), (.5, .5, 1))}   # v2: ends on the whole crib, no people
# version: file, beat, music time of edit 0, edit length s, [(shot, beats)]; the last shot fills to the end
V = {'a': ('a_magical', .5465, 1.128, 27.5, [('door', 4), ('stair', 4), ('snow', 3), ('bells', 2), ('mini', 3), ('tree', 4), ('santa', 2), ('top', 2), ('star', 4),
           ('flowers', 3), ('sun', 2), ('crib', 5), ('mary', 2), ('shep', 2), ('baby', 4), ('wide', 0)]),
     'b': ('b_cosy', .6, 2.47, 27.9, [('door', 3), ('stair', 2), ('snow', 2), ('bells', 2), ('tree', 4), ('santa', 2), ('top', 2), ('mini', 3), ('star', 4),
           ('flowers', 4), ('sun', 2), ('crib', 5), ('mary', 2), ('shep', 2), ('baby', 5), ('wide', 0)])}
# per clip: gamma (lift), white balance B G R, saturation, clarity
G = {'tree': (1.25, (.94, 1.0, 1.04), 1.10, .22), 'walk': (1.05, (1.05, 1.0, .97), 1.02, .20), 'door': (1.10, (.93, 1.0, 1.05), 1.12, .18), 'crib': (1.18, (1.02, .985, 1.03), 1.02, .25)}
def plan(v):
    f, bt, m0, L, shots = V[v]; c = [0]; k = 0
    for n, b in shots[:-1]: k += b; c.append(round(k * bt * FPS))
    return [s[0] for s in shots], c + [round(L * FPS)]
def grade(x, clip):                                             # x float32 BGR 0..1
    gm, wb, sat, cl = G[clip]; h, w = x.shape[:2]; x = np.clip(x, 0, 1) ** (1 / gm) * np.float32(wb)
    q = cv2.resize(x, (w // 4, h // 4), interpolation=cv2.INTER_AREA); Y = x.mean(2, keepdims=True)
    big = cv2.resize(cv2.GaussianBlur(q.mean(2), (0, 0), w / 100), (w, h))[..., None]
    x = x + cl * (Y - big) * (1 - np.abs(2 * np.clip(Y, 0, 1) - 1) ** 2)                                           # clarity in the midtones
    x = x + .30 * (x - .45) * np.clip(4 * x * (1 - x), 0, 1) * .8                                                 # s-curve: deeper blacks, brighter lights
    Y = np.clip(x.mean(2, keepdims=True), 0, 1); mx = x.max(2, keepdims=True) - x.min(2, keepdims=True)
    x = Y + (x - Y) * (1 + (sat - 1) + .16 * np.clip(1 - 1.6 * mx, 0, 1))                                         # dull colours get more, neon ones do not
    x = x + np.float32([-.018, 0, .022]) * Y + np.float32([.010, .003, -.006]) * (1 - Y) ** 3                      # warm lights, slightly cool blacks
    s = np.clip(q - .66, 0, 1); x = x + .38 * cv2.resize(cv2.GaussianBlur(s, (0, 0), w / 360 * 4), (w, h))       # soft glow on the lights only
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); r = ((xx / w - .5) ** 2 + ((yy / h - .5) * .9) ** 2) / .45
    return (np.clip(x * (1 - .24 * r ** 1.4)[..., None], 0, 1) * 255 + .5).astype(np.uint8)
def warp(f, fl):
    h, w = fl.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); return cv2.remap(f, xx + fl[..., 0], yy + fl[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def clean(fr, i, k=.045):                                       # noise: average the neighbours along the motion, only where they agree
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f = fr[i].astype(np.float32) / 255; g0 = cv2.cvtColor(fr[i], cv2.COLOR_BGR2GRAY); acc, W = f.copy(), np.ones(f.shape[:2] + (1,), np.float32)
    for j in (i - 1, i + 1):
        if 0 <= j < len(fr):
            o = warp(fr[j].astype(np.float32) / 255, dis.calc(g0, cv2.cvtColor(fr[j], cv2.COLOR_BGR2GRAY), None))
            d = cv2.GaussianBlur(np.abs(o - f).max(2), (0, 0), 1.5)[..., None]; w = np.exp(-(d / k) ** 2); acc += w * o; W += w
    return acc / W
def job(a):
    name, n0, n1, W, out, only = a; cv2.setNumThreads(1); H = W * 16 // 9; clip, t0, sp, A, B = S[name]; final = W == 1080; net = None
    want = [n for n in range(n0, n1) if (only is None or n in only) and not (final and os.path.exists(f'{out}/{n:04d}.png'))]
    if not want: return
    if final and clip != 'door':
        import torch, sr; torch.set_num_threads(1); net = sr.load(.5)
    v = cv2.VideoCapture(f'raw/{clip}.mp4'); v.set(cv2.CAP_PROP_POS_MSEC, max(0, t0 + (want[0] - n0) / FPS * sp - .5) * 1000); T, F = [], []; end = t0 + (want[-1] - n0) / FPS * sp + .1
    def fill(t):                                                # keep only a short window in memory
        while not T or T[-1] <= t + .08:
            ok, f = v.read()
            if not ok: break
            T.append(v.get(cv2.CAP_PROP_POS_MSEC) / 1000); F.append(f)
        while len(T) > 12: T.pop(0); F.pop(0)
    for n in want:
        t = t0 + (n - n0) / FPS * sp; fill(t); i = int(np.abs(np.array(T) - t).argmin()); f = clean(F, i) if final else F[i].astype(np.float32) / 255
        h, w = f.shape[:2]; u = (n - n0) / max(1, n1 - n0 - 1); cx, cy, z = [p + (q - p) * u for p, q in zip(A, B)]
        w2, h2 = (540, 960) if net else (W, H); k = max(w2 / w, h2 / h) * z; hw, hh = w2 / 2 / k / w, h2 / 2 / k / h; cx = min(max(cx, hw), 1 - hw); cy = min(max(cy, hh), 1 - hh)
        if k < 1: f = cv2.GaussianBlur(f, (0, 0), .35 / k)
        g = cv2.warpAffine(f, np.float32([[k, 0, w2 / 2 - k * cx * w], [0, k, h2 / 2 - k * cy * h]]), (w2, h2), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if net: g = cv2.resize(sr.up(net, (np.clip(g, 0, 1) * 255 + .5).astype(np.uint8)), (W, H), interpolation=cv2.INTER_AREA)
        g = grade(g, clip); cv2.imwrite(f'{out}/{n:04d}.png' if final else f'{out}/{n:04d}.jpg', g, [cv2.IMWRITE_PNG_COMPRESSION, 1] if final else [cv2.IMWRITE_JPEG_QUALITY, 97])
ONLY = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else None      # ONLY=walk re-renders the shots of that clip, the rest stays cached
if __name__ == '__main__':
    v, m = sys.argv[1:3]; W = 1080 if m == 'final' else 540; names, c = plan(v); N = c[-1]; d = f'work/cache/{v}-{m}'; os.makedirs(d, exist_ok=True)
    print(v, [(n, round(c[i] / FPS, 2)) for i, n in enumerate(names)], 'length', N / FPS)
    only = None if len(sys.argv) < 4 else set(range(0, N, 75)) if sys.argv[3] == 'stills' else set(range(*map(int, sys.argv[3].split('-'))))   # stills | from-to frames
    step = 12 if m == 'final' else 10 ** 6; jobs = [(n, c[i], c[i + 1], W, d, set(range(q, min(q + step, c[i + 1]))) & (only or set(range(N)))) for i, n in enumerate(names) if not ONLY or S[n][0] in ONLY for q in range(c[i], c[i + 1], step)]
    with mp.get_context('spawn').Pool(4) as p: p.map(job, [j for j in jobs if j[5]], chunksize=1)      # 12-frame chunks so all 4 cores stay busy; finished frames are kept, a stopped render resumes
    if only: sys.exit()
    f, bt, m0, L, _ = V[v]; q = ['-crf', '17', '-preset', 'slow'] if m == 'final' else ['-crf', '22', '-preset', 'fast']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', d + ('/%04d.png' if m == 'final' else '/%04d.jpg'), '-ss', str(m0), '-t', str(N / FPS), '-i', f'work/cache/{f}.wav',
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-af', f'afade=t=in:d=0.01,afade=t=out:st={N / FPS - .35}:d=0.35,loudnorm=I=-14:TP=-1.5:LRA=11,volume={-1.7 if v == "a" else 0}dB,aresample=48000',
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', *q, '-g', '30', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(N / FPS), f'out/reel-39-{v}-v2-{m}.mp4'], check=True)
