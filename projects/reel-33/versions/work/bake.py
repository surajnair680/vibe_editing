"""Gym clips WHOLE (no crop), HDR on his body only, face at half -> versions/work/clips/<name>.mp4. Every version crops from these."""
import sys, subprocess, cv2, numpy as np; sys.path.insert(0, "work"); import broll as b
C = {"machine_a": ("gym1", 1.15, 4.4), "machine_b": ("gym1", 17.6, 4.4), "press3": ("gym3", 38.3, 4.6), "flex": ("gym4", 10.0, 4.2),
     "machine_c": ("gym1", 3.9, 4.4), "machine_d": ("gym1", 8.6, 4.4), "press4": ("gym3", 41.9, 4.6), "press5": ("gym3", 45.3, 4.6), "flex_front": ("gym4", 1.6, 4.2), "flex_c": ("gym4", 12.0, 4.0), "flex_d": ("gym4", 3.9, 4.1)}
def bake(n):
    cv2.setNumThreads(1); src, s, d = C[n]; W, H = (1080, 1920) if src in ("gym1", "gym4") else (720, 1280); N = round(d * 30)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(s), "-i", f"raw/{src}.mp4", "-vf", "fps=30", "-frames:v", str(N), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "10", "-preset", "veryfast", "-g", "15", "-pix_fmt", "yuv420p", f"versions/work/clips/{n}.mp4"], stdin=subprocess.PIPE)
    m = None; k = 0
    while len(r := dec.stdout.read(W * H * 3)) == W * H * 3:
        f = np.frombuffer(r, np.uint8).reshape(H, W, 3); a = b.body(f); m = a if m is None else .6 * a + .4 * m
        g = cv2.cvtColor(b.H.hdr(cv2.cvtColor(f, cv2.COLOR_RGB2BGR), 1.), cv2.COLOR_BGR2RGB)
        enc.stdin.write((g * m[..., None] + f * (1 - m[..., None]) + .5).clip(0, 255).astype(np.uint8).tobytes()); k += 1
    enc.stdin.close(); enc.wait(); print(n, k, "of", N)
bake(sys.argv[1])
