"""reel-30 rough cut: 9 shots, 30 fps, 1080x1920, no grade / title / sound yet.

Per shot: decode the source range (vidstab smoothing where marked), pick frames for the speed,
blur the green number plate (colour track) and the red Auto Express signage, frame to 9:16.
Shot 5 is the 3-strip stack of horizontal clips.

python3 work/build_cut.py            -> out/rough_v2_master.mp4 + out/stills_rough_v2/

v2 (his note "slowed down a tad"): every shot slower and about 25 % longer (17.3 s -> 21.4 s).
Speeds that are not a whole number of source frames per output frame use motion-compensated
interpolation (ffmpeg minterpolate), so 0.4x on 60 fps and 0.6x / 0.75x on 30 fps stay smooth.
"""
import os, subprocess, numpy as np, cv2

FF = os.path.expanduser("~/.local/bin/ffmpeg")
SRC = "/Users/seraphae/Downloads/taycan"
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
TMP = os.path.join(HERE, "tmp"); os.makedirs(TMP, exist_ok=True)
W, H, FPS = 1080, 1920, 30

# name, clip, src in, frames out, speed, stab, plate, sign_ymax (source px, None = no sign blur), framing
NOSIGN = os.environ.get("NOSIGN") == "1"     # his alt version: Auto Express signs left visible, plate still blurred
VERSION = "v2nosign" if NOSIGN else "v2"
SHOTS = [   # v1 speeds/frames: hook .5/71, wheel .5/47, lightbar .5/47, front34 .5/47, stack 71, sill 1/47, crest 1/48, headlight .5/47, close 1/94
    dict(name="hook",     clip="4045", t=1.60,  n=89,  speed=0.4,  stab=False, plate=True,  sign=850,  frame="hook"),
    dict(name="wheel",    clip="4031", t=1.50,  n=59,  speed=0.4,  stab=True,  plate=False, sign=None, frame=dict(z=1.0)),
    dict(name="lightbar", clip="4034", t=11.70, n=59,  speed=0.4,  stab=True,  plate=True,  sign=None, frame=dict(z=1.30, ay=1.0)),
    dict(name="front34",  clip="4041", t=2.50,  n=59,  speed=0.4,  stab=True,  plate=True,  sign=900,  frame=dict(z=1.0)),
    dict(name="stack",    clip=None,               n=89),
    dict(name="sill",     clip="4046", t=1.00,  n=59,  speed=0.6,  stab=True,  plate=False, sign=None, frame=dict(z=1.0)),
    dict(name="crest",    clip="4029", t=3.40,  n=59,  speed=0.6,  stab=True,  plate=False, sign=None, frame=dict(z=1.0)),
    dict(name="headlight",clip="4040", t=2.20,  n=59,  speed=0.4,  stab=True,  plate=True,  sign=900,  frame=dict(z=1.0)),
    dict(name="close",    clip="4043", t=0.50,  n=110, speed=0.6,  stab=True,  plate=True,  sign=1000, frame=dict(z=1.0)),
]
STACK = [("4020", 3.0, 0.75), ("4023", 1.5, 0.5), ("4022", 5.0, 0.75)]   # top, middle, bottom
STACK_GAP = 15                                                          # frames between strip landings

def src_fps(clip):
    o = subprocess.run([FF, "-hide_banner", "-i", f"{SRC}/IMG_{clip}.MOV"], capture_output=True, text=True).stderr
    import re
    return float(re.search(r"([\d.]+) fps", o).group(1))

def decode(clip, t, dur, stab, size=None, interp_fps=None):
    p = f"{SRC}/IMG_{clip}.MOV"
    vf = []
    if stab:
        trf = os.path.join(TMP, f"{clip}_{t}.trf")
        subprocess.run([FF, "-nostdin", "-v", "error", "-y", "-ss", str(t), "-t", str(dur), "-i", p,
                        "-vf", f"vidstabdetect=shakiness=6:accuracy=15:result={trf}", "-f", "null", "-"], check=True)
        vf.append(f"vidstabtransform=input={trf}:smoothing=18:optzoom=1:interpol=bicubic")
    if interp_fps:
        vf.append(f"minterpolate=fps={interp_fps:.4f}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1")
    if size: vf.append(f"scale={size[0]}:{size[1]}")
    cmd = [FF, "-nostdin", "-v", "error", "-ss", str(t), "-t", str(dur), "-i", p]
    if vf: cmd += ["-vf", ",".join(vf)]
    cmd += ["-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    o = subprocess.run([FF, "-hide_banner", "-i", p], capture_output=True, text=True).stderr
    vert = "rotation" in o
    w, h = size if size else ((1080, 1920) if vert else (1920, 1080))
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)

