"""reel-37 preview: chat hook over the first scene, then the talking head with captions. python3 work/render.py v1 -> out/reel-37-<v>-lowres.mp4 (720x1280)
Workers start with spawn (forked ones hang on open videos)."""
import sys, os, glob, subprocess, json, multiprocessing as mp
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
BASE = "out/reel-37-rough-cut.mp4"; HOOK = 205; DY = 420; N = 1007
# confidence clip (raw/confidence.mp4, 29.97 fps, frame for frame): edit frame, first source frame, frames, crop centre x at start / end, zoom, crop top
CLIP = []   # he took the confident model out (wrong way round): was [(324, 340, 52, 875, 940, 1.0, 0), (376, 476, 31, 915, 865, 1.09, 14)]
def load_clip():
    if not CLIP: return {}
    c = cv2.VideoCapture("raw/confidence.mp4"); need = {a + k: (e + k, k / (n - 1), x0, x1, z, y) for e, a, n, x0, x1, z, y in CLIP for k in range(n)}; out = {}
    for j in range(max(need) + 1):
        ok, f = c.read(); assert ok, j
        if j not in need: continue
        i, u, x0, x1, z, y = need[j]; h = 1080 / z; w = h * 9 / 16; x = x0 + (x1 - x0) * u - w / 2; s = 1920 / h
        out[i] = cv2.warpAffine(f, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (1080, 1920), flags=cv2.INTER_CUBIC)[..., ::-1]
    return out
import scenes as SC
# explosion meme (raw/explosion.mp4): its first flash frame (28) on edit frame 962, the frame after his last word has rung out; 45 frames, plain cuts
BOOM, BOOM_SRC, BOOM_X = 962, 28, 1000
def load_boom():
    c = cv2.VideoCapture("raw/explosion.mp4"); out = {}
    for j in range(BOOM_SRC + N - BOOM):
        ok, f = c.read(); assert ok, j
        if j >= BOOM_SRC: out[BOOM + j - BOOM_SRC] = cv2.resize(f[:, BOOM_X - 304:BOOM_X + 304], (1080, 1920), interpolation=cv2.INTER_CUBIC)[..., ::-1]
    return out
def compose(f, i, C, chat, clip):                              # f rgb any size -> 1080x1920 rgb
    if i in clip and i >= BOOM: return clip[i]
    f = cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_CUBIC)
    s = SC.scene(f, i / 30)
    if s is not None: f = s
    if i in clip: f = clip[i].copy()
    if i < HOOK:
        g = np.empty_like(f); g[DY:] = f[:1920 - DY]; k = max(x for x in chat if x <= i); g[:726] = chat[k]; f = g
    return C.draw(f, i / 30)
def load():
    import captions as C
    return C, {**load_clip(), **load_boom()}, {int(p[-7:-4]): cv2.imread(p)[..., ::-1] for p in glob.glob("work/hook/frames/chat_*.png")}
def part(a):
    k, lo, hi = a; C, clip, chat = load(); cv2.setNumThreads(1); c = cv2.VideoCapture(BASE); out = f"work/part_{k}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "720x1280", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "24", "-preset", "fast",
                          "-g", "30", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(hi):
        ok, g = c.read(); f = g if ok else f; assert ok or i >= BOOM, i
        if i >= lo: p.stdin.write(cv2.resize(compose(f[..., ::-1], i, C, chat, clip), (720, 1280), interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); assert p.wait() == 0; return out
if __name__ == "__main__":
    v = sys.argv[1]; e = [0, 235, 480, 725, N]
    with mp.get_context("spawn").Pool(4) as P: parts = P.map(part, [(k, e[k], e[k + 1]) for k in range(4)])
    open("work/parts.txt", "w").write("".join(f"file '{os.path.basename(x)}'\n" for x in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "work/parts.txt", "-i", "work/audio/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                    "-movflags", "+faststart", f"out/reel-37-{v}-lowres.mp4"], check=True)
    for x in parts + ["work/parts.txt"]: os.remove(x)
