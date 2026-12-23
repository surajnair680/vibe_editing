"""reel-36 sound: his cleaned voice + Life Is Good instrumental (same song as Day 80). No sound effects yet (he has not answered).
Music starts on a hit at 0:00, the song's own silence sits under "then your trainer is a piece of...", drop 1 (187.161) lands on the cut to
the study (8.133), a short stop, then drop 2 (210.822) lands on his before/after (20.367)."""
import numpy as np, soundfile as sf, scipy.signal as ss, subprocess
SR=48000
N=859*1600
DROP,EDIT=187.161,8.1333
DROP2,EDIT2=210.822,20.3667
SILIN=184.45
GAP=.42
UNDER=(12.0,10.0)
GAP_UP=2.0
def load(p):
    r=subprocess.run(["ffmpeg","-v","error","-i",p,"-ar",str(SR),"-ac","2","-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
S=lambda t:round(t*SR); rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-12); sos=lambda n,f,k:ss.butter(n,np.array(f)/(SR/2),k,output="sos")
s=load("assets/music/life-is-good-instrumental.mp3")
def hits(a,b):
    x=ss.sosfiltfilt(sos(4,[30,120],"band"),s[S(a):S(b)].mean(1)); e=np.sqrt(np.convolve(x**2,np.ones(480)/480,"same"))[::48]; d=np.maximum(e[10:]-e[:-10],0); p,_=ss.find_peaks(d,height=.35*d.max(),distance=150); return np.round(a+p/1000+.005,3)
h=hits(174.5,184.2); print("hits",h); START=min(h,key=lambda t:abs(t-178.47))-.012; print("start",START)
vraw=load("work/audio/cut_voice.wav"); subprocess.run(["ffmpeg","-v","error","-y","-i","work/audio/cut_voice.wav","-af","highpass=f=70,acompressor=threshold=0.08:ratio=3:attack=4:release=90:knee=4:makeup=1","-ac","2","-c:a","pcm_f32le","work/audio/_vc.wav"],check=True)
v=load("work/audio/_vc.wav")[:N]; v=np.pad(v,((0,N-len(v)),(0,0))); m=np.zeros((N,2))
D,D2=S(EDIT),S(EDIT2)
def fade(x,n,out=True): x=x.copy(); r=np.linspace(1,0,n)[:,None] if out else np.linspace(0,1,n)[:,None]; (x.__setitem__(slice(-n,None),x[-n:]*r) if out else x.__setitem__(slice(0,n),x[:n]*r)); return x
p1=fade(s[S(START):S(SILIN)],S(.2)); m[:len(p1)]+=p1
pre=S(.02); a=s[S(DROP)-pre:S(DROP)-pre+(D2-D)-S(GAP)]; a=fade(fade(a,240,False),S(.09)); m[D-pre:D-pre+len(a)]+=a
b=fade(s[S(DROP2)-pre:S(DROP2)-pre+N-D2+pre],240,False); m[D2-pre:]+=b
ve=np.sqrt(np.convolve(v.mean(1)**2,np.ones(2400)/2400,"same")); act=20*np.log10(ve+1e-9)>-38; vr=rms(v[act])
hold=np.convolve(act.astype(float),np.ones(12000),"same")>0; g=np.zeros(N)
mu=np.sqrt(np.convolve(m.mean(1)**2,np.ones(9600)/9600,"same")); on=act&(20*np.log10(mu+1e-9)>-24)
for sl,u in ((slice(0,D),UNDER[0]),(slice(D,D2),UNDER[1]),(slice(D2,N),UNDER[1])): g[sl]=vr-u-rms(m[sl][on[sl]])
g+=ss.sosfiltfilt(sos(2,4,"low"),np.where(hold,0.,GAP_UP)); talk=ss.sosfiltfilt(sos(2,5,"low"),hold.astype(float)).clip(0,1)[:,None]
m=m-ss.sosfiltfilt(sos(1,[900,4500],"band"),m,axis=0)*.45*talk
f=np.ones(N); f[:240]=np.linspace(0,1,240); n=S(.6); f[-n:]=np.linspace(1,0,n)**1.5; m=m*(10**(g/20)*f)[:,None]
def lufs(p):
    e=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[1]
    return float(e.split("I:")[1].split("LUFS")[0]),float(e.split("Peak:")[1].split("dBFS")[0])
sf.write("work/audio/_pre.wav",(v+m).astype(np.float32),SR,subtype="FLOAT"); k=10**((-14-lufs("work/audio/_pre.wav")[0])/20)
for n_,st in (("voice",v),("music",m)): sf.write(f"work/audio/_stem_{n_}.wav",(st*k).astype(np.float32),SR,subtype="FLOAT")
subprocess.run(["ffmpeg","-v","error","-y","-i","work/audio/_pre.wav","-af",f"volume={k:.5f},alimiter=limit=0.84:attack=3:release=60:level=disabled:latency=1","-c:a","pcm_s16le","work/audio/mix.wav"],check=True)
o=load("work/audio/mix.wav"); print("samples",len(o),N,"LUFS/peak",lufs("work/audio/mix.wav"))
for lab,x,y in (("open",0,D),("study",D,D2),("after",D2,N)): q=on[x:y]; print(lab,"voice minus music %.1f"%(rms(v[x:y][q])-rms(m[x:y][q])))
c=ss.correlate(o.mean(1),vraw.mean(1),"full",method="fft"); print("voice lag samples",int(np.argmax(np.abs(c)))-(len(vraw)-1))
e=np.sqrt(np.convolve(ss.sosfiltfilt(sos(4,[30,120],"band"),m.mean(1))**2,np.ones(480)/480,"same"))
for a_,b_ in ((0,.4),(7.6,8.8),(19.9,21)): w=e[S(a_):S(b_)]; print("bass in at %.3f"%(a_+np.argmax(w>.35*w.max())/SR))
print("music under joke 6.7-8.1: %.0f, voice %.0f"%(rms(m[S(6.7):S(8.05)]*k),rms(v[S(6.7):S(8.05)]*k)))
