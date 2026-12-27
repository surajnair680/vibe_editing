"""Sound of one trial version: his voice pieces in the new order + the same instrumental laid fresh under them (never cut from the old mix). python3 trials/work/mix.py 81-4
Same recipe and levels as work/mix.py."""
import sys; sys.path.insert(0,'trials/work')
import numpy as np, soundfile as sf, scipy.signal as ss, subprocess, json, versions as X
v_=sys.argv[1]; C=X.V[v_]; ST=X.starts(v_); SR=48000; F=1600; N=ST[-1]*F; A='trials/work/'+v_; subprocess.run(['mkdir','-p',A])
DROP,DROP2,SILIN,GAP,UNDER,GAP_UP=187.161,210.822,184.45,.42,(12.,10.),2.
D,D2=ST[C['drop']]*F,ST[C['drop2']]*F
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ar",str(SR),"-ac","2","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
S=lambda t:round(t*SR); rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-12); sos=lambda n,f,k:ss.butter(n,np.array(f)/(SR/2),k,output="sos")
s=load("assets/music/life-is-good-instrumental.mp3")
def hits(a,b,h=.35):
    x=ss.sosfiltfilt(sos(4,[30,120],"band"),s[S(a):S(b)].mean(1)); e=np.sqrt(np.convolve(x**2,np.ones(480)/480,"same"))[::48]; d=np.maximum(e[10:]-e[:-10],0); p,_=ss.find_peaks(d,height=h*d.max(),distance=150); return np.round(a+p/1000+.005,3)
want=SILIN-(D/SR-2.1533); h=hits(want-3,want+3); START=min(h,key=lambda t:abs(t-want))-.012; print('want start',want,'hits',h,'start',START)
raw=load("work/audio/cut_voice.wav"); P=[]
for a,b in C['parts']:
    x=raw[a*F:b*F].copy(); n=240; r=np.linspace(0,1,n)[:,None]; x[:n]*=r; x[-n:]*=r[::-1]; P.append(x)
j=np.concatenate(P); assert len(j)==N; sf.write(A+'/_j.wav',j,SR,subtype='FLOAT')
subprocess.run(["ffmpeg","-v","error","-y","-i",A+"/_j.wav","-af","highpass=f=70,acompressor=threshold=0.08:ratio=3:attack=4:release=90:knee=4:makeup=1","-ac","2","-c:a","pcm_f32le",A+"/_vc.wav"],check=True)
v=load(A+"/_vc.wav")[:N]; v=np.pad(v,((0,N-len(v)),(0,0))); m=np.zeros((N,2))
def fade(x,n,out=True):
    x=x.copy(); r=np.linspace(1,0,n)[:,None]
    if out: x[-n:]*=r
    else: x[:n]*=r[::-1]
    return x
p1=fade(s[S(START):S(SILIN)],S(.2))[:D]; m[:len(p1)]+=p1
pre=S(.02); a=s[S(DROP)-pre:S(DROP)-pre+(D2-D)-S(GAP)]; m[D-pre:D-pre+len(a)]+=fade(fade(a,240,False),S(.09))
m[D2-pre:]+=fade(s[S(DROP2)-pre:S(DROP2)-pre+N-D2+pre],240,False)
ve=np.sqrt(np.convolve(v.mean(1)**2,np.ones(2400)/2400,"same")); act=20*np.log10(ve+1e-9)>-38; vr=rms(v[act])
hold=np.convolve(act.astype(float),np.ones(12000),"same")>0; g=np.zeros(N)
mu=np.sqrt(np.convolve(m.mean(1)**2,np.ones(9600)/9600,"same")); on=act&(20*np.log10(mu+1e-9)>-24)
R=((slice(0,D),0),(slice(D,D2),1),(slice(D2,N),1))
for sl,u in R: g[sl]=vr-UNDER[u]-rms(m[sl][on[sl]])
g+=ss.sosfiltfilt(sos(2,4,"low"),np.where(hold,0.,GAP_UP)); talk=ss.sosfiltfilt(sos(2,5,"low"),hold.astype(float)).clip(0,1)[:,None]
m=m-ss.sosfiltfilt(sos(1,[900,4500],"band"),m,axis=0)*.45*talk
f=np.ones(N); f[:240]=np.linspace(0,1,240); n=S(.6); f[-n:]=np.linspace(1,0,n)**1.5; m=m*(10**(g/20)*f)[:,None]
def lufs(p):
    e=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[1]
    return float(e.split("I:")[1].split("LUFS")[0]),float(e.split("Peak:")[1].split("dBFS")[0])
sf.write(A+"/_pre.wav",(v+m).astype(np.float32),SR,subtype="FLOAT"); k=10**((-14-lufs(A+"/_pre.wav")[0])/20)
subprocess.run(["ffmpeg","-v","error","-y","-i",A+"/_pre.wav","-af",f"volume={k:.5f},alimiter=limit=0.84:attack=3:release=60:level=disabled:latency=1","-c:a","pcm_s16le",A+"/mix.wav"],check=True)
o=load(A+"/mix.wav"); print("samples",len(o),N,"LUFS/peak",lufs(A+"/mix.wav"))
for sl,_ in R: q=on[sl]; print("part from %.2f voice minus music %.1f dB"%(sl.start/SR,rms(v[sl][q])-rms(m[sl][q])))
c=ss.correlate(o.mean(1),j.mean(1),"full",method="fft"); print("voice lag samples",int(np.argmax(np.abs(c)))-(len(j)-1))
hh=[round((t-DROP2)*30+D2/F,1) for t in hits(DROP2-.05,DROP2+(N-D2)/SR,.2)]; print('beat frames after drop 2 (cut starts at',D2//F,'ends',N//F,')',hh)
