"""reel-27 music (his pick, 2026-12-10): The Box (official instrumental), assets/music/the_box_instrumental.mp3.
- The 808 drop (17.06 s into the track) lands on the first B-roll cut, where the voiceover starts (edit 11.37 s);
  the quiet melodic intro before it plays under the reaction part, so the vibe is there from 0:00.
- Ducked from the dialogue envelope (Salman, his reaction, the voiceover): about 18 dB under the voice while anyone
  talks, 11 dB under in the gaps, smooth attack 60 ms / release 350 ms. A 3 dB dip at 1.5-4 kHz keeps the words clear.
- Short fade out over the last second. 117.6 bpm (beat 0.51 s)."""
import os, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DROP_SRC, DROP_AT = 17.06, 341 / 30            # drop in the track -> edit time of the first B-roll cut
UNDER_TALK, UNDER_GAP = -16.0, -9.0            # measured (RMS of the stems while he talks): music about 13 dB under the voice, his reel-25 level
INTRO_LIFT = 8.0                               # the intro is quiet: lift it under the reaction part (dB)           # music level relative to the voice's speaking level (dB)
VER = "1"


def track(sr=48000):
    w = f"{ROOT}/work/audio/box.wav"
    if not os.path.exists(w):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{ROOT}/assets/music/the_box_instrumental.mp3",
                        "-ar", str(sr), "-ac", "2", w], check=True)
    return sf.read(w)[0]


def env(x, sr, hop):
    n = len(x) // hop; return np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)


def bed(dialogue, sr=48000):
    """stereo music (len(dialogue) x 2), ducked under the mono dialogue"""
    m = track(sr); off = int((DROP_SRC - DROP_AT) * sr); n = len(dialogue)
    mus = m[off:off + n]
    if len(mus) < n: mus = np.vstack([mus, np.zeros((n - len(mus), 2))])
    sos = butter(2, [1500, 4000], btype="band", fs=sr, output="sos")
    mus = mus - 0.29 * sosfilt(sos, mus, axis=0)                              # ~3 dB presence dip
    hop = sr // 100                                                           # 10 ms
    v = env(dialogue, sr, hop); vdb = 20 * np.log10(v)
    talk_lvl = np.percentile(vdb[vdb > vdb.max() - 30], 60)                   # typical speaking level
    talking = vdb > talk_lvl - 14
    # hold "talking" 150 ms past each word so the music doesn't pump between syllables
    k = 15; held = np.convolve(talking.astype(float), np.ones(k), "full")[:len(talking)] > 0
    mus_lvl = 20 * np.log10(env(mus.mean(1), sr, hop)[sr // hop * 12: sr // hop * 40].mean())   # body of the track
    target = np.where(held, talk_lvl + UNDER_TALK, talk_lvl + UNDER_GAP) - mus_lvl
    target[: int(DROP_AT * sr / hop)] += INTRO_LIFT
    g = np.empty_like(target); g[0] = target[0]
    a_att, a_rel = np.exp(-1 / 6), np.exp(-1 / 35)                            # 60 ms down, 350 ms up
    for i in range(1, len(g)):
        a = a_att if target[i] < g[i - 1] else a_rel
        g[i] = a * g[i - 1] + (1 - a) * target[i]
    gs = np.interp(np.arange(n) / hop, np.arange(len(g)), 10 ** (g / 20))
    out = mus * gs[:, None]
    f = sr; out[-f:] *= np.linspace(1, 0, f)[:, None] ** 2                    # last second fades out
    return out
