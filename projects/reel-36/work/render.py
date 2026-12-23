"""reel-36 renderer. python3 work/render.py draft -> out/reel-36-draft-v4.mp4 (540x960, 4 processes); python3 work/render.py still 0.5 8.3 ..."""
import sys,os,subprocess; sys.path.insert(0,'work')
import cv2, numpy as np, band
from functools import lru_cache
import multiprocessing as mp; Process=mp.get_context('spawn').Process      # fork shares the open video files and hangs
from PIL import Image
import scenes as C
W,H=1080,1920; B=band.BAND; FPS=30; N=859; LY='work/hook/layers/'
cv2.setNumThreads(1); ease=lambda x:(lambda u:u*u*(3-2*u))(min(max(x,0),1)); out3=lambda x:1-(1-min(max(x,0),1))**3
class Seq:
    """frame-by-index reader that reads forward"""
    def __init__(s,p): s.c=cv2.VideoCapture(p); s.n=int(s.c.get(7)); s.i=-1; s.f=None
    def at(s,i):
        i=min(max(i,0),s.n-1)
        if i<s.i or i>s.i+90: s.c.release(); s.c.open(P[id(s)]); s.i=-1
        while s.i<i: ok,s.f=s.c.read(); s.i+=1
        return s.f[...,::-1]
