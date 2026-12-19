"""reel-30 sound. v2 (his note): ONLY the car sound (the hum bed); every other effect removed.
v1: no music (his call). Real SFX placed so each peak lands on its frame, over a soft hum bed.

Sounds: Openverse whooshes / impact (assets/sfx/openverse, CREDITS.md), uisfx CC0 UI sounds bundled with the
real-sfx skill (copied to assets/sfx/uisfx). The hum bed is made in code (Openverse hit its daily limit and
ElevenLabs had 57 credits left on 2026-12-19): a soft electric whine + low room tone.

python3 work/mix.py -> work/audio/mix.wav (48 kHz stereo, 17.300 s)
"""
import os, subprocess, shutil, numpy as np
FF = os.path.expanduser("~/.local/bin/ffmpeg")
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
SR = 48000; DUR = 642 / 30          # v2 length (v1: 519 frames)
ONLY_CAR = True                     # v2: hum bed only
SFX_BOOST = 7      # dB on every effect: first pass measured -30 LUFS, too quiet (reel-13 lesson: clearly audible)
UI = os.path.join(PROJ, "../../.claude/skills/real-sfx/vendor/node_modules/uisfx/sounds")
OV = f"{PROJ}/assets/sfx/openverse"
os.makedirs(f"{PROJ}/assets/sfx/uisfx", exist_ok=True); os.makedirs(f"{HERE}/audio", exist_ok=True)
for pack, name in (("cinematic", "lock"), ("glass", "unlock"), ("cinematic", "wake")):
    dst = f"{PROJ}/assets/sfx/uisfx/{pack}-{name}.mp3"
    if not os.path.exists(dst): shutil.copy(f"{UI}/{pack}/{name}.mp3", dst)

def load(path, af=None):
    cmd = [FF, "-nostdin", "-v", "error", "-i", path]
    if af: cmd += ["-af", af]
    cmd += ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()

def db(x): return 10 ** (x / 20)

out = np.zeros(int(DUR * SR) + 1, np.float32)
def place(sig, peak_at, gain_db):
    """put sig so that its loudest sample lands on peak_at (seconds)"""
    pk = int(np.abs(sig).argmax()); start = int(peak_at * SR) - pk
    sig = sig / (np.abs(sig).max() + 1e-9) * db(gain_db + SFX_BOOST)
    a, b = max(0, start), min(len(out), start + len(sig))
    out[a:b] += sig[a - start: b - start]

E = dict(wheel=71 / 30, lightbar=118 / 30, front34=165 / 30, stack=212 / 30, sill=283 / 30,
         crest=330 / 30, headlight=378 / 30, close=425 / 30)

if not ONLY_CAR:
    # riser into the wheel shot: the impact swell reversed, softened (reel-04 lesson: low-pass risers)
    riser = load(f"{OV}/impact-01.wav", "areverse,lowpass=f=2800,afade=t=in:d=1.0")
    place(riser, E["wheel"] - 0.02, -15)
    # low thump on the wheel shot
    place(load(f"{OV}/whoosh-03.wav", "lowpass=f=900"), E["wheel"], -9)
    # swish into the light bar
    place(load(f"{OV}/whoosh-04.wav", "lowpass=f=6000"), E["lightbar"], -15)
    # three soft mechanical clicks as the strips land (strip k lands 12 frames apart, fully in after ~6 frames)
    for k in range(3):
        place(load(f"{PROJ}/assets/sfx/uisfx/cinematic-lock.mp3"), E["stack"] + (12 * k + 5) / 30, -17)
    # swish into the crest
    place(load(f"{OV}/whoosh-01.wav"), E["crest"], -16)
    # glint as the crest settles in frame
    place(load(f"{PROJ}/assets/sfx/uisfx/glass-unlock.mp3", "highpass=f=500"), E["crest"] + 0.75, -19)
    # soft whoosh into the closing wide shot
    place(load(f"{OV}/whoosh-02.wav", "lowpass=f=5000"), E["close"], -18)
    # title: soft tone as TAYCAN 4S clears (title in at 14.65 s, sharp by ~15.2)
    place(load(f"{PROJ}/assets/sfx/uisfx/cinematic-wake.mp3"), 14.95, -18)

# hum bed (made in code): 55 Hz motor fundamental + soft whine harmonics, slow wobble, + pink-ish room tone
t = np.arange(len(out)) / SR
wob = 1 + 0.004 * np.sin(2 * np.pi * 0.23 * t)
hum = (0.6 * np.sin(2 * np.pi * 55 * wob * t) + 0.25 * np.sin(2 * np.pi * 110 * wob * t)
       + 0.18 * np.sin(2 * np.pi * 220 * wob * t)    # v2: audible on phone speakers (55 Hz is not)
       + 0.10 * np.sin(2 * np.pi * 880 * wob * t) + 0.05 * np.sin(2 * np.pi * 1320 * wob * t))
rng = np.random.default_rng(3); n = rng.normal(0, 1, len(out)).astype(np.float32)
from numpy.fft import rfft, irfft, rfftfreq
F = rfft(n); f = rfftfreq(len(n), 1 / SR); F[1:] /= np.sqrt(f[1:]); F[f > 3000] *= 0.2
room = irfft(F, len(n)); room /= np.abs(room).max()
bed = 0.7 * hum / np.abs(hum).max() + 0.5 * room
bed = bed / np.sqrt(np.mean(bed ** 2)) * db(-24 if ONLY_CAR else -27)
env = np.clip(t / 0.4, 0, 1) * np.clip((DUR - t) / 1.6, 0, 1)
out += (bed * env).astype(np.float32)

# gentle bus limiter
lim = db(-1.5)
out = (np.tanh(out * db(3) / lim) * lim).astype(np.float32)   # +3 dB master, soft limit (about -21 LUFS)
st = np.stack([out, out], 1)
import wave
with wave.open(f"{HERE}/audio/mix.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())
print("mix", len(out) / SR, "s, peak", round(20 * np.log10(np.abs(out).max()), 1), "dBFS")
