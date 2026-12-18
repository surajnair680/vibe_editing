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

if __name__ == "__main__" and not os.environ.get("OPT2B"):
    ims = []
    for i, fn in enumerate([opt1, opt2, opt3, opt4], 1):
        im = fn(); cv2.imwrite(f"{P}/out/stills/meme_opt{i}.png", im)
        pi = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).resize((432, 768)); d = ImageDraw.Draw(pi)
        d.rectangle((0, 0, 150, 50), fill="black"); d.text((12, 6), f"Option {i}", font=ImageFont.truetype(FONT, 32), fill="white")
        ims.append(pi)
    sh = Image.new("RGB", (4 * 442, 768), "white")
    for i, im in enumerate(ims): sh.paste(im, (i * 442, 0))
    sh.save(f"{P}/out/stills/meme_options.jpg", quality=90)

# ---------- option 2, final look: speech bubble on the sunglasses guy, arrows to "You" (girl) and "Me" (old man) ----------
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
CW2, CH2, CY2, CX2, CYp, S2 = 1000, 620, 440, 305, 170, 1.83
def scr(px, py): return ((px - CX2) * S2 + (S.W - CW2) / 2, (py - CYp) * S2 + CY2)   # photo px -> screen px

def bez(p0, p1, p2, n=40):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * np.array(p0) + 2 * (1 - t) * t * np.array(p1) + t ** 2 * np.array(p2)

def draw_arrow(d, p0, p1, p2, w=9):
    pts = [tuple(p) for p in bez(p0, p1, p2)]
    d.line(pts, fill=(20, 20, 20, 255), width=w + 8, joint="curve")
    d.line(pts, fill=(255, 255, 255, 255), width=w, joint="curve")
    tip = np.array(pts[-1]); v = tip - np.array(pts[-5]); v /= np.linalg.norm(v); n = np.array([-v[1], v[0]])
    head = [tuple(tip + v * 6), tuple(tip - v * 34 + n * 22), tuple(tip - v * 34 - n * 22)]
    d.polygon(head, fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=4)

def label(d, text, cx, cy, size=50):
    f = ImageFont.truetype(BOLD, size); w = f.getlength(text) + 52; h = size * 1.55
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h / 2, fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=4)
    d.text((cx, cy), text, font=f, fill=(20, 20, 20, 255), anchor="mm")

def bubble(d, cx, cy, tail_to, lines, size=46):
    """one filled shape (rounded box + curved tail) with a 5 px ink outline, so the tail has no seam"""
    f = ImageFont.truetype(BOLD, size)
    w = max(f.getlength(l) for l in lines) + 90; h = len(lines) * size * 1.25 + 60
    m = Image.new("L", (S.W, S.H), 0); md = ImageDraw.Draw(m)
    md.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h / 2.2, fill=255)
    b0, b1 = (cx - w * 0.02, cy + h / 2 - 20), (cx + w * 0.18, cy + h / 2 - 20)
    side = [tuple(p) for p in bez(b0, (cx + w * 0.02, cy + h / 2 + 40), tail_to, 20)]
    side2 = [tuple(p) for p in bez(tail_to, (cx + w * 0.12, cy + h / 2 + 30), b1, 20)]
    md.polygon(side + side2, fill=255)
    fill = np.array(m) > 127
    ring = cv2.dilate(fill.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))) > 0
    layer = np.zeros((S.H, S.W, 4), np.uint8)
    layer[ring] = (20, 20, 20, 255); layer[fill] = (255, 255, 255, 255)
    im = d._image; im.alpha_composite(Image.fromarray(layer))
    for i, l in enumerate(lines):
        d.text((cx, cy + (i - (len(lines) - 1) / 2) * size * 1.25), l, font=f, fill=(20, 20, 20, 255), anchor="mm")

def overlay(t, show=(1, 1, 1)):
    """screen coordinates (card at x 40..1040, y 440..1060; photo scale 1.83)"""
    im = Image.new("RGBA", (S.W, S.H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if show[1]:   # "You" -> the girl (label in the empty seats on the left, arrow to her face)
        label(d, "You", 150, 905)
        draw_arrow(d, (150, 858), (180, 680), (345, 640))
    if show[2]:   # "Me" -> the old man, bottom right
        label(d, "Me", 870, 540)
        draw_arrow(d, (925, 585), (1015, 600), (970, 700))
    if show[0]:   # the sunglasses guy says it; bubble above his head, tail down to his hair
        bubble(d, 650, 290, (655, 462), ["Eat boring food", "to get shredded"])
    a = np.array(im).astype(np.float32)
    return a[..., 2::-1], a[..., 3:] / 255

def opt2b(t=46.9):
    out = np.empty((S.H, S.W, 3), np.float32); out[:] = S.BG
    m = S.rrect(CW2, CH2, 34); x0 = (S.W - CW2) // 2
    sh = np.zeros((S.H, S.W), np.float32); sh[CY2:CY2 + CH2, x0:x0 + CW2] = m
    out *= 1 - (S.down(cv2.GaussianBlur(sh, (0, 0), 22), 14) * 0.28)[..., None]
    v = view(CX2, CYp, S2, CW2, CH2)
    out[CY2:CY2 + CH2, x0:x0 + CW2] = out[CY2:CY2 + CH2, x0:x0 + CW2] * (1 - m[..., None]) + v * m[..., None]
    rgb, al = overlay(t)
    out = out * (1 - al) + rgb * al
    return S.person_on(out, t)

if __name__ == "__main__" and os.environ.get("OPT2B"):
    cv2.imwrite(f"{P}/out/stills/meme_opt2b.png", opt2b())
