"""reel-35 compositor (1080x1920, light Kallaway look of Day 60 + series band).
  python3 work/comp.py stills 0,2.5,5 [--dir out/stills]     python3 work/comp.py mattes k n   |   python3 work/comp.py video f0 f1 out.mp4 [--scale .5]
Beats: MEAL him cut out over the meal | SPLIT panel page + strip with head pop | FULL him | CLIP footage full screen.
Panel frames: stills from out/panel_stills (rendered on demand), video from out/panel.mp4."""
import sys, os, json, subprocess, cv2, numpy as np
sys.path.insert(0,'work'); import band
from PIL import Image, ImageDraw, ImageFont
W,H,B=1080,1920,200; FPS=30; END=45.1333
S=json.load(open('work/cut_plan.json'))['segments']; PH=json.load(open('work/phrases.json')); PH[0]['s']=-1   # caption up from frame 1
def fnt(sz,name='Bold'):
    f=ImageFont.truetype('mg/panel/fonts/Inter-Variable.ttf',sz); f.set_variation_by_name(name); return f
# start, end, kind, options.   cap = caption centre line on screen, src(t) for clips
BEATS=[(0,4.9333,'MEAL',dict(cap=320)),(4.9333,9.2667,'SPLIT',{}),(9.2667,12.4,'FULL',{}),(12.4,21.1667,'SPLIT',{}),
 (21.1667,26.3667,'CLIP',dict(f='raw/broll-1218.mp4',at=14.7,sp=1,crop=(850,0,604,1080),cap=1130,hide=(1345,800))),
 (26.3667,27.1,'FULL',{}),
 (27.1,31.3667,'CLIP',dict(f='raw/chicken-option-1.mp4',at=3.88,sp=.6,crop=(0,200,1080,1720),cap=1060)),   # apple, then the chicken lands on '70 grams'
 (31.3667,33.6667,'FULL',{}),
 (33.6667,37.3,'SPLIT',{}),(37.3,40.8667,'FULL',{}),
 (40.8667,END,'CLIP',dict(f='raw/broll-1216.mp4',at=47.0,sp=1,crop=(0,60,720,1147),cap=1060))]
CAP_SPLIT,CAP_FULL=1300,320
KEY='60 30 70 0 25 100 waste absorb trainer study teen workout milk end growth difference nahi flexible much stop meticulous bulk lunch majority works matters distributed daily intake physique simple complicate piece meal body consume day protein saara'.split()   # red word: first of these found in the phrase
class Clip:
    """frame-exact sequential reader with cheap re-seek"""
    def __init__(s,f):
        s.c=cv2.VideoCapture(f); s.fps=s.c.get(5); s.i=-1; s.last=None; assert s.c.isOpened(),f
    def at(s,t):
        n=max(0,int(round(t*s.fps)))
        if n<s.i or n>s.i+60: s.c.set(0,n*1000/s.fps); s.i=n-1
        while s.i<n:
            ok,f=s.c.read()
            if not ok: break
            s.i+=1; s.last=f[:,:,::-1]
        return s.last
CL={}
def clip(f):
    if f not in CL: CL[f]=Clip(f)
    return CL[f]
