"""reel-21 sound design: real recorded sounds from Openverse placed on the text moments, over the
version D mix (voice + "A Moment Forever"). Each sound's peak is placed on its frame (peak found in the file).

Levels (his note "keep the sfx subtle", 2026-12-01): measured over each cue's stretch, impacts sit about
10 dB under his voice and whooshes, pops and the riser about 13 to 16 dB under. First pass had the impacts
only 3 to 4 dB under the voice.
Writes work/audio/sfx_layer.wav, work/audio/mix_DS.wav and out/reel-21-v1.mp4.
"""
import subprocess, wave, json, numpy as np

SR = 48000
REEL = 31.531
F = 1001 / 24000
D = "assets/sfx/openverse/"
# (sound, where its peak lands on the reel (s), level vs voice (dB), pan -1..1, note)
CUES = [
    ("pop-03",    5.88 + 2 * F,       -12, -0.1, '"control" rises'),
    ("riser-01",  10.11 + 0.04,       -12,  0.0, 'builds into "BACKWARDS"'),
    ("whoosh-01", 11.37 + 3 * F,      -10, -0.35, '"behavior," slides in from the left'),
    ("whoosh-04", 12.23 + 3 * F,      -10,  0.35, '"thoughts." slides in from the right'),
    ("swish-04",  18.69 + 3 * F,      -9,  0.3, '"from the other end." slides in'),
    ("impact-04", 21.30 + 9 * F,      -12,  0.0, '"FOOLISH" lands'),
    ("impact-01", 26.55 + 9 * F,      -12,  0.0, '"BEHAVIOR" lands'),
    ("pop-04",    30.41 + 2 * F,      -14,  0.1, '"follow." rises'),
]


def read(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def rms_active(x):
    m = np.abs(x).mean(1)
    win = SR // 100
    n = len(m) // win
    e = np.sqrt((m[:n * win].reshape(n, win) ** 2).mean(1))
    edb = 20 * np.log10(e + 1e-9)
    act = edb > edb.max() - 20
    return np.sqrt(np.mean(e[act] ** 2))


voice = read("work/audio/cut.wav")
v_rms = rms_active(voice)
base = read("work/audio/mix_D.wav")[: int(REEL * SR)]
layer = np.zeros_like(base)
report = []
for name, t_peak, lvl, pan, note in CUES:
    s = read(D + name + ".wav")
    env = np.abs(s).mean(1)
    pk = int(np.argmax(np.convolve(env, np.ones(240) / 240, "same")))
    g = v_rms * 10 ** (lvl / 20) / (rms_active(s) + 1e-12)
    s = s * g
    s[:, 0] *= np.sqrt(0.5 * (1 - pan)) * np.sqrt(2)
    s[:, 1] *= np.sqrt(0.5 * (1 + pan)) * np.sqrt(2)
    i0 = int(round(t_peak * SR)) - pk
    a, b = max(0, i0), min(len(layer), i0 + len(s))
    layer[a:b] += s[a - i0:b - i0]
    report.append(dict(sound=name, moment=note, peak_on_reel_s=round(t_peak, 3), starts_s=round(i0 / SR, 3),
                       level_vs_voice_db=lvl, pan=pan))
mix = base + layer
peak = np.abs(mix).max()
if peak > 0.98:
    mix *= 0.98 / peak


def write(path, x):
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


write("work/audio/sfx_layer.wav", layer)
write("work/audio/mix_DS.wav", mix)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/reel-21-text-v1-deliver.mp4", "-i", "work/audio/mix_DS.wav",
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", f"apad=whole_dur={756 * 1001 / 24000:.6f}", "-c:a", "aac", "-b:a", "256k",  # keep all 756 frames (-shortest dropped 3)
                   
                "-movflags", "+faststart", "out/reel-21-v1.mp4"], check=True)
json.dump(dict(cues=report, peak_scaled=bool(peak > 0.98)), open("work/audio/sfx_cues.json", "w"), indent=1)
for r in report:
    print(r)
print("peak scaled:", peak > 0.98, round(float(peak), 3))
