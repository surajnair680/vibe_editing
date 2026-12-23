"""reel-32: copied from projects/reel-31/work/band.py, chip DAY 78 (his number). Here the band is laid over the top 200 px and
nothing is pushed down (that would cut his chin): the graphics are fitted under it. python3 work/band.py -> assets/img/band_78.png
Slim top band for the bulking series (his pick on reel-25, 2026-12-05): light paper band 200 px tall with "BULKING SERIES"
left and a red "DAY 74" chip right; the reel's frame sits under it, full width, straight top edge (his reel-31 note), pushed down 200 px
(its bottom 200 px is cut). apply(rgb uint8 HxWx3) -> rgb. Content coords: screen y = content y + BAND."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, BAND = 1080, 1920, 200
DAY = 'DAY 78'
XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; KRED = (224, 16, 42)
def _ground():
    g = np.zeros((H, W, 3), np.float32); g[:] = (226, 226, 225)
    yy, xx = np.mgrid[0:H, 0:W]; dots = ((xx % 18 - 9) ** 2 + (yy % 18 - 9) ** 2) <= 9
    d = (xx * np.cos(np.radians(70)) + yy * np.sin(np.radians(70))); d = d / d.max()
    m = np.interp(d, [0, 0.55, 1], [1, 0.25, 0.6]) * 0.11
    g[dots] = g[dots] * (1 - m[dots, None]) + 17 * m[dots, None]; return g.astype(np.uint8)
def _static():
    bg = Image.fromarray(_ground()).convert('RGBA')
    m = Image.new('L', (W, H - BAND), 0); ImageDraw.Draw(m).rectangle((0, 0, W - 1, H - BAND), fill=255)   # his note: straight edge, no rounded corners
    sh = Image.new('L', (W, H), 0); sh.paste(m.point(lambda x: int(x * 0.35)), (0, BAND - 6)); sh = sh.filter(ImageFilter.GaussianBlur(12))
    bg.alpha_composite(Image.merge('RGBA', (Image.new('L', (W, H), 0),) * 3 + (sh,)))
    d = ImageDraw.Draw(bg); cy = BAND / 2 + 30
    d.text((44, cy), 'BULKING SERIES', font=ImageFont.truetype(XB, 46), fill=(17, 17, 17), anchor='lm')
    nochip = np.array(bg.convert('RGB'))
    _chip(bg, 1.0, 0.0)
    return np.array(bg.convert('RGB')), nochip, (np.array(m).astype(np.float32) / 255)[..., None]
CY = BAND / 2 + 30
def _chip(img, s, glow):
    """red DAY 62 chip, scaled by s about its centre, with a soft red glow (0..1)"""
    f = ImageFont.truetype(XB, int(round(40 * s))); d = ImageDraw.Draw(img)
    tw = ImageDraw.Draw(Image.new('L', (8, 8))).textlength(DAY, font=ImageFont.truetype(XB, 40))
    cx = W - 44 - (tw + 44) / 2; hw, hh = (tw + 44) / 2 * s, 34 * s
    if glow > 0:
        g = Image.new('L', (W, BAND + 60), 0); ImageDraw.Draw(g).rounded_rectangle((cx - hw - 6, CY - hh - 6, cx + hw + 6, CY + hh + 6), radius=hh + 6, fill=int(200 * glow))
        g = g.filter(ImageFilter.GaussianBlur(16)); lay = Image.new('RGBA', (W, BAND + 60), KRED + (0,)); lay.putalpha(g)
        img.alpha_composite(lay, (0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((cx - hw, CY - hh, cx + hw, CY + hh), radius=hh, fill=KRED)
    d.text((cx, CY), DAY, font=f, fill='white', anchor='mm')
BG, NOCHIP, MASK = _static()
POP = None   # time of the pop in the output's own clock (set by the caller)
def _pop(t):
    """scale and glow: up to 1.25 in 0.14 s (ease out), hold 0.2 s, settle back in 0.4 s (smooth, no overshoot)"""
    x = t - POP
    if x < 0 or x > 0.74: return 1.0, 0.0
    if x < 0.14: u = 1 - (1 - x / 0.14) ** 3
    elif x < 0.34: u = 1.0
    else: v = (x - 0.34) / 0.4; u = 1 - v * v * (3 - 2 * v)
    return 1 + 0.25 * u, u
def apply(f, t=None):
    out = BG.copy()
    if POP is not None and t is not None:
        sc, gl = _pop(t)
        if gl > 0:
            im = Image.fromarray(NOCHIP[:BAND + 60].copy()).convert('RGBA'); _chip(im, sc, gl)
            out[:BAND + 60] = np.array(im.convert('RGB'))
    c = f[:H - BAND].astype(np.float32)
    out[BAND:] = (c * MASK + out[BAND:].astype(np.float32) * (1 - MASK)).astype(np.uint8)
    return out


def apply_fit(f, t=None):
    """option B: the whole frame scaled to fit under the band (nothing cut), paper margins left and right"""
    import cv2
    out = BG.copy().astype(np.float32)
    h = H - BAND; w = int(round(W * h / H)); x0 = (W - w) // 2
    c = cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h + 63), radius=32, fill=255)
    m = (np.array(m).astype(np.float32) / 255)[..., None]
    out[BAND:, x0:x0 + w] = c * m + out[BAND:, x0:x0 + w] * (1 - m)
    return out.astype(np.uint8)

if __name__ == "__main__":      # 204 rows, the last 4 transparent, so it scales cleanly to 720 px wide
    b = np.zeros((BAND + 4, W, 4), np.uint8); b[:BAND, :, :3] = BG[:BAND]; b[:BAND, :, 3] = 255; b[BAND:, :, :3] = BG[BAND - 1]
    Image.fromarray(b).save("assets/img/band_78.png")
