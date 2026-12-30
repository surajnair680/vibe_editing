"""reel-22 sound pass (his ask on draft v6: "add sound effects, music not yet"): soft, satisfying effects on the exact
frames, under his voice, in episode 0's materials and levels (reel-13 work/sound/mix_sfx.py).
Sources: Openverse CC0 whooshes and pops copied from episode 0 (assets/sfx/openverse/orig, credits in CREDITS.md) and
earshot catalogue sounds built from recordings (assets/sfx/earshot, free, no credit; `earshot make --sound <id>`).
Levels are PEAK targets in dBFS before GAIN, after a gentle 9 kHz low-pass; GAIN 17 is where episode 0 ended
("too low" at +0 and +9). Long sounds are cut to a window around their peak with short fades.
    python3 work/sound/mix_sfx.py   -> work/sound/sfx.wav, work/sound/mix.wav, work/sound/cues.json"""
import json, subprocess
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

R = Path(__file__).resolve().parents[2]; SR = 48000; DUR = 65.5
OV, ES = R / "assets/sfx/openverse/orig", R / "assets/sfx/earshot"

def load(p, pitch=0.0, pre=0.6, post=0.9):
    if p.suffix == ".mp3":
        a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                         capture_output=True).stdout, np.float32).astype(float); sr = SR
    else:
        a, sr = sf.read(str(p), always_2d=True); a = a.mean(1)
    if sr != SR or pitch:
        import soxr
        a = soxr.resample(a, sr * (2 ** (pitch / 12)), SR)
    ip = int(np.argmax(np.abs(a))); s0, s1 = max(0, ip - int(pre * SR)), min(len(a), ip + int(post * SR))
    a = a[s0:s1].copy(); f = int(0.02 * SR)
    if s0 > 0: a[:f] *= np.linspace(0, 1, f)
    if s1 < len(a) + s0: a[-f:] *= np.linspace(1, 0, f)
    return a

LP = butter(4, 9000, "low", fs=SR, output="sos")
def soft(a): return sosfilt(LP, a)

W = lambda n: OV / f"whoosh-0{n}.mp3"; P = lambda n: OV / f"pop-0{n}.mp3"
PAGE, MARK, BOOM = ES / "next_page.wav", ES / "marker_whiteboard.wav", ES / "boom_heavy.wav"
AIRY, RUST, SWOOSH, TICK = ES / "whoosh_airy.wav", ES / "cloth_rustle.wav", ES / "send_swoosh.wav", ES / "tick_wood.wav"
SWELL, REV, ON, OFF, CHIME = ES / "swell_air.wav", ES / "cymbal_reverse.wav", ES / "toggle_rocker_on.wav", ES / "toggle_rocker_off.wav", ES / "success_rise.wav"

