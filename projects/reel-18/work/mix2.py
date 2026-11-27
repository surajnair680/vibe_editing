# reel-18 v2 mix: voice (work/audio/cut.wav) + "Echoes" (Openverse, ducked) + Openverse SFX.
# Music sits about 10 dB under the voice while he talks, 6 dB under in pauses (lessons: phone speakers).
import sys, wave, json, numpy as np, subprocess
sys.path.insert(0, "work"); import style as S
SR = 48000
N = int(round(S.TOTAL * SR))

def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "2", "-ar", str(SR),
                          "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768

def rms_db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)

voice = np.zeros((N, 2), np.float32); v = load("work/audio/cut.wav"); voice[:len(v)] = v[:N]
music = load("work/audio/openverse/echoes-b8a255.wav")[:N]
music = np.pad(music, ((0, N - len(music)), (0, 0)))

# voice activity, smoothed (fast attack, slow release) -> ducking curve
hop = SR // 100
env = np.array([rms_db(voice[i:i + hop]) for i in range(0, N, hop)])
act = (env > -40).astype(np.float32)
sm = np.zeros_like(act); g = 0.0
for i, a in enumerate(act):
    g = g + (a - g) * (0.35 if a > g else 0.04); sm[i] = g
speech = voice[np.repeat(act, hop)[:N] > 0]
v_db, m_db = rms_db(speech), rms_db(music[:int(63 * SR)])
under_talk, under_pause = 10.0, 6.0
gain_db = (v_db - under_talk - m_db) - sm * 0 + (1 - sm) * (under_talk - under_pause)
gain = np.repeat(10 ** (gain_db / 20), hop)[:N]
fade = np.clip((S.TOTAL - np.arange(N) / SR) / 2.5, 0, 1)          # 2.5 s fade out at the end
music *= (gain * fade)[:, None]

# SFX: (time the sound's peak should land, file, gain dB, peak offset in the file)
SFXD = "assets/sfx/openverse/"
SFX = [
    (3.90, "whoosh-02.wav", -14, 0.05),   # halftone card in
    (9.95, "whoosh-01.wav", -12, 0.07),   # gold card in
    (17.55, "whoosh-03.wav", -12, 0.06),  # dark card in
    (24.16, "whoosh-01.wav", -13, 0.07),  # gold card in (rule 1)
    (35.15, "whoosh-02.wav", -15, 0.05),  # halftone card in (v4: on "smiling")
    (44.40, "whoosh-03.wav", -13, 0.06),  # dark card in
    (62.50, "hit-01.wav", -9, 0.75),      # "Not once."
]
sfx = np.zeros((N, 2), np.float32)
for t, f, db, pk in SFX:
    x = load(SFXD + f) * 10 ** (db / 20)
    i = int(round((t - pk) * SR)); j = min(N, i + len(x))
    sfx[max(i, 0):j] += x[max(0, -i):j - i]

mix = voice + music + sfx
end_fade = np.clip((S.TOTAL - np.arange(N) / SR) / S.TAIL, 0, 1)   # v3: fade out with the picture
mix *= end_fade[:, None]
peak = np.abs(mix).max()
mix *= min(1.0, 0.89 / peak)                                         # -1 dBFS ceiling
o = wave.open("work/audio/mix2.wav", "wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR)
o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()
print(f"voice {v_db:.1f} dB, music raw {m_db:.1f} dB, music under talk {under_talk} dB, peak scale {min(1, 0.89/peak):.2f}")
