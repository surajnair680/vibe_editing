"""Mono (phone speaker) level of each finished file against the posted mix, in 100 ms steps on the edit clock."""
import subprocess,numpy as np,sys
def rd(f,sp=1):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','48000','-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    n=int(4800/sp); m=x.mean(1); s=np.sqrt((x**2).mean(1)); k=int(len(x)*sp/4800)
    g=lambda z,p=1:np.array([np.sqrt((z[int(i*4800/sp):int(i*4800/sp)+n]**2).mean()+1e-10) for i in range(k)])
    return 20*np.log10(g(m)),20*np.log10(g(s))
mo,so=rd('work/audio/mix.wav')
for n,sp in (('80_V1_1.00x',1),('80_V2_1.10x',1.1),('80_V3_0.95x',.95),('80_V4_1.15x',1.15),('80_V5_0.90x',.9)):
    m,s=rd(f'versions/out/{n}.mp4',sp); k=min(len(m),len(mo)); d=(m[:k]-mo[:k])
    print(n,'mono vs posted: median %.1f dB, 5%% %.1f, worst %.1f at %.1f s, steps more than 3 dB down: %d of %d | width loss median %.1f vs %.1f'%(np.median(d),np.percentile(d,5),d.min(),d.argmin()/10,(d<-3).sum(),k,np.median((m-s)[:k]),np.median((mo-so)[:k])))
