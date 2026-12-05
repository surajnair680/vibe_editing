"""reel-25 body (11.4 s to end): gym grade, captions, and two split-screen graphics
(amazing -> average, progression staircase). Same split language as hook 1: light panel on top
(620 px), him below, captions on the divider; full screen otherwise with captions low (y 1560).
python3 body_scene.py stills | render"""
import sys,os,json,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
P='/home/user/vibe_editing/projects/reel-25/'; sys.path.insert(0,P+'work'); from grade import hdr
INTRO_PILL=True   # his call (2026-12-05): the DAY 62 pill pops on "day" in the series intro, as in reel-22
W,H,FPS=1080,1920,30; T0=11.4; END=85.72; MID=620; CAP_LOW=1560
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; RED=(200,40,40); INK=(28,28,28); PAPER=(228,228,226)
def font(s): return ImageFont.truetype(B,s)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def eio(x): x=min(max(x,0),1); return x*x*(3-2*x)
TL=json.load(open(P+'work/rough_v2_timeline.json'))
GYM={f'b{i}' for i in range(5,31)}
def clip_at(t):
    c=TL[0]
    for x in TL:
        if t>=x['at']-1e-6: c=x
    return c
# ---------- captions ----------
ROM={'एक':'ek','बनाने':'banane','में':'mein','लगता':'lagta','है':'hai','अगर':'agar','तुम्हें':'tumhe','ये':'ye','बात':'baat',
 'सुनके':'sunke','बुरा':'bura','लग':'lag','रहा':'raha','तो':'toh','ध्यान':'dhyaan','से':'se','सुनो':'suno','सिर्फ':'sirf','कुछ':'kuch',
 'हफ्ते':'hafte','या':'ya','महीने':'mahine','जाते':'jaate','तुम्हारे':'tumhare','आसपास':'aaspaas','हर':'har','कोई':'koi','इंसान':'insaan',
 'कर':'kar','लेता':'leta','सबने':'sabne','लिया':'liya','नहीं':'nahi','बल्कि':'balki','बन':'ban','जाएगा':'jaayega','अब':'ab','तुम':'tum',
 'खुद':'khud','को':'ko','रख':'rakh','पा':'pa','रहे':'rahe','हो':'ho','मेरा':'mera','उसके':'uske','अगले':'agle'}
def rom(w):
    p=''
    while w and w[-1] in ',.।?!': p=(',' if w[-1]==',' else '.')+p if not p else p; w=w[:-1]
    return ROM.get(w,w)+p
words=json.load(open(P+'work/voice_v2/words.json')); words=words['words'] if isinstance(words,dict) else words
WD=[(x['s']-29.05+T0,x['e']-29.05+T0,rom(x['w'])) for x in words if x['s']>=29.0]
WD=[(s_,e,(w[0].upper()+w[1:]) if (i==0 or WD[i-1][2][-1]=='.') else w) for i,(s_,e,w) in enumerate(WD)]

WEAK={'the','a','an','to','of','ek','ye','is','for','and','50','your','you','on','in','se','ko','mein','that'}
GROUPS=[]; cur=[]
for i,(s_,e,w) in enumerate(WD):
    cur.append((s_,e,w)); txt=' '.join(c[2] for c in cur)
    nxt=WD[i+1] if i+1<len(WD) else None
    hard = w[-1] in ',.' or nxt is None or (nxt[0]-e>0.45)
    soft = (len(cur)>=5 or len(txt)>=24) and not (nxt and nxt[2][-1] in ',.' and len(txt+' '+nxt[2])<=32 and nxt[0]-e<=0.45)
    if hard: GROUPS.append(cur); cur=[]
    elif soft:
        if w.lower() in WEAK and len(cur)>1: GROUPS.append(cur[:-1]); cur=cur[-1:]
        else: GROUPS.append(cur); cur=[]
if cur: GROUPS.append(cur)
G2=[]
for g in GROUPS:                       # a lone word joins the group before; a number never ends a group
    if G2 and len(g)==1 and g[0][2][-1] not in ',.' : G2[-1]=G2[-1]+g; continue
    G2.append(g)
