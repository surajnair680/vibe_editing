"""v8 stills (red key words throughout): one frame every 2.5 s of the whole reel (0 to 40.0) plus full-size key moments -> out/stills/."""
import subprocess, glob, shutil, os
from PIL import Image, ImageDraw, ImageFont
KEY = [0.5, 1.5, 4.5, 6.5, 9.6, 11.0, 14.0, 16.6, 17.7, 19.8, 21.0, 21.6]
ts = sorted(set([i * 2.5 for i in range(16)] + [39.9] + KEY)); a = [t for t in ts if t < 22.3]; b = [t for t in ts if t >= 22.3]
for d in ("work/comp/stills", "out/kw_stills"): shutil.rmtree(d, ignore_errors=True)
P = [subprocess.Popen(["python3", "work/comp/comp.py", "stills", *map(str, a)]),
     subprocess.Popen(["python3", "../../.claude/skills/edit-like-kallawaymarketing/kit/compose.py", "kw_plan.json", "--stills", ",".join(f"{t-22.3:.2f}" for t in b), "--dir", "out/kw_stills"])]
assert not any(p.wait() for p in P)
fr = dict(zip(a, sorted(glob.glob("work/comp/stills/*.png")))); fr.update(zip(b, sorted(glob.glob("out/kw_stills/*.png"))))
BAND = Image.open("assets/img/band_78.png")
def get(t): im = Image.open(fr[t]).convert("RGB"); im.paste(BAND, (0, 0), BAND); return im
f = ImageFont.truetype("mg/panel/fonts/" + [x for x in os.listdir("mg/panel/fonts") if x.startswith("Inter")][0], 30)
def sheet(times, cols, w, out):
    h = w * 16 // 9; rows = -(-len(times) // cols); s = Image.new("RGB", (cols * (w + 10) + 10, rows * (h + 50) + 10), "white"); d = ImageDraw.Draw(s)
    for i, t in enumerate(times):
        x, y = 10 + i % cols * (w + 10), 10 + i // cols * (h + 50); s.paste(get(t).resize((w, h), Image.LANCZOS), (x, y)); d.text((x + 4, y + h + 6), f"{int(t // 60)}:{t % 60:04.1f}", fill="black", font=f)
    s.save(out)
sheet([i * 2.5 for i in range(16)] + [39.9], 6, 300, "out/stills/contact_v8.png"); sheet(KEY, 6, 430, "out/stills/keyframes_v8.png")
