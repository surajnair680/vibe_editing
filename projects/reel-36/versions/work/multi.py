"""V1, V3, V4, V5: same script, voice cuts, captions, fonts and day bar as the original, other pictures, places and colours.
python3 versions/work/multi.py v1 still 0.02 3 ... (seconds of the original edit) | python3 versions/work/multi.py v1 full"""
import sys,os,subprocess,math; os.environ['FULL']='1'; sys.path[:0]=['work','versions/work']
import cv2,numpy as np
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFilter
import render as R, scenes as C, captions as K, band, gyms
W,H=1080,1920; V=sys.argv[1]; A=f'versions/{V}/'; L=859/30; WHITE,INK=(255,255,255),(17,17,17); NAVY=(13,24,52)
SPEED,ACC,KT,MARK={'v1':(1.0,(224,16,42),WHITE,(255,196,200)),'v3':(.95,(38,110,240),WHITE,(168,205,255)),'v4':(1.15,(20,150,72),WHITE,(170,235,190)),'v5':(.90,(232,170,0),INK,(255,222,120))}[V]
N=int(round(L/SPEED*30)); OUT=f'versions/out/81_{V.upper()}_{SPEED:.2f}x.mp4'; ease,out3,over,fnt=R.ease,R.out3,R.over,C.fnt; GC=R.GC
def seq(p): s=R.Seq(p); R.P[id(s)]=p; return s
SA,SB=seq('versions/work/soy_a.mp4'),seq('versions/work/soy_b.mp4'); AL=seq('versions/v5/alpha.mp4') if V=='v5' else None
def cl(x): return min(max(x,0),1)
# ---------- shared pieces
def him(o,f,box,s,sx,sy):
    """his picture inside box (x0,y0,x1,y1); source point (sx,sy) sits on the box's top left corner, scale s"""
    x0,y0,x1,y1=box; a=R.HIM.at(f); o[y0:y1,x0:x1]=cv2.warpAffine(a,np.float32([[s,0,-sx*s],[0,s,-sy*s]]),(x1-x0,y1-y0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
@lru_cache(64)
def capimg(i,s,light):
    f=fnt(s,'Bold'); sp=f.getlength(' ')*1.05; runs=[]
    for w in K.PH[i][2].split(' '):
        k=w.startswith('*'); w=w.strip('*')
        if runs and runs[-1][1]==k: runs[-1][0]+=' '+w
        else: runs.append([w,k])
    x0=(W-sum(f.getlength(r)+28*k for r,k in runs)-sp*(len(runs)-1))/2; h=s*.66; im=Image.new('RGBA',(W,200),(0,0,0,0))
    def draw(d,sh=False):
        x=x0
        for r,k in runs:
            w=f.getlength(r)+28*k
            if k: d.rectangle((x,100-h,x+w,100+h),fill=(0,0,0,235) if sh else ACC+(255,))
            d.text((x+14*k,100),r,font=f,anchor='lm',fill=(0,0,0,235) if sh else (KT if k else INK if light else WHITE)+(255,)); x+=w+sp
    if not light:
        g=Image.new('RGBA',im.size,(0,0,0,0)); draw(ImageDraw.Draw(g),True)
        for q in (10,4): im.alpha_composite(g.filter(ImageFilter.GaussianBlur(q)))
    draw(ImageDraw.Draw(im)); return np.array(im)
def cap(o,t,y,s=64,light=False):
    i=K.at(t)
    if i is not None: over(o,capimg(i,s,light),0,int(y)-100)
@lru_cache(None)
def bowl(w):
    a=np.array(Image.open(A+'assets/bowl.png').convert('RGB')).astype(np.float32); m=np.maximum(a[...,0],a[...,2]); al=1-np.clip((a[...,1]-m-25)/90,0,1); a[...,1]=np.minimum(a[...,1],m*1.02)
    i=Image.fromarray(np.dstack([a,al*255]).astype(np.uint8),'RGBA'); i.putalpha(i.split()[3].filter(ImageFilter.MinFilter(3))); i=i.crop(i.split()[3].point(lambda v:255*(v>60)).getbbox()); i=i.resize((w,int(w*i.height/i.width)),Image.LANCZOS)
    c=Image.new('RGBA',(w+80,i.height+80),(0,0,0,0)); g=Image.new('L',c.size,0); g.paste(i.split()[3],(40,52)); g=g.filter(ImageFilter.GaussianBlur(15)).point(lambda v:int(v*.5)); s=Image.new('RGBA',c.size,(0,0,0,0)); s.putalpha(g); c.alpha_composite(s); c.alpha_composite(i,(40,40)); return np.array(c)
def putbowl(o,w,cx,y): b=bowl(w); over(o,b,cx-b.shape[1]//2,y-40)
@lru_cache(None)
def pairimg(): return cv2.imread(A+'assets/pair.png')[...,::-1].copy()
def rz(a,w,h): return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if a.shape[0]>h else cv2.INTER_CUBIC)
def card(im,w,h,r=26,line=6):
    """picture as a rounded card with an outline and soft shadow; returns RGBA with a 40 px margin"""
    k=np.zeros((h+80,w+80),np.uint8); m=Image.new('L',(w+80,h+80),0); ImageDraw.Draw(m).rounded_rectangle((40,40,39+w,39+h),radius=r,fill=255); sh=np.array(Image.fromarray(np.roll(np.array(m),12,0)).filter(ImageFilter.GaussianBlur(14)))*.45
    o=np.zeros((h+80,w+80,4),np.uint8); a=np.array(m).astype(np.float32); o[40:40+h,40:40+w,:3]=im
    if line: e=Image.new('L',(w+80,h+80),0); ImageDraw.Draw(e).rounded_rectangle((40,40,39+w,39+h),radius=r,outline=255,width=line); q=np.array(e).astype(np.float32)[...,None]/255; o[...,:3]=(o[...,:3]*(1-q)+np.array(ACC)*q).astype(np.uint8)
    aa=np.maximum(a,sh); mix=np.where(aa>0,a/np.maximum(aa,1),0)[...,None]; o[...,:3]=(o[...,:3]*mix).astype(np.uint8); o[...,3]=aa.astype(np.uint8); return o
def putcard(o,c,x,y,al=1.): over(o,c,int(round(x))-40,int(round(y))-40,al)
def grow(fn,w,h):
    m=Image.new('L',(w*3,h*3),0); fn(ImageDraw.Draw(m),3); m=m.resize((w,h),Image.LANCZOS); e=m.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1)); im=Image.new('RGBA',(w,h),(0,0,0,0))
    for q,c in ((e,WHITE),(m,ACC)): z=Image.new('RGBA',(w,h),c+(0,)); z.putalpha(q); im.alpha_composite(z)
    return np.array(im)