def seg(t): return max((g for g in S if g['edit_in']<=t+1e-4),key=lambda g:g['edit_in'])
def src_t(t): g=seg(t); return min(g['src_in']+t-g['edit_in'],g['src_out']-1/30)
def him(t): return clip('work/cut/him.mp4').at(t)      # edit time; made by make_cut.py
_s={}
def matte(t):
    """person alpha at 1080x1920: u2net_human_seg gated by MediaPipe person (cached per edit frame)"""
    n=int(round(t*30)); p=f'work/matte/{n:05d}.png'
    if os.path.exists(p): return cv2.imread(p,0)
    os.makedirs('work/matte',exist_ok=True)
    if not _s:
        import rembg, mediapipe as mp
        from mediapipe.tasks import python as T
        from mediapipe.tasks.python import vision as V
        _s['r']=rembg.new_session('u2net_human_seg'); _s['mp']=mp
        _s['m']=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite')),output_confidence_masks=True))
    import rembg
    f=np.ascontiguousarray(him(t)); a=np.array(rembg.remove(Image.fromarray(f),session=_s['r'],only_mask=True)).astype(np.float32)/255
    m=1-_s['m'].segment(_s['mp'].Image(image_format=_s['mp'].ImageFormat.SRGB,data=f)).confidence_masks[0].numpy_view()
    m=cv2.resize(np.squeeze(m).astype(np.float32),(f.shape[1],f.shape[0]))
    gate=cv2.dilate((m>.4).astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32)
    a=np.maximum(a*cv2.GaussianBlur(gate,(0,0),2),np.clip((m-.75)/.2,0,1))
    b=(a>.5).astype(np.uint8); cl=cv2.morphologyEx(b,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(17,17))); cl[:int(.3*a.shape[0])]=b[:int(.3*a.shape[0])]
    cs,hi=cv2.findContours(cl,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); fill=np.zeros_like(b)      # the fuzzy mic: close small holes below the hair
    for c,h in zip(cs,hi[0] if hi is not None else []):
        if h[3]>=0 and cv2.contourArea(c)<4000: cv2.drawContours(fill,[c],-1,1,-1)
    fill|=(cl&~b&1); fill[:int(.3*a.shape[0])]=0; a=np.maximum(a,cv2.GaussianBlur(fill.astype(np.float32),(0,0),1))
    a=cv2.resize(np.clip((a-.12)/.76,0,1),(W,H),interpolation=cv2.INTER_CUBIC)
    a=(np.clip(cv2.GaussianBlur(a,(0,0),1.2),0,1)*255).astype(np.uint8); tmp=p+f'.{os.getpid()}.png'; cv2.imwrite(tmp,a); os.replace(tmp,p); return a
PAN=None
def panel(t):
    global PAN
    if PAN:
        a=next(b[0] for b in BEATS if b[0]-1e-4<=t<b[1]-1e-4); a=round(a*30)/30
        return clip(f'out/panel_{a:05.2f}.mp4').at(t-a).astype(np.float32)
    f=f'out/panel_stills/t{t:g}'.replace('.','_')+'.png'
    if not os.path.exists(f):
        d=f'out/panel_stills/tmp{os.getpid()}'
        subprocess.run(['node','../../tools/seek_render.mjs','mg/panel/index.html','--size','1080x1920','--at',f'{t:.3f}','--dir',d],check=True,capture_output=True)
        os.replace(f'{d}/{[x for x in os.listdir(d) if x.endswith(".png")][0]}',f)
    return cv2.imread(f)[:,:,::-1].astype(np.float32)
_c={}
def caption(text,dark):
    k=(text,dark)
    if k in _c: return _c[k]
    f=fnt(70); ws=text.split(' '); lo=[w.strip('.,').lower() for w in ws]; key=next((lo.index(x) for x in KEY if x in lo),-1)
    sp=f.getlength(' ')*.9; tw=sum(f.getlength(w) for w in ws)+sp*(len(ws)-1); P=40
    im=Image.new('RGBA',(int(tw)+2*P,150),(0,0,0,0))
    def draw(d,col=None):
        x=P
        for i,w in enumerate(ws):
            d.text((x,75),w,font=f,anchor='lm',fill=col or ((224,16,42,255) if dark else (255,82,96,255)) if i==key else col or ((17,17,17,255) if dark else (255,255,255,255))); x+=f.getlength(w)+sp
    if not dark:
        from PIL import ImageFilter
        sh=Image.new('L',im.size,0); draw(ImageDraw.Draw(sh),255)
        a=np.clip(np.array(sh.filter(ImageFilter.GaussianBlur(9))).astype(np.float32)*1.9,0,215).astype(np.uint8)
        im.putalpha(Image.fromarray(a))
    draw(ImageDraw.Draw(im)) if dark else im.alpha_composite((lambda t:(draw(ImageDraw.Draw(t)),t)[1])(Image.new('RGBA',im.size,(0,0,0,0))))
    _c[k]=np.array(im).astype(np.float32); return _c[k]