def soft_blur(img, x0, y0, x1, y1, factor=12, feather=6):
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(img.shape[1], x1), min(img.shape[0], y1)
    if x1 - x0 < 4 or y1 - y0 < 4: return
    roi = img[y0:y1, x0:x1]
    b = cv2.resize(roi, (max(1, (x1 - x0) // factor), max(1, (y1 - y0) // factor)), interpolation=cv2.INTER_AREA)
    b = cv2.resize(cv2.GaussianBlur(b, (3, 3), 0), (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
    m = np.zeros(roi.shape[:2], np.float32)
    cv2.rectangle(m, (feather, feather), (x1 - x0 - feather, y1 - y0 - feather), 1, -1)
    m = cv2.GaussianBlur(m, (2 * feather + 1, 2 * feather + 1), 0)[..., None]
    img[y0:y1, x0:x1] = (b * m + roi * (1 - m)).astype(np.uint8)

def find_plate(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (40, 45, 60), (95, 255, 255)); m[: int(img.shape[0] * 0.3)] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cs = [c for c in cs if cv2.contourArea(c) > 1200]
    # a plate is wider than tall
    cs = [c for c in cs if 1.2 < cv2.boundingRect(c)[2] / max(1, cv2.boundingRect(c)[3]) < 7]
    if not cs: return None
    return cv2.boundingRect(max(cs, key=cv2.contourArea))

class PlateTrack:
    """Per shot: detect each frame, fall back to the last box, smooth the box over frames."""
    def __init__(self): self.box = None
    def __call__(self, img):
        b = find_plate(img)
        if b is not None:
            b = np.array(b, float)
            self.box = b if self.box is None else 0.5 * self.box + 0.5 * b
        if self.box is not None:
            x, y, w, h = self.box; p = 18
            soft_blur(img, int(x - p), int(y - p), int(x + w + p), int(y + h + p))

def blur_sign(img, ymax):
    """Red signage (banner + counter) above ymax: blur the red regions with their text."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (0, 130, 80), (9, 255, 255)) | cv2.inRange(hsv, (170, 130, 80), (180, 255, 255))
    m[ymax:] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
    m = cv2.dilate(m, np.ones((21, 21), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for c in cs:
        if cv2.contourArea(c) < 1500: continue
        x, y, w, h = cv2.boundingRect(c)
        soft_blur(img, x, y, x + w, y + h, factor=22, feather=10)

def frame_to_916(f, z=1.0, ax=0.5, ay=0.5):
    h, w = f.shape[:2]
    s = max(W / w, H / h) * z
    # anchor: ax/ay is the source point (fraction) that stays at the same output fraction
    tx = W * ax - s * w * ax; ty = H * ay - s * h * ay
    M = np.float32([[s, 0, tx], [0, s, ty]])
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

# hook framing (approved 2026-12-19): car centred, zoom 1.22 -> 1.30, keys measured on raw frames
HOOK_KEYS = [(1.6, 570, 792), (2.0, 558, 860), (2.4, 575, 942), (2.8, 585, 1017)]
def frame_hook(f, t, i, n):
    ts = [k[0] for k in HOOK_KEYS]
    cx = np.interp(t, ts, [k[1] for k in HOOK_KEYS]); cy = np.interp(t, ts, [k[2] for k in HOOK_KEYS])
    z = 1.22 + 0.08 * i / max(1, n - 1)
    M = np.float32([[z, 0, 540 - z * cx], [0, z, 960 - z * cy]])
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def shot_frames(s):
    fps = src_fps(s["clip"])
    step = s["speed"] * fps / FPS          # source frames per output frame
    dur = s["n"] * step / fps + 0.2
    if abs(step - round(step)) > 0.05:     # not whole frames: interpolate to the exact output rate
        fr = decode(s["clip"], s["t"], dur, s["stab"], interp_fps=FPS / s["speed"])
        fps, step = FPS / s["speed"], 1.0
    else:
        fr = decode(s["clip"], s["t"], dur, s["stab"])
    track = PlateTrack()
    if s["plate"]:   # prime with the first frame that shows the plate, so frame 0 is covered too
        for k in range(0, len(fr), 3):
            pb = find_plate(fr[k])
            if pb is not None: track.box = np.array(pb, float); break
    for i in range(s["n"]):
        f = fr[min(len(fr) - 1, int(round(i * step)))].copy()
        if s["plate"]: track(f)
        if s["sign"] and not NOSIGN: blur_sign(f, s["sign"])
        if s["frame"] == "hook":
            yield frame_hook(f, s["t"] + i * step / fps, i, s["n"])
        else:
            yield frame_to_916(f, **s["frame"])

def ease(x):  # easeOutQuint, glide in (his taste: no pops)
    x = min(1, max(0, x)); return 1 - (1 - x) ** 5

def stack_frames(n):
    SW, SH, GAP = 1080, 608, 16
    top = (H - 3 * SH - 2 * GAP) // 2
    strips = []
    for clip, t, sp in STACK:
        fps = src_fps(clip); step = sp * fps / FPS
        if abs(step - round(step)) > 0.05:
            fr = decode(clip, t, n * step / fps + 0.2, stab=False, size=(SW, SH), interp_fps=FPS / sp); step = 1.0
        else:
            fr = decode(clip, t, n * step / fps + 0.2, stab=False, size=(SW, SH))
        strips.append((fr, step))
    for i in range(n):
        out = np.zeros((H, W, 3), np.uint8)
        for k, (fr, step) in enumerate(strips):
            start = STACK_GAP * k; j = i - start
            if j < 0: continue
            a = ease((j + 5) / 19) if k == 0 else ease(j / 14)   # top strip already ~70 % in on frame 0: no black flash at the cut
            dx = int(round((1 - a) * 90 * (1 if k % 2 == 0 else -1)))
            img = fr[min(len(fr) - 1, int(round(j * step)))]
            y = top + k * (SH + GAP)
            M = np.float32([[1, 0, dx], [0, 1, 0]])
            moved = cv2.warpAffine(img, M, (SW, SH), borderMode=cv2.BORDER_CONSTANT)
            out[y:y + SH] = (out[y:y + SH] * (1 - a) + moved * a).astype(np.uint8)
        yield out

def main():
    os.makedirs(f"{PROJ}/out/stills_rough_{VERSION}", exist_ok=True)
    master = f"{PROJ}/out/rough_{VERSION}_master.mp4"
    enc = subprocess.Popen([FF, "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast",
                            "-pix_fmt", "yuv420p", master], stdin=subprocess.PIPE)
    idx = 0; edges = []
    still_at = {int(round(k * 2.5 * FPS)) for k in range(0, 10)}
    for s in SHOTS:
        edges.append((idx, s["name"]))
        gen = stack_frames(s["n"]) if s["name"] == "stack" else shot_frames(s)
        mid = idx + s["n"] // 2 if s["name"] != "stack" else idx + s["n"] - 1
        for f in gen:
            if idx == mid:
                cv2.imwrite(f"{PROJ}/out/stills_rough_{VERSION}/shot_{len(edges)}_{s['name']}.jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 90])
            if idx in still_at:
                cv2.imwrite(f"{PROJ}/out/stills_rough_{VERSION}/t{idx / FPS:05.2f}.jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 90])
            enc.stdin.write(f.tobytes()); idx += 1
        print(f"{s['name']:10s} done, total {idx} frames ({idx / FPS:.2f} s)", flush=True)
    enc.stdin.close(); enc.wait()
    with open(f"{PROJ}/out/rough_{VERSION}_edges.txt", "w") as fh:
        for i, nm in edges: fh.write(f"{i / FPS:.3f} {nm}\n")
    print("master", master)

if __name__ == "__main__":
    main()
