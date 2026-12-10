"""Series band (his pick, 2026-12-10): reel-25's light paper band, 200 px, "BULKING SERIES" left and a red "DAY 67"
chip right, on the whole reel. The edit sits under it full width with square corners (his note: no rounded corners),
pushed down 200 px; its bottom 200 px are cut. Applied as the last pass in beats.join (ffmpeg) and in apply() for stills.
Screen y = content y + BAND."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, BAND, DAY = 1080, 1920, 200, 67
XB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"; KRED = (224, 16, 42)
VER = "1"


def make():
    """work/band/band.png (RGB, W x BAND) and shadow.png (RGBA, W x 40, falls on the top of the video)"""
    d0 = f"{ROOT}/work/band"; os.makedirs(d0, exist_ok=True)
    g = np.zeros((BAND, W, 3), np.float32); g[:] = (226, 226, 225)
    yy, xx = np.mgrid[0:BAND, 0:W]; dots = ((xx % 18 - 9) ** 2 + (yy % 18 - 9) ** 2) <= 9
    dd = xx * np.cos(np.radians(70)) + yy * np.sin(np.radians(70)); dd = dd / dd.max()
    m = np.interp(dd, [0, 0.55, 1], [1, 0.25, 0.6]) * 0.11
    g[dots] = g[dots] * (1 - m[dots, None]) + 17 * m[dots, None]
    im = Image.fromarray(g.astype(np.uint8)); d = ImageDraw.Draw(im); cy = BAND / 2 + 30   # lower half: clear of the Reels top bar
    d.text((44, cy), "BULKING SERIES", font=ImageFont.truetype(XB, 46), fill=(17, 17, 17), anchor="lm")
    f = ImageFont.truetype(XB, 40); t = f"DAY {DAY}"; tw = d.textlength(t, font=f)
    cx = W - 44 - (tw + 44) / 2; hw, hh = (tw + 44) / 2, 34
    d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), radius=hh, fill=KRED)
    d.text((cx, cy), t, font=f, fill="white", anchor="mm")
    im.save(f"{d0}/band.png")
    a = (np.linspace(1, 0, 40) ** 2 * 90).astype(np.uint8)
    sh = np.zeros((40, W, 4), np.uint8); sh[..., 3] = a[:, None]
    Image.fromarray(sh, "RGBA").save(f"{d0}/shadow.png")
    return f"{d0}/band.png", f"{d0}/shadow.png"


def apply(img):
    """BGR 1080x1920 edit frame -> with the band (stills)"""
    b, s = make() if not os.path.exists(f"{ROOT}/work/band/band.png") else (f"{ROOT}/work/band/band.png", f"{ROOT}/work/band/shadow.png")
    out = np.empty_like(img); out[:BAND] = cv2.imread(b); out[BAND:] = img[:H - BAND]
    sh = cv2.imread(s, cv2.IMREAD_UNCHANGED).astype(np.float32); a = sh[..., 3:4] / 255
    out[BAND:BAND + 40] = (out[BAND:BAND + 40] * (1 - a)).astype(np.uint8)
    return out


def ffmpeg_filter(res):
    """filter_complex for beats.join: inputs [0:v] edit, [2:v] band.png, [3:v] shadow.png -> [v]"""
    k = res / 1080; bh = round(BAND * k)
    return (f"[0:v]crop=iw:ih-{bh}:0:0,pad=iw:ih+{bh}:0:{bh}[e];"
            f"[2:v]scale={res}:{bh}[b];[3:v]scale={res}:{round(40 * k)}[s];"
            f"[e][b]overlay=0:0[eb];[eb][s]overlay=0:{bh}[v]")
