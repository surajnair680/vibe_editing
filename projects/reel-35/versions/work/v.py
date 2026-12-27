"""Day 80 trial-reel versions. Same words, cuts and caption style as the original (work/comp.py stays untouched); new places, colours and pictures.
  python3 versions/work/v.py V2 stills 0,2.5,5 [--dir d]    |   V2 panels   |   V2 video f0 f1 out.mp4 [--scale .5]
All times inside are edit seconds; output frame i shows edit time i/30*SPEED, sound is stretched by the same factor (versions/work/sound.py)."""
import sys,os,subprocess,cv2,numpy as np
sys.path[:0]=['work','versions/work']; import comp as C, band
from PIL import Image,ImageDraw,ImageFilter
import hook as HK
W,H,B=1080,1920,200; NF=1354; END=NF/30
V2=dict(speed=1.10,panel='versions/panel/v2.html',plate='versions/assets/codex/v2_plate.png',
  light=(214,74,6,255),dark=(255,138,48,255),hook=(255,140,40,255),
  # him: rounded card at the top, hair out of its top edge. x0,x1,top,bottom, k=size of him
  him=dict(x0=152,x1=928,top=318,bot=782,k=.72,hair=54,r=28),cap_top=838,
  pose=dict(at=20.45,box=(40,898,1000,800),src=(556,0,1350,1080)),
  lunch=[dict(at=4.2,sp=.5,box=(70,898,462,820)),dict(at=.0,sp=.5,box=(548,898,462,820))],
  # whole squats only, played one after the other: raw start and end of each (his whole head is in the picture)
  squat=[dict(reps=[(61.58,62.84),(46.74,47.87)],box=(70,898,462,820)),dict(reps=[(51.5,52.2),(56.6,57.72),(61.58,62.3)],box=(548,898,462,820))])   # right card runs half a squat behind the left one
LU=lambda *b: [dict(at=a,sp=.5,box=x) for a,x in b]
D,A2,C2=(61.58,62.84),(46.74,47.87),(56.6,57.72); BIG=(118,330,844,1500); TALL=(90,320,900,1600)
V1=dict(speed=1.00,panel='versions/panel/v1.html',plate='versions/assets/codex/v1_plate.png',light=(224,16,42,255),dark=(255,82,96,255),meal='meal_v1',
  him=dict(x0=126,x1=954,top=1396,bot=1980,k=.78,hair=58,r=28),cap_top=1278,alone=True,cap_clip=268,
  pose=dict(at=20.45,box=(40,330,1000,1500),w=720),lunch=LU((3.9,BIG)),squat=[dict(reps=[D,A2],box=BIG)])
V3=dict(speed=0.95,panel='versions/panel/v3.html',plate='versions/assets/codex/v3_plate.png',light=(29,95,224,255),dark=(110,176,255,255),meal='meal_v3',framed=True,
  him=dict(x0=320,x1=760,top=1452,bot=1800,k=.5,hair=48,r=26),cap_top=1335,
  pose=dict(at=20.45,box=(20,228,1040,1040),w=1080),lunch=LU((4.2,(18,262,510,907)),(.0,(552,262,510,907))),squat=[dict(reps=[C2,D],box=(18,262,510,907)),dict(reps=[(47.15,47.87),D,(56.6,57.0)],box=(552,262,510,907))])
V4=dict(speed=1.15,panel='versions/panel/v4.html',plate='versions/assets/codex/v4_plate.png',light=(18,131,59,255),dark=(84,224,124,255),meal='meal_v4',
  him=dict(x0=40,x1=1040,top=974,bot=2030,k=1.0,hair=60,r=34),cap_top=808,
  pose=dict(at=20.45,box=(50,212,980,551),w=1920),lunch=LU((4.2,(54,214,304,540)),(.0,(388,214,304,540)),(1.7,(722,214,304,540))),
  squat=[dict(reps=[D,A2],box=(54,214,304,540)),dict(reps=[(51.5,52.2),C2,(61.58,62.3)],box=(388,214,304,540)),dict(reps=[C2,D],box=(722,214,304,540))])