for i in range(len(G2)-1):
    if G2[i][-1][2].replace('.','').isdigit() and G2[i][-1][2][-1]!='.': G2[i+1]=[G2[i][-1]]+G2[i+1]; G2[i]=G2[i][:-1]
GROUPS=[g for g in G2 if g]
def cap_now(t):
    if TITLE_A<=t<TITLE_B: return None
    g=None
    for i,gr in enumerate(GROUPS):
        if t>=gr[0][0]-0.05: g=(i,gr)
    if not g: return None
    i,gr=g; end=GROUPS[i+1][0][0]-0.05 if i+1<len(GROUPS) else gr[-1][1]+0.6
    if t>min(end,gr[-1][1]+1.2): return None
    return gr
_CY=None
def cap_y(gr):
    global _CY
    if _CY is None:
        try: _CY={int(k):v for k,v in json.load(open(P+'work/cap_y.json')).items()}
        except Exception: _CY={}
    return _CY.get(GROUPS.index(gr),[CAP_LOW,62])
def caption(d,t):
    gr=cap_now(t)
    if not gr: return None
    y,fs=cap_y(gr)
    k=which(t); fa=1.0
    if k and y<PHK[k]+60: u_=split_u(t); y-=PHK[k]-PHK[k]*u_; fa=u_**2   # captions in the panel or on its edge travel and fade with it
    f=font(fs); txt=' '.join(w for _,_,w in gr); tw=d.textlength(txt,font=f); x=(W-tw)/2
    for s,e,w in gr:
        a=ease((t-s+0.05)/0.22); ws=d.textlength(w+' ',font=f)
        if a>0:
            al=int(255*a*fa); d.text((x+(1-a)*24,y),w,font=f,fill=(255,255,255,al),anchor='lm',stroke_width=5,stroke_fill=(0,0,0,al))
        x+=ws
    return (int((W-tw)/2-24),int((W+tw)/2+24))
# ---------- split windows ----------
WIN=[(22.0,36.05,'avg'),(53.55,69.55,'prog')]
def split_u(t):
    for a,b,_ in WIN:
        if a<=t<=b: return eio((t-a)/0.5)*(1-eio((t-(b-0.5))/0.5))
    return 0.0
def which(t):
    for a,b,k in WIN:
        if a<=t<=b: return k
CROP=380   # source row shown at the divider while split
# ---------- light-tone look (bulking series, reel-13): ground #E2E2E1 + fading screentone, Inter ExtraBold, Marker accent ----------
PH=760; PHK={'avg':470,'prog':515}; GROUND=(226,226,225); KRED=(224,16,42); INK=(17,17,17)
XB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; MK='/home/user/vibe_editing/.claude/skills/edit-like-kallawaymarketing/assets/fonts/PermanentMarker-Regular.ttf'
def xb(s): return ImageFont.truetype(XB,s)
def mk(s): return ImageFont.truetype(MK,s)
def _ground():
    g=np.zeros((PH,W,3),np.uint8); g[:]=GROUND
    yy,xx=np.mgrid[0:PH,0:W]; dots=((xx%18-9)**2+(yy%18-9)**2)<=9
    d=(xx*np.cos(np.radians(70))+yy*np.sin(np.radians(70))); d=d/d.max()
    m=np.interp(d,[0,0.55,1],[1,0.25,0.6])*0.11
    g=g.astype(np.float32); g[dots]=g[dots]*(1-m[dots,None])+17*m[dots,None]
    return g.astype(np.uint8)
