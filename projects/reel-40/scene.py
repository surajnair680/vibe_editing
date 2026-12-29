"""reel-40 frames: python3 scene.py -> out/ stills (1080x1920)"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); W, HT = 1080, 1920
LINES = ["pov: when the anthem", "hits so hard that", "you transform"]
CREAM, EDGE = (255, 249, 205), (40, 28, 12)

def cover(path, x=0.5, y=0.5, zoom=1.0):
    """Fill 1080x1920; x, y = where the crop window sits in the spare space."""
    im = Image.open(f"{H}/assets/photos/{path}").convert("RGB")
    s = max(W / im.width, HT / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    a, b = round((im.width - W) * x), round((im.height - HT) * y)
    return im.crop((a, b, a + W, b + HT))

def caption(im, y0=1175, step=60, size=48.3):
    """y0 = first baseline. Reference: 1175 / 1235 / 1295 at 1080x1920."""
    f = ImageFont.truetype(f"{H}/assets/fonts/NotoSans-ExtraBold.ttf", size)
    sh = Image.new("L", im.size, 0); d = ImageDraw.Draw(sh)
    for i, l in enumerate(LINES): d.text((W/2, y0+i*step), l, font=f, fill=170, anchor="ms", stroke_width=4)
    im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(LINES):
        d.text((W/2, y0+i*step), l, font=f, fill=CREAM, anchor="ms", stroke_width=2, stroke_fill=EDGE)
    return im

def before(y0=1175): return caption(cover("before.jpg", y=0.35), y0)
def after(): return cover("after.jpg", x=1.0, y=0.3, zoom=1.015)  # zoom drops a sliver of the phone at the left edge

if __name__ == "__main__":
    os.makedirs(f"{H}/out", exist_ok=True)
    before().save(f"{H}/out/before_A.png"); before(1480).save(f"{H}/out/before_B.png"); after().save(f"{H}/out/after.png")
    c = Image.new("RGB", (1650, 960), "white")
    for i, n in enumerate(("before_A", "before_B", "after")):
        c.paste(Image.open(f"{H}/out/{n}.png").resize((540, 960), Image.LANCZOS), (i*555, 0))
    c.save(f"{H}/out/stills.png")
