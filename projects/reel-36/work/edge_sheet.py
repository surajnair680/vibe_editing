"""Frame strips around given source times: python3 work/edge_sheet.py out.jpg t1 t2 ... (0.1 s steps, -0.3..+0.4)"""
import subprocess, sys, numpy as np, cv2
rows = []
for t in map(float, sys.argv[2:]):
    s = max(0, t - 0.3)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{s:.3f}", "-i", "raw/take1.mp4", "-t", "0.8", "-vf",
        "fps=10:start_time=0,scale=180:320", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 320, 180, 3)[:8].copy()
    for i, im in enumerate(f): cv2.putText(im, f"{s+i*.1:.2f}", (4, 24), 0, .7, (0, 255, 255), 2)
    r = np.hstack(list(f)); rows.append(np.pad(r, ((0, 4), (0, 1440 - r.shape[1]), (0, 0))))
cv2.imwrite(sys.argv[1], np.vstack(rows))
