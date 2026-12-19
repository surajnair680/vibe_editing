"""reel-29 meme part (edit 42.51 .. 47.31): the whisper photo in the card, a speech bubble on the sunglasses guy,
"You" -> the girl, "Me" -> the old man. Approved look: out/stills/meme_opt2b.png (work/meme_options.py).
Timing: bubble on "agar" (42.65), "You" on "tumhe" (42.95), "Me" on "don't listen to them" (46.6).
"""
import os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import scene as S

P = S.P
T0, T1 = S.SEGS[8]["edit_in"], S.SEGS[9]["edit_in"]          # 42.51 .. 47.31
T_BUB, T_YOU, T_ME = T0 + 0.10, T0 + 0.42, T0 + 4.08
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INK, WHITE = (20, 20, 20, 255), (255, 255, 255, 255)

PHOTO = cv2.imread(f"{P}/assets/photos/meme_clean.png")      # cropped, "savageAF" painted out (meme_options.py)
CW, CH, CY0, PCX, PCY, PS = 1000, 620, 440, 305, 170, 1.83
X0 = (S.W - CW) // 2
M = np.float32([[PS, 0, CW / 2 - PCX * PS], [0, PS, CH / 2 - PCY * PS]])
VIEW = cv2.warpAffine(PHOTO, M, (CW, CH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
CM = S.rrect(CW, CH, 34)
_sh = np.zeros((S.H, S.W), np.float32); _sh[CY0:CY0 + CH, X0:X0 + CW] = CM
SHADOW = S.down(cv2.GaussianBlur(_sh, (0, 0), 22), 14) * 0.28
BASE = np.empty((S.H, S.W, 3), np.float32); BASE[:] = S.BG
BASE *= 1 - SHADOW[..., None]
BASE[CY0:CY0 + CH, X0:X0 + CW] = BASE[CY0:CY0 + CH, X0:X0 + CW] * (1 - CM[..., None]) + VIEW * CM[..., None]

def ease(u): return S.ease(u)

def bez(p0, p1, p2, n=40):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * np.array(p0) + 2 * (1 - t) * t * np.array(p1) + t ** 2 * np.array(p2)

def arrow(d, p0, p1, p2, u, w=9):
    """draws in along its curve as u goes 0 -> 1; the head appears at the moving tip"""
    if u <= 0: return
    pts = bez(p0, p1, p2, 60)[: max(2, int(60 * u))]
    pl = [tuple(p) for p in pts]
    d.line(pl, fill=INK, width=w + 8, joint="curve"); d.line(pl, fill=WHITE, width=w, joint="curve")
    if len(pts) >= 6:
        tip = pts[-1]; v = tip - pts[-5]; v /= np.linalg.norm(v) + 1e-6; n = np.array([-v[1], v[0]])
        d.polygon([tuple(tip + v * 6), tuple(tip - v * 34 + n * 22), tuple(tip - v * 34 - n * 22)], fill=WHITE, outline=INK, width=4)

def pill_layer(text, size=50):
    f = ImageFont.truetype(BOLD, size); w = int(f.getlength(text) + 52); h = int(size * 1.55)
    im = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w + 4, h + 4), h / 2, fill=WHITE, outline=INK, width=4)
    d.text((w / 2 + 4, h / 2 + 4), text, font=f, fill=INK, anchor="mm")
    return im

def bubble_layer(lines, tail_dx, tail_dy, size=46):
    """bubble + tail as one shape with a 5 px ink outline; returns (image, tail tip offset inside the image)"""
    f = ImageFont.truetype(BOLD, size)
    w = max(f.getlength(l) for l in lines) + 90; h = len(lines) * size * 1.25 + 60
    Wd, Hd = int(w + 40), int(h + tail_dy + 60); cx, cy = Wd / 2, 20 + h / 2
    m = Image.new("L", (Wd, Hd), 0); md = ImageDraw.Draw(m)
    md.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h / 2.2, fill=255)
    tip = (cx + tail_dx, cy + tail_dy)
    b0, b1 = (cx - w * 0.02, cy + h / 2 - 20), (cx + w * 0.18, cy + h / 2 - 20)
    side = [tuple(p) for p in bez(b0, (cx + w * 0.02, cy + h / 2 + 40), tip, 20)]
    side2 = [tuple(p) for p in bez(tip, (cx + w * 0.12, cy + h / 2 + 30), b1, 20)]
    md.polygon(side + side2, fill=255)
    fill = np.array(m) > 127
    ring = cv2.dilate(fill.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))) > 0
    layer = np.zeros((Hd, Wd, 4), np.uint8); layer[ring] = INK; layer[fill] = WHITE
    im = Image.fromarray(layer); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        d.text((cx, cy + (i - (len(lines) - 1) / 2) * size * 1.25), l, font=f, fill=INK, anchor="mm")
    return im, tip

BUB, BUB_TIP = bubble_layer(["Eat boring food", "to get shredded"], 5, 172)
BUB_AT = (650 - BUB.width / 2, 290 - 20 - (BUB.height - 172 - 60) / 2)   # same place as the approved still
YOU, ME = pill_layer("You"), pill_layer("Me")

def paste_scaled(canvas, layer, anchor_xy, at_xy, scale, alpha):
    """paste `layer` scaled about its own point anchor_xy so that point lands on at_xy, with opacity alpha"""
    if alpha <= 0: return
    w, h = max(1, int(layer.width * scale)), max(1, int(layer.height * scale))
    l = layer.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        a = np.array(l); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); l = Image.fromarray(a)
    canvas.alpha_composite(l, (int(at_xy[0] - anchor_xy[0] * scale), int(at_xy[1] - anchor_xy[1] * scale)))

def overlay(t):
    im = Image.new("RGBA", (S.W, S.H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # "You": label rises in, then its arrow draws to the girl
    u = ease((t - T_YOU) / 0.35)
    paste_scaled(im, YOU, (YOU.width / 2, YOU.height / 2), (150, 905 + 24 * (1 - u)), 1.0, u)
    arrow(d, (150, 858), (180, 680), (345, 640), ease((t - T_YOU - 0.20) / 0.45))
    # "Me": on "don't listen to them"
    u = ease((t - T_ME) / 0.35)
    paste_scaled(im, ME, (ME.width / 2, ME.height / 2), (870, 540 + 24 * (1 - u)), 1.0, u)
    arrow(d, (925, 585), (1015, 600), (970, 700), ease((t - T_ME - 0.20) / 0.45))
    # bubble grows out of his head (scaled about the tail tip), no overshoot
    u = ease((t - T_BUB) / 0.40)
    tip_screen = (BUB_AT[0] + BUB_TIP[0], BUB_AT[1] + BUB_TIP[1])
    paste_scaled(im, BUB, BUB_TIP, tip_screen, 0.55 + 0.45 * u, u)
    a = np.array(im).astype(np.float32)
    return a[..., 2::-1], a[..., 3:] / 255

def compose_meme(t):
    rgb, al = overlay(t)
    out = BASE * (1 - al) + rgb * al
    return S.person_on(out, t)

def in_range(t): return T0 <= t < T1