V5=dict(speed=0.90,panel='versions/panel/v5.html',plate='versions/assets/codex/v5_plate.png',light=(160,108,0,255),dark=(255,204,51,255),meal='meal_v5',
  him=dict(top=1300,k=.85,cut=True),cap_top=1236,alone=True,cap_clip=262,bleed=True,
  pose=dict(at=20.45,box=(0,320,1080,1600),w=729),lunch=LU((4.0,TALL)),squat=[dict(reps=[C2,D],box=TALL)])
VS=dict(V1=V1,V2=V2,V3=V3,V4=V4,V5=V5)
def his(t): return min(NF-1,int(t*30+1e-6))      # original frame number shown at edit time t: never rounds across a cut
def himf(t): return cv2.resize(C.him(his(t)/30),(W,H),interpolation=cv2.INTER_CUBIC)
_e=cv2.getStructuringElement(2,(61,61))
def alpha(t):
    """his cut-out without the bit of wall lamp that sticks to the top of his hair"""
    a=C.matte(his(t)/30).copy(); T=a[:620]; T=cv2.copyMakeBorder(T,0,60,0,0,cv2.BORDER_REPLICATE); o=cv2.morphologyEx(T,cv2.MORPH_OPEN,_e); o=cv2.GaussianBlur(cv2.dilate(o,np.ones((9,9),np.uint8)),(0,0),2)[:620]
    r=np.clip((560-np.arange(620))/60,0,1)[:,None]; a[:620]=np.minimum(a[:620],o)*r+a[:620]*(1-r); return a.astype(np.float32)/255
def paste(out,rgb,a,x,y,k):
    """draw rgb (WxH) with alpha a at scale k, top left at float x,y"""
    M=np.float32([[k,0,x],[0,k,y]]); p=np.dstack([rgb.astype(np.float32)*a[...,None],a*255]).astype(np.float32)
    p=cv2.warpAffine(cv2.GaussianBlur(p,(0,0),.35/k) if k<.8 else p,M,(W,H),flags=cv2.INTER_LINEAR); return p
