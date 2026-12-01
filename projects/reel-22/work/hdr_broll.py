"""HDR on his body only, for a B-roll clip (his ask on reel-22: "apply hdr filter so that my muscles look sharp").
Recipe copied from reel-17 (approved on the same kind of shot, pull-ups from behind in gym light):
matte = rembg u2net_human_seg x MediaPipe person classes 1-4 (class 5 grabs rings and bars), holes filled, edge
decontaminated; hdr = L + 0.9 (L - blur 25) + 0.7 (L - blur 6) + 0.35 (L - blur 1.2), saturation x1.08.
Usage: python3 work/hdr_broll.py raw/broll/x.mp4 start dur out.mp4 [k=1.0] [zoom cx cy]  (zoom: punch-in around cx, cy)"""
import subprocess, sys
import numpy as np, cv2
from rembg import new_session, remove
import mediapipe as mp, os
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
src, start, dur, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
K = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
Z, CX, CY = (float(x) for x in sys.argv[6:9]) if len(sys.argv) > 8 else (1.0, 0.5, 0.5)
W, H, FPS = 1080, 1920, 30
N = int(round(dur * FPS))
seg_r = new_session("u2net_human_seg")
seg_mp = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=mpt.BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite")),
    output_confidence_masks=True, running_mode=vision.RunningMode.VIDEO))
K9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)); K25 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))
prev = None
def matte(rgb, i):
    global prev
    al = np.array(remove(rgb, session=seg_r, only_mask=True)).astype(np.float32) / 255
    cm = seg_mp.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)), int(i * 1000 / FPS)).confidence_masks
    person = cv2.resize(sum(cm[c].numpy_view() for c in (1, 2, 3, 4)).astype(np.float32), (W, H))
    if prev is not None: person = 0.75 * person + 0.25 * prev
    prev = person
    pm = cv2.GaussianBlur(cv2.dilate((person > 0.5).astype(np.uint8) * 255, K9), (0, 0), 3).astype(np.float32) / 255
    al = np.clip(al * np.clip(pm * 1.3, 0, 1), 0, 1)
    core = cv2.morphologyEx((al > 0.5).astype(np.uint8), cv2.MORPH_CLOSE, K25)
    ff = core.copy(); m = np.zeros((H + 2, W + 2), np.uint8)
    for seed in [(0, 0), (W - 1, 0), (0, H // 2), (W - 1, H // 2)]:
        if ff[seed[1], seed[0]] == 0: cv2.floodFill(ff, m, seed, 2)
    holes = cv2.GaussianBlur(cv2.dilate((ff == 0).astype(np.float32), np.ones((7, 7), np.uint8)), (0, 0), 1.5)
    al = cv2.GaussianBlur(cv2.erode(np.maximum(al, holes), np.ones((3, 3), np.uint8)), (0, 0), 1.0)
    return al
def decontam(rgb, al):
    inside = (al > 0.5).astype(np.uint8); dist = cv2.distanceTransform(inside, cv2.DIST_L2, 5)
    solid = (dist > 8).astype(np.float32)
    num = cv2.GaussianBlur(rgb.astype(np.float32) * solid[..., None], (0, 0), 7); den = cv2.GaussianBlur(solid, (0, 0), 7)[..., None] + 1e-4
    w = np.where(al > 0.02, np.clip(1 - dist / 8, 0, 1), 0).astype(np.float32)[..., None]
    return rgb.astype(np.float32) * (1 - w) + (num / den) * w
def hdr(rgb, k):
    lab = cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32); L = lab[..., 0]
    big = cv2.GaussianBlur(L, (0, 0), 25); mid = cv2.GaussianBlur(L, (0, 0), 6); fine = cv2.GaussianBlur(L, (0, 0), 1.2)
    lab[..., 0] = np.clip(L + k * 0.9 * (L - big) + k * 0.7 * (L - mid) + k * 0.35 * (L - fine), 0, 255)
    lab[..., 1:] = 128 + (lab[..., 1:] - 128) * (1 + 0.08 * k)
    return cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", src, "-frames:v", str(N), "-vf", (f"crop=iw/{Z}:ih/{Z}:'max(0,min(iw-ow,iw*{CX}-ow/2))':'max(0,min(ih-oh,ih*{CY}-oh/2))',scale={W}:{H}:flags=lanczos,unsharp=5:5:0.35" if Z > 1 else f"scale={W}:{H}"),
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
for i in range(N):
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    rgb = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    al = matte(rgb, i)[..., None]
    o = hdr(decontam(rgb, al[..., 0]), K) * al + rgb.astype(np.float32) * (1 - al)
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print(out, i + 1, "frames")
