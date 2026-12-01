"""reel-22 music (his track: "Butterfly Effect", Travis Scott, Mike Dean version, raw/music/, not in git).
His note: the drop comes late, and the three hooks will be split into three reels (hook A / B / C + the body), so the
music is cut per hook: the drop (93.996 s in the track: highs +20 dB on a beat after the bass pulls back 89.5-90.5)
lands on the body's first frame (edit 16.9, the Episode 1 card); each hook plays the build-up that ends exactly at the
drop, cut to its own length. In the combined edit the music jumps back at the hook cuts (6.03, 12.17), 15 ms crossfades.
Level (episode 0 + reel-14 lessons): bed 12 dB under the voice while he talks, ducked from the voice envelope (6 dB,
15 ms attack, 300 ms release), so about 6 dB under in his pauses. 1 s fade at the very end.
    python3 work/sound/mix_music.py [all|A|B|C]   -> work/sound/music_<v>.wav, work/sound/mix_full_<v>.wav
A/B/C give that reel's own music (hook + body on one timeline) for when the hooks are split out."""
import subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf

R = Path(__file__).resolve().parents[2]; SR = 48000
V = sys.argv[1] if len(sys.argv) > 1 else "all"
DROP_SRC, BODY = 93.996, 16.9
HOOKS = {"A": (0.0, 6.03), "B": (6.03, 12.17), "C": (12.17, 16.9)}
END = 65.5
trk = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / "raw/music/butterfly_effect_mike_dean.mp3"), "-ac", "2", "-ar", str(SR),
                                    "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float)

# his note on draft v9: lyrics clashed with his voice -> 87.5-143.0 s replaced by the instrumental made from the
# ElevenLabs vocal stem (work/music/remove_vocals.py; ElevenLabs re-check: 19 dB less singing)
inst = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / "raw/music/section_instrumental.wav"), "-ac", "2", "-ar", str(SR),
                                     "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float)
i0 = int(round(87.5 * SR)); trk[i0:i0 + len(inst)] = inst[:len(trk) - i0]

def piece(src0, dur):
    a = trk[int(round(src0 * SR)):int(round(src0 * SR)) + int(round(dur * SR))].copy()
    return np.pad(a, ((0, int(round(dur * SR)) - len(a)), (0, 0)))

# edit-time pieces: (edit start, edit end, source start)
if V == "all":
    parts = [(a, b, DROP_SRC - (b - a)) for a, b in HOOKS.values()] + [(BODY, END, DROP_SRC)]
else:
    a, b = HOOKS[V]; L = b - a
    parts = [(0.0, L, DROP_SRC - L), (L, L + END - BODY, DROP_SRC)]
total = parts[-1][1]
mus = np.zeros((int(round(total * SR)), 2)); X = int(0.015 * SR)
for i, (a, b, s0) in enumerate(parts):
    p = piece(s0 - (0.015 if i else 0), (b - a) + (0.015 if i else 0) + 0.015)
    st = int(round(a * SR)) - (X if i else 0)
    if i: p[:X] *= np.linspace(0, 1, X)[:, None]
    if i < len(parts) - 1: p[-X:] *= np.linspace(1, 0, X)[:, None]
    n = min(len(p), len(mus) - st); mus[st:st + n] += p[:n]
f = SR; mus[-f:] *= np.linspace(1, 0, f)[:, None]
# his note on draft v8: fade the music in over each hook so the hook is clearly audible (silence -> full by the drop)
import os
FADE = os.environ.get("FADE", "1") == "1"
VOICE_DB = float(os.environ.get("VOICE_DB", "4"))   # his note: voice louder for the whole video, music and SFX unchanged
if FADE:
    for a, b, s0 in parts[:-1]:
        i0, i1 = int(round(a * SR)), int(round(b * SR)); u = np.linspace(0, 1, i1 - i0)
        mus[i0:i1] *= (u * u * (3 - 2 * u))[:, None]

# voice on the same timeline
v, _ = sf.read(str(R / "work/audio/rough_v1.wav"))
if V != "all":
    a, b = HOOKS[V]; v = np.concatenate([v[int(a * SR):int(b * SR)], v[int(BODY * SR):int(END * SR)]])
v = np.pad(v, (0, max(0, len(mus) - len(v))))[:len(mus)]
h = SR // 100
env = np.sqrt(np.convolve(v ** 2, np.ones(h) / h, "same"))
talk = env > 10 ** (-40 / 20)
vr = np.sqrt(np.mean(v[talk] ** 2)); mr = np.sqrt(np.mean(mus.mean(1)[talk] ** 2))
g = vr / mr * 10 ** (-6 / 20)          # 6 dB under the voice before ducking; ducking adds 6 more while he talks
# duck: smoothed 0/1 voice gate (15 ms attack, 300 ms release) -> -6 dB
gate = talk.astype(float); out = np.zeros_like(gate); a_, r_ = np.exp(-1 / (0.015 * SR)), np.exp(-1 / (0.30 * SR))
y = 0.0
for i in range(0, len(gate), 48):   # 1 ms steps
    x = gate[i]; c = a_ ** 48 if x > y else r_ ** 48; y = x + (y - x) * c; out[i:i + 48] = y
duck = 10 ** (-6 * out / 20)
mus = mus * g * duck[:, None]
sf.write(str(R / f"work/sound/music_{V}.wav"), mus, SR, subtype="PCM_24")
sfx_path = R / "work/sound/sfx.wav"
sfx, _ = sf.read(str(sfx_path))
if V != "all":
    a, b = HOOKS[V]; sfx = np.concatenate([sfx[int(a * SR):int(b * SR)], sfx[int(BODY * SR):int(END * SR)]])
sfx = np.pad(sfx, (0, max(0, len(mus) - len(sfx))))[:len(mus)]
# levels and ducking above are keyed from the voice before the boost, so the music stays where it was
mix = mus + (v * 10 ** (VOICE_DB / 20) + sfx)[:, None]
sf.write(str(R / f"work/sound/mix_full_{V}.wav"), mix.astype(np.float32), SR, subtype="FLOAT")   # float: no clipping before the master
mt = mus.mean(1)
print(V, f"{total:.2f} s; music under voice while talking {20*np.log10(vr/np.sqrt(np.mean(mt[talk]**2))):.1f} dB, in pauses "
      f"{20*np.log10(vr/np.sqrt(np.mean(mt[~talk & (np.arange(len(mt)) < len(mt)-SR)]**2)+1e-12)):.1f} dB; music pieces {[(round(a,2),round(b,2),round(s,3)) for a,b,s in parts]}")
