"""Song slice (raw/song.wav = his Killshot mp3 decoded) + a soft riser into the drop + a low hit on it. python3 work/mix.py"""
import subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
sr = 48000; N = 473 / 30; n = int(N * sr); S0 = 53.63; DROP = 129 / 30
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
m = load('raw/song.wav')[int(S0 * sr):int(S0 * sr) + n]; out = m.copy()
f = int(.004 * sr); out[:f] *= np.linspace(0, 1, f)[:, None]; out[-f:] *= np.linspace(1, 0, f)[:, None]
r = load('assets/sfx/riser-01.mp3'); e = np.convolve(np.abs(r).mean(1), np.ones(2400) / 2400, 'same'); pk = int(e.argmax())
L = int(1.5 * sr); r = r[max(0, pk - L):pk]; r = sosfiltfilt(butter(2, [150, 2800], 'band', fs=sr, output='sos'), r, axis=0) * (np.linspace(0, 1, len(r)) ** 1.5)[:, None]
r *= 10 ** (-24 / 20) / np.sqrt((r[-sr // 3:] ** 2).mean()); r[-240:] *= np.linspace(1, 0, 240)[:, None]
b = int((DROP - .067) * sr); out[b - len(r):b] += r                       # stops with the song's own silence
h = load('assets/sfx/low-hit.mp3'); a = np.abs(h).mean(1); on = int(np.argmax(a > .3 * a.max())); h = h[on:on + int(1.2 * sr)]
h = h / np.abs(h).max() * .28 * np.linspace(1, 0, len(h))[:, None] ** 1.5; i = int(DROP * sr); out[i:i + len(h)] += h
sf.write('work/cache/pre.wav', out, sr, subtype='FLOAT')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/cache/pre.wav', '-af', 'volume=-5dB,alimiter=limit=0.89:level=false:attack=2:release=60', '-ar', '48000', 'work/mix.wav'], check=True)
