"""v5: his meme / photo assets. Split = asset raw across the top 760 px, his shot moved down 320 px so his face stays
visible; hard cuts in and out on the words. Times are source word times mapped through the cut plan."""
import json, cv2, numpy as np, subprocess, sys
sys.path.insert(0, "work"); import dm_overlay as dm
S = json.load(open("work/cut_plan.json"))["segments"]
def ed(t):
    for g in S:
        if g["src_in"] <= t < g["src_out"] + 1e-6: return round((g["edit_in"] + (t - g["src_in"]) / g.get("speed", 1.0)) * 30) / 30
    raise ValueError(t)
W = json.load(open("work/words.json"))
def word(txt, near): return ed(min((w for w in W if txt in w["w"]), key=lambda w: abs(w["s"] - near))["s"])
E = lambda i: S[i]["edit_in"]
# v6 note: "appear and disappear too quickly" -> about 2.4 s minimum each; hold over the next line rather than cut away
CJ = word("बड़ा", 7.3); GOD = word("So", 23.24); DORA = word("I", 25.6)
BEATS = [("orange", word("gaining", 2.27), CJ), ("cj", CJ, word("जब", 13.5)), ("shake", E(4), GOD),
         ("greek", GOD, DORA), ("doraemon_fat", DORA, word("gain", 32.26)),
         ("meal", word("more", 60.12), E(12)), ("kali", word("आज", 102.3), E(15))]
dm.T_OUT = CJ - dm.D_OUT                       # the DM stays as long as the orange T-shirt guy
IMG = {n: cv2.cvtColor(cv2.imread(f"assets/panels/{n}.png"), cv2.COLOR_BGR2RGB) for n, *_ in BEATS if n != "kali"}
_k = None
def kali(t):                                                          # his clip at its own 10 fps
    global _k
    if _k is None:
        b = subprocess.run(["ffmpeg", "-v", "error", "-i", "raw/kali.mp4", "-vf", "crop=640:450:0:0,scale=1080:760:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        _k = np.frombuffer(b, np.uint8).reshape(-1, 760, 1080, 3)
    return _k[int(t * 10 + 1e-6) % len(_k)]
def compose(f, t):
    for n, a, b in BEATS:
        if a - 1e-4 <= t < b - 1e-4:
            if n == "orange": f = IMG[n]
            else:
                o = np.empty_like(f); o[:760] = kali(t - a) if n == "kali" else IMG[n]; o[760:] = f[440:1600]; f = o
    return dm.compose(f, t, "top")
if __name__ == "__main__":
    for b in BEATS: print("%-13s %6.2f - %6.2f  (%.2f s)" % (b[0], b[1], b[2], b[2] - b[1]))