def put(out,rgba,cx,cy,o=1):
    h,w=rgba.shape[:2]
    if w>1040: rgba=cv2.resize(rgba,(1040,int(h*1040/w)),interpolation=cv2.INTER_AREA); h,w=rgba.shape[:2]
    x,y=int(cx-w/2),int(cy-h/2); a=rgba[...,3:]/255*o; r=out[y:y+h,x:x+w]; r[:]=r*(1-a)+rgba[...,:3]*a
def cover(f,crop):
    x,y,w,h=crop; return cv2.resize(f[y:y+h,x:x+w],(W,H-B),interpolation=cv2.INTER_CUBIC).astype(np.float32)
HOOK='E'      # opening text hook, see work/hook.py (E = his pick: centred right above his head)
MEAL=dict(k=.62,drop=112,x=162)   # him in the opening: size, how far the bottom runs off, left edge
STRIP=dict(x0=70,x1=1010,top=1410,s=.70,r=25)
def split(t,out):
    q=STRIP; sw=q['x1']-q['x0']; f=cv2.resize(him(t),(W,H),interpolation=cv2.INTER_CUBIC); a=matte(t)
    k=.92; fw,fh=int(W*k),int(H*k); f=cv2.resize(f,(fw,fh),interpolation=cv2.INTER_AREA).astype(np.float32); a=cv2.resize(a,(fw,fh)).astype(np.float32)/255
    oy=q['top']-int(.225*fh)-62+0; ox=(W-fw)//2          # hair top sits about 60 px above the strip
    m=np.zeros((H,W),np.float32); mm=np.zeros((H-q['top']+40,sw),np.uint8); cv2.rectangle(mm,(q['r'],0),(sw-q['r'],mm.shape[0]),255,-1); cv2.rectangle(mm,(0,q['r']),(sw,mm.shape[0]),255,-1)
    for cx in (q['r'],sw-q['r']-1): cv2.circle(mm,(cx,q['r']),q['r'],255,-1,cv2.LINE_AA)
    m[q['top']:,q['x0']:q['x1']]=mm[:H-q['top']]/255.
    lay=np.zeros_like(out); al=np.zeros((H,W),np.float32); y1=min(H,oy+fh)
    lay[oy:y1,ox:ox+fw]=f[:y1-oy]; al[oy:y1,ox:ox+fw]=a[:y1-oy]
    al[q['top']:]=0; m=np.maximum(m,al)[...,None]
    return out*(1-m)+lay*m
MEALCROP=(0,200,1080,1720)
def meal_matte(t):
    """opening only: strip the laptop lid's bright rim (lower right) and fade the wrist where the camera cut it off"""
    a=matte(t).copy(); y0,x0=1540,640
    e=cv2.erode(cv2.copyMakeBorder(a,0,0,0,40,cv2.BORDER_CONSTANT,value=0),cv2.getStructuringElement(2,(27,27)))[:,:W]
    e=cv2.GaussianBlur(e,(0,0),3).astype(np.float32); w=np.zeros((H,W),np.float32)
    w[y0:,x0:]=np.minimum(np.clip(np.arange(H-y0)/50,0,1)[:,None],np.clip(np.arange(W-x0)/80,0,1)[None])
    a=a*(1-w)+np.minimum(e,a)*w; u=np.clip((W-8-np.arange(W))/130,0,1); return (a*(u*u*(3-2*u))[None]).astype(np.uint8)
