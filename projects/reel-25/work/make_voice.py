"""reel-25 voice: ElevenLabs isolated voice, cut on the voice envelope (10 ms steps).
Removes the 6.7 s lead-in, the 'Agar ye--' false start and the three retakes of 'Ab ye harsh reality'."""
import json, numpy as np, soundfile as sf
SEG = [  # source seconds (isolated voice), cut in silence
    (6.30, 25.20),   # inhale before 'Tumne' ... 'dhyaan se ye baat suno.'  ('Agar ye--' starts 25.27)
    (26.40, 47.62),  # 'agar ek amazing physique' ... 'There is no way around it.'
    (64.30, 106.10), # end of inhale before the good take 'Ab ye harsh reality' ... 'See you in the next one.'
]
a, sr = sf.read('work/audio/iso.wav')
f = int(0.01 * sr)
parts = []
for s, e in SEG:
    p = a[int(round(s * sr)):int(round(e * sr))].copy()
    p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f)
    parts.append(p)
out = np.concatenate(parts)
sf.write('out/reel-25_voice_v1.wav', out, sr, subtype='PCM_24')
json.dump({'source': 'assets/el/voice_isolated.mp3', 'segments': SEG}, open('work/voice_cut.json', 'w'), indent=1)
print('length %.2f s, peak %.1f dBFS' % (len(out) / sr, 20 * np.log10(np.abs(out).max())))
