"""Instrumental of the song section reel-22 uses (his note: "the music has some lyrics, remove that, see if ElevenLabs
can help"). ElevenLabs audio isolation (one request on 87.5-143.0 s) gives the VOCAL stem only; the instrumental is
made here by spectral masking: for each STFT bin, mask = clip(1 - BETA * |vocal| / |song|, FLOOR, 1), applied to both
channels, smoothed over time and frequency so it does not flutter. Inputs and output are derived from a commercial song,
so they stay out of git (raw/music, work/music).
    python3 work/music/remove_vocals.py [beta=1.4] [floor=0.04] -> raw/music/section_instrumental.wav"""
import subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import stft, istft
from scipy.ndimage import uniform_filter
BETA = float(sys.argv[1]) if len(sys.argv) > 1 else 1.4
FLOOR = float(sys.argv[2]) if len(sys.argv) > 2 else 0.04
SR = 44100
def dec(p, ch):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True).stdout, np.float32).reshape(-1, ch).astype(float)
x = dec("work/music/section.flac", 2); v = dec("raw/music/section_vocals_el.mp3", 1)[:, 0]
v = np.concatenate([np.zeros(88), v])[:len(x)]          # measured lag +2 ms
v = np.pad(v, (0, len(x) - len(v)))
N, H = 4096, 1024
_, _, V = stft(v, SR, nperseg=N, noverlap=N - H)
out = []
_, _, XM = stft(x.mean(1), SR, nperseg=N, noverlap=N - H)
m = np.clip(1 - BETA * np.abs(V) / (np.abs(XM) + 1e-9), FLOOR, 1)
m = uniform_filter(m, size=(3, 3))                       # smooth over 3 bins x 3 frames: no musical-noise flutter
for c in range(2):
    _, _, X = stft(x[:, c], SR, nperseg=N, noverlap=N - H)
    _, y = istft(X * m, SR, nperseg=N, noverlap=N - H)
    out.append(y[:len(x)])
y = np.stack(out, 1)
sf.write("raw/music/section_instrumental.wav", y.astype(np.float32), SR, subtype="FLOAT")
removed = 10 * np.log10(np.sum(x ** 2) / np.sum(y ** 2))
print(f"beta {BETA} floor {FLOOR}: {removed:.1f} dB of energy removed overall")
