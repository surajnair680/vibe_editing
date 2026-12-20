"""DM bubble over the opening line (his note: make it look like someone DM'd him and he is reading it out).
compose(frame_rgb, t, pos) draws work/dm/bubbles_a.png onto a 1080x1920 frame at edit time t.
Entrance: rises 36 px, fades in and settles from 96 % scale over 0.3 s (ease-out cubic) as he says "Bro";
exit: 0.2 s fade ending on the cut. Drawn at sub-pixel positions (warpAffine on premultiplied RGBA)."""
import cv2, numpy as np
T_IN, T_OUT, D_IN, D_OUT = 1.30, 3.63, 0.30, 0.20   # gone by the cut at 3.83 (next shot his head is higher)
W = 960
POS = {"low": 1250, "top": 262}          # top edge of the panel, 1080x1920 frame
_png = cv2.imread(__file__.rsplit("/", 1)[0] + "/dm/bubbles_a.png", cv2.IMREAD_UNCHANGED)
_png = cv2.cvtColor(_png, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
_png[..., :3] *= _png[..., 3:]
ease = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 3
def compose(frame, t, pos="low"):
    if t < T_IN or t > T_OUT + D_OUT: return frame
    k = ease((t - T_IN) / D_IN)
    a = k * (1 - min(max((t - T_OUT) / D_OUT, 0), 1))
    s = W / _png.shape[1] * (0.96 + 0.04 * k)
    h = _png.shape[0] * s
    x0 = (1080 - _png.shape[1] * s) / 2; y0 = POS[pos] + (W / _png.shape[1] * _png.shape[0] - h) / 2 + 36 * (1 - k)
    M = np.float32([[s, 0, x0], [0, s, y0]])
    lay = cv2.warpAffine(_png, M, (1080, 1920), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)) * a
    f = frame.astype(np.float32) / 255
    out = lay[..., :3] + f * (1 - lay[..., 3:])
    return (out * 255 + 0.5).clip(0, 255).astype(np.uint8)
