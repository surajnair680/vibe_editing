"""reel-32 sound: voice + his track (bouncy_trap) + 4 light effects -> work/audio/mix.wav (48 kHz stereo, 40.0 s).
The track's drop (19.495 s in) lands on edit 22.30, where the white theme starts. Its build-up is 2.8 s too short for
that, so two bars (4.848 s) early in the build-up play twice, joined where both passes match best.
  python3 work/mix.py            stems for checking: work/audio/_stem_{voice,music,sfx}.wav"""
import numpy as np, soundfile as sf, scipy.signal as ss, subprocess
SR, N = 48000, 40 * 48000
DROP, EDIT_DROP, LOOP = 19.495, 22.30, 4.848396
UNDER = (13.0, 10.0)        # dB the music sits under his voice while he talks: before / after the drop
VOICE_BOOST = 4.0           # his note on v9: voice clearly audible; music and effects stay where they were (master gain fixed before the boost)
GAP_UP, SFX_UNDER = 3.0, 5  # music lift in pauses; default effect peak level under the voice's loud peaks
CUES = [("receive.mp3", 3.03, 0.0, 0), ("swish.wav", 6.24, 0.07, -2), ("send.mp3", 20.75, 0.0, 0), ("thud.wav", 28.13, 0.12, 2)]
#        file, edit time of the sound's hit, where the hit is inside the file, dB trim
def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).astype(np.float64)
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
v = load("work/audio/rough.wav"); v = np.pad(v, ((0, N - len(v)), (0, 0)))
s = load("assets/music/bouncy_trap.mp3"); L = round(LOOP * SR); s0 = round((DROP + LOOP - EDIT_DROP) * SR)
# join: song time x + LOOP jumps back to x; pick x where 0.3 s of both passes match best
W = round(.3 * SR); X = range(s0 + SR // 2, round(6.0 * SR), 240); m1 = s.mean(1)
cc = [np.corrcoef(m1[x:x + W], m1[x + L:x + L + W])[0, 1] for x in X]; x = X[int(np.argmax(cc))]
f = round(.06 * SR); r = np.linspace(0, 1, f)[:, None]; a, b = s[s0:x + L + f].copy(), s[x:].copy()
a[-f:] = a[-f:] * (1 - r) + b[:f] * r; m = np.vstack([a, b[f:]])[:N]
print(f"song starts {s0/SR:.3f}, join at edit {(x+L-s0)/SR:.2f} (match {max(cc):.3f}), drop at edit {(len(a)-f + DROP*SR - x)/SR:.3f}")
ve = np.sqrt(np.convolve(v.mean(1) ** 2, np.ones(2400) / 2400, "same")); act = 20 * np.log10(ve + 1e-9) > -40; vr = db(v[act])
hold = np.convolve(act.astype(float), np.ones(12000), "same") > 0; D = round(EDIT_DROP * SR); g = np.zeros(N)
for sl, u in ((slice(0, D), UNDER[0]), (slice(D, N), UNDER[1])): g[sl] = vr - u - db(m[sl][act[sl]])
step = g.copy(); lift = ss.sosfiltfilt(ss.butter(2, 4 / (SR / 2), output="sos"), np.where(hold, 0.0, GAP_UP)); g = step + lift
fade = np.ones(N); fn = round(.8 * SR); fade[-fn:] = np.linspace(1, 0, fn) ** 1.5; fade[:240] = np.linspace(0, 1, 240)
m = m * (10 ** (g / 20) * fade)[:, None]
fx = np.zeros((N, 2)); vp = 20 * np.log10(np.percentile(np.abs(v[act]), 99.5))
for name, t, hit, trim in CUES:
    q = load("assets/sfx/" + name); q *= 10 ** ((vp - SFX_UNDER + trim) / 20) / np.abs(q).max(); i = round((t - hit) * SR); fx[i:i + len(q)] += q
mix = v + m + fx; sf.write("work/audio/_pre.wav", mix.astype(np.float32), SR, subtype="FLOAT")
def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
    return float(e.split("I:")[1].split("LUFS")[0]), float(e.split("Peak:")[1].split("dBFS")[0])
k = 10 ** ((-14 - lufs("work/audio/_pre.wav")[0]) / 20)
# louder voice without bigger peaks: light compression on the voice alone, then matched to +VOICE_BOOST dB
sf.write("work/audio/_v.wav", v.astype(np.float32), SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/audio/_v.wav", "-af", "acompressor=threshold=0.08:ratio=3:attack=4:release=90:knee=4:makeup=1", "-c:a", "pcm_f32le", "work/audio/_vc.wav"], check=True)
vc = load("work/audio/_vc.wav")[:N]; vc = np.pad(vc, ((0, N - len(vc)), (0, 0))); v = vc * 10 ** ((db(v[act]) + VOICE_BOOST - db(vc[act])) / 20)
mix = v + m + fx; sf.write("work/audio/_pre.wav", mix.astype(np.float32), SR, subtype="FLOAT")
for n_, st in (("voice", v), ("music", m), ("sfx", fx)): sf.write(f"work/audio/_stem_{n_}.wav", (st * k).astype(np.float32), SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/audio/_pre.wav", "-af", f"volume={k:.5f},alimiter=limit=0.84:attack=3:release=60:level=disabled:latency=1",
                "-c:a", "pcm_s16le", "work/audio/mix.wav"], check=True)
print("master gain %.1f dB, peak before limiter %.1f dBFS, final LUFS / true peak" % (20 * np.log10(k), 20 * np.log10(np.abs(mix * k).max())), lufs("work/audio/mix.wav"))
o = load("work/audio/mix.wav"); print("frames", len(o), "voice vs mix lag", (lambda c: int(np.argmax(c)) - 960)([np.dot(o[4800 + d:480000 + d, 0], v[4800:480000, 0]) for d in range(-960, 961, 1)][::1]) if 0 else "")
for lab, a_, b_ in (("opening", 0, D), ("after drop", D, N)):
    q = act[a_:b_]; print(lab, "voice %.1f music %.1f dB" % (db((v * k)[a_:b_][q]), db((m * k)[a_:b_][q])))
for name, t, hit, trim in CUES:
    i = round((t - .02) * SR); w = slice(i, i + 9600); print(name, t, "sfx %.0f voice %.0f music %.0f dB peak" % tuple(20 * np.log10(np.abs(z[w] * k).max() + 1e-9) for z in (fx, v, m)))
