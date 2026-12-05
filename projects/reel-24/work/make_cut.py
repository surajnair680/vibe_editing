"""reel-24 rough cut: one ffmpeg input per piece (picture), audio cut from the decoded WAV (sample accurate).
python3 work/make_cut.py [--size 540x960] -> out/rough_video.mp4 + work/audio/voice_cut.wav"""
import json, subprocess, sys, wave, numpy as np
from pathlib import Path
P = Path(__file__).resolve().parents[1]; FF = str(Path.home() / ".local/bin/ffmpeg")
out_v = sys.argv[sys.argv.index("--out")+1] if "--out" in sys.argv else "out/rough_video.mp4"
size = sys.argv[sys.argv.index("--size")+1] if "--size" in sys.argv else "540x960"
W, H = map(int, size.split("x"))
cut = json.load(open(P / "work/cut.json"))
CLOSE = "crop=1215:2160:1350:0"          # Roxie close-up, 104.64-127.84
WIDE = "crop=900:1600:2650:120"          # wide two-shot, 127.84-143.08 -> her alone
WIDE_START = 127.84
args, fc = [FF, "-v", "error", "-y"], []
# a piece that crosses the shot change becomes two inputs, split on the frame grid
vpieces = []
for p in cut["pieces"]:
    if p["src_in"] < WIDE_START < p["src_out"]:
        k = round((WIDE_START - p["src_in"]) * 25)
        vpieces += [dict(p, frames=k), dict(p, src_in=round(p["src_in"] + k / 25, 3), frames=p["frames"] - k)]
    else:
        vpieces.append(p)
for i, p in enumerate(vpieces):
    # seek 1 s early and pick frames by index: exact frame counts (a seek onto the cut lands a frame short)
    args += ["-ss", f"{p['src_in'] - 1:.3f}", "-t", f"{p['frames']/25 + 1.5:.3f}", "-i", str(P / "raw/src_4225.mp4")]
    crop = WIDE if p["src_in"] >= WIDE_START else CLOSE
    fc.append(f"[{i}:v]fps=25,trim=start_frame=25:end_frame={25 + p['frames']},setpts=N/25/TB,"
              f"{crop},scale={W}:{H},setsar=1[v{i}]")
n = len(vpieces)
fc.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1[v]")
(P / "out").mkdir(exist_ok=True)
subprocess.run(args + ["-filter_complex", ";".join(fc), "-map", "[v]", "-fps_mode", "passthrough", "-video_track_timescale", "12800", "-c:v", "libx264", "-crf", "20" if W < 1000 else "12",
                       "-preset", "veryfast", "-pix_fmt", "yuv420p", str(P / out_v)], check=True)
# voice from WAV, 8 ms fades at each join
w = wave.open(str(P / "work/audio/src_full.wav")); sr = w.getframerate()
y = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
parts = []
for p in cut["pieces"]:
    a = int(round(p["src_in"] * sr)); seg = y[a:a + int(round(p["frames"] / 25 * sr))].copy()
    f = int(0.008 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f); parts.append(seg)
v = np.concatenate(parts)
o = wave.open(str(P / "work/audio/voice_cut.wav"), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
o.writeframes((np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()
print("rough cut", cut["duration"], "s")
