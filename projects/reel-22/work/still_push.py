"""A still photo as full-screen B-roll: slow push-in drawn at sub-pixel positions (cv2.warpAffine, float scale), so
the move never steps (reel-21 lesson). Usage: python3 work/still_push.py in.jpg out.mp4 dur [z0 z1 cx cy crop_top]"""
import subprocess, sys
import cv2, numpy as np
src, out, dur = sys.argv[1], sys.argv[2], float(sys.argv[3])
z0, z1, cx, cy = (float(x) for x in (sys.argv[4:8] if len(sys.argv) > 7 else (1.0, 1.07, 0.5, 0.55)))
top = int(sys.argv[8]) if len(sys.argv) > 8 else 0
im = cv2.imread(src)[top:top + 1920, :1080].astype(np.float32)
assert im.shape[:2] == (1920, 1080), im.shape
n = int(round(dur * 30)); sm = lambda x: x * x * (3 - 2 * x)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-",
                      "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
for i in range(n):
    z = z0 + (z1 - z0) * sm(i / max(n - 1, 1)); px, py = cx * 1080, cy * 1920
    M = np.float32([[z, 0, px - z * px], [0, z, py - z * py]])
    p.stdin.write(np.clip(cv2.warpAffine(im, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT), 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print(out, n, "frames")
