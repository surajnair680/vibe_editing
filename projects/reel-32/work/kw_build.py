"""reel-32 explaining part (edit 22.30 on), Kallaway look. Local time = edit time - 22.30.
  python3 work/kw_build.py memes    out/panel.mp4 + the realization clip (raw, square corners, full width) -> out/panel_memes.mp4
  python3 work/kw_build.py end DIR  last frame of the video: the stare meme, 39.03 to 40.50 (one PNG)
Memes are raw: no crop, no rounded corners, no frame, plain cut in and out."""
import subprocess, sys
from PIL import Image
MEME = (2.72, 4.12)      # "paani ka paani" (his note at 25.1) until "tum" of the next line
SRC = 1.0                # the clip's realization moment: he looks up, mouth opens, hand to head
if sys.argv[1] == "memes":
    a, b = MEME
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/panel.mp4", "-ss", str(SRC), "-t", f"{b - a:.3f}", "-i", "assets/reactions/ohh-i-under.mp4",
        "-filter_complex", f"[1:v]scale=1080:594:flags=lanczos,setsar=1,fps=30,setpts=PTS-STARTPTS+{a}/TB[m];[0:v][m]overlay=0:440:enable='between(t,{a - .01},{b - .02})':eof_action=pass",
        "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", "out/panel_memes.mp4"], check=True)
else:
    g = Image.open("assets/reactions/stare.gif").convert("RGB"); h = round(1080 * g.height / g.width)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "15.5", "-i", "out/panel.mp4", "-frames:v", "1", "work/ground.png"], check=True)
    c = Image.open("work/ground.png").convert("RGB")      # the Day 60 light ground
    c.paste(g.resize((1080, h), Image.LANCZOS), (0, (1920 - h) // 2)); c.save(sys.argv[2])
