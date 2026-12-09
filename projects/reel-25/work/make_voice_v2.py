"""reel-25 voice v2: hook1 -> hook2 -> hook3 -> body. Each hook is his own recording, ElevenLabs-isolated
(assets/el/hookN_isolated.mp3), trimmed on the voice envelope (inhale kept, tail decayed to the floor).
Body = voice v1 from 8.20 s (just before his inhale for 'This is bulking'), i.e. without the old 'Tumne chaar saal' hook.
Writes work/voice_v2_markers.json with where each part sits, so the hooks can be split into separate reels later."""
import json, numpy as np, soundfile as sf, subprocess
SR = 48000
HOOKS = {1: (2.40, 13.10), 2: (2.55, 10.45), 3: (2.80, 11.25)}  # source seconds in work/audio/hookN_iso.wav
GAP_HOOKS, GAP_BODY, LEAD = 0.80, 0.10, 0.30
def fade(p, f=int(0.01*SR)):
    p = p.copy(); p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f); return p
def active_rms(a):
    h = SR // 100; fr = [a[i*h:(i+1)*h] for i in range(len(a)//h)]
    fr = [x for x in fr if 20*np.log10(np.sqrt(np.mean(x**2)) + 1e-9) > -35]
    return np.sqrt(np.mean(np.concatenate(fr)**2))
v, _ = sf.read('out/reel-25_voice_v1.wav')
ref = active_rms(v[int(8.2*SR):])
body = fade(v[int(8.20*SR):])
parts, marks, t = [np.zeros(int(LEAD*SR))], [], LEAD
for i, (s, e) in HOOKS.items():
    a, _ = sf.read(f'work/audio/hook{i}_iso.wav')
    p = fade(a[int(s*SR):int(e*SR)]); p *= ref / active_rms(p)   # same speech loudness as the body
    marks.append({'part': f'hook{i}', 'start': round(t, 3), 'end': round(t + len(p)/SR, 3), 'source': [s, e]})
    parts += [p, np.zeros(int((GAP_HOOKS if i < 3 else GAP_BODY)*SR))]
    t += len(p)/SR + (GAP_HOOKS if i < 3 else GAP_BODY)
marks.append({'part': 'body', 'start': round(t, 3), 'end': round(t + len(body)/SR, 3), 'source': ['voice_v1', 8.20]})
out = np.concatenate(parts + [body])
pk = np.abs(out).max()
if pk > 0.97: out *= 0.97 / pk
sf.write('out/reel-25_voice_v2.wav', out, SR, subtype='PCM_24')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'out/reel-25_voice_v2.wav', '-c:a', 'aac', '-b:a', '256k', 'out/reel-25_voice_v2.m4a'])
json.dump(marks, open('work/voice_v2_markers.json', 'w'), indent=1)
for m in marks: print(m['part'], m['start'], m['end'])
print('total %.2f s' % (len(out)/SR))
