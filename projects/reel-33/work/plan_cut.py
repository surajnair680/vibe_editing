"""Rough cut plan for reel-33 -> work/cut_plan.json.
Keeps one take of every line; drops the "1 kg of fat" slip (0:56), the two early "not an excuse" tries (1:19, 1:35)
and the second sign-off (3:03, mic drops mid-word). In/out points from the isolated voice envelope (10 ms steps): start just before the
onset (or on a short inhale), end once the word has decayed to the noise floor. Times snap to 1/30 s frames."""
import json, numpy as np, soundfile as sf
FPS = 30
v, sr = sf.read("work/audio/voice.wav")
hop = sr // 100
env = np.array([np.sqrt(np.mean(v[i:i+hop]**2)) for i in range(0, len(v)-hop, hop)])
db = 20*np.log10(env+1e-9)
floor = np.percentile(db, 10)
thr = -50.0   # gaps between lines sit at -60 to -75 dB in the isolated voice
# (first word start, last word end, text) from words.json; merged where lines run on
keep = [(1.34, 3.72), (6.34, 8.38), (11.82, 15.06), (18.62, 21.14), (23.24, 26.64), (31.08, 34.28),
        (37.44, 40.86), (44.82, 47.64), (50.86, 53.28), (59.46, 64.78), (68.72, 74.00), (99.44, 106.88),
        (112.06, 117.40), (122.12, 129.64), (132.36, 135.42), (139.34, 150.46), (157.74, 175.14),
        (177.60, 181.78)]  # first sign-off: the second one has the mic dropping before "jacked" ends
snap = lambda t: round(t*FPS)/FPS
def onset(t):
    i = int(t*100)
    while i > 0 and db[i-1] > thr: i -= 1          # walk back over the soft start
    return max(0, i/100 - 0.06)
def offset(t):
    i = int(t*100)
    while i < len(db)-1 and db[i] > thr: i += 1     # walk on through the decay
    # require 150 ms below threshold
    while i < len(db)-15 and (db[i:i+15] > thr).any(): i += 1
    return min(i/100 + 0.08, t + 0.6)               # never run on into handling noise
def split_pauses(a, b, gap=0.45, keep_gap=0.25):
    """Inside a kept range, shorten silent runs longer than `gap` to about `keep_gap`."""
    out, cur = [], a
    i, end = int(a*100), int(b*100)
    while i < end:
        if db[i] <= thr:
            j = i
            while j < end and db[j] <= thr: j += 1
            if (j - i)/100 > gap:
                out.append((cur, snap(i/100 + keep_gap*0.6)))
                cur = snap(j/100 - keep_gap*0.4)
            i = j
        else: i += 1
    out.append((cur, b)); return out
segs, t = [], 0.0
MOVE_END, MOVE_SPEED = 1.2, 3.0   # v10 note: 3x and right up to his first word (v4 1.5x, v3 1.25x)
OPEN_AT = 0.0   # his note: the opening camera move toward his face (0.0 to 1.0 s) is the visual hook, keep it
for k, (s, e) in enumerate(keep):
    parts = split_pauses(snap(onset(s)), snap(offset(e)))
    if k == 0: parts[0] = (OPEN_AT, parts[0][1])   # silent lead-in kept whole, never pause-trimmed
    if k == 0:   # v3 note: camera move quicker (v3 1.25x, v4 1.5x) (it settles by 1.0 s)
        parts = [(OPEN_AT, MOVE_END, MOVE_SPEED), (MOVE_END, parts[0][1])] + parts[1:]
    for pc in parts:
        a, b = pc[0], pc[1]; sp = pc[2] if len(pc) > 2 else 1.0
        segs.append({"src_in": a, "src_out": b, "edit_in": round(t, 4), **({"speed": sp} if sp != 1.0 else {})})
        t = snap(t + (b - a) / sp)
print(f"floor {floor:.1f} dB, length {t:.2f} s")
for g in segs: print(g)
json.dump({"fps": FPS, "length": t, "segments": segs}, open("work/cut_plan.json", "w"), indent=1)
