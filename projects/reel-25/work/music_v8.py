"""v8 music: GRAILED instrumental (his upload) edited to the reel and ducked under the voice.
Drop 1 (track 7.072) lands on the hook's vest cut at 7.8 s; the break gets two extra beats (track 50.410-51.286 repeated)
so drop 2 (track 52.162) lands on the 'One small step a week' scene at 53.766 s. Voice sits about 18 dB over the music."""
import numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
P = '/home/user/vibe_editing/projects/reel-25/'; SR = 48000
v, sr = sf.read(P + 'out/reel-25_rough_v2_mix.wav'); assert sr == SR
if v.ndim > 1: v = v.mean(1)
m, sr2 = sf.read(P + 'work/audio/grailed_inst.wav'); assert sr2 == SR
OFF = 0.648; A, B = 50.509, 51.385; N = len(v)   # instrumental version: same arrangement, 0.1 s later (drop 1 at 7.152, drop 2 at 52.261); N = len(v)
S = lambda t: int(round(t * SR))
def xf(a, b, n=S(0.01)):
    r = np.linspace(0, 1, n)[:, None]; return np.concatenate([a[:-n], a[-n:] * (1 - r) + b[:n] * r, b[n:]])
mus = xf(xf(m[:S(B)], m[S(A):S(B)]), m[S(B):])
mus = np.concatenate([np.zeros((S(OFF), 2)), mus])[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
fo = S(2.0); mus[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 2           # gentle fade out over the last 2 s
# ducking keyed from the voice (10 ms RMS)
h = SR // 100; nb = N // h
ve = 20 * np.log10(np.sqrt((v[:nb * h].reshape(nb, h) ** 2).mean(1)) + 1e-9)
act = (uniform_filter1d((ve > -42).astype(float), 25) > 0.05)              # talking, with 0.12 s hold either side
vref = 20 * np.log10(np.sqrt(np.mean(v[:nb * h].reshape(nb, h)[ve > -35] ** 2)))
mref = 20 * np.log10(np.sqrt(np.mean(m[S(10):S(45)] ** 2)))                 # body of the track (post drop)
g_talk = vref - 12 - mref; g_gap = g_talk + 5   # his note: music clearly audible, voice still on top (about 12 dB)
tgt = np.where(act, g_talk, g_gap).astype(float)
g = np.empty_like(tgt); g[0] = tgt[0]
for i in range(1, len(tgt)):                                                # fast attack (40 ms), slow release (350 ms)
    k = 0.25 if tgt[i] < g[i - 1] else 0.028; g[i] = g[i - 1] + k * (tgt[i] - g[i - 1])
gs = np.interp(np.arange(N), np.arange(nb) * h + h / 2, 10 ** (g / 20))
mix = mus * gs[:, None] + v[:, None]
pk = np.abs(mix).max(); mix *= min(1, 0.89 / pk)
sf.write(P + 'out/reel-25_v8_mix.wav', mix, SR, subtype='PCM_24')
sf.write(P + 'out/reel-25_v8_music_only.wav', mus * gs[:, None], SR, subtype='PCM_24')
print('voice ref %.1f dB, music gain talk %.1f gap %.1f, peak %.2f' % (vref, g_talk, g_gap, pk))
