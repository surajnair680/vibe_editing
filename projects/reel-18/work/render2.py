# reel-18 v2 renderer (run from projects/reel-18).
#   python3 work/render2.py stills 0 2.5 5 ...   -> out/stills2/tNN.N.jpg (+ sheet.jpg when given "sheet")
#   python3 work/render2.py sheet                -> every 2.5 s, out/stills2/sheet.jpg
#   python3 work/render2.py video a b out.mp4 [half]  -> picture for edit range [a, b), silent
import sys, os, subprocess, json
import numpy as np, cv2
sys.path.insert(0, "work")
from cuts import PIECES
import style as S
import showcase as SC
COMPOSE = SC.compose if os.environ.get('SHOWCASE') else S.compose

SRC = "raw/source.mp4"
EDL = []
t = 0.0
for n, s, e in PIECES:
    EDL.append((n, s, e, t)); t += e - s

def src_at(te):
    te = min(te, S.VOICE_END - 1 / S.FPS)
    for n, s, e, ei in EDL:
        if ei <= te < ei + (e - s): return n, s + (te - ei)
    n, s, e, ei = EDL[-1]; return n, e - 1 / S.FPS

def grab(src_t):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{src_t:.4f}", "-i", SRC, "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3)

def still(te, path):
    n, st = src_at(te)
    fr = COMPOSE(te, grab(st), n)
    cv2.imwrite(path, fr, [cv2.IMWRITE_JPEG_QUALITY, 90])

def sheet(times, out="out/stills2/sheet.jpg"):
    os.makedirs("out/stills2", exist_ok=True)
    tiles = []
    for te in times:
        p = f"out/stills2/t{te:05.1f}.jpg"; still(te, p)
        im = cv2.resize(cv2.imread(p), (270, 480), interpolation=cv2.INTER_AREA)
        cv2.rectangle(im, (0, 0), (110, 34), (0, 0, 0), -1)
        cv2.putText(im, f"{te:.1f}s", (6, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 230, 255), 2, cv2.LINE_AA)
        tiles.append(im)
    cols = 9
    while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
    cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print("wrote", out)

def video(a, b, out, half=False):
    """Frames for edit range [a, b). Source frames are streamed per piece (decoded once, frame exact)."""
    fa, fb = round(a * S.FPS), round(b * S.FPS)
    ow, oh = (S.W // 2, S.H // 2) if half else (S.W, S.H)
    enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                            "-s", f"{ow}x{oh}", "-r", str(S.FPS), "-i", "-", "-c:v", "libx264",
                            "-crf", "14" if not half else "20", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out],
                           stdin=subprocess.PIPE)
    last = None
    for n, s, e, ei in EDL:
        nf = round((e - s) * S.FPS); f0 = round(ei * S.FPS)
        lo, hi = max(fa, f0), min(fb, f0 + nf)
        if lo >= hi: continue
        start_src = s + (lo - f0) / S.FPS
        dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", f"{start_src - 0.004:.4f}", "-i", SRC,
                                "-frames:v", str(hi - lo), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                               stdout=subprocess.PIPE)
        for k in range(lo, hi):
            buf = dec.stdout.read(1920 * 1080 * 3)
            if len(buf) < 1920 * 1080 * 3: break
            src = np.frombuffer(buf, np.uint8).reshape(1080, 1920, 3); last = (src, n)
            fr = COMPOSE(k / S.FPS, src, n)
            enc.stdin.write((cv2.resize(fr, (ow, oh), interpolation=cv2.INTER_AREA) if half else fr).tobytes())
        dec.stdout.close(); dec.wait()
    # tail hold after the voice
    tail0 = round(S.VOICE_END * S.FPS)
    for k in range(max(fa, tail0), fb):
        if last is None: n, st = src_at(S.VOICE_END); last = (grab(st), n)
        fr = COMPOSE(k / S.FPS, last[0], last[1])
        enc.stdin.write((cv2.resize(fr, (ow, oh), interpolation=cv2.INTER_AREA) if half else fr).tobytes())
    enc.stdin.close(); enc.wait()
    print("wrote", out, fb - fa, "frames")

if __name__ == "__main__":
    m = sys.argv[1]
    if m == "stills":
        os.makedirs("out/stills2", exist_ok=True)
        for x in sys.argv[2:]: still(float(x), f"out/stills2/t{float(x):05.1f}.jpg")
    elif m == "sheet":
        sheet([i * 2.5 for i in range(int(S.TOTAL / 2.5) + 1)])
    elif m == "video":
        video(float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], half=len(sys.argv) > 5)
