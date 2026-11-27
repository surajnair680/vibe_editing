# Exact word onsets for the cut (user note: text must appear as he says the word).
# Whisper's word times run early by a varying amount; slide Whisper's speech/silence pattern over the
# 10 ms voice envelope in a +-1.5 s window around each word and keep the best local shift.
import json, wave, numpy as np
ws = json.load(open("work/cut_words.json"))
w = wave.open("work/audio/cut.wav"); sr = w.getframerate(); ch = w.getnchannels()
a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).mean(1) / 32768
hop = sr // 100; n = len(a) // hop
env = 20 * np.log10(np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
voiced = (env > -42).astype(np.float32)
# close tiny gaps inside words (< 60 ms)
for i in range(1, n - 6):
    if not voiced[i] and voiced[i - 1] and voiced[i + 1:i + 7].any(): voiced[i] = 1
wmask = np.zeros(n + 200, np.float32)
for x in ws: wmask[int(x["s"] * 100):int(x["e"] * 100)] = 1
out = []
for x in ws:
    c = int(x["s"] * 100); lo, hi = max(0, c - 150), min(n, c + 150)
    best, bs = 0, -1e9
    for sh in range(-30, 81):                       # Whisper early by up to 0.8 s, late by up to 0.3 s
        seg = wmask[max(0, lo - sh):max(0, hi - sh)]
        if len(seg) != hi - lo: continue
        sc = (seg * (2 * voiced[lo:hi] - 1)).sum()
        if sc > bs: bs, best = sc, sh
    t = x["s"] + best / 100
    # snap to the nearest voiced onset within 120 ms
    k = int(t * 100); cand = [j for j in range(max(1, k - 12), min(n, k + 12)) if voiced[j] and not voiced[j - 1]]
    if cand: t = min(cand, key=lambda j: abs(j - k)) / 100
    out.append({"w": x["w"], "t": round(t, 2), "shift": best / 100})
# keep order monotonic
for i in range(1, len(out)):
    out[i]["t"] = max(out[i]["t"], out[i - 1]["t"] + 0.04)
json.dump(out, open("work/word_onsets.json", "w"), indent=0)
print(" ".join(f"{o['w']}@{o['t']}" for o in out))

# Hand checks (v4): each key word re-transcribed from its start and read on the envelope.
FIX = {("work,", 0.62): 0.55, ("corner,", 5.69): 5.60, ("gets", 14.36): 14.20, ("good", 20.81): 20.74,
       ("face", 33.86): 34.22, ("of", 34.10): 34.40, ("the", 34.24): 34.48, ("work", 34.45): 34.59,
       ("joy", 53.16): 53.38,
       ("no", 36.66): 37.54, ("one", 38.16): 37.72, ("else", 38.28): 37.88, ("is", 38.32): 38.12,
       ("going", 38.56): 38.30, ("to", 38.6): 38.56, ("do", 38.64): 38.66, ("it.", 38.86): 38.92}
for o in out:
    for (wd, t0), t1 in FIX.items():
        if o["w"] == wd and abs(o["t"] - t0) < 0.02: o["t"] = t1
json.dump(out, open("work/word_onsets.json", "w"), indent=0)