def rrect(x0,y0,x1,y1,r):
    S=2; m=Image.new('L',(W*S,H*S),0); ImageDraw.Draw(m).rounded_rectangle((x0*S,y0*S,x1*S-1,y1*S-1),radius=r*S,fill=255); return np.array(m.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
_m={}
def mask(*a):
    if a not in _m: _m[a]=rrect(*a)
    return _m[a]
def shadow(out,m,k,s=20,dy=12):
    key=('sh',k)
    if key not in _m: _m[key]=np.roll(cv2.GaussianBlur(m,(0,0),s),dy,0)[...,None]*.28
    out*=1-_m[key]
def him_card(t,out,q):
    if q.get('cut'):
        k=q['k']; p=paste(out,himf(t),alpha(t),(W-W*k)/2,q['top']-.225*H*k,k); sh=cv2.GaussianBlur(p[...,3],(0,0),24)[...,None]/255*.3; out*=1-sh; out[:]=out*(1-p[...,3:]/255)+p[...,:3]; return
    k=q['k']; x=(W-W*k)/2; y=q['top']-q['hair']-.225*H*k; m=mask(q['x0'],q['top'],q['x1'],q['bot'],q['r'])
    shadow(out,m,('him',q['top']))
    a=alpha(t); f=himf(t)
    full=paste(out,f,np.ones((H,W),np.float32),x,y,k); cut=paste(out,f,a,x,y,k)
    out[:]=out*(1-m[...,None])+full[...,:3]*m[...,None]
    up=(np.arange(H)<q['top']+4)[:,None,None].astype(np.float32); ca=cut[...,3:]/255*up; out[:]=out*(1-ca)+cut[...,:3]*up
def clipbox(out,f,src,box,r,frame=None):
    x,y,w,h=box; sx,sy,sw,sh=src; g=cv2.resize(f[sy:sy+sh,sx:sx+sw],(w,h),interpolation=cv2.INTER_AREA if w<sw else cv2.INTER_CUBIC).astype(np.float32)
    m=mask(x,y,x+w,y+h,r); shadow(out,m,('box',box))
    if frame is not None: fm=mask(x-7,y-7,x+w+7,y+h+7,r+7)[...,None]; out[:]=out*(1-fm)+np.array(frame,np.float32)*fm
    q=m[y:y+h,x:x+w,None]; out[y:y+h,x:x+w]=out[y:y+h,x:x+w]*(1-q)+g*q
def ease(t,s,d=.4): u=np.clip((t-s+.1)/d,0,1); return 1-(1-u)**4
GX=(20.45,20.8,21.15,21.5,21.85,22.2,22.55,22.9,23.25,23.6,23.95,24.3,24.65,25.0,25.35,25.7); GE=(1567,1524,1480,1458,1463,1476,1480,1492,1505,1559,1570,1562,1498,1476,1480,1492)
def pose(t,s,v):
    """posing clip. Soft blur on the stranger's face behind him: starts at the edge of his trousers, so nothing of him is blurred"""
    r=v['pose']['at']+t-s; f=C.clip('raw/broll-1218.mp4').at(r).copy(); x,y=int(np.interp(r,GX,GE))-6,850; q=f[y:,x:x+270]
    w=np.minimum(np.minimum(np.clip(np.arange(q.shape[1])/14,0,1),np.clip((269-np.arange(q.shape[1]))/50,0,1))[None],np.clip(np.arange(q.shape[0])/40,0,1)[:,None])[...,None]
    f[y:,x:x+270]=(q*(1-w)+cv2.GaussianBlur(q,(0,0),22)*w).astype(np.uint8); return f
def rep_t(reps,u):
    """u 0..1 over the beat -> raw time; every rep gets time in proportion to its length"""
    L=[b-a for a,b in reps]; z=u*sum(L)
    for (a,b),l in zip(reps,L):
        if z<l or (a,b)==reps[-1]: return min(a+z,b-.001)
        z-=l
RI=(46.60,50.90,56.45,61.45)      # smoothed 60 fps copies of the four squats (motion-interpolated, so slow motion does not stutter): versions/work/smooth.sh
def squat_at(j,t):
    a=max(x for x in RI if x<=t); return rd(f'versions/work/tmp/rep_{a:.2f}.mp4',j,t-a)
def rd(f,key,t):
    k=(f,key)
    if k not in C.CL: C.CL[k]=C.Clip(f)
    return C.CL[k].at(t)
PAN={}
def panel(v,t,i=None):
    d=v['name']
    if i is not None:
        if d not in PAN: PAN[d]=C.Clip(f'versions/work/tmp/{d}_panel.mp4'); 
        return PAN[d].at(i/PAN[d].fps).astype(np.float32)
    f=f'versions/work/tmp/{d}_stills/t{t:.3f}.png'; os.makedirs(os.path.dirname(f),exist_ok=True)
    if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(v['panel']):
        q=f+'_d'; subprocess.run(['node','../../tools/seek_render.mjs',v['panel'],'--size','1080x1920','--at',f'{t:.3f}','--dir',q],check=True,capture_output=True); os.replace(q+'/'+[x for x in os.listdir(q) if x.endswith('.png')][0],f)
    return cv2.imread(f)[:,:,::-1].astype(np.float32)
_h={}
def headline(col,y1,y2,s1=104,s2=126):
    k=(col,y1,y2,s1)
    if k not in _h:
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); HK.line(d,[("You're wasting",HK.I(s1),HK.WH)],y1); HK.line(d,[('your ',HK.I(s1),HK.WH),('PROTEIN',HK.M(s2),col)],y2)
        a=np.array(im.split()[3].filter(ImageFilter.GaussianBlur(14))).astype(np.float32)*2.1; sh=Image.new('RGBA',(W,H),(0,0,0,0)); sh.putalpha(Image.fromarray(np.clip(a,0,215).astype(np.uint8))); sh.alpha_composite(im); _h[k]=np.array(sh).astype(np.float32)
    return _h[k]
