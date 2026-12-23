"""reel-35 sound: voice + his instrumental (Life Is Good, second half) + 5 soft effects -> work/audio/mix.wav (48 kHz, 45.133 s).
Song 2:55 to 3:41. Its own 3 s silence (184.0 to 187.16) sits under the trainer joke; drop 1 (187.161) lands on edit 12.167, the
cut after "a piece of"; drop 2 (210.822) on 35.900, "Total daily protein intake" (72 ms added inside the quiet break before it).
Voice: assets/voice/voice_iso.mp3 (ElevenLabs clean-up of work/cut/voice.wav, horns removed; never pay for it again).
python3 work/mix.py      (mix_v7.py = quieter beats, raw voice; mix_v6.py = the vocal version he replaced)"""
import numpy as np, soundfile as sf, scipy.signal as ss, subprocess
SR=48000; N=1354*1600; START,DROP,EDIT=175.09,187.161,12.1667; DROP2,EDIT2=210.822,35.9; UNDER=(12.0,10.0); GAP_UP=3.0; SFX_UNDER=6     # his note on v7: beats a bit louder (+4 dB), voice still on top
SIL=(184.6,186.9)             # inside the song's silence: the join between the two pieces
CUES=[("swish.wav",4.93,.07,-3),("thud.wav",15.42,.12,0),("thud.wav",16.32,.12,0),("thud.wav",17.12,.12,2),("swish.wav",33.72,.07,-3)]
def load(p):
    r=subprocess.run(["ffmpeg","-v","error","-i",p,"-ar",str(SR),"-ac","2","-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
def fit(x): return np.pad(x[:N],((0,max(0,N-len(x))),(0,0)))
subprocess.run(["ffmpeg","-v","error","-y","-i","assets/voice/voice_iso.mp3","-af","atrim=start=0.002,asetpts=PTS-STARTPTS,highpass=f=70,acompressor=threshold=0.08:ratio=3:attack=4:release=90:knee=4:makeup=1","-ac","2","-c:a","pcm_f32le","work/audio/_vc.wav"],check=True)
v=fit(load("work/audio/_vc.wav")); s=load("assets/music/life-is-good-instrumental.mp3"); S=lambda t:round(t*SR); m=np.zeros((N,2))
p1=s[S(START):S(SIL[0])]; m[:len(p1)]=p1                                   # opening, its first hit on frame 0
i2=S(EDIT-(DROP-SIL[1])); J=S(209.6); X=S(.15); ex=S(EDIT2-EDIT)-S(DROP2-DROP)    # extra samples hidden in the break
q=np.linspace(0,1,X)[:,None]; a,b=s[S(SIL[1]):J+X].copy(),s[J-ex:]; a[-X:]=a[-X:]*np.cos(q*np.pi/2)+b[:X]*np.sin(q*np.pi/2)
p2=np.vstack([a,b[X:]])[:N-i2]; m[i2:i2+len(p2)]=p2; print("hidden stretch %.0f ms"%(ex/SR*1000))
ve=np.sqrt(np.convolve(v.mean(1)**2,np.ones(2400)/2400,"same")); act=20*np.log10(ve+1e-9)>-38; vr=rms(v[act])
hold=np.convolve(act.astype(float),np.ones(12000),"same")>0; D=round(EDIT*SR); g=np.zeros(N); T=np.arange(N)/SR
mu=np.sqrt(np.convolve(m.mean(1)**2,np.ones(9600)/9600,'same')); on=act&(20*np.log10(mu+1e-9)>-24)      # levels measured where the beat plays
for sl,u in ((slice(0,D),UNDER[0]),(slice(D,N),UNDER[1])): g[sl]=vr-u-rms(m[sl][on[sl]])
talk=ss.sosfiltfilt(ss.butter(2,5/(SR/2),output="sos"),hold.astype(float)).clip(0,1)[:,None]      # while he talks, dip the music's speech range only
band=ss.sosfiltfilt(ss.butter(1,[900,4500],"band",fs=SR,output="sos"),m,axis=0); CARVE=.45; m=m-band*CARVE*talk
g=g+ss.sosfiltfilt(ss.butter(2,4/(SR/2),output="sos"),np.where(hold,0.,GAP_UP))
f=np.ones(N); f[:240]=np.linspace(0,1,240); n=round(.6*SR); f[-n:]=np.linspace(1,0,n)**1.5
m=m*(10**(g/20)*f)[:,None]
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
r=load("work/cut/voice.wav").mean(1)[:20*SR]; oo=o[:20*SR].mean(1); c=ss.correlate(oo,r,"full",method="fft"); print("\nvoice lag samples",int(np.argmax(np.abs(c)))-(len(r)-1)-0)
b=ss.sosfiltfilt(ss.butter(4,[30,120],"band",fs=SR,output="sos"),m.mean(1)); e=np.sqrt(np.convolve(b**2,np.ones(480)/480,"same")); 
for lo_,hi_ in ((0,.5),(11.5,13),(35.2,36.6)): w=e[S(lo_):S(hi_)]; print("bass hit at %.3f"%(np.argmax(w>.35*w.max())/SR+lo_),end=" | ")
print("music 9.3 to 12.1: %.0f dB, voice there %.0f"%(rms(m[S(9.3):S(12.1)]*k),rms(v[S(9.3):S(12.1)]*k)))
for name,t,h_,_ in CUES: w=slice(round((t-.03)*SR),round((t+.12)*SR)); print(name,t,"sfx %.0f voice %.0f music %.0f"%tuple(20*np.log10(np.abs(z[w]*k).max()+1e-9) for z in (fx,v,m)),end=" | ")
