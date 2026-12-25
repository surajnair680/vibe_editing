"""reel-38 v4: plain cuts on the beat + HDR on his muscles + tight crops. No effects. python3 work/build.py draft|final   (from projects/reel-38)
Edit 0 = song 53.63 s; the drop is song 57.92."""
import sys, os, cv2, numpy as np, subprocess, multiprocessing as mp
sys.path.insert(0, 'work'); from build_v1 import View, C, N, FPS; import hdr_look as H
# clip, source start, crop left x, top y, width (height = width * 16/9). v3: his whole body and both arms inside every crop (work/check_edges.py)
SHOTS = [('A', 42.42, 391, 0, 405), ('B', 43.46, 599, 30, 372), ('A', 33.60, 360, 30, 385), ('A', 12.35, 372, 35, 352),
         ('A', 58.60, 390, 40, 362), ('B', 33.52, 562, 25, 388), ('B', 17.30, 630, 25, 354)]
def job(a):
    i, W, out = a; cv2.setNumThreads(1); clip, t0, x, y, w = SHOTS[i]; Hh = W * 16 // 9; d = (C[i + 1] - C[i]) / FPS; k = W / w
    v = View(clip, (x + w / 2, 0), w, [(0, t0), (d, t0 + d)], 16 / 9)
    for n in range(C[i], C[i + 1]):
        j = int(np.abs(v.T - (t0 + (n - C[i]) / FPS)).argmin()); f = v.F[j]
        m = cv2.GaussianBlur(v.M[j][..., 0], (0, 0), 6)[..., None]
        g = (H.hdr(f, 1.15) * m + f * (1 - m) + .5).clip(0, 255).astype(np.uint8)
        g = cv2.warpAffine(g, np.float32([[k, 0, -k * (x - v.x0)], [0, k, -k * y]]), (W, Hh), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        cv2.imwrite(f'{out}/{n:04d}.png', g, [cv2.IMWRITE_PNG_COMPRESSION, 1])
if __name__ == '__main__':
    m = sys.argv[1]; W = 1080 if m == 'final' else 720; d = f'work/cache/{m}'; os.makedirs(d, exist_ok=True)
    only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(7)
    with mp.get_context('spawn').Pool(4) as p: p.map(job, [(i, W, d) for i in only], chunksize=1)
    # his song only, nothing added; 4 ms edges so it does not click
    q = ['-crf', '17', '-preset', 'slow'] if m == 'final' else ['-crf', '20', '-preset', 'fast']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', d + '/%04d.png', '-ss', '53.63', '-t', str(N / 30), '-i', 'raw/song.wav',
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-af', f'afade=t=in:d=0.004,afade=t=out:st={N/30-.004}:d=0.004,volume=-4dB',
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', *q, '-g', '30', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(N / 30), f'out/reel-38-v4-{m}.mp4'], check=True)
