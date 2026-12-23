"""Cut raw/take1.mp4 by work/cut_plan.json -> out/reel-32-rough.mp4 (1080x1920, 30 fps, isolated voice).
Method copied from reel-33 (shared lesson): the voice track is assembled sample-exact in numpy from the isolated
voice decoded to WAV from the start; the phone films at an uneven rate, so frames are placed by timestamp with
fps=30 (round=near) from each seek point, never counted; video-only concat, then muxed."""
import json, subprocess, numpy as np, soundfile as sf
plan = json.load(open("work/cut_plan.json"))
SR = 48000
v, _ = sf.read("work/audio/iso.wav")
pieces = []
for i, s in enumerate(plan["segments"]):
    a, n = round(s["src_in"] * SR), round((s["src_out"] - s["src_in"]) * 30) * SR // 30
    x = v[a:a + n].copy()
    fi, fo = int(0.008 * SR), int((0.15 if i == len(plan["segments"]) - 1 else 0.008) * SR)
    x[:fi] *= np.linspace(0, 1, fi); x[-fo:] *= np.linspace(1, 0, fo)
    pieces.append(x)
sf.write("work/audio/cut_voice.wav", np.concatenate(pieces), SR, subtype="PCM_24")
ins, parts = [], []
for i, s in enumerate(plan["segments"]):
    d = s["src_out"] - s["src_in"]
    ins += ["-ss", f"{s['src_in']:.5f}", "-t", f"{d + 0.5:.5f}", "-i", "raw/take1.mp4"]
    parts.append(f"[{i}:v]fps=30:start_time=0:round=near,trim=end_frame={round(d * 30)},setpts=PTS-STARTPTS,"
                 f"scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[v{i}]")
n = len(parts)
fc = ";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]"
ins += ["-i", "work/audio/cut_voice.wav"]
subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", fc, "-map", "[v]", "-map", f"{n}:a",
       "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-g", "30", "-c:a", "aac", "-b:a", "256k",
       "-movflags", "+faststart", "out/reel-32-rough.mp4"], check=True)
print("cut -> out/reel-32-rough.mp4")
