"""reel-30 style pass on the approved rough cut: premium grade + TAYCAN 4S title.

Grade (per frame, float): per-shot white balance measured on the white paint (fluorescent green removed,
slightly cool), blacks set down, soft S-curve, cool shadows, global saturation down with reds / magenta kept,
light sharpen, soft vignette, fine grain from a cached bank.
Title: "TAYCAN 4S" in Avenir Next Demi Bold, wide tracking, white, on the floor under the car in the last shot;
fades in with a blur that clears and a 24 px rise, drawn at sub-pixel positions (reel-21 lesson).

python3 work/style.py [--stills-only]   -> out/styled_{V}_video.mp4 + out/stills_styled_{V}/
"""
import os, sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

FF = os.path.expanduser("~/.local/bin/ffmpeg")
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
V = os.environ.get("STYLE_V", "v2")
CLEAN = os.environ.get("CLEAN") == "1"      # his note "reduce some of the noise": no added grain, hqdn3d denoise, softer sharpen          # v2nosign = his alt version without the signage blur
SRC = f"{PROJ}/out/rough_{V}_master.mp4"
W, H, FPS = 1080, 1920, 30
EDGES = [(float(l.split()[0]), l.split()[1]) for l in open(f"{PROJ}/out/rough_{V}_edges.txt")]
N = 642                                   # v2 (v1: 519)

TITLE = "TAYCAN 4S"
TITLE_IN, TITLE_DUR = EDGES[-1][0] + 0.6, 1.1   # seconds after the closing shot starts (slower in v2)
TITLE_Y = 1400                            # centre line, on the floor below the car, above the Reels UI
FONT = ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc", 92, index=2)   # Demi Bold
TRACK = 0.42                              # extra letter spacing, in em

def shot_of(i):
    t = i / FPS; k = 0
    for j, (s, _) in enumerate(EDGES):
        if t >= s - 1e-6: k = j
    return k

def read_frames(idx_list=None):
    vf = ["-vf", "hqdn3d=luma_spatial=2.5:chroma_spatial=3:luma_tmp=5:chroma_tmp=5"] if CLEAN else []
    raw = subprocess.run([FF, "-nostdin", "-v", "error", "-i", SRC, *vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return fr

def wb_gains(f):
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    m = (hsv[..., 2] > 150) & (hsv[..., 2] < 250) & (hsv[..., 1] < 45)
    if m.sum() < 5000: return np.ones(3, np.float32)
    mean = f[m].reshape(-1, 3).astype(np.float32).mean(0)             # B, G, R
    g = mean.mean() / mean
    g *= np.array([1.02, 1.0, 0.985], np.float32)                     # slightly cool whites
    return np.clip(g, 0.85, 1.2).astype(np.float32)

def tone_lut():
    x = np.linspace(0, 1, 1024, dtype=np.float32)
    y = np.clip((x - 0.06) / 0.94, 0, 1)                              # blacks down
    s = y * y * (3 - 2 * y)                                           # S-curve
    y = 0.40 * y + 0.60 * s
    y = 1 - (1 - y) ** 1.06                                           # gentle highlight roll-off
    return y.astype(np.float32)
LUT = tone_lut()

rng = np.random.default_rng(30)
GRAIN = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.7) for _ in range(8)]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / np.sqrt(2)
VIG = (1 - 0.40 * np.clip((r - 0.25) / 0.75, 0, 1) ** 1.6).astype(np.float32)[..., None]

