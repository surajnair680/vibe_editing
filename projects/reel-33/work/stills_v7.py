import sys, subprocess, numpy as np, cv2; sys.path.insert(0, "work"); import broll as b, os
from PIL import Image, ImageDraw
def fr(name, t):
    f, s, _ = b.CLIPS[name]
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(s + t), "-i", f, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
    return b.crop(cv2.cvtColor(cv2.imdecode(np.frombuffer(r, np.uint8), 1), cv2.COLOR_BGR2RGB), name)
panel = cv2.cvtColor(cv2.imread("assets/panels/meal.png"), cv2.COLOR_BGR2RGB)
r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "31.005", "-i", "out/reel-33-rough-cut.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
me = np.frombuffer(r, np.uint8).reshape(1920, 1080, 3)
raw = {n: fr(n, t) for n, t in (("machine", 0.2), ("press", 3.8), ("flex", 3.0))}
O = [("0:29 bubble", np.vstack([b.bubble(panel), me[440:1600]])), ("0:52 machine", b.grade(raw["machine"])),
     ("1:03 waist", b.tape(b.selfie(1), 1))] + [(f"1:06+ week {k}", b.label(b.tape(b.selfie(k), k), f"Week {k}")) for k in (2, 3, 4)] + \
    [("1:13 press", b.grade(raw["press"])), ("1:19 photo", b.photo()), ("1:29 flex", b.grade(raw["flex"]))]
c = Image.new("RGB", (5 * 410, 2 * 765), "white"); d = ImageDraw.Draw(c); f = b.FONT(24)
for i, (n, im) in enumerate(O):
    Image.fromarray(im).save(f"out/stills/v7_{i+1}.png"); c.paste(Image.fromarray(im).resize((405, 720), Image.LANCZOS), (i % 5 * 410, i // 5 * 765 + 40)); d.text((i % 5 * 410 + 6, i // 5 * 765 + 6), n, font=f, fill="black")
c.save("out/stills/v7_plan.jpg", quality=92)
c = Image.new("RGB", (4 * 500, 700), "white"); d = ImageDraw.Draw(c)
for i, (n, box) in enumerate((("flex", (330, 420, 980, 1240)), ("press", (0, 700, 650, 1520)))):
    for j, im in enumerate((raw[n], b.grade(raw[n]))):
        c.paste(Image.fromarray(im).crop(box).resize((495, 624), Image.LANCZOS), ((i * 2 + j) * 500, 50)); d.text(((i * 2 + j) * 500 + 6, 10), ("Before", "After: HDR on body only")[j], font=b.FONT(26), fill="black")
c.save("out/stills/v7_hdr_before_after.jpg", quality=94)
