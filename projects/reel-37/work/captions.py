"""reel-37 captions (drawing copied from projects/reel-33/work/captions.py). None while the DM chat is on screen (his note: "I'm literally
reading what is on the screen"); from "Jaise ki" on, on the wall above his hair. Roman Hinglish, red box key words, word by word as spoken.
LINES: first word index | text; * marks the red words."""
import json, cv2, numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
LINES = """24|Jaise ki...
26|You can *die* *earlier*
30|because non-lifters
32|*die* *sooner.*
34|You can have
37|*low* *confidence*
39|because you look like
43|you're *withering* *away*
46|into oblivion.
48|Another alternative is
51|to have *high* *blood* *sugar.*
56|Another alternative is
59|to have *high* *blood* *pressure.*
64|You can be *skinny* *fat.*
69|You can have *bad* *sleep.*
74|You can have a *slow* *brain.*
80|You can have *weak* *bones,*
85|and you can *fall* *easily*
90|when you are old.
94|Agar yeh sab alternatives
98|tumhein accha laga,
101|please try them
104|and let me know
108|how you feel.
111|See you in the next one."""
def words():                                            # every spoken word kept in the edit: (start, end) on the edit clock
    S = json.load(open("work/cut_plan.json"))["segments"]; W = json.load(open("work/words.json")); out = []
    for g in S:
        k = g.get("speed", 1.0)
        for w in W:
            if g["src_in"] <= (w["s"] + w["e"]) / 2 < g["src_out"]: out.append((g["edit_in"] + (w["s"] - g["src_in"]) / k, g["edit_in"] + (w["e"] - g["src_in"]) / k))
    return out
# shot starts (edit clock), look: V = white on video, D = dark on the light graphics. x, y = centre; wide = widest line; two = stack in two lines
SPOTS = [(0, None), (6.833, "wall"), (7.666, "split"), (10.8, "split"), (13.566, "split"), (15.0, "split"), (17.233, "split"), (19.933, "split"), (21.1, "split"), (22.366, "split"), (23.633, "split"), (25.033, "split"), (26.866, "wall"), (32.066, None)]
SPOT = {"wall": (540, 385, 76, 960, 0), "split": (540, 1060, 66, 960, 0)}
CUT = [s for s, _ in SPOTS[1:]]
def where(t): return next(k for s, k in reversed(SPOTS) if t >= s - 1e-3)
def build():
    W = words(); L = [l.split("|") for l in LINES.split("\n")]; out = []
    for i, (a, txt) in enumerate(L):
        a = int(a); b = int(L[i + 1][0]) if i + 1 < len(L) else len(W); T = txt.split(); assert len(T) == b - a, (txt, len(T), b - a)
        s = [W[k][0] for k in range(a, b)]
        c = next((c for c in CUT if s[0] < c <= s[0] + .25), None)                       # a line that starts just before a cut starts on it
        if c: s = [max(x, c) for x in s]
        out.append(dict(s=s, e=W[b - 1][1] + .45, w=[x.strip("*") for x in T], hot=[x.startswith("*") for x in T]))
    for p, q in zip(out, out[1:]): p["e"] = min(p["e"], q["s"][0]) if q["s"][0] - p["e"] > .3 else q["s"][0]
    for c in out: c["e"] = next((k for k in CUT if c["s"][0] < k < c["e"] and k > 7), c["e"])   # a line never hangs over a picture change
    return out
CAPS = build()
FONT = "assets/fonts/Inter-Bold.otf"
@lru_cache(None)
def font(px): return ImageFont.truetype(FONT, px)
@lru_cache(None)
def sprite(txt, px, rgb, dark):                         # premultiplied rgba with a soft shadow (dark footage) or none (light ground)
    f = font(px); tr = -.03 * px; w = sum(f.getlength(c) + tr for c in txt); P = 40
    im = Image.new("RGBA", (int(w) + 2 * P + 4, int(px * 1.5) + 2 * P), rgb + (0,)); d = ImageDraw.Draw(im); x = P
    for c in txt: d.text((x, im.height / 2), c, font=f, fill=rgb + (255,), anchor="lm"); x += f.getlength(c) + tr
    if not dark:
        al = im.getchannel("A"); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        g = np.maximum(np.asarray(al.filter(ImageFilter.GaussianBlur(12)), np.float32) * 1.25, np.asarray(al.filter(ImageFilter.GaussianBlur(4)), np.float32) * .8)
        sh.putalpha(Image.fromarray(g.clip(0, 235).astype(np.uint8))); sh.alpha_composite(im); im = sh
    a = np.asarray(im).astype(np.float32); a = a.copy(); a[..., :3] *= a[..., 3:] / 255; return a, w