@lru_cache(None)
def arrow(n):      # n 0..24
    p=n/24
    if V=='v1':    # straight solid block arrow, slides out from the man
        def f(d,k):
            x=60+300*p; d.rectangle((20*k,52*k,max(x-50,21)*k,88*k),fill=255); d.polygon([(v*k,u*k) for v,u in ((x-62,20),(x,70),(x-62,120))],fill=255)
        return grow(f,400,140)
    if V=='v3':    # loop arrow
        def f(d,k):
            q=lambda t:((30+300*t+75*math.sin(2*math.pi*t))*k,(150-56*(1-math.cos(2*math.pi*t)))*k); r=9*k
            for t in np.linspace(0,.96*max(p,.03),400): x,y=q(t); d.ellipse((x-r,y-r,x+r,y+r),fill=255)
            if p>.95: d.polygon([(v*k,u*k) for v,u in ((372,150),(306,112),(306,188))],fill=255)
        return grow(f,400,200)
    if V=='v4':    # three chevrons, one after another
        def f(d,k):
            for j in range(min(3,int(p*3.99))): x=20+j*74; d.polygon([(v*k,u*k) for v,u in ((x,14),(x+34,14),(x+78,70),(x+34,126),(x,126),(x+44,70))],fill=255)
        return grow(f,270,140)
    def f(d,k):    # v5: arc that grows thicker
        q=lambda t:((30+340*t)*k,(150-440*t*(1-t))*k)
        for t in np.linspace(0,.86*max(p,.05),240): x,y=q(t); r=(6+13*t)*k; d.ellipse((x-r,y-r,x+r,y+r),fill=255)
        if p>.85: d.polygon([(v*k,u*k) for v,u in ((388,176),(300,120),(376,66))],fill=255)
    return grow(f,420,200)
