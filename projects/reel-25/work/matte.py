"""Cut him out of a gym frame, only where it shows: the rows that pop above the graphic panel.
1. rembg u2net_human_seg mask, gated by MediaPipe's person mask (tight, so machine parts next to him drop out),
   biggest person only.
2. Hair and edges refined with closed-form matting (pymatting) on a trimap from that mask, then the foreground
   colours are re-estimated so no gym background halo is left around the hair.
3. Pop-out only when his HEAD (MediaPipe hair + face classes) crosses the panel edge: a lone fist, a bag or a
   handle never floats over the graphic on its own.
cutout(rgb, line) -> (alpha HxW float 0..1, fg HxWx3 float) ; line = source row of the panel's bottom edge."""
import os, numpy as np, cv2
from rembg import new_session, remove
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
from pymatting import estimate_alpha_cf, estimate_foreground_ml
from PIL import Image
_S = None; _M = None
def _init():
    global _S, _M
    if _S is None:
        _S = new_session('u2net_human_seg')
        _M = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=mpt.BaseOptions(model_asset_path=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite')),
            output_confidence_masks=True))
def classes(rgb):
    _init(); H, W = rgb.shape[:2]
    res = _M.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
    c = [cv2.resize(m.numpy_view().astype(np.float32), (W, H)) for m in res.confidence_masks]
    return c   # 0 bg, 1 hair, 2 body skin, 3 face skin, 4 clothes, 5 other
def head_top(rgb):
    c = classes(rgb); head = (c[1] + c[3]) > 0.5
    rows = np.where(head.sum(1) > 12)[0]; return int(rows[0]) if len(rows) else None
def cutout(rgb, line):
    _init(); H, W = rgb.shape[:2]
    line = int(np.clip(line, 0, H))
    z = np.zeros((H, W), np.float32)
    if line <= 4: return z, rgb.astype(np.float32)
    c = classes(rgb)
    head = ((c[1] + c[3]) > 0.5)
    if head[:line].sum() < 1500: return z, rgb.astype(np.float32)          # head not over the panel: no pop-out
    r1 = min(H, line + 60)                                                 # work only on the rows that show
    crop = rgb[:r1]
    small = cv2.resize(rgb, (W // 2, H // 2), interpolation=cv2.INTER_AREA)       # whole frame: needs the context
    m = cv2.resize(np.array(remove(Image.fromarray(small), session=_S, only_mask=True)).astype(np.float32) / 255, (W, H))[:r1]
    core = cv2.erode(((1 - c[0][:r1]) > 0.85).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    m = np.maximum(m, core.astype(np.float32))                                     # MediaPipe fills what rembg missed
    person = (1 - c[0][:r1]) > 0.4
    person = cv2.dilate(person.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    m = m * person
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 0.5).astype(np.uint8))
    if n > 1:
        hl = head[:r1]
        best = max(range(1, n), key=lambda i: ((lab == i) & hl).sum() * 10 + st[i, cv2.CC_STAT_AREA])
        keep = cv2.dilate((lab == best).astype(np.uint8), np.ones((21, 21), np.uint8))
        m = m * keep
    # trimap -> closed-form matte at half size (hair), foreground colours at full size (no halo)
    # wide unknown band only around the hair; skin, shirt and arms keep rembg's sharp edge
    hair = cv2.dilate((c[1][:r1] > 0.3).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))) > 0
    fg_t = cv2.erode((m > 0.9).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
    bg_t = cv2.dilate((m > 0.1).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))) == 0
    tri = np.where(m > 0.5, 1.0, 0.0)
    tri[hair & ~fg_t & ~bg_t] = 0.5
    ys, xs = np.where(tri == 0.5)
    if len(ys) == 0: a = m
    else:
        y0, y1 = max(0, ys.min() - 8), min(r1, ys.max() + 9); x0, x1 = max(0, xs.min() - 8), min(W, xs.max() + 9)
        img = crop[y0:y1, x0:x1].astype(np.float64) / 255; t = tri[y0:y1, x0:x1]
        hs = (max(8, (x1 - x0) // 2), max(8, (y1 - y0) // 2))
        th = cv2.resize(t, hs, interpolation=cv2.INTER_NEAREST)
        if (th == 1).any() and (th == 0).any():
            ah = estimate_alpha_cf(cv2.resize(img, hs, interpolation=cv2.INTER_AREA), th)
        else: ah = cv2.resize(m[y0:y1, x0:x1].astype(np.float64), hs)
        a = tri.copy(); sub = cv2.resize(ah, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
        a[y0:y1, x0:x1] = np.where(t == 0.5, sub, t)
    a = np.clip(a, 0, 1).astype(np.float32)
    soft = cv2.GaussianBlur(np.where(m > 0.5, 1.0, 0.0).astype(np.float32), (0, 0), 1.0)   # 1 px soft edge off the hair
    a = np.where(tri == 0.5, a, soft)
    hsv = cv2.cvtColor(crop, cv2.COLOR_RGB2HSV)                  # the machine's yellow hazard stripes never belong to him
    yel = (hsv[..., 0] >= 18) & (hsv[..., 0] <= 34) & (hsv[..., 1] > 110) & (hsv[..., 2] > 90)
    a[(cv2.dilate(yel.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & (c[1][:r1] < 0.6)] = 0
    a[a < 0.04] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.25).astype(np.uint8))   # drop loose islands
    if n > 2:
        hl = head[:r1]
        best = max(range(1, n), key=lambda i: ((lab == i) & hl).sum() * 10 + st[i, cv2.CC_STAT_AREA])
        a = a * (cv2.dilate((lab == best).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)
    F = estimate_foreground_ml(crop.astype(np.float64) / 255, a.astype(np.float64)) * 255
    A = z.copy(); A[:r1] = a
    Fo = rgb.astype(np.float32).copy(); Fo[:r1] = F
    return A, Fo
