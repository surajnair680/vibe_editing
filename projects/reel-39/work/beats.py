"""Beat grid, energy per second and end point of each music option."""
import sys, librosa, numpy as np
f = sys.argv[1]; y, sr = librosa.load(f, sr=22050)
t, b = librosa.beat.beat_track(y=y, sr=sr, units='time', tightness=200)
rms = librosa.feature.rms(y=y, frame_length=2205, hop_length=2205)[0]; db = 20*np.log10(rms+1e-6)
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512)); fr = librosa.fft_frequencies(sr=sr)
low = S[fr < 150].sum(0); lt = librosa.frames_to_time(np.arange(S.shape[1]), sr=sr)
on = librosa.onset.onset_strength(y=y, sr=sr); 
print(f, 'len', round(len(y)/sr, 2), 'tempo', np.round(t, 2), 'gap', round(float(np.median(np.diff(b))), 4))
print('beats', np.round(b, 2).tolist())
print('dB/s ', [round(float(db[i:i+10].mean()), 1) for i in range(0, len(db), 10)])
print('low/s', [int(low[(lt >= i) & (lt < i+1)].mean()) for i in range(int(lt[-1]))])
print('onset at beats', [round(float(on[min(len(on)-1, int(x*sr/512)+0):int(x*sr/512)+3].max()), 1) for x in b])
print('last sound over -45 dB', round(np.where(db > -45)[0][-1]/10, 1))
