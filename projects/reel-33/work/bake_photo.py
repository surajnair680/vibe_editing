"""Red tee photo: slow push anchored at the right edge so his face stays in frame. (Parallax was tried: halos and a double light.)"""
import sys, subprocess, cv2, numpy as np; sys.path.insert(0, "work"); import broll as b
im = b.photo(); N = 102
e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", "work/frames/clip_photo.mp4"], stdin=subprocess.PIPE)
for i in range(N):
    z = 1 + .07 * i / N
    e.stdin.write(cv2.warpAffine(im, np.float32([[z, 0, 1080 * (1 - z)], [0, z, 600 * (1 - z)]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).tobytes())
e.stdin.close(); e.wait()
