"""Word times on the cut timeline, aligned to his voice (no Scribe on this Mac: no ElevenLabs key).

1. Start from YouTube's auto-caption word times, mapped onto the cut.
2. Voice onsets = 10 ms envelope rises above -36 dB after 30 ms below -38 dB (work/audio/cut.wav).
3. A word snaps to the nearest unused onset from 0.10 s before to 0.25 s after its caption time
   (caption times here run early more often than late).
4. A word with no onset nearby takes its caption time plus the median correction of the snapped
   words within 2 s around it (so it follows the local caption lag, never a chain push).
5. Times stay in order with at least 40 ms between words.
Writes work/cut_words.json as [time, word, how] with how = onset | local.
"""
import json, wave, numpy as np

P = [(4335.915, 4353.182, 0.0), (4353.849, 4356.352, 17.267), (4407.695, 4418.664, 19.770)]
yt = []
for t, x in json.load(open("work/yt_words.json")):
    t /= 1000
    for s, e, o in P:
        if s - 0.05 <= t < e:
            yt.append([t - s + o, x])

a = wave.open("work/audio/cut.wav")
x = np.frombuffer(a.readframes(a.getnframes()), np.int16) / 32768
n = len(x) // 480
db = 20 * np.log10(np.sqrt((x[:n * 480].reshape(n, 480) ** 2).mean(1)) + 1e-9)
onsets = [i / 100 for i in range(3, n) if db[i] > -36 and db[i - 1] <= -36 and (db[i - 3:i] < -38).all()]

used, out = set(), []
for t, w in yt:
    c = [q for q in onsets if -0.10 <= q - t <= 0.25 and q not in used]
    if c:
        q = min(c, key=lambda q: abs(q - t))
        used.add(q)
        out.append([q, w, "onset", t])
    else:
        out.append([None, w, "local", t])
for r in out:
    if r[0] is None:
        near = [o[0] - o[3] for o in out if o[2] == "onset" and abs(o[3] - r[3]) < 2.0]
        r[0] = r[3] + (float(np.median(near)) if near else 0.0)
for i in range(1, len(out)):
    if out[i][0] < out[i - 1][0] + 0.04:
        out[i][0] = out[i - 1][0] + 0.04
json.dump([[round(r[0], 3), r[1], r[2]] for r in out], open("work/cut_words.json", "w"), indent=0)
print(" | ".join(f"{r[0]:.2f} {r[1]}{'*' if r[2] == 'onset' else ''}" for r in out))
print(f"{sum(r[2] == 'onset' for r in out)} of {len(out)} words on a voice onset")