GROUND_IM=_ground()
def mix(a,b,u): return tuple(int(a[i]+(b[i]-a[i])*u) for i in range(3))
def figure(d,cx,cy,sc,col,buff):
    hw=(14+12*buff)*sc; d.ellipse((cx-11*sc,cy-58*sc,cx+11*sc,cy-36*sc),fill=col)
    d.polygon([(cx-hw,cy-32*sc),(cx+hw,cy-32*sc),(cx+9*sc,cy+8*sc),(cx-9*sc,cy+8*sc)],fill=col)
    d.rectangle((cx-8*sc,cy+8*sc,cx-2*sc,cy+42*sc),fill=col); d.rectangle((cx+2*sc,cy+8*sc,cx+8*sc,cy+42*sc),fill=col)
    aw=(5+4*buff)*sc
    d.line([(cx-hw,cy-30*sc),(cx-hw-6*sc,cy+4*sc)],fill=col,width=int(aw)); d.line([(cx+hw,cy-30*sc),(cx+hw+6*sc,cy+4*sc)],fill=col,width=int(aw))
def panel_avg(t):
    im=Image.fromarray(GROUND_IM.copy()).convert('RGBA'); d=ImageDraw.Draw(im)
    T_SHOW,T_ALL,T_AVG=22.4,27.6,34.6
    cols,rows=8,3; gx0,gy0,dx,dy=120,215,120,96; centre=(3,1); N=cols*rows
    for r in range(rows):
        for c in range(cols):
            i=r*cols+c; a=ease((t-T_SHOW-i*0.03)/0.5)
            if a<=0: continue
            dist=abs(c-centre[0])+abs(r-centre[1])
            bu=1.0 if (c,r)==centre else ease((t-T_ALL-dist*0.22)/0.5)
            col=mix((150,150,150),KRED,bu); g=ease((t-T_AVG)/0.6); col=mix(col,(120,120,120),g)
            fig=Image.new('RGBA',(W,PH),(0,0,0,0)); fd=ImageDraw.Draw(fig)
            figure(fd,gx0+c*dx,gy0+r*dy-(1-a)*16,0.95,col+(255,),bu)
            if a<1: fig.putalpha(Image.eval(fig.getchannel('A'),lambda v:int(v*a)))
            im.alpha_composite(fig)
    g=ease((t-T_AVG)/0.6); a0=ease((t-T_SHOW)/0.5)
    have=1 if t<T_ALL else min(N,1+int(max(0,(t-T_ALL))/0.22*2.2))
    if a0>0:
        ov=Image.new('RGBA',(W,PH),(0,0,0,0)); od=ImageDraw.Draw(ov)
        am=Image.new('L',(W,PH),0); ImageDraw.Draw(am).text((W/2,66-30*g),'Amazing',font=mk(96),fill=255,anchor='mm')
        lay=Image.new('RGBA',(W,PH),KRED+(0,)); lay.putalpha(am.point(lambda v:int(v*a0*(1-g)))); ov.alpha_composite(lay)
        if g>0:
            vm=Image.new('L',(W,PH),0); ImageDraw.Draw(vm).text((W/2,66+30*(1-g)),'AVERAGE',font=xb(88),fill=255,anchor='mm')
            lay=Image.new('RGBA',(W,PH),INK+(0,)); lay.putalpha(vm.point(lambda v:int(v*g))); ov.alpha_composite(lay)
        od.text((W/2,136),f'{have} in {N} have it' if have>1 else f'1 in {N} has it',font=xb(36),fill=(80,80,80,int(255*a0)),anchor='mm')
        im.alpha_composite(ov)
    return np.array(im.convert('RGB'))
