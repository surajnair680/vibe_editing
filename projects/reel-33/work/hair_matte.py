"""Clean hair matte for the head pop-out on a LIGHT ground: the person matte also caught the wall hooks and an olive rim.
Keeps dark pixels only, removes thin shapes (hooks, wires) by opening, fills holes, smooths over 3 frames.
work/matte/kw_cut_alpha.mp4 + work/kw_cut.mp4 -> work/matte/kw_cut_hair.mp4   (use with popout_dark 400)"""
import cv2, numpy as np, subprocess, sys
# python3 work/hair_matte.py [cut alpha out "0,165"] for another clip (v11: work/matte/g/)
I, AL, OUT = sys.argv[1:4] if len(sys.argv) > 4 else ("work/matte/kw_cut.mp4", "work/matte/kw_cut_alpha.mp4", "work/matte/kw_cut_hair.mp4")
OPEN, LUM, OLIVE = 41, 72, 16
W, H = 1080, 1920
CUTS = [0, 107, 198, 278, 302, 462, 469, 568, 573, 673, 772, 778, 898, 974]   # jump cuts and range starts, frames in kw_cut
if len(sys.argv) > 4: CUTS = [int(c) for c in sys.argv[4].split(",")]
el = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
def clean(f, a):
    a = cv2.resize(a, (W, H))
    top = np.argmax((a > 128).sum(1) > 60); y1 = min(H, top + 420)          # hair band only; below it keep the matte
    y0 = max(0, top - 60); b = cv2.GaussianBlur(f[y0:y1], (0, 0), 2).astype(np.float32); lum = b.mean(2)
    olive = b[..., 2] - b[..., 0]                                           # wall and hooks are olive, hair is neutral
    k = ((a[y0:y1] > 110) & (lum < LUM) & (olive < OLIVE)).astype(np.uint8)
    k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, el(9))
    k = cv2.morphologyEx(k, cv2.MORPH_OPEN, el(OPEN))
    n, lab, st, _ = cv2.connectedComponentsWithStats(k)
    if n > 1: k = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
    c, _ = cv2.findContours(k, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    k = cv2.drawContours(np.zeros_like(k), c, -1, 1, -1)                     # fill holes (shine in the hair)
    # give back real wisps close to the solid hair
    k = np.maximum(k, cv2.dilate(k, el(13)) & (lum < 50) & (olive < OLIVE) & (a[y0:y1] > 110))
    out = a.copy(); s = cv2.GaussianBlur(k.astype(np.float32) * 255, (0, 0), 2.2)
    w = np.clip((np.arange(y1 - y0) - (y1 - y0 - 80)) / 80, 0, 1)[:, None]
    out[y0:y1] = s * (1 - w) + a[y0:y1] * w; out[:y0] = 0
    return out.astype(np.float32)
def frames():
    v, m = cv2.VideoCapture(I), cv2.VideoCapture(AL)
    while True:
        ok, f = v.read(); ok2, a = m.read()
        if not (ok and ok2): return
        yield f, a[..., 0]
def job(x): cv2.setNumThreads(1); return clean(*x).astype(np.uint8)
if __name__ == "__main__":
    from multiprocessing import Pool
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "540x960", "-r", "30", "-i", "-",
        "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
    from threading import Semaphore
    sem = Semaphore(24)                                                       # at most 24 full frames in memory (map() loaded them all: out of memory)
    def feed():
        for x in frames(): sem.acquire(); yield x
    buf = []
    with Pool(3) as pool:
        for r in pool.imap(job, feed(), chunksize=1): buf.append(cv2.resize(r, (540, 960), interpolation=cv2.INTER_AREA)); sem.release()
    for i in range(len(buf)):                                                # 3-frame average against flicker
        g = max(c for c in CUTS if c <= i); h = min([c for c in CUTS if c > i] + [len(buf)])    # never across a jump cut (ghost hair)
        p.stdin.write(np.mean(buf[max(g, i - 1):min(h, i + 2)], 0, dtype=np.float32).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print(len(buf), "frames")
