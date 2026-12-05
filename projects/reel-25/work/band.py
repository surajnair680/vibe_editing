"""Slim top band for the bulking series (his pick, 2026-12-05): light paper band 200 px tall with "BULKING SERIES"
left and a red "DAY 62" chip right; the reel's frame sits under it, full width, rounded top corners, pushed down 200 px
(its bottom 200 px is cut). apply(rgb uint8 HxWx3) -> rgb. Content coords: screen y = content y + BAND."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, BAND = 1080, 1920, 200
XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; KRED = (224, 16, 42)
def _ground():
    g = np.zeros((H, W, 3), np.float32); g[:] = (226, 226, 225)
    yy, xx = np.mgrid[0:H, 0:W]; dots = ((xx % 18 - 9) ** 2 + (yy % 18 - 9) ** 2) <= 9
    d = (xx * np.cos(np.radians(70)) + yy * np.sin(np.radians(70))); d = d / d.max()
    m = np.interp(d, [0, 0.55, 1], [1, 0.25, 0.6]) * 0.11
    g[dots] = g[dots] * (1 - m[dots, None]) + 17 * m[dots, None]; return g.astype(np.uint8)
def _static():
    bg = Image.fromarray(_ground()).convert('RGBA')
    m = Image.new('L', (W, H - BAND), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W - 1, H - BAND + 63), radius=32, fill=255)
    sh = Image.new('L', (W, H), 0); sh.paste(m.point(lambda x: int(x * 0.35)), (0, BAND - 6)); sh = sh.filter(ImageFilter.GaussianBlur(12))
    bg.alpha_composite(Image.merge('RGBA', (Image.new('L', (W, H), 0),) * 3 + (sh,)))
    d = ImageDraw.Draw(bg); cy = BAND / 2 + 30
    d.text((44, cy), 'BULKING SERIES', font=ImageFont.truetype(XB, 46), fill=(17, 17, 17), anchor='lm')
    f = ImageFont.truetype(XB, 40); tw = d.textlength('DAY 62', font=f); x1 = W - 44
    d.rounded_rectangle((x1 - tw - 44, cy - 34, x1, cy + 34), radius=34, fill=KRED)
    d.text((x1 - 22 - tw / 2, cy), 'DAY 62', font=f, fill='white', anchor='mm')
    return np.array(bg.convert('RGB')), (np.array(m).astype(np.float32) / 255)[..., None]
BG, MASK = _static()
def apply(f):
    out = BG.copy(); c = f[:H - BAND].astype(np.float32)
    out[BAND:] = (c * MASK + out[BAND:].astype(np.float32) * (1 - MASK)).astype(np.uint8)
    return out