STEPS=[(54.5,'50 kg','× 6'),(56.7,'50 kg','× 7'),(58.5,'50 kg','× 8'),(64.6,'50 kg','× 9'),(65.3,'50 kg','× 10'),(66.3,'52.5 kg','× 6')]
def panel_prog(t):
    im=Image.fromarray(GROUND_IM.copy()); d=ImageDraw.Draw(im)
    at=ease((t-54.0)/0.5)
    if at>0:
        f1=xb(56); f2=mk(66); t1='One small '; t2='step'; t3=' a week'
        w1,w2,w3=d.textlength(t1,font=f1),d.textlength(t2,font=f2),d.textlength(t3,font=f1); x=(W-w1-w2-w3)/2; y=56+(1-at)*10
        d.text((x,y),t1,font=f1,fill=mix(GROUND,INK,at),anchor='lm'); d.text((x+w1,y+2),t2,font=f2,fill=mix(GROUND,KRED,at),anchor='lm')
        d.text((x+w1+w2,y),t3,font=f1,fill=mix(GROUND,INK,at),anchor='lm')
    base=470; bw=150; gap=12; x0=(W-(6*bw+5*gap))/2
    for i,(ts,kg,reps) in enumerate(STEPS):
        h=100+46*i+(30 if i==5 else 0); x=x0+i*(bw+gap)
        a=ease((t-ts)/0.5)
        if i==3 and 60.5<=t<ts:
            ga=ease((t-60.5)/0.4); gc=mix(GROUND,(120,120,120),ga)
            for yy in range(int(base-h),int(base),14): d.line([(x,yy),(x,yy+7)],fill=gc,width=3); d.line([(x+bw,yy),(x+bw,yy+7)],fill=gc,width=3)
            for xx in range(int(x),int(x+bw),14): d.line([(xx,base-h),(xx+7,base-h)],fill=gc,width=3)
            d.text((x+bw/2,base-h+60),'?',font=xb(60),fill=gc,anchor='mm')
            d.text((x+bw/2,base-h-44),'fix your form',font=mk(40),fill=mix(GROUND,KRED,ga),anchor='mm')
        if a<=0: continue
        col=KRED if i==5 else (30,30,30); hh=h*a
        d.rounded_rectangle((x,base-hh,x+bw,base),radius=14,fill=mix(GROUND,col,min(1,a*1.4)))
        if a>0.6:
            ta=ease((a-0.6)/0.4); tc=mix(col,(255,255,255),ta)
            d.text((x+bw/2,base-hh+28),kg,font=xb(30),fill=tc,anchor='mm')
            d.text((x+bw/2,base-hh+68),reps,font=xb(46),fill=tc,anchor='mm')
            d.text((x+bw/2,base+22),f'Week {i+1}' if i<5 else 'then',font=xb(26),fill=mix(GROUND,(90,90,90),ta),anchor='mm')
    return np.array(im)

# ---------- series title over the B-roll (episode 0 look: word-by-word Inter ExtraBold + Permanent Marker accent) ----------
TITLE_A,TITLE_B=12.0,15.53
def _w(name): return next(x for x in WD if x[2].lower().strip('.,')==name)[0]
TITLE=[[('Bulking',_w('bulking'),'xb'),('till',_w('till'),'xb'),('I',_w('i'),'xb'),('look',_w('look'),'xb'),('like',_w('like'),'xb')],
       [('an',_w('an'),'xb'),('ANIME',_w('anime'),'mk'),('VILLAIN',_w('anime'),'mk')]]
T_DAY=_w('day'); T_THIS=_w('this')
CW,CHh=450,672; CARD_Y=600; CARD_X=[60,570]
def _card(path,glow=False):
    src=Image.open(path).convert('RGB'); r=CW/CHh; w,h=src.size
    if w/h>r: nw=int(h*r); src=src.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    else: nh=int(w/r); src=src.crop((0,0,w,nh))
    src=src.resize((CW,CHh),Image.LANCZOS); pad=40
    out=Image.new('RGBA',(CW+2*pad,CHh+2*pad),(0,0,0,0))
    m=Image.new('L',(CW,CHh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,CW-1,CHh-1),radius=22,fill=255)
    sh=Image.new('L',out.size,0); sh.paste(m.point(lambda v:int(v*0.45)),(pad,pad+14)); sh=sh.filter(ImageFilter.GaussianBlur(16))
    out.alpha_composite(Image.merge('RGBA',(Image.new('L',out.size,0),)*3+(sh,)))
    body=src.convert('RGBA'); body.putalpha(m); out.alpha_composite(body,(pad,pad))
    ImageDraw.Draw(out).rounded_rectangle((pad,pad,pad+CW-1,pad+CHh-1),radius=22,outline=(255,255,255,255),width=5)
    return out
