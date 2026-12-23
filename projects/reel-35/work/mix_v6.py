"""reel-35 sound: voice + his song (Life Is Good) + 5 soft effects -> work/audio/mix.wav (48 kHz stereo, 45.133 s).
The bass drop (23.66 s in) lands on edit 12.167, the cut right after "he is a piece of"; the music stops for the last
half second of the joke so the drop hits harder. Recipe from projects/reel-32/work/mix.py.   python3 work/mix.py"""
import numpy as np, soundfile as sf, scipy.signal as ss, subprocess
SR=48000; N=1354*1600; DROP,EDIT=23.66,12.1667; UNDER=(17.0,14.0); GAP_UP=3.0; SFX_UNDER=6
STOP=(11.66,12.1667)          # music silent on "a piece of"
CUES=[("swish.wav",4.93,.07,-3),("thud.wav",15.42,.12,0),("thud.wav",16.32,.12,0),("thud.wav",17.12,.12,2),("swish.wav",33.72,.07,-3)]
def load(p):
    r=subprocess.run(["ffmpeg","-v","error","-i",p,"-ar",str(SR),"-ac","2","-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
def fit(x): return np.pad(x[:N],((0,max(0,N-len(x))),(0,0)))
subprocess.run(["ffmpeg","-v","error","-y","-i","work/cut/voice.wav","-af","highpass=f=70,acompressor=threshold=0.08:ratio=3:attack=4:release=90:knee=4:makeup=1","-ac","2","-c:a","pcm_f32le","work/audio/_vc.wav"],check=True)
v=fit(load("work/audio/_vc.wav")); s=load("assets/music/life-is-good.mp3"); a=round((DROP-EDIT)*SR); m=s[a:a+N].copy()
ve=np.sqrt(np.convolve(v.mean(1)**2,np.ones(2400)/2400,"same")); act=20*np.log10(ve+1e-9)>-38; vr=rms(v[act])
hold=np.convolve(act.astype(float),np.ones(12000),"same")>0; D=round(EDIT*SR); g=np.zeros(N); T=np.arange(N)/SR
on=act&~((T>STOP[0])&(T<STOP[1]))
for sl,u in ((slice(0,D),UNDER[0]),(slice(D,N),UNDER[1])): g[sl]=vr-u-rms(m[sl][on[sl]])
g=g+ss.sosfiltfilt(ss.butter(2,4/(SR/2),output="sos"),np.where(hold,0.,GAP_UP))
f=np.ones(N); f[:240]=np.linspace(0,1,240); n=round(.6*SR); f[-n:]=np.linspace(1,0,n)**1.5
f*=np.interp(T,[STOP[0]-.05,STOP[0],STOP[1]-.012,STOP[1]-.004],[1,0,0,1]); m=m*(10**(g/20)*f)[:,None]
fx=np.zeros((N,2)); vp=20*np.log10(np.percentile(np.abs(v[act]),99.5))
for name,t,hit,trim in CUES:
    q=load("assets/sfx/"+name); q*=10**((vp-SFX_UNDER+trim)/20)/np.abs(q).max(); i=round((t-hit)*SR); fx[i:i+len(q)]+=q
def lufs(p):
    e=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[1]
    return float(e.split("I:")[1].split("LUFS")[0]),float(e.split("Peak:")[1].split("dBFS")[0])
sf.write("work/audio/_pre.wav",(v+m+fx).astype(np.float32),SR,subtype="FLOAT"); k=10**((-14-lufs("work/audio/_pre.wav")[0])/20)
for n_,st in (("voice",v),("music",m),("sfx",fx)): sf.write(f"work/audio/_stem_{n_}.wav",(st*k).astype(np.float32),SR,subtype="FLOAT")
subprocess.run(["ffmpeg","-v","error","-y","-i","work/audio/_pre.wav","-af",f"volume={k:.5f},alimiter=limit=0.84:attack=3:release=60:level=disabled:latency=1","-c:a","pcm_s16le","work/audio/mix.wav"],check=True)
o=load("work/audio/mix.wav"); print("samples",len(o),N,"LUFS / true peak",lufs("work/audio/mix.wav"),"gain %.1f peak in %.1f"%(20*np.log10(k),20*np.log10(np.abs((v+m+fx)*k).max())))
for lab,x,y in (("before drop",0,D),("after drop",D,N)): q=on[x:y]; print(lab,"voice minus music %.1f dB"%(rms(v[x:y][q])-rms(m[x:y][q])))
for w in range(0,45,3):
    z=slice(w*SR,min(N,(w+3)*SR)); q=on[z]; print(w,"%.0f"%(rms(v[z][q])-rms(m[z][q])),end=" | ")
r=load("work/cut/voice.wav").mean(1)[:20*SR]; oo=o[:20*SR].mean(1); c=ss.correlate(oo,r,"full",method="fft"); print("\nvoice lag samples",int(np.argmax(np.abs(c)))-(len(r)-1)-0)
b=ss.sosfiltfilt(ss.butter(4,[30,120],"band",fs=SR,output="sos"),m.mean(1)); e=np.sqrt(np.convolve(b**2,np.ones(480)/480,"same")); print("drop heard at",np.argmax(e[11*SR:14*SR]>e[11*SR:14*SR].max()*.4)/SR+11)
for name,t,h_,_ in CUES: w=slice(round((t-.03)*SR),round((t+.12)*SR)); print(name,t,"sfx %.0f voice %.0f music %.0f"%tuple(20*np.log10(np.abs(z[w]*k).max()+1e-9) for z in (fx,v,m)),end=" | ")
