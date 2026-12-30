"""Day 78 versions. Lays him, the grounds, the graphics page (versions/vN/panel.html) and the original day bar together.
python3 versions/work/build.py v2 stills 0,2.5,...   |   python3 versions/work/build.py v2 final versions/out/78_V2_1.10x.mp4"""
import sys,subprocess,os,cv2,numpy as np,shutil
from concurrent.futures import ThreadPoolExecutor
W,H=1080,1920; V=sys.argv[1]; SPEED={'v1':1.,'v2':1.1,'v3':.95,'v4':1.15,'v5':.9}[V]; T0=22.30; GAIN={'v2':1.7,'v3':1.2,'v4':2.0,'v5':2.0}.get(V,0)
S='/tmp/claude-0/s/893417604034/scratchpad/'
band=cv2.imread('assets/img/band_78.png',-1); paper=cv2.imread('versions/assets/paper.png').astype(np.float32)
def over(dst,src,a): return dst*(1-a)+src*a
def feather(n,m,f): return np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/f,0,1)[None,:,None]
def rmask(w,h,r):
    m=np.zeros((h*4,w*4),np.uint8); r*=4; cv2.rectangle(m,(r,0),(w*4-r,h*4),255,-1); cv2.rectangle(m,(0,r),(w*4,h*4-r),255,-1)
    for x in(r,w*4-r-1):
        for y in(r,h*4-r-1): cv2.circle(m,(x,y),r,255,-1)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)[...,None]/255.
RM=rmask(940,580,25)
def him_v2(f,al,t):
    f=f.astype(np.float32)
    if t<T0:                                   # opening: him whole on top, soft copy of the same shot at the sides, dark ground below
        small=cv2.resize(f,(W//8,H//8),interpolation=cv2.INTER_AREA); bg=cv2.resize(cv2.GaussianBlur(small,(0,0),6),(W,H))
        out=np.empty_like(f); out[880:]=bg[440:1480]*.32; s=.52; w,h=round(W*s),round(H*s); g=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA)
        p=g[h-680:]; fill=side(p,W); k=feather(w,h,14); x=(W-w)//2
        fill[:,x:x+w]=over(fill[:,x:x+w],p,k); out[200:880]=fill; out[:200]=0; return out
    out=paper.copy(); s=.5; w,h=540,960; y1=880; top=y1-580; g=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA); a=cv2.resize(al,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
    fill=side(g[h-580:],940); k=feather(w,h,14); x=(940-w)//2
    fill[:,x:x+w]=over(fill[:,x:x+w],g[h-580:],k); out[top:y1,70:1010]=over(out[top:y1,70:1010],fill,RM)
    y0=205; n=top-y0; ga=a[h-580-n:h-580]; out[y0:top,70+x:70+x+w]=over(out[y0:top,70+x:70+x+w],g[h-580-n:h-580],ga); return out
def side(p,W2):                                 # the phone frame ends at his sleeve: carry on only the colours of its outer edge, softly, getting plainer and darker outwards. Never mirrored (his head would show twice)
    h,w=p.shape[:2]; x=(W2-w)//2; r=np.empty((h,W2,3),np.float32); r[:]=0; n=W2-w-x
    for a,m,flip in((p[:,:10],x+16,True),(p[:,-10:],n+16,False)):
        c=a.mean(1,keepdims=True); near=cv2.GaussianBlur(c,(1,61),12,borderType=cv2.BORDER_REPLICATE).reshape(h,1,3); far=cv2.GaussianBlur(c,(1,601),130,borderType=cv2.BORDER_REPLICATE).reshape(h,1,3)
        d=np.clip(np.arange(m)/m,0,1)[None,:,None]; k=1-(1-d)**2; g=(near*(1-k)+far*k)*(1-.45*d)
        if flip: r[:,:m]=g[:,::-1]
        else: r[:,-m:]=g
    return r
def strip(f,out,y0,y1,s):                        # him across the full width between two rows, everything the phone filmed down to its bottom edge
    f=f.astype(np.float32); w,h=round(W*s),round(H*s); g=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA)[h-(y1-y0):]; x=(W-w)//2; r=side(g,W); r[:,x:x+w]=over(r[:,x:x+w],g,feather(w,1,14)); out[y0:y1]=r; return out
