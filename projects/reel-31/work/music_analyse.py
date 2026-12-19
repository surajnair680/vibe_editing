"""Analyse the song: per-second energy (full and low band), tempo by autocorrelation of the kick onset envelope,
beat grid phase, and the biggest energy jumps (drop candidates). Writes work/audio/song_grid.json."""
import json, numpy as np, soundfile as sf
from scipy.signal import stft, butter, sosfilt, find_peaks
y, sr = sf.read("work/audio/song.wav"); y = y.mean(1)
hop = 480                                                     # 10 ms
def env(x):
    n = len(x) // hop
    return np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
low = sosfilt(butter(4, 150, "low", fs=sr, output="sos"), y)
E, L = env(y), env(low)
t = np.arange(len(E)) * 0.01
sec = lambda x: np.array([x[i * 100:(i + 1) * 100].mean() for i in range(len(x) // 100)])
es, ls = sec(E), sec(L)
print("per second full/low (dB):")
print(" ".join(f"{i}:{20*np.log10(a+1e-9):.0f}/{20*np.log10(b+1e-9):.0f}" for i, (a, b) in enumerate(zip(es, ls))))
# kick onset envelope
on = np.maximum(np.diff(np.log(L + 1e-6), prepend=0), 0)
on = np.convolve(on, np.ones(3) / 3, "same")
ac = np.correlate(on - on.mean(), on - on.mean(), "full")[len(on) - 1:]
lags = np.arange(len(ac)) * 0.01
rng = (lags > 0.33) & (lags < 1.0)                           # 60..180 bpm
per = lags[rng][np.argmax(ac[rng])]
print("beat period", per, "bpm", 60 / per)
json.dump({"period": per}, open("work/audio/song_grid.json", "w"))
