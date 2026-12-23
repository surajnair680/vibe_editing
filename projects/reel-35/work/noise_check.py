import soundfile as sf,numpy as np,scipy.signal as ss
r,sr=sf.read('work/cut/voice.wav');r=r if r.ndim==1 else r.mean(1);c,_=sf.read('work/audio/voice_iso.wav');n=min(len(r),len(c));r,c=r[:n],c[:n]
k=ss.correlate(c,r,'full',method='fft');lag=int(np.argmax(k))-(n-1);print('lag samples',lag)
if lag: c=np.roll(c,-lag)
g=(r@c)/(c@c);d=r-g*c;db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-7);print('gain match %.2f'%g)
print('per 1.5 s raw floor / clean floor (quietest 10%), removed level')
h=960
for s in np.arange(0,45,1.5):
    z=slice(int(s*sr),int((s+1.5)*sr));q=lambda x:np.percentile([db(x[z][i:i+h]) for i in range(0,len(x[z])-h,h)],10);print(f'{s:.1f}: {q(r):.0f}/{q(c*g):.0f} {db(d[z]):.0f}',end=' | ')
# tonal events (horns) in what was removed
f,t,S=ss.stft(d,sr,nperseg=4096,noverlap=3072);P=20*np.log10(np.abs(S)+1e-7);_,_,C=ss.stft(c*g,sr,nperseg=4096,noverlap=3072);Q=20*np.log10(np.abs(C)+1e-7)
b=(f>300)&(f<4000);X=P[b];m=np.median(X,0);pk=X.max(0);fr=f[b][X.argmax(0)];ev=[(t[i],fr[i],pk[i],Q[b][X[:,i].argmax(),i]) for i in range(len(t)) if pk[i]-m[i]>28 and pk[i]>-62]
print('\ntonal removed: time freq level / left after');last=-9
for e in ev:
    if e[0]-last>.25: print('%.2fs %.0fHz %.0f/%.0f'%e,end=' | ')
    last=e[0]
