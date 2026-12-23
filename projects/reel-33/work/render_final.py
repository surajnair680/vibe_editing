"""Full-size master in 16 parts, 4 at a time (crf 14), then the delivery file (his setting: crf 26, preset slow, a keyframe every second, AAC 256k from mix.wav)."""
import subprocess, sys, cv2, numpy as np
sys.path.insert(0, "work"); W, H, N, K = 1080, 1920, 2768, 16
def part(k):
    cv2.setNumThreads(1); import overlays as o
    a, b = round(N * k / K), round(N * (k + 1) / K)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, a/30 - .005):.4f}", "-i", "work/final/base.mp4", "-frames:v", str(b - a), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-g", "30", "-threads", "1",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", f"work/final/m{k:02d}.mp4"], stdin=subprocess.PIPE)
    for n in range(a, b): enc.stdin.write(o.compose(np.frombuffer(dec.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3), n / 30).tobytes())
    enc.stdin.close(); assert enc.wait() == 0; print("part", k, flush=True)
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4, maxtasksperchild=1) as p: p.map(part, range(K), chunksize=1)
    open("work/final/m.txt", "w").write("".join(f"file 'm{k:02d}.mp4'\n" for k in range(K)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "work/final/m.txt", "-c", "copy", "work/final/master.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/final/master.mp4", "-i", "work/audio/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "26", "-preset", "slow", "-g", "30", "-keyint_min", "30", "-sc_threshold", "0",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "out/reel-33-final.mp4"], check=True)
    print("FINAL DONE")
