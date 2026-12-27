"""python3 versions/work/verify.py file speed : opens the finished MP4. Bar identical in every frame, no black frames, picture and sound length, pitch, lip sync lag, loudness, contact sheet."""
import sys,subprocess,cv2,numpy as np; from concurrent.futures import ThreadPoolExecutor
p,sp=sys.argv[1],float(sys.argv[2]); S='/tmp/claude-0/s/893417604034/scratchpad/'
sh=lambda c:subprocess.run(c,shell=True,capture_output=True)
def pic():
    c=cv2.VideoCapture(p); b=cv2.imread('assets/img/band_78.png',-1); ref=b[:196,:,:3].astype(int); op=b[:196,:,3]==255; n=0; worst=0; dark=255; far=0
    while True:
        ok,f=c.read()
        if not ok: break
        n+=1; d=np.abs(f[:196].astype(int)-ref)[op]; worst=max(worst,d.mean()); far=max(far,(d.max(-1)>40).mean()*100); dark=min(dark,f[200:].mean())
    return f'picture {n} frames {n/30:.3f} s | bar: biggest mean difference to the original bar {worst:.2f} of 255, pixels far off {far:.3f} % | darkest frame {dark:.0f}'
def pcm(f,af='anull'): return np.frombuffer(sh(f'ffmpeg -v error -i {f} -af "{af}" -ac 1 -ar 16000 -f f32le -').stdout,np.float32)
def snd():
    a=pcm(p); o=pcm('work/audio/mix.wav'); n=len(a); e=lambda x,h:np.sqrt(np.convolve(x**2,np.ones(h)/h,'same'))[::80]
    ea=e(a,320); eo=e(o,320); r=[]; m=[]
    for t in np.arange(0,n/16000-2.6,2.5):  # the sound at output time t must match the original at t*speed
        k=np.arange(int(t*200),int((t+2.5)*200)); k=k[k<len(ea)]; best=max(range(-40,41),key=lambda L:np.corrcoef(ea[k],np.interp(k*sp+L*sp,np.arange(len(eo)),eo))[0,1]); r.append(best*5); m.append(np.corrcoef(ea[k],np.interp(k*sp+best*sp,np.arange(len(eo)),eo))[0,1])
    sp_=lambda x:np.abs(np.fft.rfft(x[:len(x)//4096*4096].reshape(-1,4096)*np.hanning(4096),axis=1)).mean(0); f=np.geomspace(80,4000,2000); fr=np.fft.rfftfreq(4096,1/16000); A,B=[np.log(np.interp(f,fr,sp_(x))) for x in(a,o)]; L=max(range(-120,121),key=lambda L:np.corrcoef(A[120:-120],np.roll(B,L)[120:-120])[0,1])
    return f'sound {n/16000:.3f} s | whole length in 2.5 s pieces: lag {min(r)} to {max(r)} ms, worst match with the original mix {min(m):.3f} | pitch change {100*(np.exp(L*np.log(50)/1999)-1):+.1f} %'
def loud(): return ' '.join(sh(f'ffmpeg -hide_banner -nostats -i {p} -af ebur128=peak=true -f null -').stderr.decode().split('Summary:')[1].split())
def sheet(): sh(f'ffmpeg -v error -y -i {p} -vf "fps=1/1.5,scale=300:-1,tile=9x3" -frames:v 1 {S}final_{sys.argv[3]}.png'); return 'sheet'
with ThreadPoolExecutor(4) as e:
    for f in [e.submit(x) for x in(pic,snd,loud,sheet)]: print(f.result())
