"""reel-25 body (11.4 s to end): gym grade, captions, and two split-screen graphics
(amazing -> average, progression staircase). Same split language as hook 1: light panel on top
(620 px), him below, captions on the divider; full screen otherwise with captions low (y 1560).
python3 body_scene.py stills | render"""
import sys,os,json,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
P='/home/user/vibe_editing/projects/reel-25/'; sys.path.insert(0,P+'work'); from grade import hdr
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
    g=None
    for i,gr in enumerate(GROUPS):
        if t>=gr[0][0]-0.05: g=(i,gr)
    if not g: return None
    i,gr=g; end=GROUPS[i+1][0][0]-0.05 if i+1<len(GROUPS) else gr[-1][1]+0.6
    if t>min(end,gr[-1][1]+1.2): return None
    return gr
def cap_y(t):
    s=split_u(t); return CAP_LOW+(MID-CAP_LOW)*s
def caption(d,t):
    gr=cap_now(t)
    if not gr: return None
    f=font(62); txt=' '.join(w for _,_,w in gr); tw=d.textlength(txt,font=f); x=(W-tw)/2; y=cap_y(t)
    for s,e,w in gr:
        a=ease((t-s+0.05)/0.22); ws=d.textlength(w+' ',font=f)
        if a>0:
            al=int(255*a); d.text((x+(1-a)*24,y),w,font=f,fill=(255,255,255,al),anchor='lm',stroke_width=5,stroke_fill=(0,0,0,al))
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
# ---------- graphic A: amazing -> average ----------
def figure(d,cx,cy,sc,col,buff):
    hw=(14+12*buff)*sc; d.ellipse((cx-11*sc,cy-58*sc,cx+11*sc,cy-36*sc),fill=col)
    d.polygon([(cx-hw,cy-32*sc),(cx+hw,cy-32*sc),(cx+9*sc,cy+8*sc),(cx-9*sc,cy+8*sc)],fill=col)
    d.rectangle((cx-8*sc,cy+8*sc,cx-2*sc,cy+42*sc),fill=col); d.rectangle((cx+2*sc,cy+8*sc,cx+8*sc,cy+42*sc),fill=col)
    aw=(5+4*buff)*sc
    d.line([(cx-hw,cy-30*sc),(cx-hw-6*sc,cy+4*sc)],fill=col,width=int(aw)); d.line([(cx+hw,cy-30*sc),(cx+hw+6*sc,cy+4*sc)],fill=col,width=int(aw))
def mix(a,b,u): return tuple(int(a[i]+(b[i]-a[i])*u) for i in range(3))
def panel_avg(t):
    im=Image.new('RGB',(W,MID),PAPER); d=ImageDraw.Draw(im)
    T_SHOW,T_ALL,T_AVG=22.4,27.6,34.6
    cols,rows=8,3; gx0,gy0,dx,dy=120,300,120,118
    centre=(3,1); N=cols*rows
    for r in range(rows):
        for c in range(cols):
            i=r*cols+c; a=ease((t-T_SHOW-i*0.025)/0.3)
            if a<=0: continue
            dist=abs(c-centre[0])+abs(r-centre[1])
            if (c,r)==centre: bu=1.0
            else: bu=ease((t-T_ALL-dist*0.22)/0.35)
            col=mix((150,150,150),RED,bu); g=ease((t-T_AVG)/0.5); col=mix(col,(110,110,110),g)
            fig=Image.new('RGBA',(W,MID),(0,0,0,0)); fd=ImageDraw.Draw(fig)
            figure(fd,gx0+c*dx,gy0+r*dy-(1-a)*20,1.15,col+(255,),bu)
            if a<1: fig.putalpha(Image.eval(fig.getchannel('A'),lambda v:int(v*a)))
            im.paste(fig,(0,0),fig)
    # title + count line
    g=ease((t-T_AVG)/0.45); a0=ease((t-T_SHOW)/0.35)
    have=1 if t<T_ALL else min(N,1+int(max(0,(t-T_ALL))/0.22*2.2))
    f1=font(84); f2=font(40)
    if a0>0:
        ov=Image.new('RGBA',(W,MID),(0,0,0,0)); od=ImageDraw.Draw(ov)
        od.text((W/2,96-60*g),'AMAZING',font=f1,fill=RED+(int(255*a0*(1-g)),),anchor='mm')
        od.text((W/2,96+60*(1-g)),'AVERAGE',font=f1,fill=INK+(int(255*g),),anchor='mm')
        od.text((W/2,170),f'{have} in {N} have it' if have>1 else f'1 in {N} has it',font=f2,fill=(70,70,70,int(255*a0)),anchor='mm')
        im.paste(ov,(0,0),ov)
    return np.array(im)
