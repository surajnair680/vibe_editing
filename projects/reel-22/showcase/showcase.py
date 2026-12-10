"""reel-22 (reel A) before/after showcase, copied from projects/reel-24/showcase/showcase.py: in the reel-21 layout (projects/reel-21/showcase/build_showcase.jsx), built in code:
light grey paper + vignette, BEFORE (raw cut, no text or effects, sound off) 360x640 at (51, 644) labelled "before",
AFTER (the final, with its sound) 540x960 at (451, 427) labelled "after", 28 px rounded corners, soft shadows,
his line 'DM "Reels" to get started' centred at y 1521.
    python3 showcase/showcase.py still 13.0   |   python3 showcase/showcase.py render
"""
import sys, os, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FF = os.path.expanduser("~/.local/bin/ffmpeg")
ROOT = os.path.dirname(os.path.dirname(P))
INTER = f"{ROOT}/.claude/skills/vox-explainer/example/fonts/Inter-600.ttf"
BEFORE = os.environ.get("BEFORE", os.path.expanduser("~/Downloads/reel-22-A-rough-preview.mp4"))  # plain cut, 540x960, sound off
AFTER = os.environ.get("AFTER", os.path.expanduser("~/Downloads/VID_20261202_231820_911_bsl.mp4"))  # finished edit, with its sound
FPS, DUR = 30, 54.6
LAG = 1  # the edit runs 1 frame (~33 ms) behind the plain cut (audio xcorr): show the cut's first frame twice
INK = (17, 17, 17)

# background: paper + vignette + labels + panel shadows, drawn once
bg = Image.open(f"{P}/showcase/media/showcase_paper.png").convert("RGBA")
bg.alpha_composite(Image.open(f"{P}/showcase/media/showcase_vignette.png"))
PANELS = [(51, 644, 360, 640), (451, 427, 540, 960)]
sh = Image.new("L", bg.size, 0); d = ImageDraw.Draw(sh)
for x, y, w, h in PANELS:
    d.rounded_rectangle((x, y + 10, x + w, y + h + 14), 28, fill=70)
sh = sh.filter(__import__("PIL.ImageFilter", fromlist=["GaussianBlur"]).GaussianBlur(22))
bg.alpha_composite(Image.merge("RGBA", (*[Image.new("L", bg.size, 0)] * 3, sh)))
d = ImageDraw.Draw(bg)
d.text((55, 630), "before", font=ImageFont.truetype(INTER, 52), fill=INK, anchor="ls")
d.text((457, 412), "after", font=ImageFont.truetype(INTER, 60), fill=INK, anchor="ls")
d.text((540, 1521), 'DM "Reels" to get started', font=ImageFont.truetype(INTER, 36), fill=(56, 56, 56), anchor="ms")
BG = cv2.cvtColor(np.array(bg.convert("RGB")), cv2.COLOR_RGB2BGR)


def mask(w, h, r=28):
    m = Image.new("L", (w * 4, h * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), r * 4, fill=255)
    return (np.array(m.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255)[..., None]


MASKS = [mask(w, h) for x, y, w, h in PANELS]


def compose(fb, fa):
    out = BG.astype(np.float32)
    for (x, y, w, h), m, src in zip(PANELS, MASKS, (fb, fa)):
        p = cv2.resize(src, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
        out[y:y + h, x:x + w] = out[y:y + h, x:x + w] * (1 - m) + p * m
    return out.astype(np.uint8)


def frames():
    cb, ca = cv2.VideoCapture(BEFORE), cv2.VideoCapture(AFTER)
    lb = None
    q = []
    for i in range(int(round(DUR * FPS))):
        ok, fb = cb.read()
        if ok:
            q.append(fb); fb = q.pop(0) if len(q) > LAG else q[0]
        lb = fb if ok else lb          # hold the last frame if the raw runs out
        ok, fa = ca.read()
        yield i / FPS, compose(lb, fa)


if __name__ == "__main__":
    if sys.argv[1] == "still":
        T = float(sys.argv[2])
        for t, f in frames():
            if abs(t - T) < 0.5 / FPS:
                cv2.imwrite(f"{P}/showcase/still_{T:g}.jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 92]); break
    else:
        out = f"{P}/out/reel-22-A-before-after.mp4"
        p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920",
                              "-r", "30", "-i", "-", "-i", AFTER, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                              "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy",
                              "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for t, f in frames():
            p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait()
        print("wrote", out)
