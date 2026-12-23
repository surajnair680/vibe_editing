"""v5: his meme / photo assets. Split = asset raw across the top 760 px, his shot moved down 320 px so his face stays
visible; hard cuts in and out on the words. Times are source word times mapped through the cut plan."""
import json, cv2, numpy as np, subprocess, sys
sys.path.insert(0, "work"); import dm_overlay as dm
# v10: the opening move got 14 frames shorter. Every time in this file (and kw.py, mg/panel) stays on the v9 clock; compose() adds SHIFT.
SHIFT = 14 / 30
S = json.load(open("work/cut_plan_v9.json"))["segments"]
def ed(t):
    for g in S:
        if g["src_in"] <= t < g["src_out"] + 1e-6: return round((g["edit_in"] + (t - g["src_in"]) / g.get("speed", 1.0)) * 30) / 30
    raise ValueError(t)
W = json.load(open("work/words.json"))
def word(txt, near): return ed(min((w for w in W if txt in w["w"]), key=lambda w: abs(w["s"] - near))["s"])
E = lambda i: S[i]["edit_in"]
# v6 note: "appear and disappear too quickly" -> about 2.4 s minimum each; hold over the next line rather than cut away
CJ = word("बड़ा", 7.3); GOD = word("So", 23.24); DORA = word("I", 25.6)
import os; KWD = os.environ.get("KWD", "work/frames/kw")     # the final reads its graphics from near-lossless files
BEATS = [("orange", word("gaining", 2.27), CJ), ("cj", CJ, 7.0), ("shake", 9.4, GOD),
         ("greek", GOD, DORA), ("doraemon_fat", DORA, word("gain", 32.26)),
         ("meal", word("more", 60.12), E(12)), ("kali", word("आज", 102.3), E(15))]
# v7: his clips and photos, full screen (work/broll.py, baked by work/bake_clips.py). Each holds 2.4 s or longer.
def spoken(phrase, after=50.0):                # edit time where this run of words starts
    p = phrase.split()
    for i in range(len(W)):
        if all(q in w["w"] for q, w in zip(p, W[i:i + len(p)])):
            try: t = ed(W[i]["s"])
            except ValueError: continue
            if t >= after: return t
    raise ValueError(phrase)
WAIST, FAT, TAPE = spoken("One great hack"), spoken("अगर every week"), spoken("measure your waist")
PRESS = spoken("And in the gym")
FULL = [("first_bulk", 7.0, 9.4), ("machine", spoken("And also make"), spoken("does not have")), ("waist", WAIST, PRESS),
        ("press", PRESS, spoken("You have more energy")), ("photo", spoken("You have more fuel"), spoken("और अगर gym")),
        ("flex", spoken("So keep bulking"), 999.0)]
WK = [FAT + round((PRESS - FAT) * i / 3 * 30) / 30 for i in range(3)]      # week 2, 3, 4 start here
_cap, _self = {}, {}
def clip(n, i):                                                       # frame i of a baked clip, read in order
    c = _cap.get(n)
    if c is None or i < c[1]: c = _cap[n] = [cv2.VideoCapture(f"work/frames/clip_{n}.mp4"), -1, None]
    while c[1] < i:
        ok, f = c[0].read()
        if not ok: break
        c[1] += 1; c[2] = f
    return cv2.cvtColor(c[2], cv2.COLOR_BGR2RGB)
def first_bulk(u):                                                    # raw photo, full width, slow push toward the belly
    if "fb" not in _self:
        im = cv2.cvtColor(cv2.imread("assets/img/first_bulk.jpg"), cv2.COLOR_BGR2RGB); _self["fb"] = im[:1920]
    z = 1 + .05 * u / 2.4
    return cv2.warpAffine(_self["fb"], np.float32([[z, 0, 700 * (1 - z)], [0, z, 0]]), (1080, 1920), flags=cv2.INTER_CUBIC)
def waist(t):                                                         # lean selfie, tape wraps on "measure", then week 2 to 4
    import broll as b
    k = 1 + sum(t >= x - 1e-4 for x in WK); p = np.clip((t - TAPE) / .6, 0, 1); p = 1 - (1 - p) ** 3
    if k not in _self: _self[k] = b.selfie(k)
    im = _self[k].copy()
    if p > .02: im = b.tape(im, k, p)
    z = 1 + .05 * (t - WAIST) / (PRESS - WAIST)                       # one slow push through the whole beat
    im = cv2.warpAffine(im, np.float32([[z, 0, 540 * (1 - z)], [0, z, 1100 * (1 - z)]]), (1080, 1920), flags=cv2.INTER_CUBIC)
    return im if k == 1 else b.label(im, f"Week {k}")