# ---------- graphic B: progression staircase ----------
STEPS=[(54.5,'50 kg','× 6'),(56.7,'50 kg','× 7'),(58.5,'50 kg','× 8'),(64.6,'50 kg','× 9'),(65.3,'50 kg','× 10'),(66.3,'52.5 kg','× 6')]
def panel_prog(t):
    im=Image.new('RGB',(W,MID),PAPER); d=ImageDraw.Draw(im)
    at=ease((t-54.0)/0.4)
    if at>0: d.text((W/2,70),'One small step a week',font=font(50),fill=mix(PAPER,INK,at),anchor='mm')
    base=570; bw=162; gap=8; x0=(W-(6*bw+5*gap))/2
    for i,(ts,kg,reps) in enumerate(STEPS):
        h=150+48*i+(40 if i==5 else 0); x=x0+i*(bw+gap)
        a=ease((t-ts)/0.35)
        # ghost step 4 during "can't get the next rep, clean up your form"
        if i==3 and 60.5<=t<ts:
            ga=ease((t-60.5)/0.3)
            for yy in range(int(base-h),int(base),14): d.line([(x,yy),(x,yy+7)],fill=mix(PAPER,(120,120,120),ga),width=3); d.line([(x+bw,yy),(x+bw,yy+7)],fill=mix(PAPER,(120,120,120),ga),width=3)
            for xx in range(int(x),int(x+bw),14): d.line([(xx,base-h),(xx+7,base-h)],fill=mix(PAPER,(120,120,120),ga),width=3)
            d.text((x+bw/2,base-h/2),'?',font=font(60),fill=mix(PAPER,(120,120,120),ga),anchor='mm')
            d.text((x+bw/2+80,base-h-40),'fix your form',font=font(34),fill=mix(PAPER,RED,ga),anchor='mm')
        if a<=0: continue
        col=RED if i==5 else (52,52,52); hh=h*a
        d.rounded_rectangle((x,base-hh,x+bw,base),radius=10,fill=mix(PAPER,col,min(1,a*1.4)))
        if a>0.6:
            ta=ease((a-0.6)/0.4); tc=mix(col,(255,255,255),ta)
            d.text((x+bw/2,base-hh+36),kg,font=font(34),fill=tc,anchor='mm')
            d.text((x+bw/2,base-hh+88),reps,font=font(56),fill=tc,anchor='mm')
            d.text((x+bw/2,base+22),f'Week {i+1}' if i<5 else 'then',font=font(26),fill=mix(PAPER,(90,90,90),ta),anchor='mm')
    return np.array(im)
# ---------- frame ----------
def frame(t,src):
    c=clip_at(t)
    if c['clip'] in GYM: src=hdr(src)
    u=split_u(t)
    if u>0:
        top=int(round(MID*u)); off=(MID-CROP)*u
        full=cv2.warpAffine(src,np.float32([[1,0,0],[0,1,off]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        out=full.copy()
        pan=panel_avg(t) if which(t)=='avg' else panel_prog(t)
        out[:top]=pan[MID-top:]
    else: out=src
    im=Image.fromarray(out).convert('RGBA'); ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    gap=caption(d,t)
    if u>0:
        top=int(round(MID*u)); g0,g1=gap if gap else (W,W)
        d.rectangle((0,top-3,g0,top+2),fill=(255,255,255,255)); d.rectangle((g1,top-3,W,top+2),fill=(255,255,255,255))
        im.alpha_composite(ov); im2=im
    else: im.alpha_composite(ov); im2=im
    return np.array(im2.convert('RGB'))
def src_at(t):
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',P+'work/rough/video_v2.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(H,W,3)
if __name__=='__main__':
    if sys.argv[1]=='stills':
        ts=[float(x) for x in sys.argv[2:]]
        os.makedirs(P+'out/body_stills',exist_ok=True)
        for t in ts: Image.fromarray(frame(t,src_at(t))).save(P+f'out/body_stills/t{t:05.1f}.png')
    else:
        n0=int(round(T0*FPS)); n1=int(round(END*FPS))
        dec=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{T0}','-i',P+'work/rough/video_v2.mp4','-frames:v',str(n1-n0),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
        enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',P+'work/rough/body_styled.mp4'],stdin=subprocess.PIPE)
        for n in range(n0,n1):
            b=dec.stdout.read(W*H*3)
            if len(b)<W*H*3: break
            enc.stdin.write(frame(n/FPS,np.frombuffer(b,np.uint8).reshape(H,W,3)).tobytes())
        enc.stdin.close(); enc.wait(); print('ok')
