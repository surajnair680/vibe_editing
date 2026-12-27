"""python3 versions/work/render.py v2 -> versions/out/<NAME>.mp4 (1080x1920, 30 fps). Picture: every output frame k shows original time k / 30 * SPEED, graphics are drawn at that exact time.
Sound: the approved mix (his voice, music, stops and drops) made faster or slower with rubberband, pitch unchanged."""
import sys, importlib, os, subprocess, cv2, numpy as np; sys.path.insert(0, "versions/work")
from multiprocessing import get_context
v = sys.argv[1]; K = 16; W, H = 1080, 1920; D = f"versions/work/r_{v}"; BT = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
def total(M): return round(2768 / M.SPEED)
def part(k):
    cv2.setNumThreads(1); M = importlib.import_module(v); N = total(M); a, b = N * k // K, N * (k + 1) // K; at = lambda i: (lambda t: (min(2767, int(t * 30 + .04)), t))(i / 30 * M.SPEED)
    c = cv2.VideoCapture("work/final/base.mp4"); cur = at(a)[0] - 1; c.set(cv2.CAP_PROP_POS_FRAMES, cur + 1); f = None
    e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-g", "30", "-threads", "1", "-pix_fmt", "yuv420p", *BT, f"{D}/m{k:02d}.mp4"], stdin=subprocess.PIPE)
    for i in range(a, b):
        n, t = at(i)
        while cur < n: ok, g = c.read(); assert ok; f = cv2.cvtColor(g, cv2.COLOR_BGR2RGB); cur += 1
        e.stdin.write(M.compose(f, n, t).tobytes())
    e.stdin.close(); assert e.wait() == 0; print("part", k, flush=True)
if __name__ == "__main__":
    os.makedirs(D, exist_ok=True); M = importlib.import_module(v); only = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else range(K); out = f"versions/out/{M.NAME}.mp4"
    with get_context("spawn").Pool(4, maxtasksperchild=4) as p: p.map(part, only, chunksize=1)
    open(f"{D}/m.txt", "w").write("".join(f"file 'm{k:02d}.mp4'\n" for k in range(K))); d = total(M) / 30
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/audio/mix.wav", "-af", f"rubberband=tempo={M.SPEED}:pitch=1:transients=mixed:formant=preserved:pitchq=quality:channels=together,apad,atrim=0:{d:.5f}" if M.SPEED != 1 else f"atrim=0:{d:.5f}", "-ar", "48000", f"{D}/mix0.wav"], check=True)
    lufs = lambda x: float(subprocess.run(["ffmpeg", "-i", x, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1].split("I:")[1].split()[0]); g = lufs("work/audio/mix.wav") - lufs(f"{D}/mix0.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/mix0.wav", "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:level=disabled", "-ar", "48000", f"{D}/mix.wav"], check=True); print(f"level {g:+.2f} dB, now as loud as the original")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", f"{D}/m.txt", "-i", f"{D}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-g", "30", "-keyint_min", "30", "-sc_threshold", "0", "-pix_fmt", "yuv420p", *BT, "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], check=True); print("DONE", out)
