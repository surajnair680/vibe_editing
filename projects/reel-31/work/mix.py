"""reel-31 music mix: only the song (raw room / gym sound muted, the gym's own music clashed).
Song (assets/music/song.mp3, 126 BPM) starts at SONG_IN so its drop hit (19.72 s) lands on the gym cut (edit 8.4).
Level: the used section normalised to about -14 LUFS (Instagram), 10 ms fade in, 0.35 s fade out at the end.
  python3 work/mix.py <video in> <video out>     (writes work/audio/mix.wav and muxes it)"""
import json, subprocess, sys, re
SONG_IN, DROP, CUT = 11.32, 19.72, 8.4
assert abs(DROP - SONG_IN - CUT) < 1e-6
src, dst = sys.argv[1], sys.argv[2]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
dur = round(dur * 30) / 30
seg = ["-ss", f"{SONG_IN}", "-t", f"{dur}", "-i", "work/audio/song.wav"]
m = subprocess.run(["ffmpeg", "-hide_banner", *seg, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])
gain = -14.0 - lufs
af = f"volume={gain:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={dur - 0.35:.3f}:d=0.35,alimiter=limit=0.95"
subprocess.run(["ffmpeg", "-v", "error", "-y", *seg, "-af", af, "-c:a", "pcm_s16le", "work/audio/mix.wav"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", "work/audio/mix.wav", "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", dst], check=True)
print(f"section {lufs:.1f} LUFS, gain {gain:+.1f} dB, {dur:.3f} s -> {dst}")