# (event time s on the edit, file, peak dBFS, pitch semitones, note); times from mg/panel/index.html (draft v6)
C = [
 (0.90, W(4), -26, 0, "hook: flex and eating cards rise from the bottom and land"),
 (3.55, SWOOSH, -29, 0, "cards out, the four steps in"),
 (3.80, PAGE, -31, 0, "pills land"),
 (4.95, P(2), -28, 0, "Surplus lights up + 'I'm here'"),
 (6.35, W(2), -28, 1, "hook B: flex card rises, steps land"),
 (8.60, P(3), -29, -1, "steps 1 and 2 grey out, 'skipped?'"),
 (11.67, BOOM, -27, 0, "'the opposite' (full-screen punch word)"),
 (12.35, RUST, -31, 0, "hook C: Day 1 line draws"),
 (12.30, PAGE, -32, 1, "Day 60 card"),
 (14.35, AIRY, -29, 0, "camera slides back to the dip, eating card"),
 (15.06, MARK, -28, 0, "red cross over the eating card"),
 (17.30, W(3), -27, 0, "Episode 1 card: you and Toji rise"),
 (18.60, BOOM, -26, -2, "Toji's red glow ('anime villain')"),
 (19.80, PAGE, -30, 0, "step 1: cut photo"),
 (21.30, MARK, -30, 2, "'as lean as possible' tag and leader line"),
 (22.60, W(1), -28, 0, "cut to the pull-ups"),
 (24.55, PAGE, -30, -1, "ripped and fat bodies"),
 (25.50, ON, -27, 0, "green tick under the ripped body"),
 (25.62, OFF, -27, 0, "red cross under the fat body"),
 (26.50, PAGE, -31, 0, "cut photo + dial"),
 (28.30, SWELL, -33, 0, "dial needle swings to High"),
 (31.00, PAGE, -31, 1, "jars"),
 (33.35, P(4), -29, 0, "Muscle / Fat tags"),
 (34.70, PAGE, -30, 0, "step 2: big 2"),
 (36.42, W(4), -29, -1, "cut to the white vest flex"),
 (38.60, PAGE, -31, 0, "calorie bars"),
 (40.85, PAGE, -30, -1, "step 3: scale"),
 (42.00, SWOOSH, -29, 1, "eating card slides in"),
 (44.12, RUST, -31, 0, "eating goes full screen"),
 (45.15, PAGE, -30, 0, "fuel scene: press card + gauge"),
 (46.30, SWELL, -32, 2, "fuel needle climbs to F"),
 (47.60, AIRY, -29, 0, "cut to the chest fly"),
 (49.70, PAGE, -30, 0, "lift graph"),
 (50.20, RUST, -32, 1, "lift line draws"),
 (51.85, SWOOSH, -29, 0, "graph shrinks, measuring and weigh-in cards in"),
 (54.75, CHIME, -32, 0, "three green arrows up ('go up too')"),
 (55.85, PAGE, -30, 0, "step 4: months chart"),
 (56.60, RUST, -32, -1, "body fat line draws"),
 (57.85, P(2), -29, -1, "'mini cut' tag"),
 (60.10, SWOOSH, -29, -1, "loop arrow + the line climbs back into surplus"),
 (60.12, P(3), -30, 1, "'surplus' tag"),
 (61.85, W(2), -29, -2, "your photo full screen (parallax)"),
 (63.40, REV, -28, 0, "photo shrinks into the end card, Toji rises: soft swell into 'this journey'"),
 (64.35, P(1), -30, 0, "'Episode 2 next'"),
]

GAIN = 17.0
sfx = np.zeros(int(DUR * SR) + SR)
rows = []
for t, f, pk, pitch, note in sorted(C, key=lambda c: c[0]):
    a = soft(load(f, pitch, pre=1.2 if f == REV else 0.6, post=0.4 if f == REV else 0.9)); ip = int(np.argmax(np.abs(a)))
    if f == PAGE: pk -= 3   # earshot critique: too many salient hits; the repeated card sounds sit 3 dB lower than reveals
    a = a / (np.abs(a).max() + 1e-9) * 10 ** ((pk + GAIN) / 20)
    st = int(round(t * SR)) - ip
    if st < 0: a, st = a[-st:], 0
    sfx[st:st + len(a)] += a[:len(sfx) - st]
    rows.append({"t": t, "file": f.name, "peak_dbfs": pk, "pitch": pitch, "what": note})
sfx = sfx[:int(DUR * SR)]
sfx = 0.7 * np.tanh(sfx / 0.7)   # soft limiter on the effects bus
sf.write(str(R / "work/sound/sfx.wav"), sfx, SR)
json.dump(rows, open(R / "work/sound/cues.json", "w"), indent=1)

v, _ = sf.read(str(R / "work/audio/rough_v1.wav"))   # the cut's voice (isolated, peak -1.5 dBFS), sample exact
v = np.pad(v, (0, max(0, len(sfx) - len(v))))[:len(sfx)]
mix = v + sfx
pk = np.abs(mix).max()
if pk > 0.95: mix *= 0.95 / pk
sf.write(str(R / "work/sound/mix.wav"), mix, SR, subtype="PCM_24")
# report: effect peaks vs the voice around each cue (how far under the voice they sit)
h = SR // 20
for r in rows:
    i = int(r["t"] * SR); w = slice(max(0, i - SR // 2), i + SR // 2)
    vp = 20 * np.log10(np.abs(v[w]).max() + 1e-9); sp = 20 * np.log10(np.abs(sfx[w]).max() + 1e-9)
    r["under_voice_db"] = round(vp - sp, 1)
print(f"{len(rows)} cues; effects sit {np.median([r['under_voice_db'] for r in rows]):.1f} dB (median) under the voice peak nearby")
print("closest to the voice:", sorted(rows, key=lambda r: r["under_voice_db"])[:3])