def putarrow(o,t,x,y): over(o,arrow(int(round(24*ease((t-.05)/.7)))),x,y)
L1,L2='Soy chunks will','make you female'
@lru_cache(None)
def headline():
    im=Image.new('RGBA',(W,300),(0,0,0,0)); d=ImageDraw.Draw(im); T=lambda y,t,s,c:d.text((W/2,y),t,font=fnt(s),fill=c,anchor='mm'); w=lambda t,s:fnt(s).getlength(t)
    if V=='v1':    # white box, red box
        for i,(t,b,c) in enumerate(((L1,WHITE,INK),(L2,ACC,WHITE))): q=w(t,96)/2+28; d.rectangle((540-q,i*130,540+q,i*130+122),fill=b); T(i*130+61,t,96,c)
    elif V=='v3':  # one big blue card
        q=w(L2,104)/2+44; d.rounded_rectangle((540-q,0,540+q,254),radius=34,fill=ACC,outline=WHITE,width=6); T(72,L1,104,WHITE); T(184,L2,104,WHITE)
    elif V=='v4':  # slanted boxes
        for i,(t,b) in enumerate(((L1,INK),(L2,ACC))): q=w(t,90)/2+34; y=i*112; d.polygon([(540-q+18,y),(540+q+18,y),(540+q-18,y+106),(540-q-18,y+106)],fill=b); T(y+53,t,90,WHITE)
    else:          # full-width banner
        d.rectangle((0,0,W,246),fill=ACC); d.rectangle((0,246,W,254),fill=INK); T(68,L1,106,INK); T(180,L2,106,INK)
    return np.array(im)
@lru_cache(64)
def study(w,st):
    """the real screenshot, only scaled; marker in the version's colour"""
    c=Image.open('assets/study/pubmed-33383165.png').convert('RGB'); q=w/c.width; h=int(c.height*q); c=c.resize((w,h),Image.LANCZOS); m=Image.new('RGB',c.size,'white'); d=ImageDraw.Draw(m); p=st/40
    for (x0,y0,x1,y1),a,l in (((18,88,645,122),0,.6),((18,124,332,158),.6,.4)):
        k=cl((p-a)/l)
        if k>0:
            if V=='v1': y0=y1-9      # thick underline instead of a filled marker
            d.rectangle([v*q for v in (x0,y0,x0+(x1-x0)*k,y1)],fill=(236,60,80) if V=='v1' else MARK)
    return card((np.array(c).astype(float)*np.array(m)/255).astype(np.uint8),w,h,r=6 if V=='v1' else 22,line=0 if V=='v1' else 6)
