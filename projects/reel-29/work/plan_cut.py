"""Cut plan for reel-29: keep the clean-transcript takes (word index ranges from work/words.json),
then set every in/out point from the isolated voice envelope (10 ms steps) so no word is clipped.
  python3 work/plan_cut.py  -> work/cut_plan.json, work/words_full.json, work/parts.json
"""
import json, os
import numpy as np, soundfile as sf

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open(f"{P}/work/words.json"))
W = W if isinstance(W, list) else W["words"]
idx = [i for i, w in enumerate(W) if w["w"].strip()]

# (first word idx, last word idx, label) in the order of the clean transcript
KEEP = [
    (0, 50, "Reddit post + his reason"),
    (51, 51, "So,"),
    (52, 56, "some of you vegetarian guys,"),
    (61, 72, "I feel bad for you ... this guy"),   # v2: cut "you guys are insufferable" (his timeline note)
    (73, 86, "But reality ... boring bland meals"),
    (94, 117, "Soya is amazing ... cooking skills"),
    (140, 156, "recipes + screenshot kar lo"),
    (157, 182, "I ate soya for years ... transformation"),
    (236, 259, "agar koi tumhe bolta hai ... don't listen"),
    (260, 264, "And yes, don't eat this"),
]
FPS = 30
SPEED = 1.25            # v2: whole video at 1.25x (his note)
x, sr = sf.read(f"{P}/work/audio/full_iso.wav")
if x.ndim > 1: x = x.mean(1)
h = sr // 100
n = len(x) // h
env = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
floor = np.percentile(env, 10)
thr = -40.0              # speech sits at -8..-25 dB; breaths and room residue at -45..-60 dB
print(f"noise floor {floor:.1f} dB, threshold {thr:.1f} dB")

def onset(t, limit):
    """walk back from a word start to where the sound (incl. inhale) begins, not past limit"""
    k = int(t * 100)
    while k > int(limit * 100) and env[k - 1] > thr: k -= 1
    return k / 100

def decay(t, limit):
    """walk forward from a word end until the sound has decayed to the floor for 50 ms"""
    k = int(t * 100); quiet = 0
    while k < min(int(limit * 100), n - 1):
        quiet = quiet + 1 if env[k] <= thr else 0
        if quiet >= 5: return (k - 4) / 100
        k += 1
    return k / 100

snap = lambda t: round(round(t * FPS) / FPS, 4)
segs = []
for a, b, label in KEEP:
    s, e = W[a]["s"], W[b]["e"]
    prev_e = max([W[i]["e"] for i in idx if W[i]["e"] <= s] or [0])
    next_s = min([W[i]["s"] for i in idx if W[i]["s"] >= e] or [n / 100])
    i0 = onset(s, (prev_e + s) / 2) - (0.03 if not segs else 0.12)  # hook: 1 frame before the voice; others a breath of air
    o1 = decay(e, (e + next_s) / 2) + 0.10         # let the tail ring out
    i0 = max(i0, prev_e + 0.05, segs[-1]["src_out"] if segs else 0); o1 = min(o1, next_s - 0.05)
    text = " ".join(W[i]["w"] for i in range(a, b + 1) if W[i]["w"].strip())
    segs.append({"src_in": snap(i0), "src_out": snap(o1), "speed": SPEED, "text": text, "label": label})

t = 0
for g in segs:
    g["edit_in"] = round(t, 4); t += (g["src_out"] - g["src_in"]) / g["speed"]
plan = {"fps": FPS, "length": round(t, 4), "segments": segs}
json.dump(plan, open(f"{P}/work/cut_plan.json", "w"), indent=1, ensure_ascii=False)
json.dump([{"w": w["w"], "s": w["s"], "e": w["e"]} for w in W], open(f"{P}/work/words_full.json", "w"), ensure_ascii=False)
json.dump({"parts": ["raw/take1.mp4"], "offsets": [0.0], "length": round(n / 100, 2)}, open(f"{P}/work/parts.json", "w"))
for g in segs: print(f"{g['edit_in']:6.2f}  src {g['src_in']:7.3f}-{g['src_out']:7.3f}  {g['label']}")
print("length", round(t, 2))
