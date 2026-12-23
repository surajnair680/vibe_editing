"""v8: light Kallaway scenes. Panel page (mg/panel) + him in the rounded bottom strip, hair popping out (same geometry as the kit's
compose.py: strip x 70-1010, top 1410, scale 0.7, pop-out 60, limit 95). RANGES are edit frames; matte clips hold them back to back."""
import cv2, numpy as np
W, H = 1080, 1920
GLASS = (1391, 1561, "work/matte/g/hair.mp4")      # v11: the two-glass scene starts earlier and has its own matte clip
RANGES = [(575, 877), (1016, 1183), (1457, 1561), (1676, 1881), (2468, 2668)]          # end exclusive
SCENES = [(575, 686), (686, 877), (1016, 1183), (1391, 1561), (1676, 1881), (2468, 2668)]
X0, X1, TOP, R = 70, 1010, 1410, 25; SW = X1 - X0; FW = int(SW * .7); SH = int(1920 * FW / 1080); FX = (SW - FW) // 2
def idx(n):                                            # edit frame -> frame in the matte clips
    k = 0
    for a, b in RANGES:
        if a <= n < b: return k + n - a
        k += b - a
    return None
def grab(path, ks):
    c = cv2.VideoCapture(path); out = {}; i = 0; m = max(ks)
    while i <= m:
        ok, f = c.read()
        if not ok: break
        if i in ks: out[i] = f
        i += 1
    return out
_w = np.zeros((H - TOP, SW), np.uint8); _w = cv2.rectangle(_w, (R, 0), (SW - R, H), 255, -1); _w = cv2.rectangle(_w, (0, R), (SW, H), 255, -1)
for cx in (R, SW - R - 1): _w = cv2.circle(_w, (cx, R), R, 255, -1, cv2.LINE_AA)
WIN = _w[..., None].astype(np.float32) / 255
def head_top(a): r = np.where((a > 128).mean(1) > .03)[0]; return r[0] / a.shape[0] if len(r) else .1
def compose(panel, src, alpha, head, pop=60, lim=95):
    out = panel.astype(np.float32).copy(); oy = int(TOP - pop - head * SH); wh = H - TOP
    sp = cv2.resize(src, (FW, SH), interpolation=cv2.INTER_AREA).astype(np.float32)
    fh = int(1920 * SW / 1080); fill = cv2.resize(cv2.GaussianBlur(cv2.resize(src, (SW // 4, fh // 4), interpolation=cv2.INTER_AREA).astype(np.float32), (0, 0), 6.25), (SW, fh), interpolation=cv2.INTER_CUBIC)
    fy = int(np.clip((TOP - oy) * SW / FW, 0, fill.shape[0] - wh)); c = fill[fy:fy + wh].copy()
    part = sp[TOP - oy:TOP - oy + wh]; ramp = np.clip(np.minimum(np.arange(FW), np.arange(FW)[::-1]) / 40, 0, 1)[None, :, None]
    t = c[:len(part), FX:FX + FW]; t[:] = t * (1 - ramp) + part * ramp
    r = out[TOP:, X0:X1]; r[:] = r * (1 - WIN) + c * WIN
    al = cv2.resize(alpha, (FW, SH)).astype(np.float32)[..., None] / 255; top = max(0, oy)
    ys = np.arange(top, TOP)[:, None, None]; al = al[top - oy:TOP - oy] * np.clip((ys - (TOP - lim)) / 20, 0, 1)
    g = out[top:TOP, X0 + FX:X0 + FX + FW]; g[:] = g * (1 - al) + sp[top - oy:TOP - oy] * al
    return out.clip(0, 255).astype(np.uint8)
