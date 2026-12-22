"""v8 stills: panel frame + him in the strip for each new graphic, plus the first bulk photo. Needs kw_cut_hair.mp4 and the panel page."""
import sys, subprocess, os, cv2, numpy as np; sys.path.insert(0, "work"); import kw
from PIL import Image, ImageDraw, ImageFont
T = [21.8, 24.2, 28.4, 34.5, 38.2, 49.6, 51.7, 56.5, 60.0, 62.4, 83.9, 88.5]
os.makedirs("out/panel_stills", exist_ok=True)
subprocess.run(["node", "tools/seek_render.mjs", "projects/reel-33/mg/panel/index.html", "--size", "1080x1920", "--at", ",".join(map(str, T)), "--dir", "projects/reel-33/out/panel_stills"], cwd="../..", check=True)
N = [round(t * 30) for t in T]; tops = {s: [kw.idx(n) for n in np.linspace(s[0], s[1] - 1, 7).astype(int)] for s in kw.SCENES}
ks = {kw.idx(n) for n in N}; allk = ks | {k for v in tops.values() for k in v}
V = kw.grab("work/matte/kw_cut.mp4", ks); A = kw.grab("work/matte/kw_cut_hair.mp4", allk)
import glob; P = sorted(glob.glob("out/panel_stills/*.png"), key=os.path.getmtime)[-len(T):]; print(P)
import overlays as o
f = ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", "Inter:bold"], capture_output=True, text=True).stdout, 24)
O = [(8.2, o.first_bulk(1.2))]
for t, n, p in zip(T, N, P):
    sc = next(s for s in kw.SCENES if s[0] <= n < s[1]); head = float(np.median([kw.head_top(A[k][..., 0]) for k in tops[sc]]))
    O.append((t, kw.compose(cv2.imread(p)[..., ::-1], V[kw.idx(n)][..., ::-1], A[kw.idx(n)][..., 0], head)))
c = Image.new("RGB", (5 * 410, 3 * 765), "white"); d = ImageDraw.Draw(c)
for i, (t, im) in enumerate(O):
    im = Image.fromarray(im); im.save(f"out/stills/v8_{t:05.1f}.png"); x, y = i % 5 * 410, i // 5 * 765
    c.paste(im.resize((405, 720), Image.LANCZOS), (x, y + 40)); d.text((x + 6, y + 6), f"{int(t // 60)}:{t % 60:04.1f}", font=f, fill="black")
c.save("out/stills/v8_plan.jpg", quality=93)
