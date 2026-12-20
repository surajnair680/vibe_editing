"""Round the corners of bubbles_a/b.png and make bubbles_pair.png (a review image)."""
from PIL import Image, ImageDraw
ims = []
for k in "1ab":
    im = Image.open(f"bubbles_{k}.png").convert("RGBA")
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 48, fill=255)
    im.putalpha(m); im.save(f"bubbles_{k}.png"); ims.append(im)
_, a, b = ims
c = Image.new("RGBA", (1170 * 2 + 60, b.height + 40), (235, 235, 235, 255)); c.alpha_composite(a, (0, 20)); c.alpha_composite(b, (1230, 20))
c.convert("RGB").resize((c.width // 2, c.height // 2), Image.LANCZOS).save("bubbles_pair.png")
Image.open("bubbles_b.png").crop((0, 200, 500, 560)).save("scrib_zoom.png")