def grade(f, gains, i):
    x = f.astype(np.float32) / 255.0 * gains
    x = np.clip(x, 0, 1)
    x = LUT[(x * 1023).astype(np.int32)]
    L = x.mean(2, keepdims=True)
    x[..., 0:1] += 0.030 * (1 - L) ** 2                               # cool shadows
    x[..., 2:3] -= 0.010 * (1 - L) ** 2
    x = np.clip(x, 0, 1)
    hsv = cv2.cvtColor((x * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    h = hsv[..., 0]
    red = (((h < 10) | (h > 150)) & (hsv[..., 1] > 110)).astype(np.float32)   # strong reds only, not the pink ceiling
    red = cv2.GaussianBlur(red, (0, 0), 3)
    hsv[..., 1] *= 0.60 * (1 - red) + 1.05 * red
    hsv[..., 1] = np.clip(hsv[..., 1], 0, 255)
    x = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255.0
    bl = cv2.GaussianBlur(x, (0, 0), 1.2)
    x = x + (0.15 if CLEAN else 0.35) * (x - bl)                      # light sharpen
    x = x * VIG
    if not CLEAN: x = x + (0.012 * GRAIN[i % len(GRAIN)])[..., None]
    return (np.clip(x, 0, 1) * 255 + 0.5).astype(np.uint8)

# ---- title -------------------------------------------------------------------------------
def title_sprite():
    em = FONT.size; gap = int(em * TRACK)
    widths = [FONT.getbbox(c)[2] - FONT.getbbox(c)[0] if c != " " else int(em * 0.25) for c in TITLE]
    tw = sum(widths) + gap * (len(TITLE) - 1); pad = 60
    img = Image.new("L", (tw + 2 * pad, em * 2 + 2 * pad), 0); d = ImageDraw.Draw(img)
    x = pad
    for c, w in zip(TITLE, widths):
        if c != " ": d.text((x - FONT.getbbox(c)[0], pad), c, fill=255, font=FONT)
        x += w + gap
    a = np.array(img, np.float32) / 255.0
    ys = np.where(a.max(1) > 0)[0]; a = a[max(0, ys[0] - pad): ys[-1] + pad]
    return a
SPR = title_sprite()

def ease_out(x): x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 4

def draw_title(frame, t):
    p = (t - TITLE_IN) / TITLE_DUR
    if p <= 0: return frame
    e = ease_out(p)
    alpha = e; blur = 10 * (1 - e); dy = 24 * (1 - e)
    a = SPR
    if blur > 0.05: a = cv2.GaussianBlur(a, (0, 0), blur)
    h, w = a.shape
    x0 = (W - w) / 2.0; y0 = TITLE_Y - h / 2.0 + dy
    M = np.float32([[1, 0, x0], [0, 1, y0]])                          # float offsets: sub-pixel
    A = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)[..., None] * alpha
    # soft shadow for legibility on the lit floor
    S = cv2.GaussianBlur(A, (0, 0), 14)[..., None] * 0.35
    f = frame.astype(np.float32)
    f = f * (1 - S)
    f = f * (1 - A) + 250 * A
    return np.clip(f, 0, 255).astype(np.uint8)

def main():
    stills_only = "--stills-only" in sys.argv
    fr = read_frames()
    assert len(fr) == N, len(fr)
    # per-shot white balance from a few frames of each shot
    gains = []
    for k, (s, name) in enumerate(EDGES):
        e = EDGES[k + 1][0] if k + 1 < len(EDGES) else N / FPS
        idx = [int((s + (e - s) * q) * FPS) for q in (0.25, 0.5, 0.75)]
        g = np.mean([wb_gains(fr[min(N - 1, i)]) for i in idx], 0)
        if name == "stack": g = 0.5 * g + 0.5                       # interior: keep the magenta glow
        gains.append(g.astype(np.float32)); print(f"{name:10s} WB gains B,G,R = {np.round(g, 3)}")
    od = f"{PROJ}/out/stills_styled_{V}{'_clean' if CLEAN else ''}"; os.makedirs(od, exist_ok=True)
    grid = {int(round(k * 2.5 * FPS)) for k in range(10) if int(round(k * 2.5 * FPS)) < N}
    extra = {int(round(EDGES[k][0] * FPS)) + 20 for k in range(len(EDGES))} | {int(TITLE_IN * FPS) + 8, int((TITLE_IN + TITLE_DUR) * FPS) + 5, N - 1}
    if stills_only:
        for i in sorted(grid | extra):
            out = draw_title(grade(fr[i], gains[shot_of(i)], i), i / FPS)
            cv2.imwrite(f"{od}/f{i:03d}_t{i / FPS:05.2f}.jpg", out, [cv2.IMWRITE_JPEG_QUALITY, 92])
        print("stills done"); return
    enc = subprocess.Popen([FF, "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast",
                            "-pix_fmt", "yuv420p", f"{PROJ}/out/styled_{V}{'_clean' if CLEAN else ''}_video.mp4"], stdin=subprocess.PIPE)
    for i in range(N):
        out = draw_title(grade(fr[i], gains[shot_of(i)], i), i / FPS)
        if i in grid or i in extra:
            cv2.imwrite(f"{od}/f{i:03d}_t{i / FPS:05.2f}.jpg", out, [cv2.IMWRITE_JPEG_QUALITY, 92])
        enc.stdin.write(out.tobytes())
    enc.stdin.close(); enc.wait(); print("video done")

if __name__ == "__main__":
    main()
