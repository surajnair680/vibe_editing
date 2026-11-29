"""reel-20 cut plan: picks each line's words, then finds in/out points on the voice envelope.

In point: the quietest 10 ms step in the gap before the first word (after the previous word ends).
Out point: the first step after the last word where the voice has decayed to near the gap floor
and stays there for 80 ms (never inside the next word). Both snapped to the 29.97 fps frame grid.
Writes work/cuts.json.
"""
import json, wave
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
FPS = 30000 / 1001
LINES = [  # (approx start, approx end) in source seconds, from transcript.txt
    ("if_apple", 208.40, 213.92),
    ("we_make", 214.50, 223.76),
    ("heres_how", 250.22, 252.72),
    ("everything", 254.34, 261.72),
    ("just_happen", 269.40, 272.50),
    ("people_dont", 279.16, 281.84),
]

words = json.load(open(HERE / "words.json"))
w = wave.open(str(HERE / "audio/full.wav"))
sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = sr // 100
env = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-6)


def db(t):
    return env[int(round(t * 100))]


def snap(t):
    return round(t * FPS) / FPS


cuts = []
for name, a, b in LINES:
    ws = [wd for wd in words if a - 0.05 <= wd["s"] <= b - 0.05]
    i0, i1 = words.index(ws[0]), words.index(ws[-1])
    prev_end = words[i0 - 1]["e"] if i0 else 0
    next_start = words[i1 + 1]["s"]
    s0, e1 = ws[0]["s"], ws[-1]["e"]
    # in: quietest point in the gap before the line (search the last 0.6 s of the gap)
    lo = max(prev_end, s0 - 0.6)
    steps = np.arange(int(lo * 100), int(s0 * 100) + 1)
    floor_in = env[steps].min()
    # take the latest step within 3 dB of the gap minimum, so we start right before the onset/inhale
    quiet = [k for k in steps if env[k] <= floor_in + 3]
    t_in = quiet[-1] / 100 if quiet else lo
    # out: after the last word, find where the voice falls near the floor of the gap that follows
    gap = np.arange(int(e1 * 100), int(next_start * 100))
    floor_out = env[gap].min() if len(gap) else env[int(e1 * 100)]
    t_out = None
    for k in gap:
        if np.all(env[k:k + 8] <= floor_out + 6):
            t_out = k / 100
            break
    if t_out is None:
        t_out = (e1 + next_start) / 2
    t_out = min(t_out + 0.05, next_start - 0.04)
    c = dict(name=name, text=" ".join(wd["w"] for wd in ws), word_in=s0, word_out=e1,
             gap_before=round(s0 - prev_end, 2), gap_after=round(next_start - e1, 2),
             floor_in=round(float(floor_in), 1), floor_out=round(float(floor_out), 1),
             src_in=round(snap(t_in), 4), src_out=round(snap(t_out), 4))
    c["dur"] = round(c["src_out"] - c["src_in"], 3)
    cuts.append(c)
    print(f"{name:12s} in {c['src_in']:8.3f} (word {s0:7.2f}, gap {c['gap_before']:.2f}, floor {c['floor_in']})"
          f"  out {c['src_out']:8.3f} (word {e1:7.2f}, gap {c['gap_after']:.2f})  dur {c['dur']:.2f}  | {c['text']}")

print("total", round(sum(c["dur"] for c in cuts), 2), "s")
json.dump(cuts, open(HERE / "cuts.json", "w"), indent=1)
