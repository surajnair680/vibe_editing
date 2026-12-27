"""python3 versions/work/look.py v1: from the finished file: last frame before and first frame after every scene change, start and end (sheet), plus the level in mono every 100 ms against the original mix (one phone speaker)"""
import sys, importlib, subprocess, cv2, numpy as np; sys.path.insert(0, "versions/work")
v = sys.argv[1]; M = importlib.import_module(v); F = f"versions/out/{M.NAME}.mp4"; from v2 import SHOTS
N = round(2768 / M.SPEED); want = [0]
for s, _ in SHOTS[1:]: k = next(i for i in range(N) if int(i * M.SPEED + .04) / 30 >= s - 1e-3 or i / 30 * M.SPEED >= s - 1e-3); want += [k - 1, k]
want += [N - 1]; c = cv2.VideoCapture(F); T = []; ws = set(want); got = {}
for i in range(N):
    ok = c.grab(); assert ok, i
    if i in ws: got[i] = cv2.resize(c.retrieve()[1], (180, 320), interpolation=cv2.INTER_AREA)
for i in want: f = got[i].copy(); cv2.putText(f, str(i), (4, 14), 0, .45, (0, 0, 255), 1); T.append(f)
while len(T) % 12: T.append(np.zeros_like(T[0]))
cv2.imwrite(f"versions/out/look_{v}.jpg", np.vstack([np.hstack(T[r:r + 12]) for r in range(0, len(T), 12)]))
def pcm(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", "pan=mono|c0=.5*c0+.5*c1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
a, b = pcm("work/audio/mix.wav"), pcm(F); L = lambda x, t, d: 20 * np.log10(np.sqrt(np.mean(x[int(t * 16000):int((t + d) * 16000)] ** 2)) + 1e-5); t = np.arange(.2, 91.5, .1); D = np.array([L(b, q / M.SPEED, .1 / M.SPEED) - L(a, q, .1) for q in t]); loud = np.array([L(a, q, .1) for q in t]) > -30
print(f"mono level against the original: middle {np.median(D[loud]):+.1f} dB, 95 % within {np.percentile(np.abs(D[loud]), 95):.1f} dB, biggest drop {D[loud].min():+.1f} dB at {t[loud][D[loud].argmin()]:.1f} s")