@lru_cache(64)
def row(n,w,h,g):
    """result row; g 0..20 = how far its line / box has grown"""
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); g/=20; NC='NO CHANGE'
    if V=='v1': # outlined stamp
        d.text((10,h/2),n,font=fnt(70),fill=INK,anchor='lm'); q=fnt(52).getlength(NC); d.rectangle((w-q-54,8,w-4,h-8),outline=ACC,width=8); d.text((w-29,h/2),NC,font=fnt(52),fill=ACC,anchor='rm')
    elif V=='v3': # flat line = no change
        d.rounded_rectangle((0,0,w-1,h-1),radius=26,fill=WHITE); d.text((34,52),n,font=fnt(62),fill=INK,anchor='lm'); q=fnt(50).getlength(NC); d.rounded_rectangle((w-q-66,16,w-20,88),radius=14,fill=ACC); d.text((w-43,52),NC,font=fnt(50),fill=WHITE,anchor='rm'); x=40+(w-80)*g; d.line((40,h-30,x,h-30),fill=ACC,width=10); d.ellipse((x-15,h-45,x+15,h-15),fill=ACC)
    elif V=='v4':
        d.rounded_rectangle((0,0,w-1,h-1),radius=h//2,fill=INK); d.text((40,h/2),n,font=fnt(56),fill=WHITE,anchor='lm'); q=fnt(46).getlength(NC); d.rounded_rectangle((w-q-68,10,w-12,h-10),radius=h//2-10,fill=ACC); d.text((w-40,h/2),NC,font=fnt(46),fill=WHITE,anchor='rm')
    else:
        d.rectangle((0,0,w,h),fill=INK); d.rectangle((0,0,16,h),fill=ACC); d.text((44,h/2),n,font=fnt(66),fill=WHITE,anchor='lm'); q=fnt(52).getlength(NC); d.rectangle((w-q-56,0,w,h),fill=ACC); d.text((w-28,h/2),NC,font=fnt(52),fill=INK,anchor='rm')
    return np.array(im)
def rows(o,t,x,y,w,h,gap):
    for n,(nm,t0) in enumerate((('Testosterone',12.98),('Estrogen',14.54))):
        if t>=t0:
            e=out3((t-t0)/.35); r=row(nm,w,h,int(20*ease((t-t0)/.5)) if V=='v3' else 20)
            if V=='v5': r=r[:,:max(2,int(w*e))]      # opens from the left
            over(o,r,x,int(y+n*gap+(0 if V=='v5' else 40*(1-e))),1. if V=='v5' else e)
@lru_cache(None)
def photo(n,cx,w,h,s,top):
    """his real photo, box w x h, s source px per screen px (the same s for before and after)"""
    a=np.array(Image.open(f'assets/photos/hdr/{n}.png').convert('RGB')); x=min(max(int(cx-w*s/2),0),max(0,a.shape[1]-int(w*s))); return rz(a[top:top+int(h*s),x:x+int(w*s)],w,h)
@lru_cache(None)
def tag(n):
    w=int(fnt(36).getlength(n)+36); im=Image.new('RGBA',(w,54),(0,0,0,0)); b=n=='AFTER'; d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,53),radius={'v1':0,'v3':12,'v4':27,'v5':0}[V],fill=ACC if b else INK); d.text((w/2,27),n,font=fnt(36),fill=KT if b else WHITE,anchor='mm'); return np.array(im)
def tags(o,xb,xa,y): over(o,tag('BEFORE'),xb,y); a=tag('AFTER'); over(o,a,xa-a.shape[1],y)
GYM={}
def gym(i,j):
    if i not in GYM: GYM[i]=np.load(f'{A}gym_{i}.npy',mmap_mode='r')
    return np.array(GYM[i][min(j,len(GYM[i])-1)])
def gymshots(f): return [(i,s,f-s[10]) for i,s in enumerate(gyms.SH[V]) if s[10]<=f<s[11]]
@lru_cache(None)
def paper(): return band._ground().copy()
def soy(t): return int((t-15.3)*60)
# ---------- the four layouts
def v1(o,t,f):
    if f<140: k=1+.03*t/4.667; o[200:1170]=R.zoom(_v1pair(),k,540,430,W,970); putbowl(o,300,540,745); putarrow(o,t,345,300); him(o,f,(0,1170,W,H),1.,0,430); over(o,headline(),0,1040)
    elif f<244: a,b,k=(140,201,1.) if f<201 else (201,244,1.13); k+=.04*(f-a)/(b-a); him(o,f,(0,200,W,H),k,600-600/k,850-750/k); cap(o,t,450,62)
    elif f<459:
        o[200:]=paper()[200:]; g=ease((t-12.3667)/.45); e=out3((t-8.1333)/.35); putcard(o,study(1000,int(40*cl((t-8.9)/.9))),40,(640+(250-640)*g)+70*(1-e),e)
        if f<371: cap(o,t,1230,72,True)
        else: rows(o,t,40,725,1000,112,126); y=int(round(1050+870*(1-out3((t-12.3667)/.4)))); him(o,f,(0,y,W,H),1.,0,440) if y<H else None; cap(o,t,y+46,60)
    elif f<611: o[200:1130]=SA.at(soy(t)); him(o,f,(0,1130,W,H),1.,0,400); cap(o,t,1130)
    elif f<719:
        for n,x,w,cx,top in (('before',0,484,480,57),('after',484,596,594,15)): o[200:1210,x:x+w]=photo(n,cx,w,1010,1.591,top)
        o[200:1210,481:487]=255; tags(o,0,W,200); him(o,f,(0,1210,W,H),1.,0,385); cap(o,t,1210)
    else:
        S=gymshots(f)
        for i,s,j in S:
            g=gym(i,j)
            if s[0]=='PHOTO': o[200:]=cv2.GaussianBlur(cv2.resize(g,(W,1720)),(0,0),30)*.6
            o[s[7]:s[7]+s[9],s[6]:s[6]+s[8]]=g
        two=len(S)==2
        if two: o[1056:1064]=ACC
        cap(o,t,1060 if two else 1505,66 if two else 56)
