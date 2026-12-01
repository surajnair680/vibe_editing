"""Rough cut for reel-22 from work/cut_plan.json -> out/reel-22-rough-<ver>.mp4 (+ a 540x960 low-res preview).
Picture: each piece is its own ffmpeg input (-ss before -i) from work/full.mp4 (the three parts joined, 30 fps CFR),
exact frame count, no fps filter (it duplicates a piece's first frame, 33 ms late: reel-18 lesson).
Sound: cut sample-accurately from work/audio/full_iso.wav (ElevenLabs isolation, aligned within about 1 ms),
5 ms fades at every cut. Adapted from reel-14. Usage: python3 work/make_cut.py v1"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf

VER = sys.argv[1] if len(sys.argv) > 1 else "v1"
plan = json.load(open("work/cut_plan.json"))
FPS, SR = plan["fps"], 48000
FADE = int(0.005 * SR)
iso = sf.read("work/audio/full_iso.wav")[0]
os.makedirs("work/cut", exist_ok=True); os.makedirs("out", exist_ok=True)
pieces, audio = [], []
for k, g in enumerate(plan["segments"]):
    n = int(round((g["src_out"] - g["src_in"]) * FPS))
    out = f"work/cut/piece_{k:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{g['src_in'] - 0.004:.4f}", "-i", "work/full.mp4",
                    "-vf", f"setpts=PTS-STARTPTS,trim=end_frame={n},setsar=1", "-an", "-c:v", "libx264",
                    "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], check=True)
    got = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries",
                              "stream=nb_read_packets", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
    assert got == n, (k, got, n)
    a = int(round(g["src_in"] * SR)); m = int(round(n / FPS * SR))
    seg = iso[a:a + m].copy(); seg = np.pad(seg, (0, m - len(seg)))
    if k: seg[:FADE] *= np.linspace(0, 1, FADE)
    seg[-FADE:] *= np.linspace(1, 0, FADE)
    audio.append(seg); pieces.append(out)
mix = np.concatenate(audio)
pk = np.abs(mix).max(); gain = 10 ** (-1.5 / 20) / pk; mix = mix * gain   # rough cut: peak to -1.5 dBFS
sf.write(f"work/audio/rough_{VER}.wav", mix, SR, subtype="PCM_24")
with open("work/cut/list.txt", "w") as fh:
    fh.writelines(f"file '{os.path.basename(p)}'\n" for p in pieces)
master = f"out/reel-22-rough-{VER}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "work/cut/list.txt", "-i",
                f"work/audio/rough_{VER}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
                "-preset", "medium", "-g", "30", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", master], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", master, "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "26",
                "-preset", "medium", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                f"out/reel-22-rough-{VER}-preview.mp4"], check=True)
print("pieces", len(pieces), "total", round(len(mix) / SR, 3), "s, gain", round(20 * np.log10(gain), 1), "dB")
