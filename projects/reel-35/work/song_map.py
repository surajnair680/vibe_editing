import soundfile as sf,numpy as np,sys
from scipy.signal import butter,sosfiltfilt
x,sr=sf.read(sys.argv[1]);m=x.mean(1);print('dur',len(m)/sr)
B=lambda a,b:sosfiltfilt(butter(4,[a,b],'band',fs=sr,output='sos'),m)
lo,mi,hi=B(30,120),B(300,3000),B(6000,16000);h=480;n=len(m)//h
E=[np.sqrt((v[:n*h].reshape(n,h)**2).mean(1)) for v in(lo,mi,hi)]
on=lambda q,th:sum(1 for i in range(1,len(q)) if q[i]-q[i-1]>th)
print('t: low mid high dB, hat hits, bass hits per 4 s')
for s in range(0,n//100-3,4):
    z=slice(s*100,s*100+400); print(f'{s//60}:{s%60:02d}',*[f'{20*np.log10(np.sqrt((v[z]**2).mean())+1e-6):.0f}' for v in E],on(E[2][z],.01),on(E[0][z],.03),end=' | ')
lb=np.array([20*np.log10(np.sqrt((E[0][i:i+10]**2).mean())+1e-6) for i in range(0,n-10,10)])
print('\nbass comes in after >=3 s without:')
q=0
for i,v in enumerate(lb):
    if v>-22:
        if q>=25: print(f'{i/10//60:.0f}:{i/10%60:04.1f} after {q/10:.1f}s quiet',end=' | ')
        q=0
    else: q+=1
for a,b in((0.2,.4),(.4,.6),(.6,.8),(.75,.95)):
    f=np.maximum(np.diff(np.log(E[2][int(a*n):int(b*n)]+1e-3)),0); r=[(abs((f*np.exp(-2j*np.pi*np.arange(len(f))*p/6000)).sum()),p) for p in np.arange(60,180,.05)]; print('\nbpm',a,[round(p,1) for _,p in sorted(r)[::-1][:6]],end='')
