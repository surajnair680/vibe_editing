"""Prepare his v5 assets -> assets/panels/*.png. Panels are 1080x760 (top of the split); orange is full 1080x1920.
Doraemon's head is cut from the picture he sent (nothing redrawn) and laid on the Codex fat statue."""
import cv2, numpy as np, os
os.makedirs("assets/panels", exist_ok=True)
R = lambda p: cv2.imread(p, cv2.IMREAD_COLOR)
W, H = 1080, 760
def fit(im, x0, y0, w):                       # crop at panel aspect, scale up
    h = round(w * H / W); assert y0 + h <= im.shape[0] and x0 + w <= im.shape[1], (y0 + h, im.shape)
    return cv2.resize(im[y0:y0+h, x0:x0+w], (W, H), interpolation=cv2.INTER_LANCZOS4)
def on_backdrop(im, h):                       # statue: scale the top h rows to the panel, continue the plain backdrop sideways
    s = H / h; im = cv2.resize(im[:h], None, fx=s, fy=s, interpolation=cv2.INTER_LANCZOS4)[:H]
    w = im.shape[1]; l = (W - w) // 2; r = W - w - l
    def side(col, n):
        c = cv2.GaussianBlur(np.repeat(np.median(col, axis=1, keepdims=True).astype(np.float32), 3, 1), (1, 201), 60)[:, :1]
        return np.repeat(c, n, 1)
    f = np.concatenate([side(im[:, :12], l), im.astype(np.float32), side(im[:, -12:], r)], 1)
    k = 40; ramp = np.linspace(0, 1, k)[None, :, None]                 # soft seam
    f[:, l:l+k] = f[:, l:l+k] * ramp + f[:, l-1:l] * (1 - ramp)
    f[:, l+w-k:l+w] = f[:, l+w-k:l+w] * ramp[:, ::-1] + f[:, l+w:l+w+1] * (1 - ramp[:, ::-1])
    return f.clip(0, 255).astype(np.uint8)
save = lambda n, im: cv2.imwrite(f"assets/panels/{n}.png", im)
# 1 orange T-shirt: Codex wall/legs, his original photo pasted back in the middle with a feathered edge
tall = cv2.resize(R("work/gen/orange_tall.png"), (1080, 1920), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
src = R("work/gen/orange_canvas.png")[520:1575].astype(np.float32); a = np.ones(src.shape[:2], np.float32)
r = np.linspace(0, 1, 40); a[:40] = r[:, None]; a[-40:] = r[::-1, None]
tall[520:1575] = src * a[..., None] + tall[520:1575] * (1 - a[..., None]); save("orange", tall.clip(0, 255).astype(np.uint8))
save("cj", fit(R("assets/img/cj_hands_on_head.jpg"), 0, 0, 531))
save("shake", fit(R("assets/img/shake_kitchen.jpg"), 60, 0, 1020))
save("meal", fit(R("assets/img/meal_10_meme.jpg"), 134, 142, 472))     # caption above and logo at left are outside the crop
save("greek", on_backdrop(R("assets/img/greek_god.jpg"), 200))
# 2 Doraemon head on the fat statue
from PIL import Image
d = cv2.cvtColor(np.array(Image.open("assets/img/doraemon.png").convert("RGB")), cv2.COLOR_RGB2BGR)
K = 4; D = cv2.resize(d, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
ff = D.copy(); m = np.zeros((D.shape[0] + 2, D.shape[1] + 2), np.uint8)
for p in [(2, 2), (D.shape[1] - 3, 2), (2, 300)]: cv2.floodFill(ff, m, p, 0, (40,)*3, (40,)*3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
alpha = 255 - m[1:-1, 1:-1]
keep = np.zeros_like(alpha)                    # everything above the collar's lower edge
cv2.fillPoly(keep, [np.array([(40, 0), (286, 0), (286, 200), (227, 205), (222, 213), (200, 219), (172, 218), (145, 212), (120, 203),
                              (100, 193), (86, 181), (77, 171), (40, 160)]) * K], 255)
alpha = cv2.GaussianBlur(cv2.erode(cv2.bitwise_and(alpha, keep), np.ones((3, 3), np.uint8)), (0, 0), 1.5).astype(np.float32) / 255
print('head mask share', round(float(alpha.mean()), 3)); assert alpha.mean() > .2
f = R("work/gen/fat_statue.png"); PAD = 90
f = cv2.copyMakeBorder(f, PAD, 0, 0, 0, cv2.BORDER_REPLICATE)
s = 480 / (225 * K); M = np.float32([[s, 0, 575 - 170 * K * s], [0, s, PAD + 395 - 219 * K * s]])
sz = (f.shape[1], f.shape[0])
lay = cv2.warpAffine(D.astype(np.float32) * alpha[..., None], M, sz, flags=cv2.INTER_LINEAR); la = cv2.warpAffine(alpha, M, sz)
sh = cv2.GaussianBlur(np.roll(la, 22, 0), (0, 0), 16) * 0.55           # soft contact shadow on the shoulders
g = f.astype(np.float32) * (1 - sh[..., None]) ; g = g * (1 - la[..., None]) + lay
save("doraemon_fat", on_backdrop(g.clip(0, 255).astype(np.uint8), 1090))
