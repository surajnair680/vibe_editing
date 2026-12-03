"""Rough-cut listening previews: voice + each music option, music ducked ~18 dB under the voice, starts at 0:00.
-> out/rough_<option>.mp4"""
import subprocess, wave, numpy as np
from pathlib import Path
P = Path(__file__).resolve().parents[1]; FF = str(Path.home() / ".local/bin/ffmpeg"); SR = 48000
def read_wav(f):
    w = wave.open(str(f)); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a.reshape(-1, w.getnchannels()).mean(1) if w.getnchannels() > 1 else a
voice = read_wav(P / "work/audio/voice_cut.wav")
voice *= 10 ** ((-19 - 20*np.log10(np.sqrt(np.mean(voice[np.abs(voice) > 0.01]**2)))) / 20)   # speech RMS ~ -19 dBFS
n = len(voice); t = np.arange(n) / SR
env = np.sqrt(np.convolve(voice**2, np.ones(SR//50)/(SR//50), "same"))
talk = (env > 10**(-40/20)).astype(np.float32)
k = int(0.25*SR); talk = np.convolve(talk, np.ones(k)/k, "same").clip(0, 1)   # smooth duck in/out
for mp3 in sorted((P / "assets/music").glob("violin-*.mp3")):
    wav = P / f"work/audio/{mp3.stem}.wav"
    subprocess.run([FF, "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", str(SR), str(wav)], check=True)
    m = read_wav(wav)[:n]; m = np.pad(m, (0, n - len(m)))
    m *= 10 ** ((-19 - 20*np.log10(np.sqrt(np.mean(m**2)) + 1e-9)) / 20)   # same loudness as voice...
    gain = 10 ** ((-18 * talk + -8 * (1 - talk)) / 20)                        # ...then 18 dB under while she talks
    fade = np.clip((t[-1] - t) / 1.0, 0, 1)
    mix = voice + m * gain * fade
    mix *= 0.89 / max(1e-6, np.abs(mix).max()) if np.abs(mix).max() > 0.89 else 1
    out = P / f"work/audio/mix_{mp3.stem}.wav"
    o = wave.open(str(out), "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR)
    o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()
    subprocess.run([FF, "-v", "error", "-y", "-i", str(P / "out/rough_video.mp4"), "-i", str(out), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(P / f"out/rough_{mp3.stem}.mp4")], check=True)
    print("wrote", f"out/rough_{mp3.stem}.mp4")
