"""reel-24 mix: voice + violin B (ducked ~18 dB under her voice, starts at 0:00) + subtle Openverse SFX
placed so each sound's measured peak lands on its frame (impacts ~10 dB under the voice, the rest 13-16 dB).
-> work/audio/mix_final.wav (48 kHz stereo, length = END + TAIL of text_scene.py)"""
import json, subprocess, wave, numpy as np
from pathlib import Path
P = Path(__file__).resolve().parents[1]; FF = str(Path.home() / ".local/bin/ffmpeg"); SR = 48000
END, TAIL = 27.16, 0.6
N = int(round((END + TAIL) * SR))
SFX = P / "assets/sfx/openverse"


def read(f, sr=SR):
    f = Path(f)
    if f.suffix != ".wav" or "openverse" in str(f):
        tmp = P / f"work/audio/_{f.stem}_{sr}.wav"
        subprocess.run([FF, "-v", "error", "-y", "-i", str(f), "-ac", "1", "-ar", str(sr), str(tmp)], check=True)
        f = tmp
    w = wave.open(str(f)); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a.reshape(-1, w.getnchannels()).mean(1) if w.getnchannels() > 1 else a


def rms_db(a):
    a = a[np.abs(a) > 1e-4]
    return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9)


VOICE_DB = -19.0
voice = read(P / "work/audio/voice_cut.wav")
voice *= 10 ** ((VOICE_DB - rms_db(voice[np.abs(voice) > 0.01])) / 20)
voice = np.pad(voice, (0, N - len(voice)))
t = np.arange(N) / SR

# music: ducked by the voice envelope
env = np.sqrt(np.convolve(voice ** 2, np.ones(SR // 50) / (SR // 50), "same"))
talk = (env > 10 ** (-40 / 20)).astype(np.float32)
k = int(0.25 * SR); talk = np.convolve(talk, np.ones(k) / k, "same").clip(0, 1)
m = read(P / "assets/music/violin-b-legato-swell.mp3")[:N]; m = np.pad(m, (0, N - len(m)))
m *= 10 ** ((VOICE_DB - rms_db(m)) / 20)
m *= 10 ** ((-18 * talk - 8 * (1 - talk)) / 20)
m *= np.clip((END + TAIL - t) / 1.4, 0, 1)                    # fades out with the picture

# SFX cues: (file, edit time the peak lands on, dB under the voice)
LAND = 0.30      # rise/punch entrances land ~9 frames after they start; peak a touch before full stop
CUES = [
    ("whoosh-01", 1.98 + 0.14, 15),    # comparing (slide)
    ("thud-03",   3.92 + LAND, 14),    # tools
    ("whoosh-04", 7.58 + 0.14, 16),    # myself (slide)
    ("whoosh-01", 9.00 + 0.10, 17),    # black card dissolves in (was hit-03 boom: "too jarring", his note)
    ("swish-03",  9.80 + 0.20, 15),    # INSPIRATION wipes in
    ("whoosh-02", 12.52 + LAND, 11),   # POSSIBLE (punch)
    ("thud-02",   14.54 + LAND, 11),   # SCARCITY (punch)
    ("swish-01",  15.02 + 0.14, 16),   # mindset
    ("thud-03",   16.76 + LAND, 14),   # less for you
    ("whoosh-01", 18.28 + 0.14, 15),   # someone else
    ("thud-02",   20.54 + LAND, 11),   # WATCH
    ("whoosh-04", 22.66 + 0.06, 14),   # grid card in
    ("thud-03",   23.68 + LAND, 14),   # possible?
    ("hit-03",    25.70 + LAND, 10),   # HEAL
    ("swish-01",  26.52 + 0.14, 16),   # in myself
]
meta = {}
cr = json.load(open(SFX / "credits.json"))
for it in (cr if isinstance(cr, list) else cr.get("items", list(cr.values()))):
    meta[it.get("name") or it.get("file") or it.get("id")] = it
fx = np.zeros(N, np.float32)
for name, land, under in CUES:
    s = read(SFX / f"{name}.wav")
    pk = int(np.argmax(np.abs(np.convolve(s, np.ones(SR // 100) / (SR // 100), "same"))))   # measured peak
    s = s * 10 ** ((VOICE_DB - under - rms_db(s)) / 20)
    a = int(round(land * SR)) - pk
    if a < 0:
        s, a = s[-a:], 0
    s = s[:N - a]
    fx[a:a + len(s)] += s

mix = voice + m + fx
pk = np.abs(mix).max()
if pk > 0.89:
    mix *= 0.89 / pk
st = np.repeat(mix[:, None], 2, 1)
o = wave.open(str(P / "work/audio/mix_final.wav"), "wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR)
o.writeframes((st * 32767).astype(np.int16).tobytes()); o.close()
print(f"mix {N / SR:.2f} s, peak {20 * np.log10(np.abs(mix).max()):.1f} dBFS, sfx cues {len(CUES)}")
