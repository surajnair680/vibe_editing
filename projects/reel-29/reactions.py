"""reel-29 reaction assets laid straight on the normal talking-head video (his note: no cut-out, no circle,
no rounded corners, plain cut in and out, "natural raw feeling"). Both sit top right, clear of his face and hair.
  anime facepalm  on "taste कुछ खास नहीं है"          edit 25.62 .. 27.05
  cooking GIF     on "But all you need is some cooking skills"  edit 27.05 .. 28.83 (recipes start), plays at its own 10 fps, looped
"""
import cv2, numpy as np
from PIL import Image
import scene as S

FACE = (25.62, 27.05)
COOK = (27.05, 28.83)
_face = cv2.imread(f"{S.P}/assets/photos/anime_facepalm.jpg")
FACE_IMG = cv2.resize(_face, (430, 430), interpolation=cv2.INTER_LANCZOS4)
FACE_XY = (1080 - 430 - 50, 70)

_g = Image.open(f"{S.P}/assets/photos/cooking.gif")
COOK_FR, COOK_DUR = [], []
for i in range(_g.n_frames):
    _g.seek(i)
    a = np.array(_g.convert("RGB"))[42:, :, ::-1]                 # top 42 px cut: drops the LiveLeak watermark
    COOK_FR.append(cv2.resize(a, (340, int(round(a.shape[0] * 340 / a.shape[1]))), interpolation=cv2.INTER_LANCZOS4))
    COOK_DUR.append(_g.info.get("duration", 100) / 1000)
COOK_XY = (1080 - 340 - 50, 70)
_cum = np.cumsum(COOK_DUR)

def active(t): return FACE[0] <= t < FACE[1] or COOK[0] <= t < COOK[1]

def overlay(im, t):
    im = im.copy()
    if FACE[0] <= t < FACE[1]:
        x, y = FACE_XY; h, w = FACE_IMG.shape[:2]; im[y:y + h, x:x + w] = FACE_IMG
    elif COOK[0] <= t < COOK[1]:
        k = int(np.searchsorted(_cum, (t - COOK[0]) % _cum[-1], side="right")) % len(COOK_FR)
        fr = COOK_FR[k]; x, y = COOK_XY; h, w = fr.shape[:2]; im[y:y + h, x:x + w] = fr
    return im

# ---- confident guy meme straight over his face on "I think my transformation is quite good" (Before/Now scene) ----
CONF = (40.96, 42.51)                     # 'I' .. the whisper meme cut
CONF_SRC0 = 1.9                           # clip time at CONF[0]: hands on head, grin
CONF_W, CONF_H = 340, 434                 # clip is 502x640, same shape; covers his whole head incl. hair
_conf_cap, _conf_cache = None, {}
def conf_frame(t):
    global _conf_cap
    if _conf_cap is None: _conf_cap = cv2.VideoCapture(f"{S.P}/assets/memes/confident_guy.mp4")
    fps = _conf_cap.get(cv2.CAP_PROP_FPS)
    k = int((CONF_SRC0 + t - CONF[0]) * fps)
    if k not in _conf_cache:
        _conf_cap.set(cv2.CAP_PROP_POS_FRAMES, k); ok, fr = _conf_cap.read()
        _conf_cache[k] = cv2.resize(fr, (CONF_W, CONF_H), interpolation=cv2.INTER_AREA)
    return _conf_cache[k]
def conf_overlay(im, t):
    """centred on where his face sits in the head pop (S.HEAD_AT)"""
    im = im.copy(); fr = conf_frame(t)
    x, y = S.HEAD_AT[0] - CONF_W // 2, 1150
    im[y:y + CONF_H, x:x + CONF_W] = fr; return im
