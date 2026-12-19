"""reel-31 full build: rough cut (make_cut.py, 720x1280) -> HDR (hdr.py) -> 1080x1920 Lanczos -> text (text.py).
  python3 work/build.py out/reel-31-rough-v4.mp4 out/reel-31-v6.mp4"""
import cv2, subprocess, sys
sys.path.insert(0, "work")
from hdr import hdr
import text as T
import band          # bulking series band, DAY chip (reel-25/29 style), applied last

src, dst = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920",
                        "-r", "30", "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "copy",
                        "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
i = 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    f = cv2.resize(hdr(f), (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
    f = T.draw(f, i / 30)
    f = band.apply(f[..., ::-1].copy())[..., ::-1]     # band works in RGB
    enc.stdin.write(f.tobytes())
    i += 1
enc.stdin.close(); enc.wait()
print(dst, i, "frames")
