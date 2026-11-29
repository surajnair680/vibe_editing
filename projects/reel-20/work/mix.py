"""reel-20 mix: voice (work/audio/cut.wav) + music bed ducked under the voice + Openverse SFX on their frames.

    python3 work/mix.py            -> work/audio/mix.wav (48 kHz stereo, 28.95 s)

Each SFX is placed so its measured peak (from tools/openverse_sfx.py) lands on the event time. Levels are dB relative
to the voice's speech level. Effects bus: 9 kHz low-pass and a soft limiter (house sound rule). Music from 0:00,
about 18 dB under the voice while he talks, 10 dB under in the gaps, fades with the picture at the end.
"""
import subprocess, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
DUR = 28.95
SFX = ROOT / "assets/sfx/openverse"
MUSIC = ROOT / "work/audio/openverse/music-inspiring-02.wav"   # "Future Inspiration" (jamendo, CC BY)

# (event time, file, peak time inside the file, dB vs voice, low-pass Hz or None)
CUES = [
    (1.57,  "boom-02",   0.01, -17, 4000),   # EVERYONE ELSE lands: soft low hit
    (2.40,  "swish-03",  0.17, -17, 7000),   # he shrinks into the photo card
    (4.83,  "typing-01", 0.04, -20, 7000),   # typed caps: a key every 2 to 3 letters
    (4.90,  "typing-02", 0.04, -21, 7000),
    (4.97,  "typing-03", 0.04, -21, 7000),
    (5.27,  "typing-02", 0.04, -20, 7000),
    (5.34,  "typing-01", 0.04, -21, 7000),
    (5.47,  "typing-03", 0.04, -20, 7000),
    (5.54,  "typing-01", 0.04, -21, 7000),
    (5.61,  "typing-02", 0.04, -21, 7000),
    (5.68,  "typing-03", 0.04, -21, 7000),
    (6.30,  "whoosh-01", 0.07, -16, 9000),   # cut to the iPhone clip
    (12.31, "thud-01",   0.64, -13, 3000),   # MEH.
    (12.95, "riser-02",  0.49, -18, 6000),   # into the dark turn: air swell...
    (12.97, "boom-02",   0.01, -15, 2500),   # ...into a low thud
    (17.25, "whoosh-03", 0.06, -16, 9000),   # the status quo crowd
    (21.82, "cloth-03",  0.07, -13, 6000),   # THINK
    (23.25, "whoosh-01", 0.07, -17, 9000),   # MacBook clip
    (26.35, "cloth-03",  0.07, -13, 6000),   # WHAT YOU DO
    (27.48, "boom-03",   0.29, -11, 5000),   # WHY: the biggest word
]
BEDS = [  # (start, end, file, dB vs voice, low-pass): ambience under a scene, faded in and out
    (17.25, 20.35, "footsteps-01", -24, 6000),   # the crowd walking
]


def load(path, sr=SR):
    tmp = "/tmp/claude-502/_mix_in.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-ac", "2", "-ar", str(sr), tmp], check=True)
    w = wave.open(tmp)
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, 2) / 32768


def lowpass(x, hz):
    if not hz: return x
    a = np.exp(-2 * np.pi * hz / SR); y = np.empty_like(x); s = np.zeros(2, np.float32)
    for _ in range(2):   # two one-pole passes = 12 dB/octave
        for i in range(len(x)):
            s = (1 - a) * x[i] + a * s; y[i] = s
        x = y.copy()
    return y


def rms_db(x):
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)


def main():
    n = int(DUR * SR)
    voice = load(ROOT / "work/audio/cut.wav")
    v = np.zeros((n, 2), np.float32); v[:min(n, len(voice))] = voice[:n]
    mono = v.mean(1)
    hop = SR // 100
    env = np.sqrt(np.convolve(mono ** 2, np.ones(hop) / hop, "same"))
    talking = env > 10 ** (-40 / 20)
    speech_db = rms_db(mono[talking])
    print(f"voice speech level {speech_db:.1f} dB")

    # music: duck keyed from the voice (50 ms attack, 350 ms release)
    m = load(MUSIC)[:n]
    m = np.pad(m, ((0, n - len(m)), (0, 0)))
    mus_db = rms_db(m.mean(1))
    g_talk, g_gap = 10 ** ((speech_db - 18 - mus_db) / 20), 10 ** ((speech_db - 10 - mus_db) / 20)
    tgt = np.where(talking, g_talk, g_gap).astype(np.float32)
    g = np.empty_like(tgt); cur = g_gap
    at, rl = np.exp(-1 / (0.05 * SR)), np.exp(-1 / (0.35 * SR))
    for i in range(n):
        k = at if tgt[i] < cur else rl
        cur = k * cur + (1 - k) * tgt[i]; g[i] = cur
    fade = np.clip((DUR - np.arange(n) / SR) / 0.6, 0, 1)   # fade with the picture (28.35 to 28.95)
    music = m * (g * fade)[:, None]

    fx = np.zeros((n, 2), np.float32)
    for t, name, pk, db, lp in CUES:
        s = load(SFX / f"{name}.wav")
        s = lowpass(s, lp)
        s *= 10 ** ((speech_db + db - rms_db(s.mean(1)[np.abs(s.mean(1)) > 1e-3])) / 20)
        i0 = int(round((t - pk) * SR))
        a, b = max(i0, 0), min(i0 + len(s), n)
        fx[a:b] += s[a - i0:b - i0]
    for t0, t1, name, db, lp in BEDS:
        s = lowpass(load(SFX / f"{name}.wav"), lp)
        L = int((t1 - t0) * SR); s = np.tile(s, (L // len(s) + 1, 1))[:L]
        ramp = np.minimum(1, np.minimum(np.arange(L), np.arange(L)[::-1]) / (0.4 * SR))[:, None]
        s = s * ramp * 10 ** ((speech_db + db - rms_db(s.mean(1))) / 20)
        fx[int(t0 * SR):int(t0 * SR) + L] += s
    fx = np.tanh(fx * 1.2) / 1.2   # soft limiter on the effects bus

    mix = v + music + fx
    pk = np.abs(mix).max()
    if pk > 0.89: mix *= 0.89 / pk   # about -1 dBFS peak
    out = ROOT / "work/audio/mix.wav"
    w = wave.open(str(out), "w"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    talk = talking[:n]
    print(f"music under speech {rms_db(music.mean(1)[talk]) - speech_db:.1f} dB, in gaps "
          f"{rms_db(music.mean(1)[~talk]) - speech_db:.1f} dB; peak {20*np.log10(np.abs(mix).max()):.1f} dBFS -> {out}")


if __name__ == "__main__":
    main()
