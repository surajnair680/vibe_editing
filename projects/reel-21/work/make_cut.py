"""reel-21 rough cut: Huberman "behavior first" (Rich Roll Podcast, 1:12:15 to 1:13:39).

Cut points come from the voice envelope (work/audio/env_4300.npy, silent gaps), not caption times.
Every in/out sits in silence and is snapped to the 23.976 fps frame grid.
Audio is cut from work/audio/seg_4300.wav (decoded from the start of the source, starts at 4300 s).

usage: python3 work/make_cut.py [draft|full]
"""
import subprocess, sys, os, json

FPS = 24000 / 1001
SRC = "raw/huberman.mp4"
WAV = "work/audio/seg_4300.wav"
WAV0 = 4300.0
X0 = 361            # fixed 9:16 crop (608 x 1080), face centre x ~ 665 in every piece
CW = 608

PIECES = [
    # (in, out, line)
    (4335.90, 4353.20, "It's incredible because if you think about sensation, perception, feeling, thought and behavior, "
                       "actually the way to control our nervous system and feel the way we want to feel is to run that "
                       "backwards. Behavior, thoughts. So if you change your behavior, then generally your thoughts, "
                       "your feelings and your perceptions change."),
    (4353.85, 4356.35, "And everyone tries to come at it from the other end."),
    (4407.70, 4418.68, "It's absolutely foolish for any of us, me included, to think that we can do that by changing our "
                       "thoughts first. It's behavior first. Thoughts, feelings and perceptions follow."),
]
# 4418.706 = camera cuts to Rich; C ends 1 frame before it.


def snap(t):
    return round(t * FPS) / FPS


def main(mode="draft"):
    w, h = (540, 960) if mode == "draft" else (1080, 1920)
    crf = 23 if mode == "draft" else 14
    os.makedirs("work/pieces", exist_ok=True)
    parts = []
    for i, (a, b, _) in enumerate(PIECES):
        a, b = snap(a), snap(b)
        n = round((b - a) * FPS)
        v = f"work/pieces/p{i}_{mode}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.6f}", "-i", SRC,
                        "-ss", f"{a - WAV0:.6f}", "-t", f"{n / FPS:.6f}", "-i", WAV,
                        "-map", "0:v", "-map", "1:a", "-frames:v", str(n),
                        "-vf", f"crop={CW}:1080:{X0}:0,scale={w}:{h}:flags=lanczos,setsar=1",
                        "-c:v", "libx264", "-crf", str(crf), "-preset", "veryfast", "-pix_fmt", "yuv420p",
                        "-r", "24000/1001", "-c:a", "pcm_s16le", "-ar", "48000", v], check=True)
        parts.append(v)
        print(f"piece {i}: {a:.3f}-{b:.3f}  {n} frames  {n / FPS:.2f}s")
    lst = "work/pieces/list.txt"
    open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    out = f"out/reel-21-roughcut-{mode}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], check=True)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "draft")
