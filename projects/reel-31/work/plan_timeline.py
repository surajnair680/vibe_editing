"""Write cut_plan.json, parts.json and the joined audio WAV for the timeline page (joined source = flex then train)."""
import json, numpy as np, soundfile as sf, sys
sys.path.insert(0, "work")
from make_cut import CUTS, snap
OFF = {"flex": 0.0, "train": 2061 / 30}          # flex has 2061 frames at 30 fps
LEN = OFF["train"] + 2006 / 30
json.dump({"parts": ["raw/flex.mp4", "raw/train.mp4"], "offsets": [0.0, round(OFF["train"], 4)],
           "length": round(LEN, 4)}, open("work/parts.json", "w"), indent=1)
segs, t = [], 0.0
for clip, a, b, note in CUTS:
    a, b = snap(a), snap(b)
    segs.append({"src_in": round(OFF[clip] + a, 4), "src_out": round(OFF[clip] + b, 4), "text": note, "edit_in": round(t, 4)})
    t += b - a
json.dump({"fps": 30, "length": round(t, 4), "segments": segs}, open("work/cut_plan.json", "w"), indent=1)
sr = 48000
f, _ = sf.read("work/audio/flex_48k.wav"); g, _ = sf.read("work/audio/train_48k.wav")
f, g = f.mean(1), g.mean(1)
n0 = int(round(OFF["train"] * sr)); f = np.pad(f, (0, max(0, n0 - len(f))))[:n0]
sf.write("work/audio/full_iso.wav", np.concatenate([f, g]), sr)
print("edit length", round(t, 2))
