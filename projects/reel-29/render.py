"""Render reel-29 frame by frame: the post scene (scene.compose) where he talks about the post, the plain cut elsewhere.
  python3 render.py frames <a> <b> [--h 960]     -> work/frames/<h>/NNNNN.jpg for edit frames a..b-1 (run several in parallel)
  python3 render.py encode [--h 960] --out out/v3_draft.mp4
"""
import argparse, os, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene as S
import reactions as R
import captions as C

ap = argparse.ArgumentParser()
ap.add_argument("cmd"); ap.add_argument("a", nargs="?", type=int); ap.add_argument("b", nargs="?", type=int)
ap.add_argument("--h", type=int, default=960); ap.add_argument("--out", default="out/v3_draft.mp4")
ap.add_argument("--crf", type=int, default=24)
a = ap.parse_args()
P = S.P
N = int(round(S.PLAN["length"] * S.FPS))
D = f"{P}/work/frames/{a.h}"

def is_post(t): return S.is_scene(t)

if a.cmd == "frames":
    os.makedirs(D, exist_ok=True)
    w = a.h * 9 // 16
    for f in range(a.a, min(a.b, N)):
        p = f"{D}/{f:05d}.jpg"
        if os.path.exists(p): continue
        t = f / S.FPS
        if is_post(t): im = S.compose(t)
        else:
            im = S.src_frame(int(round(S.edit_to_src(t) * S.FPS)))
            if R.active(t): im = R.overlay(im, t)
        im = C.draw(im, t)
        im = cv2.resize(im, (w, a.h), interpolation=cv2.INTER_AREA)
        cv2.imwrite(p + ".tmp.jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 98 if a.h >= 1920 else 92]); os.replace(p + ".tmp.jpg", p)
elif a.cmd == "encode":
    out = f"{P}/{a.out}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(S.FPS), "-i", f"{D}/%05d.jpg",
                    "-i", f"{P}/work/audio/mix.wav" if os.path.exists(f"{P}/work/audio/mix.wav") else f"{P}/work/audio/cut_voice.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", str(a.crf), "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)
    print(out, round(os.path.getsize(out) / 2**20, 2), "MiB", N, "frames")
