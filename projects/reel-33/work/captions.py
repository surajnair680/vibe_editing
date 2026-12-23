"""Captions, Roman Hinglish, 2 to 5 words, red key word, each word fades in as it is spoken. Clock: the NEW edit clock (work/cut_plan.json).
where(t) picks the spot per shot: never on his face, beard, mic, physique, or a label.
LINES: first word index | text; one written word per spoken word (checked), * marks the red words, _ keeps two written words as one."""
import json, cv2, numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
LINES = """0|Bro, I just end up
5|gaining *fat*
7|when I am *bulking.*
11|Because tum ek bahut
15|bada *galti* kar rahe ho.
20|Aur yeh same *galti*
24|maine bhi kiya tha
28|jab maine pehli baar
32|*bulk* kiya tha.
35|Main around *1000* *calories*
39|ke surplus pe
42|kha raha tha.
45|So instead of turning
49|into a *Greek* *god,*
53|I turned into *Doraemon.*
57|So how do you
61|make sure you
64|gain more of *muscle*
68|and less of *fat?*
72|*200* *to* *300* *calories*
76|ka surplus
78|is more than enough.
82|And the rate at which
87|you gain weight
90|should be *very* *slow.*
94|*Half* *kg* *to* *1* *kg*
99|is more than enough.
103|If you are gaining
107|more than *1* *kg*
111|of weight every month,
115|you are probably eating
119|*too* *much.*
121|*Muscle* building
123|is a very *slow* process
128|and therefore
130|the rate at which
134|you gain weight
137|should be *slow* as well.
142|Bulking is not an *excuse*
147|to act like a child
152|and tell yourself,
155|aaj toh main
158|*jelly* bhi khaunga,
161|*ice* *cream* bhi khaunga,
165|*cookies* bhi khaunga,
168|*cake* bhi khaunga.
171|You still need
174|to be *disciplined* enough
178|to make sure
181|ki tum utna hi
185|*surplus* kha rahe ho
189|jitna tumhare *muscles*
192|ko zaroorat hai.
195|And also make sure
199|you are *training* *hard*
203|in the gym.
206|Otherwise, your body
209|does not have
212|any reason to use
216|that surplus
218|to build *muscle.*
221|Aur woh surplus jo
225|use nahi hoga,
228|will be stored
231|as *fat.*
233|One great hack
236|that you can use is
241|*measure* your waist
244|every day.
246|Agar every week
249|tumhara *waist*
251|bahut *fast*
253|badh raha hai,
256|that means you are probably
261|gaining too much *fat*
265|and not *muscle.*
268|And in the gym,
272|your *strength*
274|has to go up.
278|I mean, tum caloric
282|*surplus* mein ho.
285|You have more *energy.*
289|You have more *fuel*
293|that your body can
297|use to build *muscle.*
301|Aur agar gym mein
305|tumhara *strength*
307|nahi badh raha hai,
311|that means you are probably
316|not gaining *muscle*
319|and whatever
321|weight you are gaining
325|is mostly *fat.*
328|So keep *bulking,*
331|keep making those *gains*
335|and let's get *jacked.*"""
def words():                                            # every spoken word kept in the edit: (start, end) on the edit clock
    S = json.load(open("work/cut_plan.json"))["segments"]; W = json.load(open("work/words.json")); out = []
    for g in S:
        k = g.get("speed", 1.0)
        for w in W:
            if g["src_in"] <= (w["s"] + w["e"]) / 2 < g["src_out"]: out.append((g["edit_in"] + (w["s"] - g["src_in"]) / k, g["edit_in"] + (w["e"] - g["src_in"]) / k))
    return out
# shot starts (edit clock), look: V = white on video, D = dark on the light graphics. x, y = centre; wide = widest line; two = stack in two lines
SPOTS = [(0, "open"), (1.40, "orange"), (4.133, "cj"), (6.533, "bulk"), (8.933, "split"), (16.467, "chest"), (18.70, "light"), (28.767, "split"), (33.20, "chest"), (33.40, "light"),
         (38.967, "chest"), (41.867, "split"), (45.90, "light"), (51.567, "machine"), (55.40, "light"), (62.233, "waist"), (73.133, "press"), (77.30, "chest"),
         (78.533, "photo"), (81.80, "light"), (88.467, "flex")]
SPOT = {"open": (540, 1060, 72, 960, 0), "orange": (540, 1060, 72, 960, 0), "split": (540, 760, 72, 960, 0), "cj": (540, 790, 72, 960, 0), "bulk": (215, 330, 52, 330, 1), "chest": (540, 1490, 72, 960, 0), "light": (540, 1282, 54, 900, 0),
        "machine": (540, 320, 72, 960, 0), "waist": (862, 505, 52, 400, 1), "press": (600, 1270, 60, 370, 1), "photo": (400, 330, 64, 640, 1), "flex": (540, 1490, 72, 960, 0)}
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
    return out
CAPS = build()
FONT = "work/fonts/Inter-Bold.otf"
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