@lru_cache(None)
def layout(i, spot):                                    # word -> x, y of its left middle
    cx, cy, px, wide, two = SPOT[spot]; c = CAPS[i]
    while True:
        f = font(px); wd = [sum(f.getlength(ch) - .03 * px for ch in w) for w in c["w"]]; sp = px * .25; n = len(wd)
        tot = lambda a, b: sum(wd[a:b]) + sp * (b - a - 1)
        k = min(range(1, n), key=lambda k: max(tot(0, k), tot(k, n))) if two and n > 1 and tot(0, n) > wide * (1 if spot == "photo" else .8) else n
        rows = [(0, k), (k, n)] if k < n else [(0, n)]
        if max(tot(*r) for r in rows) <= wide: break
        px -= 2
    out = []
    for r, (a, b) in enumerate(rows):
        x = cx - tot(a, b) / 2; y = cy + (r - (len(rows) - 1) / 2) * px * 1.12
        for j in range(a, b): out.append((x, y, px)); x += wd[j] + sp
    return out
def draw(im, t):                                        # im rgb uint8 1080x1920, t = edit time
    spot = where(t); i = next((i for i, c in enumerate(CAPS) if c["s"][0] - 1e-3 <= t < c["e"] - 1e-3), None)
    if spot is None or i is None: return im
    dark = spot == "light"; im = im.copy(); c = CAPS[i]
    Z = list(zip(layout(i, spot), c["w"], c["hot"], c["s"]))
    P = [1 - (1 - float(np.clip((t - s + 1 / 30) / .18, 0, 1))) ** 3 for *_, s in Z]
    if spot == "bulk":                                  # cream wall: black box per line, like the Week labels
        for y in {z[0][1] for z in Z}:
            r = [z for z in Z if z[0][1] == y]; px = r[0][0][2]; q = float(np.clip((t - r[0][3] + 1 / 30) / .18, 0, 1))
            l, e = r[0][0][0] - px * .22, r[-1][0][0] + sum(font(px).getlength(ch) - .03 * px for ch in r[-1][1]) + px * .2
            b = im[int(y - px * .56):int(y + px * .56), int(l):int(e)]; b[:] = (b * (1 - q)).astype(np.uint8)
    if not dark:                                        # on video the key words are white on a red box (red text drowned in red and dark shots)
        for j, ((x, y, px), w, hot, s) in enumerate(Z):
            if not hot or P[j] <= 0: continue
            r = x + sum(font(px).getlength(ch) - .03 * px for ch in w) + px * .14 + 26 * (1 - P[j]); l = x - px * .16 + 26 * (1 - P[j])
            if j and Z[j - 1][2] and Z[j - 1][0][1] == y: l = min(l, x - px * .16)
            y0, y1, x0, x1 = int(y - px * .60), int(y + px * .62), int(l), int(r); q = im[y0:y1, x0:x1]; q[:] = (q * (1 - P[j]) + np.float32([224, 16, 42]) * P[j] + .5).astype(np.uint8)
    for (((x, y, px), w, hot, s), p) in zip(Z, P):
        if p <= 0: continue
        a, _ = sprite(w, px, (224, 16, 42) if hot and dark else (17, 17, 17) if dark else (255, 255, 255), dark or hot)
        X = x - 40 + 26 * (1 - p); Y = y - a.shape[0] / 2; x0, y0 = int(np.floor(X)), int(np.floor(Y)); h, wd = a.shape[0] + 1, a.shape[1] + 1
        g = cv2.warpAffine(a, np.float32([[1, 0, X - x0], [0, 1, Y - y0]]), (wd, h), flags=cv2.INTER_LINEAR) * p
        u0, v0 = max(0, -x0), max(0, -y0); u1, v1 = min(wd, 1080 - x0), min(h, 1920 - y0); q = im[y0 + v0:y0 + v1, x0 + u0:x0 + u1]; g = g[v0:v1, u0:u1]
        q[:] = (q * (1 - g[..., 3:] / 255) + g[..., :3] + .5).clip(0, 255).astype(np.uint8)
    return im
if __name__ == "__main__":
    for i, c in enumerate(CAPS): print(f"{c['s'][0]:6.2f} {c['e']:6.2f} {c['e'] - c['s'][0]:.2f} {where(c['s'][0]):8s}{'->' + where(c['e'] - .02) if where(c['e'] - .02) != where(c['s'][0]) else '':10s} {' '.join(c['w'])}")
