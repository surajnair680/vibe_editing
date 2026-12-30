"""reel-39 Christmas at home. Plain cuts on the beat, warm grade, soft glow on the lights, music only, no text.
python3 work/build.py a|b draft|final [stills]     (from projects/reel-39)
Shot = name, clip, source start, speed, start crop (cx, cy, zoom), end crop, beats in version a, beats in version b."""
import sys, os, cv2, numpy as np, subprocess, multiprocessing as mp
FPS = 30
S = {'door':   ('door', 3.00, 1.35, (.5, .5, 1), (.5, .5, 1)),      'stair': ('door', 8.0, 1.0, (.5, .5, 1), (.5, .5, 1)),
     'snow':   ('tree', 0.05, .85, (.45, .42, 1.3), (.45, .42, 1.3)), 'bells': ('tree', 3.35, .9, (.70, .47, 1.6), (.38, .40, 1.6)),
     'mini':   ('walk', 66.6, .8, (.52, .40, 1.25), (.40, .40, 1.25)), 'tree': ('tree', 6.9, 1.0, (.5, .5, 1), (.5, .5, 1)),
     'santa':  ('tree', 8.3, .9, (.36, .72, 1.7), (.30, .66, 1.7)),  'top':   ('tree', 7.0, .8, (.5, .40, 1.6), (.5, .32, 1.6)),
     'star':   ('walk', 32.8, 1.0, (.42, .42, 1.2), (.42, .42, 1.2)), 'flowers': ('walk', 75.6, .9, (.5, .5, 1), (.5, .5, 1)),
     'sun':    ('walk', 80.2, .9, (.5, .5, 1), (.5, .5, 1)),          'crib':  ('crib', 0.9, 1.3, (.5, .5, 1), (.5, .5, 1)),
     'mary':   ('crib', 10.3, .8, (.5, .5, 1), (.5, .5, 1)),          'shep':  ('crib', 13.4, .9, (.5, .5, 1), (.5, .5, 1)),
     'baby':   ('crib', 6.1, 1.0, (.5, .40, 1.2), (.5, .40, 1.2)),    'smile': ('walk', 120.2, 1.0, (.64, .52, 1.45), (.40, .55, 1.45))}
# version: file, beat, music time of edit 0, edit length s, [(shot, beats)]; the last shot fills to the end
V = {'a': ('a_magical', .5465, 1.128, 27.5, [('door', 4), ('stair', 4), ('snow', 3), ('bells', 2), ('mini', 3), ('tree', 4), ('santa', 2), ('top', 2), ('star', 4),
           ('flowers', 3), ('sun', 2), ('crib', 5), ('mary', 2), ('shep', 2), ('baby', 4), ('smile', 0)]),
     'b': ('b_cosy', .6, 2.47, 27.9, [('door', 3), ('stair', 2), ('snow', 2), ('bells', 2), ('tree', 4), ('santa', 2), ('top', 2), ('mini', 3), ('star', 4),
           ('flowers', 4), ('sun', 2), ('crib', 5), ('mary', 2), ('shep', 2), ('baby', 5), ('smile', 0)])}
GAMMA = {'tree': 1.22, 'walk': 1.0, 'door': 1.08, 'crib': 1.12}
def plan(v):
    f, bt, m0, L, shots = V[v]; c = [0]; k = 0
    for n, b in shots[:-1]: k += b; c.append(round(k * bt * FPS))
    return [s[0] for s in shots], c + [round(L * FPS)]
def grade(f, clip):
    x = (f.astype(np.float32) / 255) ** (1 / GAMMA[clip]); x = x + .10 * (x - .5) * (1 - np.abs(2 * x - 1))      # lift, then a little contrast
    x *= np.float32([1.05, 1.0, .97] if clip == 'walk' else [.95, 1.0, 1.035]); g = x.mean(2, keepdims=True); x = g + (x - g) * (.94 if clip == 'walk' else 1.08)                       # warm, slightly richer
    h, w = x.shape[:2]; s = cv2.resize(np.clip(x - .62, 0, 1), (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    x = x + (.25 if clip == 'walk' else .45) * cv2.resize(cv2.GaussianBlur(s, (0, 0), w / 90), (w, h))                                          # soft glow around the lights
    return (x.clip(0, 1) * 255 + .5).astype(np.uint8)
def job(a):
    name, n0, n1, W, out, only = a; cv2.setNumThreads(1); H = W * 16 // 9; clip, t0, sp, A, B = S[name]
    want = [n for n in range(n0, n1) if only is None or n in only]
    if not want: return
    v = cv2.VideoCapture(f'raw/{clip}.mp4'); v.set(cv2.CAP_PROP_POS_MSEC, max(0, t0 - .5) * 1000)
    rd = lambda: (lambda ok, f: (v.get(cv2.CAP_PROP_POS_MSEC) / 1000, f) if ok else None)(*v.read())
    cur = rd(); nx = rd()
    for n in want:
        t = t0 + (n - n0) / FPS * sp
        while nx and abs(nx[0] - t) <= abs(cur[0] - t): cur, nx = nx, rd()
        f = cur[1]; h, w = f.shape[:2]; u = (n - n0) / max(1, n1 - n0 - 1); cx, cy, z = [p + (q - p) * u for p, q in zip(A, B)]
        k = max(W / w, H / h) * z; hw, hh = W / 2 / k / w, H / 2 / k / h; cx = min(max(cx, hw), 1 - hw); cy = min(max(cy, hh), 1 - hh)
        M = np.float32([[k, 0, W / 2 - k * cx * w], [0, k, H / 2 - k * cy * h]])
        g = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        cv2.imwrite(f'{out}/{n:04d}.jpg', grade(g, clip), [cv2.IMWRITE_JPEG_QUALITY, 97])
ONLY = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else None      # ONLY=walk re-renders the shots of that clip, the rest stays cached
if __name__ == '__main__':
    v, m = sys.argv[1:3]; W = 1080 if m == 'final' else 540; names, c = plan(v); N = c[-1]; d = f'work/cache/{v}-{m}'; os.makedirs(d, exist_ok=True)
    print(v, [(n, round(c[i] / FPS, 2)) for i, n in enumerate(names)], 'length', N / FPS)
    only = set(range(0, N, 75)) if len(sys.argv) > 3 else None
    with mp.get_context('spawn').Pool(4) as p: p.map(job, [(n, c[i], c[i + 1], W, d, only) for i, n in enumerate(names) if not ONLY or S[n][0] in ONLY], chunksize=1)
    if only: sys.exit()
    f, bt, m0, L, _ = V[v]; q = ['-crf', '17', '-preset', 'slow'] if m == 'final' else ['-crf', '22', '-preset', 'fast']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', d + '/%04d.jpg', '-ss', str(m0), '-t', str(N / FPS), '-i', f'work/cache/{f}.wav',
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-af', f'afade=t=in:d=0.01,afade=t=out:st={N / FPS - .35}:d=0.35,loudnorm=I=-14:TP=-1.5:LRA=11,volume={-1.7 if v == "a" else 0}dB,aresample=48000',
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', *q, '-g', '30', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(N / FPS), f'out/reel-39-{v}-{m}.mp4'], check=True)
