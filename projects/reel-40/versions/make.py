"""Trial versions of reel-40: same photos, same words. Only mirror, font and speed change.
python3 versions/make.py stills | draft | final [v1 v3 ...]   (needs raw/ref.mp4 for the audio)"""
import os, sys, subprocess, re
import numpy as np
from scipy.signal import butter, sosfiltfilt
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R)
from scene import cover, LINES, CREAM, EDGE, W
OUT = f"{R}/out/versions"; os.makedirs(OUT, exist_ok=True)
NOTO, MONT, TYPE, ROUND, ANTON = ("NotoSans-ExtraBold", 551, 60), ("montserrat", 640, 66), ("courier-prime", 660, 62), ("fredoka", 600, 68), ("anton", 500, 74)
# name: mirror, (font, width of line 1, line step), speed
V = {"v1": (True, NOTO, 1.0), "v2": (False, MONT, 1.0), "v3": (False, NOTO, 1.15),
     "v4": (True, TYPE, 1.1), "v5": (False, ROUND, 0.9), "v6": (True, ANTON, 1.2)}

def caption(im, font, width, step, mid=1218):
    p = f"{R}/assets/fonts/{font}.ttf"
    f = ImageFont.truetype(p, 100 * width / ImageFont.truetype(p, 100).getlength(LINES[0]))
    pos = [((W / 2, mid + (i - 1) * step), l) for i, l in enumerate(LINES)]
    sh = Image.new("L", im.size, 0); d = ImageDraw.Draw(sh)
    for q, l in pos: d.text(q, l, font=f, fill=170, anchor="mm", stroke_width=4)
    im = Image.composite(Image.new("RGB", im.size), im, sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(im)
    for q, l in pos: d.text(q, l, font=f, fill=CREAM, anchor="mm", stroke_width=2, stroke_fill=EDGE)
    return im

def frames(n):
    m, (f, w, st), sp = V[n]
    b, a = cover("before.jpg", y=0.35), cover("after.jpg", x=1.0, y=0.3, zoom=1.015)
    if m: b, a = ImageOps.mirror(b), ImageOps.mirror(a)
    caption(b, f, w, st).save(f"{OUT}/{n}_before.png"); a.save(f"{OUT}/{n}_after.png")

def level(args):
    e = subprocess.run(["ffmpeg", "-hide_banner", *args, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])

def drop(path, near):
    """Second at which the bass of the drop hits: the first strong low-band jump within 0.25 s of `near`."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout
    x = sosfiltfilt(butter(4, 150, "low", fs=48000, output="sos"), np.frombuffer(raw, np.float32)); h = 240
    e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)); a = int((near - .12) * 200); b = int((near + .25) * 200)
    return (a + int(np.argmax(e[a:b] > .6 * e[a:b].max()))) / 200

def video(n, final):
    sp = V[n][2]; ref = f"{R}/raw/ref.mp4"
    o = f"{OUT}/reel-40-{n}{'' if final else '-draft'}.mp4"; aud = ["-map", "2:a", "-c:a", "copy"]; src = ref; trim = 0
    if sp != 1:
        src = f"{OUT}/{n}.wav"; rb = f"rubberband=tempo={sp}:channels=together"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ref, "-af", rb, "-c:a", "pcm_f32le", src], check=True)
        trim = drop(src, 6.885 / sp) % (1 / 30)   # shift the music under one frame so the drop starts a frame
        g = level(["-i", ref]) - level(["-i", src])
        aud = ["-map", "2:a", "-af", f"atrim=start={trim:.5f},asetpts=PTS-STARTPTS,volume={g:.2f}dB,alimiter=limit=0.97:level=0", "-c:a", "aac", "-b:a", "256k"]
    cut = round((drop(src, 6.885 / sp) - trim) * 30); tot = int((10.62 / sp - trim) * 30)
    size = "" if final else "scale=540:960,"
    fc = (f"[0:v]trim=end_frame={cut},setpts=PTS-STARTPTS[a];[1:v]trim=end_frame={tot-cut},setpts=PTS-STARTPTS[b];"
          f"[a][b]concat=n=2:v=1,{size}scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]")
    img = lambda k: ["-framerate", "30", "-loop", "1", "-t", "12", "-i", f"{OUT}/{n}_{k}.png"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *img("before"), *img("after"), "-i", src, "-filter_complex", fc, "-map", "[v]", *aud,
        "-c:v", "libx264", "-crf", "12" if final else "24", "-preset", "slow" if final else "veryfast", "-threads", "2", "-r", "30", "-g", "30",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", o], check=True)
    return n, f"cut {cut/30:.3f}s drop {drop(o, 6.885 / sp):.3f}s length {tot/30:.2f}s level {level(['-i', o]):.1f} (ref {level(['-i', ref]):.1f})"

if __name__ == "__main__":
    mode = sys.argv[1]; pick = sys.argv[2:] or list(V)   # e.g. final v1 v3
    for n in V: frames(n)
    if mode == "stills":
        c = Image.new("RGB", (6 * 370, 1380), "white"); d = ImageDraw.Draw(c); f = ImageFont.truetype(f"{R}/assets/fonts/NotoSans-ExtraBold.ttf", 24)
        for i, n in enumerate(V):
            m, ft, sp = V[n]; d.text((i * 370 + 8, 12), f"{n.upper()}  {'mirrored' if m else 'normal'}  {sp:g}x", font=f, fill="black")
            for j, k in enumerate(("before", "after")): c.paste(Image.open(f"{OUT}/{n}_{k}.png").resize((360, 640), Image.LANCZOS), (i * 370, 60 + j * 660))
        c.save(f"{OUT}/stills.png")
    else:
        with ThreadPoolExecutor(2) as ex:
            for r in ex.map(lambda n: video(n, mode == "final"), pick): print(*r)
