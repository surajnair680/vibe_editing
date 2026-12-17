"""reel-29 music mix: his track (assets/music/bouncy_trap.mp3) from 0:00, started 0.61 s in so its 808 drop (19.46 s)
lands on the cut out of the Reddit post (edit 18.85, "But reality..."). Ducked under the voice: about 13 dB under the
voice while he talks, 4 dB up in gaps (smooth). 1.2 s fade at the end. Output work/audio/mix.wav (48 kHz stereo)."""
import numpy as np, soundfile as sf, scipy.signal as ss, subprocess, json
P = "/home/user/vibe_editing/projects/reel-29"
SR = 48000; OFF = 0.61; GAP_UP = 4.0
UNDER = 7.0     # his note: soundtrack was 'very feeble' at 13 dB under the voice; now 7
L = json.load(open(f"{P}/work/cut_plan.json"))["length"]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(OFF), "-i", f"{P}/work/audio/music_full.wav", "-t", f"{L:.4f}",
                "-ar", str(SR), "-ac", "2", f"{P}/work/audio/music_cut.wav"], check=True)   # WAV seek is sample exact
v, sr = sf.read(f"{P}/work/audio/cut_voice.wav"); assert sr == SR, sr
if v.ndim == 1: v = np.stack([v, v], 1)
m, _ = sf.read(f"{P}/work/audio/music_cut.wav")
n = len(v); m = np.pad(m, ((0, max(0, n - len(m))), (0, 0)))[:n]
def env(x, win):                       # rms envelope
    k = int(SR * win); p = np.convolve(x ** 2, np.ones(k) / k, "same"); return np.sqrt(p + 1e-12)
ve = env(v.mean(1), 0.05); vdb = 20 * np.log10(ve)
active = vdb > -40
v_rms = 20 * np.log10(np.sqrt(np.mean(v.mean(1)[active] ** 2)))
m_rms = 20 * np.log10(np.sqrt(np.mean(m.mean(1) ** 2)))
base = v_rms - UNDER - m_rms                                        # dB gain while he talks
# gaps: hold voice 'active' 0.25 s, then let the music rise GAP_UP dB, smoothed
hold = np.convolve(active.astype(float), np.ones(int(SR * 0.25)), "same") > 0
g = np.where(hold, base, base + GAP_UP)
g = ss.filtfilt(*ss.butter(2, 4 / (SR / 2)), g)                       # ~0.1 s glide
gain = 10 ** (g / 20)
fade = np.ones(n); fn = int(SR * 1.2); fade[-fn:] = np.linspace(1, 0, fn) ** 2
mix = v + m * (gain * fade)[:, None]
# master to about -14 LUFS (measured with ffmpeg), true peak under -1 dBFS
sf.write(f"{P}/work/audio/mix_pre.wav", mix, SR)
out = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{P}/work/audio/mix_pre.wav", "-af", "ebur128", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
I = float(out.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
mix *= 10 ** ((-14 - I) / 20)
pk = np.abs(mix).max()
if pk > 0.89: mix *= 0.89 / pk
sf.write(f"{P}/work/audio/mix.wav", mix, SR)
print(f"voice {v_rms:.1f} dB, music gain {base:.1f} dB, integrated before {I:.1f} LUFS, peak {20*np.log10(np.abs(mix).max()):.1f} dBFS")