@lru_cache(None)
def _v1pair(): return rz(pairimg()[60:1186],W,970)
def v3(o,t,f):
    o[200:]=NAVY
    if 140<=f<244: k=1+.05*(f-140)/104; c=np.zeros((1500,960,3),np.uint8); him(c,f,(0,0,960,1500),.889*k,600-600/k,700-467/k); putcard(o,card(c,960,1500),60,420); cap(o,t,310,66); return
    him(c:=np.zeros((560,760,3),np.uint8),f,(0,0,760,560),.76,75,440); putcard(o,card(c,760,560),160,1375)
    def pop(im,w,h,y,t0): e=out3((t-t0)/.35); putcard(o,card(im,w,h),40,y+60*(1-e),e if t0>1 else 1.)
    if f<140:
        c=rz(pairimg()[30:1234],1000,960); putarrow(c,t,285,95); putbowl(c,330,503,585); putcard(o,card(c,1000,960),40,225); over(o,headline(),0,1112); return
    if f<459:
        g=ease((t-12.3667)/.45); e=out3((t-8.1333)/.35); putcard(o,study(1000,int(40*cl((t-8.9)/.9))),40,500+(228-500)*g+60*(1-e),e); rows(o,t,40,715,1000,170,190)
    elif f<611: pop(rz(SA.at(soy(t))[:,::-1],1000,880),1000,880,315,15.3)
    elif f<719:
        c=np.zeros((1010,1000,3),np.uint8)
        for n,x,w,cx,top in (('before',0,436,480,57),('after',436,564,594,15)): c[:,x:x+w]=photo(n,cx,w,1010,1.59,top)
        c[:,432:440]=ACC; tags(c,16,984,16); pop(c,1000,1010,240,20.3667)
    else:
        for i,s,j in gymshots(f): putcard(o,card(gym(i,j),s[8],s[9]),s[6],s[7])
    cap(o,t,1322,62)
def v4(o,t,f):
    if 140<=f<244: k=1.12+.05*(f-140)/104; him(o,f,(0,200,W,H),k,(1080-1080/k)*.72,70); cap(o,t,330 if f<201 else 320,64); return
    him(o,f,(0,200,W,H),1.,0,-290); r=o[200:560].astype(np.float32); m=np.clip((330-np.arange(360))/80,0,1)[:,None,None]; o[200:560]=(cv2.GaussianBlur(r,(0,0),45)*m+r*(1-m)).astype(np.uint8); e=lambda t0:out3((t-t0)/.35)
    if f<140:
        p=pairimg()
        for x,x0 in ((20,0),(1080-20-392,910)): putcard(o,card(rz(p[:,x0:x0+626],392,641)[:470],392,470),x,428) if 0 else putcard(o,_v4card(x0),20 if x0==0 else 1060-_v4card(0).shape[1]+80,436)
        putbowl(o,330,540,470); putarrow(o,t,405,752); over(o,headline(),0,214); return
    if f<459:
        g=ease((t-12.3667)/.45); w=int(980-220*g)//4*4; q=e(8.1333); putcard(o,study(w,int(40*cl((t-8.9)/.9))),540-w/2-(1-q)*W,320+(218-320)*g); rows(o,t,110,578,860,104,118)
    elif f<611: q=e(15.3); putcard(o,card(SB.at(soy(t)),1000,584),40+(1-q)*W,250)
    elif f<719:
        q=e(20.3667)
        for n,w,cx,top,x in (('before',300,480,57,184),('after',372,594,15,524)): c=photo(n,cx,w,650,2.4,top).copy(); tg=tag(n.upper()); over(c,tg,12 if n=='before' else w-12-tg.shape[1],12); putcard(o,card(c,w,650),x+(1-q)*(W if n=='after' else -W),216)
    else:
        for i,s,j in gymshots(f): q=out3((j/30+.05)/.25); putcard(o,card(gym(i,j),s[8],s[9]),s[6],s[7]+50*(1-q),q)
    cap(o,t,908,60)
