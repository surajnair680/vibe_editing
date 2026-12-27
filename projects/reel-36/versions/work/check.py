"""python3 versions/work/check.py FILE SPEED : bar, black frames, loudness, sound timing against the original mix, pitch, stills"""
import sys,subprocess,cv2,numpy as np,scipy.signal as ss
from concurrent.futures import ThreadPoolExecutor
F,SP=sys.argv[1],float(sys.argv[2]); T='/tmp/claude-0/s/591969686762/scratchpad/'; SR=16000
L=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def sound():
    o,n=L('work/audio/mix.wav'),L(F); h=80; env=lambda x:np.log(np.sqrt(np.mean(x[:len(x)//h*h].reshape(-1,h)**2,1))+1e-4)
    a,b=env(o),env(n); w=np.interp(np.arange(len(b))*SP,np.arange(len(a)),a); r=[]
    for s in range(0,len(b)-400,200):
        x,y=b[s:s+400],w[s:s+400]; c=ss.correlate(x-x.mean(),y-y.mean(),'full'); r.append((int(np.argmax(c))-399)*5)
    f=lambda x:ss.welch(x,SR,nperseg=8192); fa,pa=f(o); _,pb=f(n); la,lb=[np.interp(np.arange(np.log(90),np.log(3000),.002),np.log(fa[1:]),np.log(p[1:])) for p in(pa,pb)]; c=[np.corrcoef(la[60:-60],np.roll(lb,-k)[60:-60])[0,1] for k in range(-60,61)]
    return f'sound length {len(n)/SR:.3f} s, expected {len(o)/SR/SP:.3f} | timing offset per 2 s window (ms): {r} | pitch shift {100*(np.argmax(c)-60)*.002:.1f} %'
def loud():
    e=subprocess.run(['ffmpeg','-hide_banner','-i',F,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1]; return 'loudness '+' '.join(e.split()[2:4])+' peak '+e.split('Peak:')[1].split('dBFS')[0].strip()
def pic():
    import os; c=cv2.VideoCapture(F); q=cv2.VideoCapture('out/reel-36-final.mp4'); q.set(1,100); ref=q.read()[1][:192].astype(np.int16); worst=0; dark=255; n=0; fr={}; want=[int(x) for x in np.linspace(0,1,25)*0]
    while 1:
        ok,f=c.read()
        if not ok: break
        worst=max(worst,np.abs(f[:192].astype(np.int16)-ref).mean()); dark=min(dark,f[200:].mean()); n+=1
        if n%18==1: fr[n]=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA)
        last=f
    fr[n]=cv2.resize(last,(270,480),interpolation=cv2.INTER_AREA); v=list(fr.values()); v+=[v[0]*0]*(-len(v)%12); cv2.imwrite(T+'sheet.jpg',np.vstack([np.hstack(v[i:i+12]) for i in range(0,len(v),12)])); return f'{n} frames, day bar difference from the original max {worst:.2f} of 255, darkest frame mean {dark:.0f}'
with ThreadPoolExecutor(3) as e: [print(x.result()) for x in [e.submit(sound),e.submit(loud),e.submit(pic)]]
