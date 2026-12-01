"""Stills-first shortcut: build stand-in panel and matte videos that are exact only at the still times, so
compose.py --every can make the stills before the full matte (about an hour) and the full panel render exist.
Each frame index holds the nearest still at or before it. Usage: python3 work/sparse_inputs.py 2.5 65.5"""
import glob, os, subprocess, sys
import cv2, numpy as np
from PIL import Image
FPS = 30
if "," in sys.argv[1]:   # explicit times: python3 work/sparse_inputs.py 2.6,4.6,... 65.5 [suffix]
    dur = float(sys.argv[2]); idx = sorted({int(round(float(x) * FPS)) for x in sys.argv[1].split(",")})
else:
    step, dur = float(sys.argv[1]), float(sys.argv[2])
    idx = [int(round(k * step * FPS)) for k in range(int(dur // step) + 1) if k * step < dur]
N = int(round(dur * FPS))
SUF = sys.argv[3] if len(sys.argv) > 3 else ""
times = ",".join(f"{i / FPS:.4f}" for i in idx)
os.makedirs(f"work/sparse/panel{SUF}", exist_ok=True); os.makedirs("work/sparse/matte", exist_ok=True)
subprocess.run(["node", "../../tools/seek_render.mjs", "mg/panel/index.html", "--size", "1080x1920", "--at", times,
                "--dir", f"work/sparse/panel{SUF}"], check=True, capture_output=True)
pngs = sorted(glob.glob(f"work/sparse/panel{SUF}/t*.png"), key=lambda f: float(os.path.basename(f)[1:-4]))
assert len(pngs) == len(idx), (len(pngs), len(idx))
from rembg import new_session, remove
sess = new_session("u2net_human_seg")
mats = []
for i in idx:
    d = subprocess.run(["ffmpeg", "-v", "error", "-i", "out/reel-22-rough-v1.mp4", "-vf", f"select=eq(n\\,{i})", "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(d, np.uint8).reshape(1920, 1080, 3)
    m = np.asarray(remove(Image.fromarray(fr), session=sess, only_mask=True), np.float32) / 255
    mats.append((np.clip(cv2.GaussianBlur(m, (0, 0), 1.2), 0, 1) * 255).astype(np.uint8))
def write(path, frames_for):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-crf", "12", "-preset", "ultrafast", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for n in range(N):
        p.stdin.write(frames_for(max((k for k, i in enumerate(idx) if i <= n), default=0)).tobytes())
    p.stdin.close(); p.wait()
pan = [cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB) for f in pngs]
write(f"work/sparse/panel{SUF}.mp4", lambda k: pan[k])
write(f"work/sparse/matte{SUF}.mp4", lambda k: np.repeat(mats[k][..., None], 3, 2))
print("stills", len(idx), "frames", N)
