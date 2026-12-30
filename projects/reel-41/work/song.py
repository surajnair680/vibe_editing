import numpy as np,soundfile as sf
from scipy.signal import stft
y,sr=sf.read("work/audio/garou.wav"); y=y.mean(1); f,t,Z=stft(y,sr,nperseg=2048,noverlap=2048-480); P=np.abs(Z)**2; db=lambda x:10*np.log10(x+1e-12)
g=lambda a,c:P[(f>=a)&(f<c)].sum(0); lo,mi,hi,al=g(30,130),g(300,3000),g(5000,12000),g(30,15000)
print("  s   all   low   mid  high")
for s in range(int(t[-1])):
    m=(t>=s)&(t<s+1); print(f"{s:3d} {db(al[m].mean()):6.1f} {db(lo[m].mean()):6.1f} {db(mi[m].mean()):6.1f} {db(hi[m].mean()):6.1f} ","#"*int(max(0,db(lo[m].mean())+45)/1.5))