@lru_cache(None)
def _v4card(x0): return card(rz(pairimg()[:,x0:x0+626],275,450),275,450)
def ext(o,y):      # the picture runs on behind him: blurred and darker
    s=o[y-260:y][::-1]; b=cv2.GaussianBlur(cv2.resize(s,(W,H-y)),(0,0),40).astype(np.float32); o[y:]=(b*np.linspace(.8,.35,H-y)[:,None,None]).astype(np.uint8)
def v5(o,t,f):
    if 140<=f<244: a,b,k=(140,201,1.02) if f<201 else (201,244,1.10); k+=.04*(f-a)/(b-a); him(o,f,(0,200,W,H),k,600-600/k,850-750/k); cap(o,t,440,64); return
    light=False
    if f<140:
        o[200:]=_v5bg(); putbowl(o,390,543,880); putarrow(o,t,340,655)
    elif f<459:
        o[200:]=paper()[200:]; q=out3((t-8.1333)/.4); g=ease((t-12.3667)/.45); putcard(o,study(1000,int(40*cl((t-8.9)/.9))),40,(430+(228-430)*g)-600*(1-q)); rows(o,t,40,704,1000,132,152); light=True
    elif f<611: o[200:1100]=rz(SA.at(soy(t)),W,900)[:,::-1]; ext(o,1100)
    elif f<719:
        for n,x,w,cx,top in (('before',0,478,430,57),('after',478,602,540,15)): o[200:1100,x:x+w]=photo(n,cx,w,900,1.785,top)
        o[200:1100,474:482]=ACC; tags(o,0,W,200); ext(o,1100)
    else:
        S=gymshots(f)
        for i,s,j in S: o[s[7]:s[7]+s[9],s[6]:s[6]+s[8]]=gym(i,j)
        if len(S)==2: o[200:1100,536:544]=ACC
        ext(o,1100)
    y0=1110; r0=380; a=AL.at(f)[:H-y0].astype(np.float32)/255; h=R.HIM.at(f)[r0:r0+H-y0].astype(np.float32); o[y0:]=(o[y0:]*(1-a)+h*a+.5).astype(np.uint8)
    if f<140: over(o,headline(),0,200)
    else: cap(o,t,1140,62,light)
@lru_cache(None)
def _v5bg():
    p=rz(pairimg(),W,1620); return np.vstack([np.repeat(p[:1],100,0),p])
def frame(t):
    f=min(int(t*30+1e-6),858); o=band.BG.copy(); globals()[V](o,t,f); o[:200]=band.BG[:200]; return o
def tm(n): return min((n+.5)/30*SPEED,L-1e-4)
def part(j,a,b):
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 12 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {A}p{j}.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(frame(tm(n)).tobytes())
    p.stdin.close(); sys.exit(p.wait())
if __name__=='__main__':
    if sys.argv[2]=='still':
        ts=[float(x) for x in sys.argv[3:]]; I=Image.new('RGB',(min(len(ts),7)*340,((len(ts)-1)//7+1)*600))
        for q,t in enumerate(ts): I.paste(Image.fromarray(frame(t)).resize((330,587),Image.LANCZOS),(q%7*340,q//7*600))
        I.save(f'versions/stills/{V}_sheet.png'); sys.exit()
    c=[round(N*q/4) for q in range(5)]; ps=[R.Process(target=part,args=(q,c[q],c[q+1])) for q in range(4)]; [p.start() for p in ps]; [p.join() for p in ps]; assert all(p.exitcode==0 for p in ps)
    open(A+'l.txt','w').write(''.join(f"file 'p{q}.mp4'\n" for q in range(4)))
    af=(f'rubberband=tempo={SPEED}:pitchq=quality,' if SPEED!=1 else '')+(f'volume={sys.argv[3]}dB,' if len(sys.argv)>3 else '')+f'apad,atrim=end_sample={N*1600}'
    subprocess.run(['ffmpeg','-v','error','-y','-i','work/audio/mix.wav','-af',af,'-ar','48000','-c:a','pcm_s16le',A+'mix.wav'],check=True)
    subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {A}l.txt -i {A}mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 12M -bufsize 24M -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart {OUT}'.split(),check=True)
    [os.remove(f'{A}p{q}.mp4') for q in range(4)]; os.remove(A+'l.txt'); print('DONE',V,N)
