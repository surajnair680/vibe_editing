"""Low-res preview of the current version: 4 frame ranges in parallel, joined, voice added once.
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
    from multiprocessing import Process
    v = sys.argv[1]; os.makedirs("work/frames", exist_ok=True)
    N = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout.strip(",\n"))
    e = [round(N * i / 4) for i in range(5)]
    P = [Process(target=chunk, args=(k, e[k], e[k + 1])) for k in range(4)]
    [p.start() for p in P]; [p.join() for p in P]; assert all(p.exitcode == 0 for p in P)
    open("work/frames/l.txt", "w").write("".join(f"file 'p{k}.mp4'\n" for k in range(4)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "work/frames/l.txt", "-i", "work/audio/cut_voice.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", f"out/reel-33-{v}-preview.mp4"], check=True)
    print("frames", N)
