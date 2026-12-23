"""Low-res preview of the current version: 12 frame ranges, 4 at a time, joined, voice added once.
python3 work/render_preview.py v5 -> out/reel-33-v5-preview.mp4 (540x960)"""
import subprocess, sys, os, cv2, numpy as np
sys.path.insert(0, "work"); W, H = 1080, 1920
SRC = "out/reel-33-rough-cut.mp4"
def chunk(k, a, b):
    cv2.setNumThreads(1); import overlays as o
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, a/30 - .005):.4f}", "-i", SRC, "-frames:v", str(b - a), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "540x960", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "23", "-preset", "medium", "-g", "30", "-threads", "1", "-pix_fmt", "yuv420p", f"work/frames/p{k}.mp4"], stdin=subprocess.PIPE)
    for n in range(a, b):
        f = np.frombuffer(dec.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3)
        enc.stdin.write(cv2.resize(o.compose(f, n / 30), (540, 960), interpolation=cv2.INTER_AREA).tobytes())
    enc.stdin.close(); assert enc.wait() == 0
if __name__ == "__main__":
    from multiprocessing import Pool
    v = sys.argv[1]; os.makedirs("work/frames", exist_ok=True)
    N = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout.strip(",\n"))
    K = 12; e = [round(N * i / K) for i in range(K + 1)]
    with Pool(4, maxtasksperchild=1) as p: p.starmap(chunk, [(k, e[k], e[k + 1]) for k in range(K) if len(sys.argv) < 3 or str(k) in sys.argv[2].split(",")], chunksize=1)   # v12 0,3 = only those pieces, the rest is reused
    open("work/frames/l.txt", "w").write("".join(f"file 'p{k}.mp4'\n" for k in range(K)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "work/frames/l.txt", "-i", "work/audio/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"out/reel-33-{v}-preview.mp4"], check=True)
    print("frames", N)
