"""Put each TTS hook in front of his real voice (voice v1 from 8.20 s, just before his inhale for 'This is bulking').
Hook loudness matched to his own first line (active-speech RMS)."""
import numpy as np, soundfile as sf, subprocess, sys
SR = 48000
def env(a):
    h = SR // 100; return 20 * np.log10(np.array([np.sqrt(np.mean(a[i*h:(i+1)*h]**2)) for i in range(len(a)//h)]) + 1e-9)
def active_rms(a):
    e = env(a); h = SR // 100
    fr = [a[i*h:(i+1)*h] for i in range(len(e)) if e[i] > -35]
    return np.sqrt(np.mean(np.concatenate(fr)**2))
v, _ = sf.read('out/reel-25_voice_v1.wav')
ref = active_rms(v[:int(8.04*SR)])
rest = v[int(8.20*SR):]
for t in sys.argv[1:]:
    a, _ = sf.read(f'work/audio/hook_{t}.wav'); e = env(a)
    on = max(0, np.argmax(e > -45) - 5); off = min(len(e), len(e) - np.argmax(e[::-1] > -45) + 15)
    h = a[on*SR//100: off*SR//100] * (ref / active_rms(a))
    f = int(0.01*SR); h[:f] *= np.linspace(0, 1, f); h[-f:] *= np.linspace(1, 0, f)
    out = np.concatenate([np.zeros(int(0.40*SR)), h, np.zeros(int(0.10*SR)), rest])
    pk = np.abs(out).max()
    if pk > 0.97: out *= 0.97 / pk
    sf.write(f'out/reel-25_voice_hook-{t}.wav', out, SR, subtype='PCM_24')
    sf.write(f'out/hook-{t}_only.wav', h, SR, subtype='PCM_24')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/reel-25_voice_hook-{t}.wav','-c:a','aac','-b:a','256k',f'out/reel-25_voice_hook-{t}.m4a'])
    print(t, 'hook %.2f s, total %.2f s' % (len(h)/SR, len(out)/SR))
