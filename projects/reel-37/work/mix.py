"""reel-37 sound: his cleaned voice + the Day 80 instrumental (Life Is Good, reel-35) -> work/audio/mix.wav (48 kHz, 32.3 s). Mixer copied from reel-33.
Same opening as Day 80 (song 2:55, its first hit on frame 0) and its two big drops (187.161 and 210.822). The music stops before a big line and
the beat drops on the cut where he says it. D = (edit time, song bar, stop after so many 16ths, line). Bar k starts at 187.161 + k * BAR in the song."""
import numpy as np, soundfile as sf, scipy.signal as ss, subprocess, json
SR = 48000
N = 1007 * 1600
BOOM = 962 * 1600                             # the explosion: picture and boom on the same frame, the music stops there
BAR = (210.822 - 187.161) / 7
ST = BAR / 16
OPEN = (175.09 - 187.161) / BAR               # Day 80 starts here, 6.86 sixteenths into bar -4
D = [(0.0, OPEN, 32.14, "DM chat"),
     (7.6667, 0, 25, "YOU CAN DIE EARLIER"),
     (13.5667, -24, 27, "WITHERING AWAY"),
     (19.9333, -12, 39, "SKINNY FAT + fast list"),
     (28.8333, 7, (962 / 30 - 28.8333) / ST, "PLEASE TRY THEM")]
UNDER = [12, 10, 10, 10, 10]                  # voice over music in dB, as on Day 80
CARVE = .45                                   # while he talks, the music's 0.9 to 4.5 kHz range dips
S = lambda t: round(t * SR)
rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).astype(np.float64)
fit = lambda x: np.pad(x[:N], ((0, max(0, N - len(x))), (0, 0)))
v = fit(load("work/audio/cut_voice.wav")); s = load("assets/music/life-is-good-instrumental.mp3")
ve = np.sqrt(np.convolve(v.mean(1) ** 2, np.ones(2400) / 2400, "same")); act = 20 * np.log10(ve + 1e-9) > rms(v) - 12; vr = rms(v[act])
hold = np.convolve(act.astype(float), np.ones(12000), "same") > 0
rng = np.random.default_rng(33); L = S(.9); T = np.arange(L) / SR                                    # short room tail so a stop sounds meant, not cut
ir = rng.standard_normal((L, 2)) * np.exp(-T / .16)[:, None]; ir = ss.sosfiltfilt(ss.butter(2, [250, 6000], "band", fs=SR, output="sos"), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
m = np.zeros((N, 2)); stops = []
for i, (t, k, n16, _) in enumerate(D):
    a = S(t); src = S(187.161 + k * BAR); end = min(BOOM, a + S(n16 * ST)); assert i + 1 == len(D) or end <= S(D[i + 1][0]), t
    x = s[src:src + end - a].copy(); on = act[a:end]; e = np.sqrt(np.convolve(x.mean(1) ** 2, np.ones(9600) / 9600, "same")); z = on & (e > .05)
    f = np.ones(len(x)); f[:96] = np.linspace(0, 1, 96); fo = S(.03) if end < N else S(.35); f[-fo:] = np.linspace(1, 0, fo) ** 1.3
    x *= f[:, None] * 10 ** ((vr - UNDER[i] - rms(x[z])) / 20); m[a:end] += x
    if end < N:
        w = ss.fftconvolve(x[-S(.35):], ir, axes=0)[S(.35):] * .35; w = w[:min(len(w), N - end)]; m[end:end + len(w)] += w; stops.append((end / SR, D[i + 1][0] if i + 1 < len(D) else BOOM / SR))
talk = ss.sosfiltfilt(ss.butter(2, 5 / (SR / 2), output="sos"), hold.astype(float)).clip(0, 1)[:, None]
m -= ss.sosfiltfilt(ss.butter(1, [900, 4500], "band", fs=SR, output="sos"), m, axis=0) * CARVE * talk
def lufs(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
    return float(e.split("I:")[1].split("LUFS")[0]), float(e.split("Peak:")[1].split("dBFS")[0])
sf.write("work/audio/_pre.wav", (v + m)[:969 * 1600].astype(np.float32), SR, subtype="FLOAT"); g = 10 ** ((-14 - lufs("work/audio/_pre.wav")[0]) / 20)   # level set without the boom, so the voice stays as approved
b = load("assets/sfx_explosion.wav"); on = int(np.argmax(np.abs(b).max(1) > .25 * np.abs(b).max())); b = b[on:on + N - BOOM].copy()    # the clip's own boom, cut to its first hit (in the clip it comes 6 s late)
b *= 10 ** ((vr + 3 - rms(b[:S(.6)])) / 20); b[-S(.3):] *= np.linspace(1, 0, S(.3))[:, None] ** 1.5; m[BOOM:] += b
sf.write("work/audio/_pre.wav", (v + m).astype(np.float32), SR, subtype="FLOAT")
for n, x in (("voice", v), ("music", m)): sf.write(f"work/audio/_stem_{n}.wav", (x * g).astype(np.float32), SR, subtype="FLOAT")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/audio/_pre.wav", "-af", f"volume={g:.5f},alimiter=limit=0.84:attack=3:release=60:level=disabled:latency=1", "-c:a", "pcm_s16le", "work/audio/mix.wav"], check=True)
o = load("work/audio/mix.wav"); print("samples", len(o), N, "LUFS / peak", lufs("work/audio/mix.wav"), "gain %.1f" % (20 * np.log10(g)))
lo = np.sqrt(np.convolve(ss.sosfiltfilt(ss.butter(4, [30, 150], "band", fs=SR, output="sos"), m.mean(1)) ** 2, np.ones(480) / 480, "same"))
for i, (t, k, n16, w) in enumerate(D):
    e = lo[max(0, S(t - .1)):S(t + .3)]; h = np.argmax(e > .35 * e.max()) / SR + max(0, t - .1); z = slice(S(t), min(N, S(t + n16 * ST))); q = act[z]
    st = stops[i - 1] if i else None; print("%6.2f %-20s bass hit %+4.0f ms  voice over music %.1f dB  %s" % (t, w, 1000 * (h - t), rms(v[z][q]) - rms(m[z][q]), "stop %.2f, quiet %.2f s" % (st[0], t - st[0]) if i else ""))
c = ss.correlate(o[:20 * SR].mean(1), v[:20 * SR].mean(1), "full", method="fft"); print("voice lag samples", int(np.argmax(np.abs(c))) - 20 * SR + 1)