P={}; HIM=Seq('out/reel-36-rough-v1.mp4'); P[id(HIM)]='out/reel-36-rough-v1.mp4'; SOY=Seq('work/soy/soy.mp4'); P[id(SOY)]='work/soy/soy.mp4'; GYM=Seq('work/gym/montage.mp4'); P[id(GYM)]='work/gym/montage.mp4'; GC=[719,737,757,777,794,814,839,859]
def zoom(a,k,cx,cy,w=W,h=H,sx=1.):
    """sub-pixel scale of an image about (cx,cy) in output pixels; sx = base scale source to output"""
    s=sx*k; return cv2.warpAffine(a,np.float32([[s,0,cx*(1-k)],[0,s,cy*(1-k)]]),(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def him(f,y0,h,k=1.,cy=650):      # his picture: 1080 wide, rows y0..y0+h of the 1080x1920 frame, pushed in by k about his face
    a=HIM.at(f); s=W/a.shape[1]*k; return cv2.warpAffine(a,np.float32([[s,0,600*(1-k)],[0,s,cy*(1-k)-y0]]),(W,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def over(o,rgba,x=0,y=0,al=1.):
    h,w=rgba.shape[:2]; y0,y1=max(y,0),min(y+h,H); x0,x1=max(x,0),min(x+w,W)
    if y1<=y0 or x1<=x0: return
    r=rgba[y0-y:y1-y,x0-x:x1-x]; a=r[...,3:].astype(np.float32)/255*al; o[y0:y1,x0:x1]=(o[y0:y1,x0:x1]*(1-a)+r[...,:3]*a+.5).astype(np.uint8)
@lru_cache(64)
def capl(i,y,dark,s):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); C.cap(im,max(C.PH[i][0],0),y,dark,s); return np.array(im)[y-130:y+130]
def cap(o,t,y,dark=False,s=60):
    i=next((i for i,p in enumerate(C.PH) if p[0]<=t+1e-6<p[1]),None)
    if i is not None: over(o,capl(i,y,dark,s),0,y-130)
@lru_cache(None)
def png(p): return np.array(Image.open(p))
@lru_cache(None)
def ground(): return np.array(C.ground().convert('RGB'))
@lru_cache(4)
def card(step):
    im=Image.new('RGBA',(W,620),(0,0,0,0)); C.paste_card(im,C.study_card(step/40),40,60); return np.array(im)
@lru_cache(None)
def row(n):
    im=Image.new('RGBA',(W,110),(0,0,0,0)); d=C.ImageDraw.Draw(im); d.text((60,55),n,font=C.fnt(70),fill=C.INK,anchor='lm'); w=C.fnt(54).getlength('NO CHANGE'); d.rectangle((W-60-w-48,9,W-60,101),fill=C.RED); d.text((W-84,55),'NO CHANGE',font=C.fnt(54),fill='white',anchor='rm'); return np.array(im)
@lru_cache(None)
def photo(n,cx,s):
    p=Image.open(f'assets/photos/{n}.jpg').convert('RGB'); ch=int(s*1010/540); return np.array(p.crop((cx-s//2,p.height-ch,cx+s//2,p.height)))
@lru_cache(None)
def labels():
    im=Image.new('RGBA',(W,1010),(0,0,0,0)); d=C.ImageDraw.Draw(im); d.rectangle((537,0,543,1010),fill='white')
    for x,n,c in ((270,'BEFORE',(0,0,0)),(810,'AFTER',C.RED)): w=C.fnt(50).getlength(n)/2+24; d.rectangle((x-w,938,x+w,1010),fill=c); d.text((x,974),n,font=C.fnt(50),fill='white',anchor='mm')
    return np.array(im)
def content(f):
    t=f/FPS; o=np.zeros((H,W,3),np.uint8)
    if f<140:      # hook
        o[:970]=zoom(png(LY+'top.png'),1+.045*t/4.667,540,430,W,970); o[970:]=him(f,430,950)
        over(o,png(LY+f'arrow_{int(round(24*ease((t-.05)/.75))):02d}.png'),300,0); over(o,png(LY+'boxes.png')); cap(o,t,732)
    elif f>=719:   # gym montage to the end, slow push inside each shot
        i=max(j for j in range(7) if GC[j]<=f); u=(f-GC[i])/(GC[i+1]-GC[i]); o[:1720]=zoom(GYM.at(f-719),1.01+.05*u,540,700,W,1720); cap(o,t,1290)
    elif f<244:
        a,b,k0=(140,201,1.) if f<201 else (201,244,1.13)
        o[:]=him(f,100,H,k0+.04*(f-a)/(b-a),850); cap(o,t,250)
    elif f<459:    # study: big and alone, then it glides up and he comes back under it
        o[:]=ground(); g=ease((t-12.3667)/.45); y=450+(110-450)*g+70*(1-out3((t-8.1333)/.35)); st=int(40*min(max((t-8.9)/.9,0),1))
        c=card(st); M=np.float32([[1,0,0],[0,1,y-60]]); L=cv2.warpAffine(c,M,(W,H)); over(o,L)
        if f<371: cap(o,t,1050,True,70)
        else:
            for i,(n,t0) in enumerate((('Testosterone',12.98),('Estrogen',14.54))):
                if t>=t0: e=out3((t-t0)/.35); r=cv2.warpAffine(row(n),np.float32([[1,0,90*(1-e)],[0,1,0]]),(W,110)); over(o,r,0,585+i*120,e)
            y=int(round(850+870*(1-out3((t-12.3667)/.4)))); h=him(f,325,H-850); o[y:]=h[:H-y]; cap(o,t,y+66,s=58)
    elif f<611: o[:1010]=SOY.at(f-459); o[1010:]=him(f,330,910); cap(o,t,1085)
    else:          # before / after
        k=1+.04*(f-611)/108
        for n,x,cx,s in (('before',0,430,860),('after',540,590,855)): o[:1010,x:x+540]=zoom(photo(n,cx,s),k,270,420,540,1010,540/s)
        over(o,labels()); o[1010:]=him(f,330,910); cap(o,t,1085,s=66)
    return o
def frame(f): r=band.BG.copy(); r[B:]=content(f)[:H-B]; return r
def part(i,a,b):
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 540x960 -r 30 -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p work/_p{i}.mp4'.split(),stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(cv2.resize(frame(f),(540,960),interpolation=cv2.INTER_AREA).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    if sys.argv[1]=='still':
        fs=[int(round(float(x)*30)) for x in sys.argv[2:]]; n=len(fs); S=Image.new('RGB',(min(n,6)*340,((n-1)//6+1)*600))
        for i,f in enumerate(fs): S.paste(Image.fromarray(frame(f)).resize((330,587),Image.LANCZOS),(i%6*340,i//6*600))
        S.save('out/stills/render_check.png'); sys.exit()
    c=[round(N*i/4) for i in range(5)]; ps=[Process(target=part,args=(i,c[i],c[i+1])) for i in range(4)]; [p.start() for p in ps]; [p.join() for p in ps]; assert all(p.exitcode==0 for p in ps)
    open('work/_l.txt','w').write(''.join(f"file '_p{i}.mp4'\n" for i in range(4)))
    subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i work/_l.txt -i work/audio/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 23 -g 15 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out/reel-36-draft-v4.mp4'.split(),check=True)
    [os.remove(f'work/_p{i}.mp4') for i in range(4)]; os.remove('work/_l.txt')