def meal(t):
    f=clip('raw/chicken-option-2.mp4').at(t*.70); out=np.zeros((H,W,3),np.float32); out[B:]=cover(f,MEALCROP)
    k=MEAL['k']; fw,fh=int(W*k),int(H*k); f=cv2.resize(cv2.resize(him(t),(W,H),interpolation=cv2.INTER_CUBIC),(fw,fh),interpolation=cv2.INTER_AREA).astype(np.float32); a=cv2.resize(meal_matte(t),(fw,fh),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    oy=H-fh+MEAL['drop']; ox=MEAL['x']; A=np.zeros((H,W),np.float32); L=np.zeros_like(out); w=min(fw,W-ox); L[oy:,ox:ox+w]=f[:H-oy,:w]; A[oy:,ox:ox+w]=a[:H-oy,:w]
    sh=cv2.GaussianBlur(A,(0,0),22)[...,None]*.45; out*=1-sh
    if HOOK:
        import hook; hook.draw(HOOK,out,behind=True)
    out=out*(1-A[...,None])+L*A[...,None]
    if HOOK: hook.draw(HOOK,out,behind=False)
    return out
def frame(t):
    s,e,k,o=next(b for b in BEATS if b[0]-1e-4<=t<b[1]-1e-4); dark=False; cy=o.get('cap',CAP_FULL)
    if k=='MEAL':
        out=meal(t)
        if HOOK: import hook; cy=hook.CAP[HOOK]
    elif k=='SPLIT': out=split(t,panel(t)); dark=True; cy=CAP_SPLIT
    elif k=='FULL': out=np.zeros((H,W,3),np.float32); out[B:]=cover(cv2.resize(him(t),(W,H),interpolation=cv2.INTER_CUBIC),(0,90,1080,1720))
    else:
        f=clip(o['f']).at(o['at']+(t-s)*o['sp'])
        if 'hide' in o:   # soft blur on a gym member's face in the bottom right corner
            x,y=o['hide']; f=f.copy(); q=f[y:,x:]; w=np.minimum(np.clip((np.arange(q.shape[1])-0)/50,0,1)[None],np.clip(np.arange(q.shape[0])/50,0,1)[:,None])[...,None]
            f[y:,x:]=(q*(1-w)+cv2.GaussianBlur(q,(0,0),22)*w).astype(np.uint8)
        out=np.zeros((H,W,3),np.float32); out[B:]=cover(f,o['crop'])
    p=next((p for p in PH if p['s']-.02<=t<p['off']-1e-4),None)
    if p:
        u=min(1,(t-p['s']+.05)/.16); u=1-(1-u)**3; put(out,caption(p['t'],dark),W/2,cy+(1-u)*10,u)
    out[:B]=band.BG[:B]; return np.clip(out,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='stills':
        d=sys.argv[sys.argv.index('--dir')+1] if '--dir' in sys.argv else 'out/stills'; os.makedirs(d,exist_ok=True)
        for t in map(float,sys.argv[2].split(',')): cv2.imwrite(f'{d}/{t:05.2f}.png',frame(t)[:,:,::-1])
    elif sys.argv[1]=='mattes':      # worker k of n: contiguous chunk of every frame that needs a cut-out
        k,n=int(sys.argv[2]),int(sys.argv[3]); F=[i for i in range(1354) if next(b[2] for b in BEATS if b[0]-1e-4<=i/30<b[1]-1e-4) in ('MEAL','SPLIT')]
        F=F[len(F)*k//n:len(F)*(k+1)//n]
        for j,i in enumerate(F):
            matte(i/30)
            if j%25==0: print(j,len(F),flush=True)
    elif sys.argv[1]=='video':
        PAN=True; a,b=int(sys.argv[2]),int(sys.argv[3]); sc=float(sys.argv[sys.argv.index('--scale')+1]) if '--scale' in sys.argv else 1
        w,h=int(W*sc),int(H*sc)
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18' if sc<1 else '14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',sys.argv[4]],stdin=subprocess.PIPE)
        for i in range(a,b):
            f=frame(i/30); p.stdin.write((cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA) if sc<1 else f).tobytes())
        p.stdin.close(); assert p.wait()==0
