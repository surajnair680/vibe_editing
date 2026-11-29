"""reel-13 sound pass: soft, satisfying SFX on the exact frames (peak of each sound on its event), under his voice.
Sources: Openverse CC0 (assets/sfx/openverse) and earshot renders (assets/sfx/earshot, free, no credit).
Levels are PEAK targets in dBFS after a gentle 9 kHz low-pass (soft, never harsh). Voice sits around -16 to -6 dBFS
peak, so every effect stays 10 to 20 dB below it.
    python3 work/sound/mix_sfx.py   -> work/sound/sfx.wav, work/sound/mix.wav"""
import json, subprocess
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

R = Path(__file__).resolve().parents[2]; SR = 48000; DUR = 55.95
OV, ES = R / "assets/sfx/openverse", R / "assets/sfx/earshot"

def load(p, pitch=0.0):
    a, sr = sf.read(str(p), always_2d=True); a = a.mean(1)
    if sr != SR or pitch:
        import soxr
        a = soxr.resample(a, sr * (2 ** (pitch / 12)), SR)
    return a

LP = butter(4, 9000, "low", fs=SR, output="sos")
def soft(a): return sosfilt(LP, a)

# (event time s, file, peak dBFS, pitch semitones, note)
C = [
 (0.50, OV / "whoosh-04.wav", -26, 0, "hook: you and Toji rise from the bottom (swell peaks as they land)"),
 (2.51, ES / "impact.wav", -23, -2, "'villain': Toji's red glow"),
 (3.10, ES / "card.wav", -29, 0, "shirtless Toji card arrives"),
 (4.90, ES / "marker_stroke.wav", -31, 0, "label: Wide back"),
 (5.65, ES / "marker_stroke.wav", -31, 1, "label: Arms like stone"),
 (7.39, ES / "marker_stroke.wav", -31, -1, "label: V-taper"),
 (8.80, OV / "pop-04.wav", -27, -2, "'Looks fake' box"),
 (14.15, ES / "card.wav", -29, 1, "the three drawings appear"),
 (15.68, ES / "softwhoosh_2.wav", -28, 0, "camera glides to the DNA"),
 (17.35, ES / "softwhoosh_3.wav", -28, 0, "glide to the clock"),
 (18.33, ES / "softwhoosh_1.wav", -28, 0, "glide to the syringe"),
 (22.55, ES / "card.wav", -29, -1, "physique photo card"),
 (28.30, ES / "underline.wav", -31, 0, "'years old' underline"),
 (32.75, OV / "pop-02.wav", -30, 0, "insulin tag"),
 (38.75, ES / "paper.wav", -31, 0, "timeline line draws"),
 (40.45, OV / "pop-03.wav", -29, 0, "Day 60 dot"),
 (42.05, ES / "card.wav", -31, 0, "REC card"),
 (42.22, ES / "rec.wav", -31, 0, "REC shutter"),
 (43.42, ES / "card.wav", -29, 0, "training / food / supplements cards"),
 (45.62, ES / "card.wav", -30, 1, "graph cards"),
 (46.25, ES / "sweep.wav", -31, 2, "green line climbs"),
 (47.15, ES / "sweep.wav", -31, -3, "red line drops"),
 (49.25, ES / "softwhoosh_3.wav", -32, 0, "timeline slides on"),
 (49.30, OV / "pop-02.wav", -30, 1, "'6 months?' tag"),
 (50.27, ES / "softwhoosh_1.wav", -32, 0, "timeline slides on"),
 (50.16, OV / "pop-02.wav", -30, -1, "'1 year?' tag"),
 (51.90, OV / "whoosh-04.wav", -28, 0, "your photo rises in"),
 (52.60, ES / "softwhoosh_2.wav", -28, 0, "photos slide apart, Toji in"),
 (53.36, ES / "impact.wav", -23, -2, "'him': Toji's red glow"),
 (54.45, ES / "rise.wav", -26, 0, "end card: soft rise into the 'this journey' box"),
]
# the 27 count-up: a decelerating run of soft ticks
for i, dt in enumerate([0.0, 0.05, 0.11, 0.18, 0.27, 0.40, 0.60]):
    C.append((27.85 + dt, ES / "tick.wav", -33 - i * 0.6, 0, "27 counts up"))
# timeline thumbnails pop on
for t, pv in [(38.65, 0), (38.93, 1), (39.41, -1), (39.63, 2), (40.01, 0)]:
    C.append((t, ES / "tick.wav", -32, pv, "timeline thumbnail"))
for t in (44.26, 44.80): C.append((t, ES / "tick.wav", -32, 0, "card lights up"))

GAIN = 17.0  # pass 3: pass 1 (21 dB under his voice peak) and pass 2 (+9) were both "too low"; +17 dB total
sfx = np.zeros(int(DUR * SR) + SR)
rows = []
for t, f, pk, pitch, note in sorted(C, key=lambda c: c[0]):
    a = soft(load(f, pitch)); ip = int(np.argmax(np.abs(a)))
    a = a / (np.abs(a).max() + 1e-9) * 10 ** ((pk + GAIN) / 20)
    st = int(round(t * SR)) - ip
    if st < 0: a, st = a[-st:], 0
    sfx[st:st + len(a)] += a[:len(sfx) - st]
    rows.append({"t": t, "file": f.name, "peak_dbfs": pk, "pitch": pitch, "what": note})
sfx = sfx[:int(DUR * SR)]
sfx = 0.7 * np.tanh(sfx / 0.7)   # soft limiter on the effects bus: loud hits round off instead of clipping
sf.write(str(R / "work/sound/sfx.wav"), sfx, SR)
json.dump(rows, open(R / "work/sound/cues.json", "w"), indent=1)

# voice: the cut's audio decoded from the start (never seeked)
vw = R / "work/sound/voice.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(R / "out/reel-13-rough-v2.mp4"), "-vn", "-ac", "1", "-ar", str(SR), str(vw)], check=True)
v, _ = sf.read(str(vw)); v = np.pad(v, (0, max(0, len(sfx) - len(v))))[:len(sfx)]
mix = v + sfx
mix = mix / max(1.0, np.abs(mix).max() / 0.89)
sf.write(str(R / "work/sound/mix.wav"), mix, SR)
print(len(rows), "cues; sfx peak", round(20 * np.log10(np.abs(sfx).max() + 1e-9), 1), "dBFS; voice peak", round(20 * np.log10(np.abs(v).max()), 1))
