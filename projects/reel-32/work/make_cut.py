"""Rough cut: one ffmpeg input per piece (picture from the phone MP4, sound from the isolated voice WAV, which is
sample accurate), concatenated to out/reel-32-rough.mp4 at 1080x1920 30 fps."""
import json, subprocess
p = json.load(open("work/cut_plan.json"))
args, filt = ["ffmpeg", "-v", "error", "-y"], []
for i, s in enumerate(p["segments"]):
    d = s["src_out"] - s["src_in"]
    # the phone's frames sit at 0.0177 + n/30 s: seek a little early so the first frame is the one on screen at src_in
    args += ["-ss", f"{s['src_in'] - 0.025:.4f}", "-t", f"{d + 0.1:.4f}", "-i", s["src"]]
    args += ["-ss", f"{s['src_in']:.4f}", "-t", f"{d:.4f}", "-i", "work/audio/iso.wav"]
    filt.append(f"[{2*i}:v]scale=1080:1920:flags=lanczos,fps=30,setsar=1,trim=duration={d:.4f},setpts=PTS-STARTPTS[v{i}];"
                f"[{2*i+1}:a]atrim=duration={d:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={d-0.015:.4f}:d=0.015[a{i}]")
n = len(p["segments"])
filt.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
args += ["-filter_complex", ";".join(filt), "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-g", "30",
         "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", "out/reel-32-rough.mp4"]
subprocess.run(args, check=True)