dm.D_OUT = 1e-3; dm.T_OUT = 7.0 - .5 / 30          # v9 note: the DM stays through the whole CJ shot and leaves on its cut, no fade
IMG = {n: cv2.cvtColor(cv2.imread(f"assets/panels/{n}.png"), cv2.COLOR_BGR2RGB) for n, *_ in BEATS if n != "kali"}
_k = None
def kali(t):                                                          # his clip at its own 10 fps
    global _k
    if _k is None:
        b = subprocess.run(["ffmpeg", "-v", "error", "-i", "raw/kali.mp4", "-vf", "crop=640:450:0:0,scale=1080:760:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        _k = np.frombuffer(b, np.uint8).reshape(-1, 760, 1080, 3)
    return _k[int(t * 10 + 1e-6) % len(_k)]
_kw = {}
def _seq(path, i):                                                    # frame i of a file, cheap when read in order
    c = _kw.get(path)
    if c is None or i < c[1]: c = _kw[path] = [cv2.VideoCapture(path), -1, None]
    if i - c[1] > 60 : c[0].set(cv2.CAP_PROP_POS_FRAMES, i); c[1] = i - 1
    while c[1] < i:
        ok, g = c[0].read(); assert ok, (path, i); c[1] += 1; c[2] = g
    return c[2]
def kallaway(f, n):                                                   # v8: light graphic scene k with him in the strip
    import kw
    k, (a, b) = next((k, r) for k, r in enumerate(kw.SCENES) if r[0] <= n < r[1])
    if k == 3 and ("head", 3) not in _kw:                             # he leans in and out here: follow his head, smoothed, never across the jump cut
        A = kw.grab(kw.GLASS[2], set(range(b - a))); h = np.float32([kw.head_top(A[i][..., 0]) for i in range(b - a)]); s = h.copy()
        for x, y in ((0, 165), (165, b - a)):
            p = np.pad(h[x:y], 24, mode="edge"); g = np.exp(-(np.arange(-24, 25) / 9.0) ** 2 / 2); s[x:y] = np.convolve(p, g / g.sum(), "valid")
        _kw["head", 3] = s
    if ("head", k) not in _kw:
        A = kw.grab(*((kw.GLASS[2], {int(m) - a for m in np.linspace(a, b - 1, 7)}) if k == 3 else ("work/matte/kw_cut_hair.mp4", {kw.idx(int(m)) for m in np.linspace(a, b - 1, 7)})))
        _kw["head", k] = float(np.median([kw.head_top(x[..., 0]) for x in A.values()]))
    if k == 3:                                                        # v11: two glasses, small surplus / huge surplus
        import glasses
        return kw.compose(glasses.draw(_seq(f"{KWD}/s3.mp4", n - a)[..., ::-1], (n - a) / 30), f, _seq(kw.GLASS[2], n - a)[..., 0], float(_kw["head", 3][n - a]))
    if k == 4:                                                        # v11: one surplus, two ways to go
        import fork
        return kw.compose(fork.draw(_seq(f"{KWD}/s4.mp4", n - a)[..., ::-1], (n - a) / 30), f, _seq("work/matte/kw_cut_hair.mp4", kw.idx(n))[..., 0], _kw["head", k])
    return kw.compose(_seq(f"{KWD}/s{k}.mp4", n - a)[..., ::-1], f, _seq("work/matte/kw_cut_hair.mp4", kw.idx(n))[..., 0], _kw["head", k])
def compose(f, t):                                      # v11: everything, then the captions on top (new clock)
    import captions, band                                  # v11: series band, DAY 79
    return band.finish(captions.draw(picture(f, t), t), captions.where(t))
def picture(f, t):
    t += SHIFT
    n = round(t * 30)
    if any(a <= n < b for a, b in ((575, 877), (1016, 1183), (1391, 1561), (1676, 1881), (2468, 2668))): return kallaway(f, n)
    for n, a, b in FULL:
        if a - 1e-4 <= t < b - 1e-4: return waist(t) if n == "waist" else first_bulk(t - a) if n == "first_bulk" else clip(n, round((t - a) * 30))
    for n, a, b in BEATS:
        if a - 1e-4 <= t < b - 1e-4:
            if n == "orange": f = IMG[n]
            else:
                o = np.empty_like(f); o[:760] = kali(t - a) if n == "kali" else IMG[n]; o[760:] = f[440:1600]; f = o
    return dm.compose(f, t, "top" if t < CJ - 1e-4 else "chest")       # on CJ it sits on his vest, clear of his face
def _bubble():
    import broll as b; return b.bubble(IMG["meal"])
IMG["meal"] = _bubble()                        # cloud: "I'm bulking bro"
if __name__ == "__main__":
    print("weeks", WK, "tape", TAPE)
    for b in BEATS + FULL: print("%-13s %6.2f - %6.2f  (%.2f s)" % (b[0], b[1], b[2], b[2] - b[1]))
