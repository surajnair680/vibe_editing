"""Cut raw/take1.mp4 by work/cut_plan.json -> out/reel-36-rough-v1.mp4 (540x960 low-res draft, 30 fps, isolated voice).
Audio comes from work/audio/voice_norm.wav (ElevenLabs isolation of the whole take, decoded to WAV from the start,
one gain to about -16 LUFS), never by seeking into the MP4 or MP3. The voice track is assembled sample-exact in numpy
(ffmpeg -ss + atrim on the WAV made each piece ~3 ms long: 88 ms drift over 26 pieces, and concat then duplicated
4 video frames). The phone films at an uneven rate (32.9 ms frames plus one 69 ms frame every
3.6 s), so frames are placed by timestamp with fps=30 (round=near) from the seek point, never counted. Picture: one seeked input per piece, exact frame counts, concatenated video-only, then muxed."""
import json, subprocess, numpy as np, soundfile as sf
plan = json.load(open("work/cut_plan.json"))
SR = 48000
v, _ = sf.read("work/audio/voice_norm.wav")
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
    k = i
    parts.append(f"[{k}:v]fps=30:start_time=0:round=near,trim=end_frame={round(d * 30)},setpts=PTS-STARTPTS,"
                 f"scale=540:960:flags=lanczos,setsar=1,format=yuv420p[v{i}]")
n = len(parts)
fc = ";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]"
ins += ["-i", "work/audio/cut_voice.wav"]
subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", fc, "-map", "[v]", "-map", f"{n}:a",
       "-c:v", "libx264", "-crf", "23", "-preset", "medium", "-g", "30", "-c:a", "aac", "-b:a", "256k",
       "-movflags", "+faststart", "out/reel-36-rough-v1.mp4"], check=True)
print("cut -> out/reel-36-rough-v1.mp4")
