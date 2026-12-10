"""Cut-out matte of him from a reaction clip: rembg u2net_human_seg, gated by MediaPipe's person mask.
python3 work/matte.py raw/react1.mp4 work/matte/react1 [t1 t2 ...]   (no times = every frame)
Writes <out>/<frame:05d>.png (8-bit alpha, full 1080x1920)."""
import sys, os, cv2, numpy as np
from rembg import new_session, remove
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

src, out = sys.argv[1], sys.argv[2]
times = [float(t) for t in sys.argv[3:]]
os.makedirs(out, exist_ok=True)
sess = new_session("u2net_human_seg")
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite")),
    output_confidence_masks=True))
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
want = sorted({min(n - 1, round(t * fps)) for t in times}) if times else list(range(n))
i = -1
for f in want:
    while i < f:
        ok, img = cap.read(); i += 1
        if not ok: break
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    a = np.array(remove(rgb, session=sess, only_mask=True)).astype(np.float32) / 255
    res = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    bg = res.confidence_masks[0].numpy_view()          # class 0 = background
    person = cv2.resize(1 - bg, (img.shape[1], img.shape[0]))
    gate = cv2.GaussianBlur(cv2.dilate((person > 0.3).astype(np.float32), np.ones((25, 25))), (31, 31), 0)
    alpha = np.clip(np.maximum(a, person * 0.0) * gate, 0, 1)
    cv2.imwrite(f"{out}/{f:05d}.png", (alpha * 255).astype(np.uint8))
    print(f, flush=True)
