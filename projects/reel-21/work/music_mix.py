"""Fit a music track to reel-21 and mix it under his voice.

- Music from 0:00 (house rule), to the end of the fade to black (31.54 s).
- Window: the 31.5 s stretch of the track whose biggest energy rise lands nearest the BEHAVIOR punch
  (26.55 s on the reel), start snapped to the track's beat grid when a tempo is found.
- Ducking keyed from his voice: music about 18 dB under the voice while he talks (reel-12 lesson),
  about 11 dB under in pauses, smooth 80 ms down / 400 ms up. Voice stays exactly as it is.
- Fades: 0.3 s in, and out with the picture's fade (last 0.45 s).
Writes work/audio/mix_<tag>.wav and out/reel-21-music-<tag>.mp4 (video stream copied from the text v1 delivery).

usage: python3 work/music_mix.py <track.wav> <tag>
"""
import sys, subprocess, wave, json, numpy as np

SR = 48000
REEL = 31.531
PUNCH = 26.55
VIDEO = "out/reel-21-text-v1-deliver.mp4"


def read(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def env(x, win):
    m = x.mean(1) if x.ndim == 2 else x
    n = len(m) // win
    return np.sqrt((m[:n * win].reshape(n, win) ** 2).mean(1) + 1e-12)


def tempo(m):
    """BPM from the onset-strength autocorrelation (60 to 160 BPM), or None."""
    hop = 480
    e = env(m, hop)
    o = np.maximum(np.diff(np.log(e + 1e-6)), 0)
    o -= o.mean()
    ac = np.correlate(o, o, "full")[len(o) - 1:]
    lags = np.arange(len(ac)) * hop / SR
    ok = (lags > 60 / 160) & (lags < 60 / 60)
    if not ok.any():
        return None, 0
    i = np.argmax(np.where(ok, ac, -np.inf))
    strength = ac[i] / (ac[0] + 1e-9)
    return 60 / lags[i], float(strength)


def main(track, tag):
    voice = read("work/audio/cut.wav")[:, 0]
    voice = np.concatenate([voice, np.zeros(int(REEL * SR) - len(voice))]) if len(voice) < REEL * SR else voice[:int(REEL * SR)]
    mus = read(track)
    dur = len(mus) / SR
    bpm, strength = tempo(mus)
    # energy rises in the track (1 s smoothing), pick the window that puts the biggest rise on the punch
    hop = SR // 10
    e = 20 * np.log10(env(mus, hop) + 1e-9)
    k = 10
    sm = np.convolve(e, np.ones(k) / k, "same")
    rise = np.zeros_like(sm); rise[k:] = sm[k:] - sm[:-k]
    best, start = -1e9, 0.0
    for s in np.arange(0, max(0.0, dur - REEL) + 1e-6, 0.1):
        i = int((s + PUNCH) * 10)
        if i < len(rise):
            score = rise[max(0, i - 3):i + 4].max()
            if score > best:
                best, start = score, s
    if bpm and strength > 0.2:
        beat = 60 / bpm
        start = round(start / beat) * beat
        start = min(max(start, 0), max(0.0, dur - REEL))
    seg = mus[int(start * SR):int(start * SR) + int(REEL * SR)]
    if len(seg) < REEL * SR:  # short track: loop it with a 1 s crossfade
        tail = mus[:int(REEL * SR) - len(seg) + SR]
        xf = np.linspace(0, 1, SR)[:, None]
        seg = np.concatenate([seg[:-SR], seg[-SR:] * (1 - xf) + tail[:SR] * xf, tail[SR:]])[:int(REEL * SR)]

    # levels: music RMS (while it plays) set relative to voice RMS (while he speaks)
    vwin = SR // 100
    ve = env(voice, vwin)
    vdb = 20 * np.log10(ve + 1e-9)
    speaking = vdb > (np.percentile(vdb, 95) - 25)
    v_rms = np.sqrt(np.mean(ve[speaking] ** 2))
    m_rms = np.sqrt(np.mean(env(seg, vwin) ** 2))
    base = v_rms / (m_rms + 1e-12)
    # gain curve per 10 ms: -18 dB under voice when talking, -11 dB in pauses, smoothed
    target = np.where(speaking, 10 ** (-18 / 20), 10 ** (-11 / 20))
    g = np.empty_like(target); g[0] = target[0]
    a_dn, a_up = np.exp(-0.01 / 0.08), np.exp(-0.01 / 0.40)
    for i in range(1, len(target)):
        a = a_dn if target[i] < g[i - 1] else a_up
        g[i] = a * g[i - 1] + (1 - a) * target[i]
    gs = np.interp(np.arange(len(seg)) / SR, np.arange(len(g)) * 0.01, g) * base
    t = np.arange(len(seg)) / SR
    fade = np.clip(t / 0.3, 0, 1) * np.clip((REEL - t) / 0.45, 0, 1)
    music = seg * (gs * fade)[:, None]
    mix = music + voice[:len(music), None]
    peak = np.abs(mix).max()
    if peak > 0.98:
        mix *= 0.98 / peak
    out = f"work/audio/mix_{tag}.wav"
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VIDEO, "-i", out, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", f"apad=whole_dur={756 * 1001 / 24000:.6f}", "-c:a", "aac", "-b:a", "256k",  # keep all 756 frames (-shortest dropped 3)
                    "-movflags", "+faststart", f"out/reel-21-music-{tag}.mp4"],
                   check=True)
    # report
    under = 20 * np.log10(np.sqrt(np.mean(env(music, vwin)[speaking[:len(env(music, vwin))]] ** 2)) / v_rms)
    info = dict(track=track, track_s=round(dur, 1), bpm=round(float(bpm), 1) if bpm else None, beat_strength=round(strength, 2),
                window_start_s=round(float(start), 2), music_under_voice_db=round(float(under), 1), peak_scaled=bool(peak > 0.98), window_start_s_float=float(start))
    json.dump(info, open(f"work/audio/mix_{tag}.json", "w"), indent=1)
    print(json.dumps(info))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