_p={}
def meal_v2(t,v):
    """him sitting behind the table, the whole new plate in front of him. Slow push on everything (the plate stays whole)"""
    if 'v2' not in _p: _p['v2']=cv2.resize(cv2.imread(v['plate'])[:,:,::-1],(W,int(1672*W/941)),interpolation=cv2.INTER_CUBIC)[:H]
    E=946; z=1+.05*t/4.9333; g=np.zeros((H,W,3),np.uint8); q=_p['v2']; g[:len(q)]=q; g[len(q):]=q[-1]; bg=g.astype(np.float32)
    f=himf(t); a=alpha(t); k=.66; p=paste(bg,f,a,W/2-540*k-6,362-.225*H*k,k); p[E:]=0
    sh=cv2.GaussianBlur(p[...,3],(0,0),30)[...,None]/255*.38; sh[E:]*=.6; bg*=1-sh; bg=bg*(1-p[...,3:]/255)+p[...,:3]
    M=np.float32([[z,0,540*(1-z)],[0,z,E*(1-z)]]); return cv2.warpAffine(bg,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def head(name,lines,shadow=True):
    """headline from (parts, baseline y, left x or None for centred)"""
    k=('head',name)
    if k not in _h:
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        for parts,y,x in lines: HK.line(d,parts,y,x)
        if shadow:
            a=np.array(im.split()[3].filter(ImageFilter.GaussianBlur(14))).astype(np.float32)*2.1; sh=Image.new('RGBA',(W,H),(0,0,0,0)); sh.putalpha(Image.fromarray(np.clip(a,0,205).astype(np.uint8))); sh.alpha_composite(im); im=sh
        _h[k]=np.array(im).astype(np.float32)
    return _h[k]
def over(out,h): a=h[...,3:]/255; return out*(1-a)+h[...,:3]*a
def push(img,z,cx,cy): return cv2.warpAffine(img,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def plate_on(v,base,ell,k,cx,cy,pad,fe):
    """the plate (ellipse x0,x1,y0,y1 in the Codex picture) at scale k, centred on cx,cy, over a clean piece of the same table"""
    q=cv2.imread(v['plate'])[:,:,::-1]; x0,x1,y0,y1=ell; m=np.zeros(q.shape[:2],np.uint8); cv2.ellipse(m,((x0+x1)//2,(y0+y1)//2),((x1-x0)//2+pad,(y1-y0)//2+pad),0,0,360,255,-1)
    m=cv2.GaussianBlur(m,(0,0),fe).astype(np.float32)/255; M=np.float32([[k,0,cx-k*(x0+x1)/2],[0,k,cy-k*(y0+y1)/2]])
    I=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32); m=cv2.warpAffine(m,M,(W,H))[...,None]; return base*(1-m)+I*m
def front(bg,t,k,x,drop,sh=.45):
    """him in front, cut out. His arm leaves the raw picture on the right, so that edge sits on the screen edge (never a faded arm)"""
    p=paste(bg,himf(t),alpha(t),x,H-H*k+drop,k); s_=cv2.GaussianBlur(p[...,3],(0,0),22)[...,None]/255*sh; bg=bg*(1-s_); return bg*(1-p[...,3:]/255)+p[...,:3]
INK=(17,17,17,255)
def meal_v1(t,v):
    if 'v1' not in _p:
        q=cv2.imread(v['plate'])[:,:,::-1]; b=cv2.resize(q[1040:],(W,int(632*W/941)),interpolation=cv2.INTER_CUBIC); b=np.vstack([b[::-1],b,b[::-1]])[:H].astype(np.float32); _p['v1']=plate_on(v,b,(47,883,126,971),.74,540,668,22,9)
    out=push(_p['v1'],1+.045*t/4.9333,540,668)
    out=front(out,t,.72,303,390,.30); return over(out,head('v1',[([("You're wasting",HK.I(100),INK)],1092,None),([('your ',HK.I(100),INK),('PROTEIN',HK.M(122),(224,16,42,255))],1206,None)],False)),True,270
def meal_v3(t,v):
    if 'v3' not in _p: _p['v3']=cv2.resize(cv2.imread(v['plate'])[:,:,::-1],(W,int(1672*W/941)),interpolation=cv2.INTER_CUBIC).astype(np.float32); _p['v3']=np.vstack([_p['v3'],_p['v3'][-1:]])[:H]
    out=push(_p['v3'],1+.02*t/4.9333,540,970); him_card(t,out,v['him'])
    return over(out,head('v3',[([("You're wasting",HK.I(122),HK.WH)],450,None),([('your ',HK.I(122),HK.WH),('PROTEIN',HK.M(148),(120,200,255,255))],590,None)])),False,282
def meal_v4(t,v):
    if 'v4' not in _p:
        q=cv2.resize(cv2.imread(v['plate'])[:,:,::-1],(W,608),interpolation=cv2.INTER_AREA).astype(np.float32); b=np.zeros((H,W,3),np.float32); y0=165; b[y0:y0+608]=q; e=cv2.GaussianBlur(q[-60:],(0,0),25).mean((0,1)); b[y0+608:]=e*.8
        w=np.clip((np.arange(H)-(y0+530))/78,0,1)[:,None,None]; g=b.copy(); b=g*(1-w)+e*.8*w; _p['v4']=b
    out=push(_p['v4'],1+.03*t/4.9333,790,500); him_card(t,out,v['him'])
    return over(out,head('v4',[([("You're",HK.I(98),HK.WH)],350,46),([('wasting',HK.I(98),HK.WH)],456,46),([('your',HK.I(98),HK.WH)],562,46),([('PROTEIN',HK.M(104),(96,232,136,255))],682,40)])),False,808
def meal_v5(t,v):
    if 'v5' not in _p:
        q=cv2.imread(v['plate'])[:,:,::-1].astype(np.float32); l=q[:,2:10].mean(1); r=q[:,-10:-2].mean(1); u=np.linspace(0,1,W)[None,:,None]; b=l[:,None]*(1-u)+r[:,None]*u; b=cv2.GaussianBlur(cv2.resize(b,(W,H)),(0,0),20); b+=np.random.default_rng(1).normal(0,2.2,b.shape[:2])[...,None]
        _p['v5']=plate_on(v,b.astype(np.float32),(36,894,470,1220),.78,540,898,14,6)
    out=push(_p['v5'],1+.045*t/4.9333,540,898); out=front(out,t,.72,303,394,.4)
    return over(out,head('v5',[([("You're wasting",HK.I(108),INK)],418,None),([('your ',HK.I(108),INK)],536,170),([('PROTEIN',HK.M(128),(255,255,255,255))],538,452)],False)),False,270
def caption(p,dark,v):
    k=(p,dark,v['name'])
    if k not in _h: _h[k]=recolor(C.caption(p,dark),dark,v)
    return _h[k]
KEEP=('waste',)      # these words stay red: they say something is wrong
def recolor(im,dark,v):
    """the original caption picture, only its red word gets the version's main colour (fill pixels are weighted between base ink and red)"""
    im=im.copy(); red=np.array((224,16,42) if dark else (255,82,96),np.float32); ink=np.array((17,17,17) if dark else (255,255,255),np.float32); new=np.array((v['light'] if dark else v['dark'])[:3],np.float32)
    c=im[...,:3]; w=np.clip((c[...,0]-c[...,1])/(red[0]-red[1]),0,1)[...,None]; im[...,:3]=np.clip(c+w*(new-red),0,255); return im
BEATS=C.BEATS
EXT=__import__('json').load(open('versions/work/pose_extent.json')) if os.path.exists('versions/work/pose_extent.json') else []
def pose_src(v,r):
    """crop of the posing clip around him; follows him slowly when the box is narrow"""
    p=v['pose']
    if 'src' in p: return p['src']
    w=p['w']; T=[e[0] for e in EXT]; X=np.array([(e[1]+e[2])/2 for e in EXT]); X=np.convolve(np.pad(X,3,'edge'),np.ones(7)/7,'valid'); x=np.interp(r,T,X)-w/2 if w<1500 else 0
    if 1000<w<1500: x=X.mean()-w/2
    return (float(np.clip(x,0,1920-w)),0,w,1080)
def cliparea(out,f,src,box,r,fr):
    if isinstance(src[0],float): f=cv2.warpAffine(f,np.float32([[1,0,-src[0]],[0,1,0]]),(int(src[2]),f.shape[0]),flags=cv2.INTER_LINEAR); src=(0,0,int(src[2]),src[3])
    clipbox(out,f,src,box,r,fr)
def side_fill(out,f,y):      # soft blurred copy of the clip beside the whole upright picture, so nothing has to be cut
    g=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(108,192)),(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)*.75; out[y:]=g[y:]
def frame(t,v,i=None):
    s,e,k,o=next(b for b in BEATS if b[0]-1e-4<=t<b[1]-1e-4); dark=True; cy=v['cap_top']
    if k=='MEAL':
        if v['name']=='V2':
            out=meal_v2(t,v); h=headline(v['hook'],902,1022); a=h[...,3:]/255; out=out*(1-a)+h[...,:3]*a; dark=False; cy=290
        else: out,dark,cy=globals()[v['meal']](t,v)
    elif k=='FULL':
        dark=False; cy=C.CAP_FULL
        if v.get('framed'):       # smaller: his whole picture in a frame on the page
            out=panel(v,23.0,None if i is None else int(23.0/v['speed']*30)); clipbox(out,himf(t).astype(np.uint8),(0,0,1080,1728),(75,330,930,1488),30,np.array(v['light'][:3],np.float32)); dark=True; cy=265
        else: out=np.zeros((H,W,3),np.float32); out[B:]=C.cover(himf(t),(0,90,1080,1720))
    else:
        out=panel(v,t,i)
        if k=='CLIP':
            fr=None if v.get('bleed') else np.array(v['light'][:3],np.float32); R=0 if v.get('bleed') else 28
            if 'broll-1218' in o['f']: p=v['pose']; cliparea(out,pose(t,s,v),pose_src(v,p['at']+t-s),p['box'],R,fr)
            else:
                L_=v['lunch'] if 'chicken' in o['f'] else v['squat']
                for j,p in enumerate(L_):
                    f=rd('versions/work/tmp/lunch60.mp4',j,min(6.36,p['at']+(t-s)*p['sp'])) if 'chicken' in o['f'] else squat_at(j,rep_t(p['reps'],(t-s)/(e-s)))
                    if v.get('bleed'): side_fill(out,f,p['box'][1])
                    clipbox(out,f,(0,0,720,1280),p['box'],R,fr)
            if v.get('alone'): cy=v['cap_clip']
        if not (k=='CLIP' and v.get('alone')): him_card(t,out,v['him'])
    p=next((p for p in C.PH if p['s']-.02<=t<p['off']-1e-4),None)
    if p:
        u=min(1,(t-p['s']+.05)/.16); u=1-(1-u)**3; c=C.caption(p['t'],dark) if any(x in p['t'] for x in KEEP) else caption(p['t'],dark,v); C.put(out,c,W/2,cy+(1-u)*10,u)
    out[:B]=band.BG[:B]; return np.clip(out,0,255).astype(np.uint8)
def total(v): return int(round(NF/v['speed']))
if __name__=='__main__':
    n=sys.argv[1]; v=VS[n]; v['name']=n; sp=v['speed']; A=lambda x,d=None: sys.argv[sys.argv.index(x)+1] if x in sys.argv else d
    if sys.argv[2]=='stills':
        d=A('--dir',f'versions/out/{n}_stills'); os.makedirs(d,exist_ok=True)
        for t in map(float,sys.argv[3].split(',')): cv2.imwrite(f'{d}/{t:05.2f}.png',frame(t,v)[:,:,::-1])
    elif sys.argv[2]=='panels':     # one page render at exactly the output's frame times, in 4 parts
        os.makedirs('versions/work/tmp',exist_ok=True); N=total(v); fps=30/sp; Q=[N*j//4 for j in range(5)]
        P=[subprocess.Popen(['node','../../tools/seek_render.mjs',v['panel'],'--size','1080x1920','--fps',repr(fps),'--dur','99','--start',repr(Q[j]/fps),'--end',repr(Q[j+1]/fps),'--crf','8','-o',f'versions/work/tmp/{n}_p{j}.mp4'],stdout=subprocess.DEVNULL) for j in range(4)]
        assert not any(p.wait() for p in P); open(f'versions/work/tmp/{n}.txt','w').write(''.join(f"file '{n}_p{j}.mp4'\n" for j in range(4)))
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',f'versions/work/tmp/{n}.txt','-c','copy',f'versions/work/tmp/{n}_panel.mp4'],check=True); print('panel frames',int(cv2.VideoCapture(f'versions/work/tmp/{n}_panel.mp4').get(7)),N)
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]); sc=float(A('--scale','1')); w,h=int(W*sc),int(H*sc)
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18' if sc<1 else '14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',sys.argv[5]],stdin=subprocess.PIPE)
        for i in range(a,b):
            f=frame(min(i/30*sp,END-1e-3),v,i); p.stdin.write((cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA) if sc<1 else f).tobytes())
        p.stdin.close(); assert p.wait()==0
