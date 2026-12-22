"""reel-32 explaining part (edit 22.30 on), Kallaway look. Local time = edit time - 22.30.
  python3 work/kw_build.py memes    out/panel.mp4 + the realization clip (raw, square corners, full width) -> out/panel_memes.mp4
The stare meme lives in the panel page itself (last scene).
Memes are raw: no crop, no rounded corners, no frame, plain cut in and out."""
import subprocess, sys
MEME = (1.44, 4.90)      # on "tab hoga doodh ka doodh aur paani ka paani", held on through "jitna bhi tum kha rahe the" (3.5 s)
SRC = 0.6                # so his jaw drops on the reveal ("paani ka paani")
if sys.argv[1] == "memes":
    a, b = MEME
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/panel.mp4", "-ss", str(SRC), "-t", f"{b - a:.3f}", "-i", "assets/reactions/ohh-i-under.mp4",
        "-filter_complex", f"[1:v]scale=1080:594:flags=lanczos,setsar=1,fps=30,setpts=PTS-STARTPTS+{a}/TB[m];[0:v][m]overlay=0:552:enable='between(t,{a - .01},{b - .02})':eof_action=pass",
        "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", "out/panel_memes.mp4"], check=True)
