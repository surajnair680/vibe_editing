"""Song: Garou's speech x Help Urself (his upload). Drop (45.20 s in the song) lands on rep 4 of 28 Dec (edit 10.23, the rep that beats the old 3; he wanted it earlier than rep 5). The reel opens on "All I want" by taking a bit out of the
speech pause at 36.4 to 39.1, at the splice where both sides match best.  python3 work/mix.py -> work/audio/mix.wav, work/words_full.json"""
import json,subprocess,numpy as np,soundfile as sf
y,sr=sf.read("work/audio/garou.wav"); DROP,HIT,D=45.20,307/30,17.8; m=y.mean(1); s=lambda t:int(round(t*sr))
best=[]; w=s(.35); e=m.astype(np.float64)
for L in range(s(DROP-HIT-34.35),s(DROP-HIT-34.24),24):                       # length taken out
    for t in np.arange(36.75,39.05-L/sr-.3,.02):
        a,b=e[s(t)-w:s(t)+w],e[s(t)+L-w:s(t)+L+w]; best.append((float(a@b/np.sqrt((a@a)*(b@b)+1e-9)),t,L))
c,t,L=max(best); start=DROP-HIT-L/sr
print(f"splice at {t:.2f}, {L/sr:.3f} s out, match {c:.2f}, reel starts at {start:.3f} in the song; runner-ups",[(round(q[0],2),round(q[1],2),round(q[2]/sr,3)) for q in sorted(best)[::-1][1:400:80]])
x=s(.03); r=np.linspace(0,1,2*x)[:,None]; A,B=y[s(start):s(t)+x],y[s(t)+L-x:]
o=np.concatenate([A[:-2*x],A[-2*x:]*np.cos(r*np.pi/2)**2+B[:2*x]*np.sin(r*np.pi/2)**2,B[2*x:]])[:s(D)]
f=s(.004); o[:f]*=np.linspace(0,1,f)[:,None]; f=s(.35); o[-f:]*=(np.cos(np.linspace(0,np.pi/2,f))[:,None])**1.5
sf.write("work/audio/raw.wav",o,sr,subtype="FLOAT")
j=subprocess.run("ffmpeg -hide_banner -i work/audio/raw.wav -af ebur128=peak=true -f null -".split(),capture_output=True,text=True).stderr.split("Summary")[1]; I=float(j.split("I:")[1].split()[0]); P=float(j.split("Peak:")[1].split()[0]); g=min(-14-I,-1.2-P)
sf.write("work/audio/mix.wav",o*10**(g/20),sr,subtype="PCM_24"); print(f"source {I} LUFS peak {P}, gain {g:.1f} dB -> {I+g:.1f} LUFS")
T=lambda q: q-start if q<t else q-L/sr-start
W=[dict(w=k["w"].strip(),s=round(T(k["s"]),3),e=round(T(k["e"]),3)) for k in json.load(open("work/audio/words.json")) if k["w"].strip() and k["s"]>start-.05 and T(k["s"])<D]
json.dump(W,open("work/words_full.json","w"),indent=0); print(" ".join(f"{k['w']}@{k['s']:.2f}" for k in W))