CARDS=[_card(P+'assets/hook_cards/me.jpg'),_card(P+'assets/hook_cards/toji.jpg')]
def _glow():
    pad=40; g=Image.new('L',(CW+2*pad,CHh+2*pad),0)
    ImageDraw.Draw(g).rounded_rectangle((pad-4,pad-4,pad+CW+3,pad+CHh+3),radius=26,outline=255,width=8)
    g=g.filter(ImageFilter.GaussianBlur(9)); out=Image.new('RGBA',g.size,KRED+(0,)); out.putalpha(g.point(lambda v:min(255,int(v*1.6))))
    ImageDraw.Draw(out).rounded_rectangle((pad-1,pad-1,pad+CW,pad+CHh),radius=23,outline=KRED+(255,),width=4); return out
GLOW=_glow(); T_VILLAIN=_w('villain')
def eout(x): x=min(max(x,0),1); return 1-(1-x)**4
def series_title(im,t):
    if not (TITLE_A<=t<TITLE_B): return
    W_,H_=im.size
    wash=np.zeros((H_,W_),np.float32); yy=np.arange(H_)[:,None]; wash[:]=np.clip(1.3-np.abs(yy-760)/620,0,1)*0.55
    a=ease((t-TITLE_A)/0.4); im_np=np.array(im).astype(np.float32); im_np[...,:3]*=1-wash[...,None]*a
    im.paste(Image.fromarray(im_np.astype(np.uint8)))
    # cards glide up from below the screen (decelerate only), Toji 0.1 s behind; red glow on Toji on "villain"
    for i,(cx,cd) in enumerate(zip(CARD_X,CARDS)):
        u=eout((t-TITLE_A-0.05-0.1*i)/0.95); y=CARD_Y+(1-u)*(H_-CARD_Y+60)
        im.alpha_composite(cd,(cx-40,int(round(y))-40))
        if i==1 and t>=T_VILLAIN:
            g=GLOW.copy(); ga=ease((t-T_VILLAIN)/0.4); g.putalpha(g.getchannel('A').point(lambda v:int(v*ga)))
            im.alpha_composite(g,(cx-40,int(round(y))-40))
    lay=Image.new('RGBA',(W_,H_),(0,0,0,0)); sh=Image.new('RGBA',(W_,H_),(0,0,0,0))
    fx,fm=xb(76),mk(80); ys=[400,500]
    for li,line in enumerate(TITLE):
        d=ImageDraw.Draw(lay); ws=[d.textlength(w,font=fx if k=='xb' else fm) for w,_,k in line]; sp=18
        x=(W_-sum(ws)-sp*(len(ws)-1))/2
        for (w,ts,k),wd in zip(line,ws):
            u=ease((t-ts+0.04)/0.35)
            if u>0:
                f=fx if k=='xb' else fm; col=(255,255,255) if k=='xb' else KRED
                m=Image.new('L',(W_,H_),0); ImageDraw.Draw(m).text((x,ys[li]+(1-u)*24),w,font=f,anchor='lm',fill=255)
                if k=='mk' and u<1: m=m.filter(ImageFilter.GaussianBlur(6*(1-u)))
                c=Image.new('RGBA',(W_,H_),col+(0,)); c.putalpha(m.point(lambda v:int(v*u))); lay.alpha_composite(c)
                s_=Image.new('RGBA',(W_,H_),(0,0,0,0)); s_.putalpha(m.point(lambda v:int(v*u*0.85))); sh.alpha_composite(s_)
            x+=wd+sp
    u=ease((t-T_THIS+0.04)/0.35) if INTRO_PILL else 0   # "DAY / 62" card, same style as the hook's BODY card; pops in on "This" (his call)
    if u>0:
        f1,f2=xb(34),xb(64); bd0=ImageDraw.Draw(lay)
        cw=max(bd0.textlength('DAY',font=f1),bd0.textlength('62',font=f2))+80; ch=150
        sc=0.82+0.18*u; cx,cy=W_/2,215+(1-u)*16
        card=Image.new('RGBA',(int(cw)+8,ch+8),(0,0,0,0)); cd=ImageDraw.Draw(card)
        cd.rounded_rectangle((4,4,4+cw,4+ch),radius=20,fill=KRED+(245,))
        cd.text((4+cw/2,4+40),'DAY',font=f1,fill=(255,255,255,215),anchor='mm')
        cd.text((4+cw/2,4+100),'62',font=f2,fill=(255,255,255,255),anchor='mm')
        card=card.resize((max(1,int(card.width*sc)),max(1,int(card.height*sc))),Image.LANCZOS)
        card.putalpha(card.getchannel('A').point(lambda v:int(v*u)))
        sh_=Image.new('RGBA',card.size,(0,0,0,0)); sh_.putalpha(card.getchannel('A').point(lambda v:int(v*0.6)))
        sh.alpha_composite(sh_,(int(cx-card.width/2),int(cy-card.height/2)))
        lay.alpha_composite(card,(int(cx-card.width/2),int(cy-card.height/2)))
    sh=sh.filter(ImageFilter.GaussianBlur(10)); sh=ImageChops.offset(sh,0,6)
    im.alpha_composite(sh); im.alpha_composite(lay)
