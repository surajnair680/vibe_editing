"""Round the corners of bubbles_a.png (reel-33: one incoming bubble)."""
from PIL import Image, ImageDraw
im = Image.open("bubbles_a.png").convert("RGBA")
m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 48, fill=255)
im.putalpha(m); im.save("bubbles_a.png")
