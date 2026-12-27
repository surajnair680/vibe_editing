"""MediaPipe person parts, only the main person. parts(rgb) -> skin+face+hair mask, whole person mask (bool, full size)."""
import cv2, os, numpy as np, mediapipe as mp
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
_s = None
def raw(rgb):
    global _s
    if _s is None: _s = V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(output_confidence_masks=True, base_options=T.BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite"))))
    return [cv2.resize(x.numpy_view().squeeze(), rgb.shape[1::-1]) for x in _s.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb))).confidence_masks]
def parts(rgb, seed=None):
    m = raw(rgb); skin = np.maximum.reduce([m[1], m[2], m[3]]) > .4; whole = (m[1] + m[2] + m[3] + m[4]) > .4
    k, l, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(whole.astype(np.uint8), np.ones((9, 9))))
    if k > 1: j = l[seed[1], seed[0]] if seed and l[seed[1], seed[0]] else 1 + st[1:, 4].argmax(); whole &= l == j; skin &= l == j
    return skin, whole
def head(rgb):
    m = raw(rgb); h = np.maximum(m[1], m[3]) > .5; k, l, st, _ = cv2.connectedComponentsWithStats(h.astype(np.uint8)); x, y, w, hh, _ = st[1 + st[1:, 4].argmax()]; return x, y, x + w, y + hh