# ---------- him in front of the graphic ----------
from matte import cutout, head_top as mp_head_top
_PREV={'t':None,'a':None,'clip':None}
HEAD_T={'avg':560,'prog':650}      # where his head top lands on screen while a graphic is up
_OFF={}
def clip_off(c,k):
    key=(c['clip'],k)
    if key not in _OFF:
        mid=c['at']+0.5*c['len']; src=src_at(mid)
        if c['clip'] in GYM: src=hdr(src)
        ht=mp_head_top(src); _OFF[key]=0 if ht is None else int(np.clip(HEAD_T[k]-ht,0,560))
    return _OFF[key]
def frame(t,src):
    c=clip_at(t)
    if c['clip'] in GYM: src=hdr(src)
    u=split_u(t)
    if u>0:
        k=which(t); ph=PHK[k]; py=int(round(ph*u))
        out=np.empty_like(src); out[py:]=src[:H-py]
        if py>0:
            out[:py]=(panel_avg(t) if k=='avg' else panel_prog(t))[ph-py:ph]
            out[py:py+3]=255                                   # thin white divider
    else: out=src
    im=Image.fromarray(out).convert('RGBA'); ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    series_title(im,t); caption(d,t); im.alpha_composite(ov)
    return np.array(im.convert('RGB'))
def src_at(t):
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',P+'work/rough/video_v3.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(H,W,3)
if __name__=='__main__':
    if sys.argv[1]=='stills':
        ts=[float(x) for x in sys.argv[2:]]
        os.makedirs(P+'out/body_stills',exist_ok=True)
        for t in ts: Image.fromarray(frame(t,src_at(t))).save(P+f'out/body_stills/t{t:05.1f}.png')
    else:
        a0=float(sys.argv[2]) if len(sys.argv)>2 else T0; a1=float(sys.argv[3]) if len(sys.argv)>3 else END
        n0=int(round(a0*FPS)); n1=int(round(a1*FPS)); outp=P+(f'work/rough/body_part_{n0}.mp4' if len(sys.argv)>2 else 'work/rough/body_styled.mp4')
        dec=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{n0/FPS:.4f}','-i',P+'work/rough/video_v3.mp4','-frames:v',str(n1-n0),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
        enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',outp],stdin=subprocess.PIPE)
        for n in range(n0,n1):
            b=dec.stdout.read(W*H*3)
            if len(b)<W*H*3: break
            enc.stdin.write(frame(n/FPS,np.frombuffer(b,np.uint8).reshape(H,W,3)).tobytes())
        enc.stdin.close(); enc.wait(); print('ok')
