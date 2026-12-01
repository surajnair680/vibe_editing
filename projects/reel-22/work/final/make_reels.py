"""reel-22 finals: three reels (hook A / B / C + the shared body) from the approved picture and sound.
    python3 work/final/make_reels.py   -> out/reel-22-A-final.mp4, -B-, -C-
Picture: out/reel-22-draft-v6-full.mp4 (1965 frames @ 30, panel v6, unchanged since v6). Frame ranges per hook,
body 507-1965. Audio: work/sound/mix_music.py <V> builds each reel's own music + voice + SFX, then the approved
master chain volume=-3.73dB,alimiter=limit=0.83:level=disabled (fixed gain, not re-normalised)."""
import subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
PIC = R / "out/reel-22-draft-v6-full.mp4"
HOOKF = {"A": (0, 181), "B": (181, 365), "C": (365, 507)}; BODY = (507, 1965)
def run(c): print(" ".join(map(str, c))[:200]); subprocess.run(c, check=True)
for V in (sys.argv[1:] or ["A", "B", "C"]):
    run(["python3", str(R / "work/sound/mix_music.py"), V])
    wav = R / f"work/sound/mix_{V}_master.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(R / f"work/sound/mix_full_{V}.wav"), "-af",
         "volume=-3.73dB,alimiter=limit=0.83:level=disabled", "-ar", "48000", "-c:a", "pcm_s24le", str(wav)])
    a, b = HOOKF[V]
    sel = f"between(n\\,{a}\\,{b-1})+between(n\\,{BODY[0]}\\,{BODY[1]-1})"
    out = R / f"out/reel-22-{V}-final.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(PIC), "-i", str(wav), "-map", "0:v", "-map", "1:a",
         "-vf", f"select='{sel}',setpts=N/30/TB", "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", "-g", "30", "-keyint_min", "30", "-sc_threshold", "0", "-color_primaries", "bt709",
         "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", str(out)])
