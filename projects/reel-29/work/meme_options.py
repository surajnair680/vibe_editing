"""Four ways to show the whisper meme for "agar koi tumhe bolta hai ... don't listen to them" (edit 42.51 .. 47.31).
One still per option -> out/stills/meme_opt{1..4}.png + meme_options.jpg
"""
import os, sys
import cv2, numpy as np
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, P); sys.argv = sys.argv[:1]
import scene as S
from PIL import Image, ImageDraw, ImageFont

# photo: crop off the white caption space, paint out the "savageAF" watermark
raw = cv2.imread(f"{P}/assets/photos/meme_raw.jpg")[256:595, 18:629].copy()
box = raw[18:52, 500:595]
g = cv2.cvtColor(box, cv2.COLOR_BGR2GRAY).astype(np.float32)
txt = (g < cv2.medianBlur(g.astype(np.uint8), 15) - 10).astype(np.uint8)
mask = np.zeros(raw.shape[:2], np.uint8); mask[18:52, 500:595] = cv2.dilate(txt, np.ones((5, 5), np.uint8)) * 255
PHOTO = cv2.inpaint(raw, mask, 5, cv2.INPAINT_TELEA)
cv2.imwrite(f"{P}/assets/photos/meme_clean.png", PHOTO)
PHh, PWw = PHOTO.shape[:2]                      # 339 x 611

FONT = f"{P}/../../.claude/skills/vox-explainer/example/fonts/Inter-600.ttf"
def pill(img, text, cx, cy, size=40):
    """white pill label centred at (cx, cy) on a BGR float image"""
    f = ImageFont.truetype(FONT, size); w = int(f.getlength(text)) + 2 * size // 2 + 8; h = int(size * 1.6)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=(255, 255, 255, 255))
    d.text((w / 2, h / 2), text, font=f, fill=(20, 20, 20, 255), anchor="mm")
    a = np.array(im).astype(np.float32); rgb, al = a[..., 2::-1], a[..., 3:] / 255
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    img[y0:y0 + h, x0:x0 + w] = img[y0:y0 + h, x0:x0 + w] * (1 - al) + rgb * al

def view(cx, cy, s, w, h):
    M = np.float32([[s, 0, w / 2 - cx * s], [0, s, h / 2 - cy * s]])
    return cv2.warpAffine(PHOTO, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)

def card_scene(t, cx, cy, s, labels=()):
    CW, CH, CY0 = 1000, 620, 440                 # card 1000 x 620, bottom at 1060 (clear of his head)
    out = np.empty((S.H, S.W, 3), np.float32); out[:] = S.BG
    m = S.rrect(CW, CH, 34); x0 = (S.W - CW) // 2
    sh = np.zeros((S.H, S.W), np.float32); sh[CY0:CY0 + CH, x0:x0 + CW] = m
    out *= 1 - (S.down(cv2.GaussianBlur(sh, (0, 0), 22), 14) * 0.28)[..., None]
    v = view(cx, cy, s, CW, CH)
    for text, px, py in labels:                  # label positions in photo pixels
        pill(v, text, (px - cx) * s + CW / 2, (py - cy) * s + CH / 2, 42)
    out[CY0:CY0 + CH, x0:x0 + CW] = out[CY0:CY0 + CH, x0:x0 + CW] * (1 - m[..., None]) + v * m[..., None]
    return S.person_on(out, t)

LBL = [("Eat boring food to get shredded", 330, 24), ("You", 200, 300), ("Me", 545, 195)]

def opt1(t=45.0): return card_scene(t, 360, 150, 2.6)                      # push on the whisper
def opt2(t=46.9): return card_scene(t, 305, 170, 1.83, LBL)                # labels, wide
def opt3(t=45.0):                                                           # full screen takeover, blurred fill
    bg = cv2.GaussianBlur(cv2.resize(PHOTO, (S.W, S.H)), (0, 0), 30).astype(np.float32) * 0.55
    v = view(305, 170, S.W / 560, S.W, int(339 * S.W / 560))
    y0 = (S.H - v.shape[0]) // 2 - 80
    bg[y0:y0 + v.shape[0]] = v
    pill(bg, LBL[0][0], 540, y0 - 60, 44)
    return np.clip(bg, 0, 255).astype(np.uint8)
def opt4(t=45.0):                                                           # sticker over his talking head
    k = int(round(S.edit_to_src(t) * S.FPS)); out = S.src_frame(k).astype(np.float32)
    CW, CH, B = 600, 333, 14
    card = np.full((CH + 2 * B, CW + 2 * B, 3), 255, np.float32)
    card[B:B + CH, B:B + CW] = view(305, 170, CW / 611, CW, CH)
    rot = cv2.getRotationMatrix2D((card.shape[1] / 2, card.shape[0] / 2), 4, 1.0)
    big = (card.shape[1] + 80, card.shape[0] + 80); rot[:, 2] += 40
    c = cv2.warpAffine(card, rot, big, flags=cv2.INTER_CUBIC)
    a = cv2.warpAffine(np.ones(card.shape[:2], np.float32), rot, big)
    x0, y0 = (S.W - big[0]) // 2 + 70, 70
    sh = S.down(cv2.GaussianBlur(a, (0, 0), 16), 12) * 0.45
    reg = out[y0:y0 + big[1], x0:x0 + big[0]]
    reg *= 1 - sh[..., None]; reg[:] = reg * (1 - a[..., None]) + c * a[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    ims = []
    for i, fn in enumerate([opt1, opt2, opt3, opt4], 1):
        im = fn(); cv2.imwrite(f"{P}/out/stills/meme_opt{i}.png", im)
        pi = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).resize((432, 768)); d = ImageDraw.Draw(pi)
        d.rectangle((0, 0, 150, 50), fill="black"); d.text((12, 6), f"Option {i}", font=ImageFont.truetype(FONT, 32), fill="white")
        ims.append(pi)
    sh = Image.new("RGB", (4 * 442, 768), "white")
    for i, im in enumerate(ims): sh.paste(im, (i * 442, 0))
    sh.save(f"{P}/out/stills/meme_options.jpg", quality=90)
