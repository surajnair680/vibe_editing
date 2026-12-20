"""v4 (v2 with notes): the rough cut (out/reel-33-rough-cut.mp4) + the DM bubble over the opening line -> out/reel-33-v4.mp4,
plus a 540x960 preview for the timeline page (out/reel-33-v4-preview.mp4). Voice from work/audio/cut_voice.wav."""
import subprocess, sys, numpy as np
sys.path.insert(0, "work"); from dm_overlay import compose
W, H, FPS = 1080, 1920, 30
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "out/reel-33-rough-cut.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-i", "work/audio/cut_voice.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast",
       "-g", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "out/reel-33-v4.mp4"], stdin=subprocess.PIPE)
n = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    enc.stdin.write(compose(f, n / FPS, "top").tobytes()); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/reel-33-v4.mp4", "-vf", "scale=540:960:flags=lanczos", "-c:v", "libx264",
       "-crf", "23", "-preset", "slow", "-g", "30", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "out/reel-33-v4-preview.mp4"], check=True)
print("frames", n)
