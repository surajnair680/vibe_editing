"""reel-32 rough cut plan -> work/cut_plan.json.
Best (last clean) take of every line; mistakes and retakes dropped. In/out points come from the isolated voice
envelope in 10 ms steps: start in the silence just before the onset (keeping a short inhale), end only after the
word has decayed to the noise floor. Times snap to 1/30 s frames."""
import json, numpy as np, soundfile as sf

FPS = 30
# (first word start, last word end, text) from work/words.json
lines = [
    (8.72, 11.34, "Bro, mujhe lagta hai I am eating a lot, but I am not gaining weight. (take 2)"),
    (12.28, 13.66, "I think it's because of my fast metabolism."),
    (26.60, 35.30, "Ye similar cheez maine r/fitnessIndia mein bhi dekha... Turns out I was just under eating. (take 3)"),
    (36.68, 40.72, "And as you can see, vo sirf 1250 to 1350 calories hi kha raha tha."),
    (77.34, 80.82, "Tumhe lagta hai tum bahut zyada kha rahe ho, par actually tum bahut kam kha rahe ho. (take 3)"),
    (97.44, 100.52, "Track your calories once, tab hoga doodh ka doodh aur paani ka paani. (take 2)"),
    (106.00, 109.76, "Aur jitna bhi tum kha rahe the, uske upar 200 to 300 calories add kar do."),
    (131.86, 135.10, "Add foods that are very dense in calories like peanut butter, oats, etc. (take 3)"),
    (144.54, 147.56, "Check your weight every day and make sure your weekly average goes up."),
    (151.24, 153.08, "Your feelings can lie, but numbers won't."),
]
# index -> (in, out) after looking at the frames around each cut
EXACT = {3: (36.60, 40.97),    # the mic drops after 41.0 (handling noise at 41.0 too)
         4: (77.27, 80.97),    # mic still coming up at 77.17; inhale starts about 77.25
         6: (105.93, 109.93)}  # mic below frame at 105.80; "aur" onset 106.00

v, sr = sf.read("work/audio/iso.wav")
hop = sr // 100
env = 20 * np.log10(np.sqrt(np.convolve(v ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-9)
floor = np.percentile(env, 20)
thr = -48  # speech sits near -10 dB, decayed tails and room below -55
quiet = env < thr
def run_quiet(i, n, step):  # n quiet frames starting at i going in direction step
    idx = [i + k * step for k in range(n)]
    return all(0 <= j < len(quiet) and quiet[j] for j in idx)

snap = lambda t: round(t * FPS) / FPS
segs, t = [], 0.0
for k, (s, e, text) in enumerate(lines):
    i = int(s * 100)
    while i > int((s - 0.6) * 100) and not run_quiet(i, 8, -1):
        i -= 1
    a = max(i / 100 - 0.03, s - 0.6)
    j = int(e * 100)
    while j < int((e + 0.8) * 100) and not run_quiet(j, 12, 1):
        j += 1
    b = min(j / 100 + 0.06, e + 0.8)
    if k in EXACT:
        a, b = EXACT[k]
    a, b = snap(a), snap(b)
    segs.append({"src": "raw/take1.mp4", "src_in": a, "src_out": b, "edit_in": round(t, 5), "text": text})
    t = snap(t + b - a)
json.dump({"fps": FPS, "length": round(t, 5), "segments": segs}, open("work/cut_plan.json", "w"), indent=1)
print(f"floor {floor:.1f} dB")
for s in segs:
    print(f"{s['edit_in']:6.2f}  {s['src_in']:7.2f}-{s['src_out']:7.2f}  {s['text'][:60]}")
print("length", round(t, 2))
