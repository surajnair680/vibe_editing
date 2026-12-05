"""reel-24 cut plan: pieces in raw seconds (raw/src_4225.mp4 starts at source 42:25),
refined from the voice envelope (end after decay to the noise floor, start on the onset / inhale).
Writes work/cut.json. Edit times are snapped to the 25 fps grid."""
import json, wave, numpy as np
from pathlib import Path
W = Path(__file__).resolve().parent
_w = wave.open(str(W / "audio/src_full.wav")); sr = _w.getframerate()
y = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(np.float32) / 32768
hop = sr // 100
env = np.sqrt(np.convolve(y**2, np.ones(hop)/hop, "same"))[::hop]   # 10 ms RMS
def db(t): return 20*np.log10(env[int(round(t*100))] + 1e-9)
# (first word start, last word end, hard limit before, hard limit after, label)
PIECES = [
    (104.98, 108.12, 104.84, 108.14, "I have a whole step on, like, how to stop comparing yourself to others."),
    (108.28, 110.64, 108.27, 111.85, "And I have lots of tools in the book about how to do that,"),
    (111.92, 114.24, 111.0, 114.31, "and I've used them lots myself."),
    (114.32, 114.94, 114.30, 115.00, "So one of them"),
    (117.84, 119.18, 117.10, 119.55, "is turn envy into inspiration."),
    (119.62, 123.10, 119.59, 123.30, "So allow people to really, like, show you what's possible rather than being"),
    (124.64, 127.98, 124.61, 128.10, "in this scarcity mindset where if someone has something that might mean less for you"),
    (128.36, 137.92, 128.31, 138.00, "it's in fact allowing someone else to show you what's possible. So being able to watch your envy... What is it showing me I need to heal more, right, in myself?"),
]
floor = np.percentile(20*np.log10(env + 1e-9), 15)
out, t_edit = [], 0.0
for s, e, lo, hi, label in PIECES:
    a = s
    while a - 0.01 > lo and db(a - 0.01) > floor + 6 and s - a < 0.25: a -= 0.01
    b = e
    while b + 0.01 < hi and db(b) > floor + 6 and b - e < 0.45: b += 0.01
    a, b = round(a - 0.02, 2), round(b + 0.03, 2)
    a, b = max(a, lo), min(b, hi)
    a = round(a * 25) / 25                      # snap to the 25 fps frame grid
    n = round((b - a) * 25)                     # whole frames
    out.append({"src_in": a, "src_out": round(a + n/25, 3), "frames": n, "edit_in": round(t_edit, 3), "text": label})
    t_edit += n / 25
json.dump({"fps": 25, "pieces": out, "duration": round(t_edit, 3)}, open(W / "cut.json", "w"), indent=1)
for p in out: print(f"{p['edit_in']:6.2f}  src {p['src_in']:7.2f}-{p['src_out']:7.2f}  {p['text'][:60]}")
print("total", round(t_edit, 2), "s   floor", round(floor, 1), "dB")
