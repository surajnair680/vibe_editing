"""v3 = v2 with the stack's first frames fixed (no black flash at 8.87 s). Only frames 266-354 are rebuilt;
every other frame is copied from the decoded v2 styled video. -> out/styled_v3_video.mp4"""
import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_cut as B, style as S
FF = B.FF; PROJ = B.PROJ; W, H = 1080, 1920
A, N_ST = 266, 89
new = list(B.stack_frames(N_ST))
g = np.mean([S.wb_gains(new[int(N_ST * q)]) for q in (0.25, 0.5, 0.75)], 0); g = (0.5 * g + 0.5).astype(np.float32)
styled = [S.grade(f, g, A + i) for i, f in enumerate(new)]
raw = subprocess.run([FF, "-nostdin", "-v", "error", "-i", f"{PROJ}/out/styled_v2_video.mp4", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); assert len(fr) == 642
enc = subprocess.Popen([FF, "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"{PROJ}/out/styled_v3_video.mp4"], stdin=subprocess.PIPE)
for i in range(642):
    enc.stdin.write((styled[i - A] if A <= i < A + N_ST else fr[i]).tobytes())
enc.stdin.close(); enc.wait(); print("v3 written; stack frame 0 mean", round(float(styled[0].mean()), 1), "v2 was", round(float(fr[A].mean()), 1))