def window(f,al,out,top,s,limit):                # rounded window at the bottom, hair pops out over its top edge (matte), as in the original
    f=f.astype(np.float32); n=H-top; w,h=round(W*s),round(H*s); g=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA); x=70+(940-w)//2; p=g[h-n:]; r=side(p,940); r[:,x-70:x-70+w]=over(r[:,x-70:x-70+w],p,feather(w,1,14)); m=RMB[:n]; out[top:,70:1010]=over(out[top:,70:1010],r,m)
    if al is not None:
        a=cv2.resize(al,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; k=top-limit; out[k:top,x:x+w]=over(out[k:top,x:x+w],g[h-n-limit:h-n],a[h-n-limit:h-n])
    return out
RMB=rmask(940,900,25)
def dark(f): 
    s=cv2.resize(f.astype(np.float32),(W//8,H//8),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(s,(0,0),6),(W,H))*.32
def him_v1(f,al,t):
    if t<T0: return strip(f,dark(f),1046,H,.667)
    return window(f,al,paper.copy(),1346,.5,74)
def him_v3(f,al,t): return window(f,al,paper.copy(),1376 if t>=T0 else 1330,.46 if t>=T0 else .447,64)
def him_v4(f,al,t): return strip(f,np.zeros((H,W,3),np.float32),200,H,.896)
def him_v5(f,al,t): return np.zeros((H,W,3),np.float32)
def front_v5(out,f):                              # him in an upright box over the picture: the box is the phone's own frame, so nothing of him is cut
    g=cv2.resize(f.astype(np.float32),(540,960),interpolation=cv2.INTER_AREA)[-655:]; y,x=1250,270; sh=np.zeros((H//4,W//4),np.float32); sh[(y+14)//4:(y+669)//4,x//4:(x+540)//4]=.5; sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),8),(W,H))[...,None]; out=out*(1-sh); out[y:y+655,x:x+540]=g; return out
HIM={'v1':him_v1,'v2':him_v2,'v3':him_v3,'v4':him_v4,'v5':him_v5}[V]
def finish(out,gp,f=None):
    g=cv2.imread(gp,-1).astype(np.float32); out=over(out,g[...,:3],g[...,3:]/255) if g.shape[2]==4 else g
    if V=='v5': out=front_v5(out,f)
    b=band.astype(np.float32); n=b.shape[0]; out[:n]=over(out[:n],b[...,:3],b[...,3:]/255); return (np.clip(out,0,255)+.5).astype(np.uint8)
class Seq:                                     # frames of a constant 30 fps file, read in order from the start (never seeked)
    def __init__(s,p): s.c=cv2.VideoCapture(p); s.i=-1; s.f=None
    def at(s,n):
        while s.i<n:
            ok,f=s.c.read(); s.i+=1
            if ok: s.f=f
        return s.f
def frames(ts):                                # (edit time) -> raw talking frame + matte; the last frame holds to 40.0 as in the original
    a,m=Seq('out/reel-32-rough.mp4'),Seq('work/matte/kw_cut_hair_ext.mp4')
    for t in ts:
        n=min(int(t*30+.5),1178); al=m.at(min(n-669,533))[...,0] if n>=669 else None; yield t,a.at(n),al
def cut_t(t): return (int(t*30+.5))/30         # a scene changes on the same raw frame as his cut
if __name__=='__main__':
    if sys.argv[2]=='stills':
        ts=sorted(float(x) for x in sys.argv[3].split(',')); g=S+f'g_{V}_st'; shutil.rmtree(g,ignore_errors=True)
        subprocess.run(['node','versions/work/render_g.cjs',V,g,str(SPEED),','.join(map(str,ts))],check=True); os.makedirs(f'versions/out/{V}_stills',exist_ok=True)
        for t,f,al in frames(ts): cv2.imwrite(f'versions/out/{V}_stills/t{t:05.2f}.png',finish(HIM(f,al,t),f'{g}/t{t:05.2f}.png',f))
    else:
        g=S+f'g_{V}'; shutil.rmtree(g,ignore_errors=True); subprocess.run(['node','versions/work/render_g.cjs',V,g,str(SPEED)],check=True); N=round(1200/SPEED); out=sys.argv[3]
        cv2.setNumThreads(1); rb=f'rubberband=tempo={SPEED}:pitch=1:formant=preserved:pitchq=quality:channels=together' if SPEED!=1 else 'anull'
        enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','work/audio/mix.wav','-map','0:v','-map','1:a','-af',rb+(f',volume={GAIN}dB,alimiter=limit=0.76:level=0:latency=1' if SPEED!=1 else '')+',apad','-t',f'{N/30:.4f}','-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-g','30','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE)
        one=lambda a: finish(HIM(a[1][1],a[1][2],a[1][0]),f'{g}/{a[0]:04d}.png',a[1][1]).tobytes()
        with ThreadPoolExecutor(4) as ex:
            q=[]
            for it in enumerate(frames(i/30*SPEED for i in range(N))):
                q.append(ex.submit(one,(it[0],(it[1][0],it[1][1].copy(),it[1][2])) ))
                if len(q)>=12: enc.stdin.write(q.pop(0).result())
            for f in q: enc.stdin.write(f.result())
        enc.stdin.close(); assert enc.wait()==0; print('frames',N)
