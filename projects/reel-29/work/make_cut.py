"""Rough cut from work/cut_plan.json: one ffmpeg input per piece (picture from the raw take),
audio cut sample-accurately from the isolated voice WAV (work/audio/full_iso.wav).
  python3 work/make_cut.py [--height 960] [--out out/rough_v1.mp4]
"""
import argparse, json, os, subprocess
import numpy as np, soundfile as sf

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("--height", type=int, default=960); ap.add_argument("--out", default="out/rough_v1.mp4")
ap.add_argument("--crf", type=int, default=24)
a = ap.parse_args()
plan = json.load(open(f"{P}/work/cut_plan.json"))
fps = plan["fps"]

# audio: sample-exact pieces from the WAV, 5 ms fades at every join so nothing clicks
x, sr = sf.read(f"{P}/work/audio/full_iso.wav")
pieces = []
for g in plan["segments"]:
    nfr = round((g["src_out"] - g["src_in"]) * fps)
    i0 = round(g["src_in"] * sr); y = x[i0:i0 + round(nfr / fps * sr)].copy()
    f = int(0.005 * sr); r = np.linspace(0, 1, f)
    y[:f] *= r; y[-f:] *= r[::-1]
    pieces.append(y)
mix = np.concatenate(pieces)
os.makedirs(f"{P}/work/audio", exist_ok=True)
sf.write(f"{P}/work/audio/cut_voice_1x.wav", mix, sr)
speed = plan["segments"][0].get("speed", 1.0)
# time-stretch the joined voice once (rubberband keeps the pitch and the consonants clean)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{P}/work/audio/cut_voice_1x.wav", "-af",
                f"rubberband=tempo={speed}:pitch=1:transients=crisp:detector=compound:formant=preserved",
                f"{P}/work/audio/cut_voice.wav"], check=True)

ins, fl = [], []
for k, g in enumerate(plan["segments"]):
    nfr = round((g["src_out"] - g["src_in"]) * fps)
    ins += ["-ss", f"{g['src_in']:.4f}", "-t", f"{nfr / fps + 0.2:.4f}", "-i", f"{P}/raw/take1.mp4"]
    fl.append(f"[{k}:v]fps={fps},trim=end_frame={nfr},setpts=PTS-STARTPTS,scale=-2:{a.height},setsar=1[v{k}]")
n = len(plan["segments"])
fl.append("".join(f"[v{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=0,setpts=PTS/{speed},fps={fps}[v]")
out = f"{P}/{a.out}"; os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-i", f"{P}/work/audio/cut_voice.wav",
                "-filter_complex", ";".join(fl), "-map", "[v]", "-map", f"{n}:a",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", str(a.crf), "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print(out, round(os.path.getsize(out) / 2**20, 2), "MiB")
