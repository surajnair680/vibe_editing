"""Cut him out of a gym frame: rembg u2net_human_seg, gated by MediaPipe's person mask, keep only the biggest
person (drops people in the background). alpha(rgb) -> float32 HxW in 0..1. Cached per frame in work/matte/."""
import os, numpy as np, cv2
from rembg import new_session, remove
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
from PIL import Image
_S = None; _M = None
def _init():
    global _S, _M
    if _S is None:
        _S = new_session('u2net_human_seg')
        _M = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=mpt.BaseOptions(model_asset_path=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite')),
            output_confidence_masks=True))
def alpha(rgb):
    _init(); H, W = rgb.shape[:2]
    small = cv2.resize(rgb, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    m = np.array(remove(Image.fromarray(small), session=_S, only_mask=True)).astype(np.float32) / 255
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
    res = _M.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(small)))
    person = 1 - cv2.resize(res.confidence_masks[0].numpy_view().astype(np.float32), (W, H))
    gate = (person > 0.3).astype(np.uint8)
    gate = cv2.dilate(gate, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
    a = m * gate
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))
    if n > 1:
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(np.float32)
        a = a * keep
    a = cv2.GaussianBlur(a, (0, 0), 1.2)
    return np.clip((a - 0.08) / 0.84, 0, 1)
