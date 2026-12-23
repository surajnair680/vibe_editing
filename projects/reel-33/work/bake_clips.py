"""One continuous take per clip, HDR on him only (matte smoothed over time so it can't flicker) -> work/frames/clip_<name>.mp4"""
import sys, subprocess, cv2, numpy as np; sys.path.insert(0, "work"); import broll as b
LEN = {"machine": 3.95, "press": 4.3, "flex": 3.95}
def bake(n):
    cv2.setNumThreads(1); src, s, (x, y, w) = b.CLIPS[n]; h = round(w * 16 / 9); N = round(LEN[n] * 30)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(s), "-i", src, "-vf", f"fps=30,crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos", "-frames:v", str(N), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"work/frames/clip_{n}.mp4"], stdin=subprocess.PIPE)
    m = None; k = 0
    while len(r := dec.stdout.read(1080 * 1920 * 3)) == 1080 * 1920 * 3:
        f = np.frombuffer(r, np.uint8).reshape(1920, 1080, 3); a = b.body(f); m = a if m is None else .6 * a + .4 * m
        g = cv2.cvtColor(b.H.hdr(cv2.cvtColor(f, cv2.COLOR_RGB2BGR), 1.), cv2.COLOR_BGR2RGB)
        enc.stdin.write((g * m[..., None] + f * (1 - m[..., None]) + .5).clip(0, 255).astype(np.uint8).tobytes()); k += 1
    enc.stdin.close(); enc.wait(); print(n, k, "of", N)
bake(sys.argv[1])
