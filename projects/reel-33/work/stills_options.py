"""Mockups of six ways to show 0:48 (A) and 0:55 (B) instead of the glass -> out/stills/options_{A,B}.jpg, opt_A1.png ..."""
import sys, subprocess, cv2, numpy as np; sys.path.insert(0, "work"); import kw
from PIL import Image, ImageDraw, ImageFont
subprocess.run(["node", "tools/seek_render.mjs", "projects/reel-33/mg/options/index.html", "--size", "1080x1920", "--at", "0.5,1.5,2.5,3.5,4.5,5.5", "--dir", "projects/reel-33/out/opt"], cwd="../..", check=True)
F = {"A": (1500, (1457, 1561)), "B": (1790, (1676, 1881))}
ks = {k: [kw.idx(int(m)) for m in np.linspace(r[0], r[1] - 1, 7)] for k, (n, r) in F.items()}
A = kw.grab("work/matte/kw_cut_hair.mp4", {x for v in ks.values() for x in v} | {kw.idx(n) for n, _ in F.values()}); V = kw.grab("work/matte/kw_cut.mp4", {kw.idx(n) for n, _ in F.values()})
f = ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", "Inter:bold"], capture_output=True, text=True).stdout, 44)
for j, k in enumerate("AB"):
    i = kw.idx(F[k][0]); head = float(np.median([kw.head_top(A[x][..., 0]) for x in ks[k]])); c = Image.new("RGB", (3 * 620 + 20, 1170), "white"); d = ImageDraw.Draw(c)
    for m in range(3):
        p = cv2.imread(f"out/opt/t{j * 3 + m + .5:05.1f}.png")[..., ::-1]
        im = Image.fromarray(p if (k, m) == ("B", 1) else kw.compose(p, V[i][..., ::-1], A[i][..., 0], head)); im.save(f"out/stills/opt_{k}{m + 1}.png")
        c.paste(im.resize((600, 1067), Image.LANCZOS), (20 + m * 620, 85)); d.text((24 + m * 620, 18), f"{k}{m + 1}", font=f, fill="black")
    c.save(f"out/stills/options_{k}.jpg", quality=92)
