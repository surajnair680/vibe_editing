"""Join the 3 phone parts into one source (lines run across the p1/p2 and p2/p3 seams).
Picture: work/full.mp4 (stream copy, all parts 30 fps CFR). Sound: work/audio/full.wav, each part decoded from its
start, placed at its audio start_time (4 to 13 ms, no negative pre-roll this time), padded/trimmed to its picture
length, so global time = part offset + local time. Writes work/parts.json. Copied from reel-14. Run from the project."""
import json, subprocess
import numpy as np, soundfile as sf
SR = 48000
parts = [f"raw/ep1_part{i}.mp4" for i in range(1, 4)]
out, offs, t = [], [], 0.0
tail = np.zeros(0, np.float32)
for p in parts:
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration,start_time,nb_frames",
                                      "-of", "json", p], capture_output=True, text=True).stdout)["streams"]
    v = next(s for s in info if s["codec_type"] == "video"); a = next(s for s in info if s["codec_type"] == "audio")
    vd, ast = int(v["nb_frames"]) / 30, float(a["start_time"])
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    x = np.concatenate([np.zeros(int(round(ast * SR)), np.float32), x])
    # the previous part's audio runs past its picture by about as much as this part's audio starts late
    # (16 ms / 4 ms here): put that overflow into the gap so the seam has no dropout
    k = min(len(tail), int(round(ast * SR)))
    x[:k] = tail[:k]
    n = int(round(vd * SR)); tail = x[n:].copy(); x = np.pad(x, (0, max(0, n - len(x))))[:n]
    out.append(x); offs.append(round(t, 4)); t += vd
    print(p, "frames", v["nb_frames"], "video", round(vd, 4), "audio start", ast)
full = np.concatenate(out)
# the phone's split leaves 5 to 10 ms of digital silence at the seams (AAC padding): fill each zero run near a
# seam with a crossfade of the sound just before and just after it, so the seam does not click
for o in offs[1:]:
    c = int(round(o * SR)); w = slice(c - 2400, c + 2400); seg = full[w]
    z = np.where(seg == 0)[0]
    if len(z) < 32: continue
    a, b = z.min() + c - 2400, z.max() + c - 2400 + 1; n = b - a
    ramp = np.linspace(0, 1, n, dtype=np.float32)
    full[a:b] = full[a - n:a] * (1 - ramp) + full[b:b + n] * ramp
    print(f"seam {o}: filled {n} zero samples ({n / SR * 1000:.1f} ms) at {a / SR:.4f}")
sf.write("work/audio/full.wav", full, SR, subtype="FLOAT")
with open("work/cut/join.txt", "w") as fh:
    fh.writelines(f"file '../../{p}'\n" for p in parts)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "work/cut/join.txt", "-an", "-c", "copy",
                "work/full.mp4"], check=True)
json.dump({"parts": parts, "offsets": offs, "length": round(t, 4)}, open("work/parts.json", "w"), indent=1)
print("offsets", offs, "total", round(t, 3))
