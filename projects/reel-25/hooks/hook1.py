"""reel-25 hook 1: Degree vs Body split. python3 hook1.py stills|render"""
import sys, subprocess, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/home/user/vibe_editing/projects/reel-25/work'); from grade import hdr
P='/home/user/vibe_editing/projects/reel-25/'
W,H,FPS=1080,1920,30; DUR=11.4; MID=620   # uneven split: degree top third, him two thirds
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
RED=(200,40,40)
C1=dict(src=P+'raw/h1_clip1.mp4',start=0.5)   # grey tee, mirror + tripod
C2=dict(src=P+'raw/h1_clip2.mp4',start=1.0)   # white vest pose (letterboxed 128 px)
T_LEKIN=5.1; T_BODY=5.7; T_CUT=7.8; T_DEG=3.7; T_LIFE=10.0
CAPS=[(1.0,'Jo college degree'),(2.0,'tumhe pasand bhi nahi thi,'),(3.4,'usko chaar saal de diye,'),
      (5.1,'lekin apni body ko'),(6.2,'chaar saal nahi de sakte,'),(7.8,'jabki ye us degree se'),
      (9.1,'kahin zyada tumhari'),(10.0,'life badal degi.')]
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def eio(x): x=min(max(x,0),1); return x*x*(3-2*x)
_cache={}
def frames(c):
    if c['src'] in _cache: return _cache[c['src']]
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(c['start']),'-i',c['src'],'-t',str(DUR),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(p,np.uint8).reshape(-1,1920,1080,3); _cache[c['src']]=a; return a
def grab(c,t):
    a=frames(c); return hdr(a[min(int(round(t*FPS)),len(a)-1)])   # gym grade
deg=None
def degree():
    global deg
    if deg is None:
        im=cv2.imread(P+'assets/codex/degree.png')[:,:,::-1].astype(np.float32)
        g=im.mean(2,keepdims=True); im=(im*0.2+g*0.8)*0.80+10   # greyed, a bit dimmer
        deg=np.clip(im,0,255).astype(np.float32)
    return deg
def top_half(t):
    d=degree(); h,w=d.shape[:2]
    s=(430/1055)*(1+0.04*min(t/T_LEKIN,1.2))     # whole frame (1055 px tall in source) fits the half
    cx,cy=w*472/941,h*857/1672                    # frame centre
    M=np.float32([[s,0,W/2-cx*s],[0,s,345-cy*s]])
    return cv2.warpAffine(d,M,(W,MID),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.uint8)
CAP_TOP=62; CAP_LOW=1480   # content y, under his fists; the top band pushes the frame 200 px down (screen 1620)
CROP1=130   # source row shown at the divider while split
def font(s): return ImageFont.truetype(B,s)
def label_box(d,x,y,text,size,fg,bg,a,rad=10):
    if a<=0: return
    f=font(size); tw=d.textlength(text,font=f); off=(1-ease(a))*60
    x=x+off; al=int(255*ease(a))
    d.rounded_rectangle((x,y,x+tw+36,y+size*1.55),radius=rad,fill=bg+(al,))
    d.text((x+18,y+size*0.77),text,font=f,fill=fg+(al,),anchor='lm')
def stack_label(d,cx,cy,top,big,fg,bg):
    f1,f2=font(34),font(54); w=max(d.textlength(top,font=f1),d.textlength(big,font=f2))+44
    h=44+66+18
    d.rounded_rectangle((cx-w/2,cy-h/2,cx+w/2,cy+h/2),radius=18,fill=bg+(235,))
    d.text((cx,cy-h/2+12+22),top,font=f1,fill=fg+(200,),anchor='mm')
    d.text((cx,cy-h/2+44+33+4),big,font=f2,fill=fg+(255,),anchor='mm')
def caption(d,t):
    cur=None
    for i,(s,txt) in enumerate(CAPS):
        if t>=s: cur=(s,txt)
    if not cur: return
    s,txt=cur; f=font(62); words=txt.split(' ')
    red = txt.startswith('life')
    tw=d.textlength(txt,font=f); x=(W-tw)/2; y=MID if t<T_LEKIN else CAP_TOP   # once full screen: just under the top band, above his hair (his hands drop to the bottom)
    if t>=T_CUT: y=H/2                     # clip 2: captions centred on screen
    # words appear one by one across the group's span (0.12 s apart), slide 24 px from right
    for k,wd in enumerate(words):
        ws=d.textlength(wd+' ',font=f); a=ease((t-s-k*0.12)/0.22)
        if a>0:
            xo=x+(1-a)*24; al=int(255*a)
            d.text((xo,y),wd,font=f,fill=((235,70,60) if red else (255,255,255))+(al,),anchor='lm',stroke_width=5,stroke_fill=(0,0,0,al))
        x+=ws
def cap_gap(t):
    cur=[txt for s,txt in CAPS if t>=s]
    if not cur: return W,W
    tw=ImageDraw.Draw(Image.new('L',(1,1))).textlength(cur[-1],font=font(62))
    return int((W-tw)/2-24),int((W+tw)/2+24)
def frame(t):
    out=np.zeros((H,W,3),np.uint8)
    if t<T_CUT:
        u=eio((t-T_LEKIN)/0.6)            # 0 split -> 1 full
        top=int(round(MID*(1-u)))          # bottom panel top edge
        off=(MID-CROP1)*(1-u)              # source y offset
        src=grab(C1,t)
        M=np.float32([[1,0,0],[0,1,off]])
        full=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_LINEAR)
        out[top:]=full[top:]
        if top>0:
            th=top_half(t); out[:top]=th[MID-top:]   # degree pushed up
            g0,g1=cap_gap(t)                           # thin white divider, gapped around the caption
            out[max(top-3,0):top+3,:g0]=255; out[max(top-3,0):top+3,g1:]=255
    else:
        u=eio((t-T_CUT)/(DUR-T_CUT)); s=1.19*(1+0.10*u)
        src=grab(C2,t-T_CUT)[150:1770]
        cx,cy=540,810
        M=np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]])
        out=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_LINEAR)
    im=Image.fromarray(out).convert('RGBA'); ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    if t<T_LEKIN+0.6:                     # on screen from frame 1, left of the certificate; rides up with the panel
        yshift=-MID*eio((t-T_LEKIN)/0.6)
        stack_label(d,181,444+yshift,'DEGREE','4 years',(20,20,20),(255,255,255))
    if t<T_CUT:                           # on screen from frame 1, left of his head
        stack_label(d,175,800-(MID-CROP1)*eio((t-T_LEKIN)/0.6),'BODY','0.33 years',(255,255,255),RED)   # follows his head up
    caption(d,t)
    return np.array(Image.alpha_composite(im,ov).convert('RGB'))
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='stills':
        import os; os.makedirs(P+'out/hook1_stills',exist_ok=True)
        ts=[0,2.5,5,7.5,10]+[3.9,4.3,5.4,6.1,8.0,10.4,11.3]
        for t in ts: Image.fromarray(frame(t)).save(P+f'out/hook1_stills/t{t:05.2f}.png')
        # contact sheet
        ims=[Image.open(P+f'out/hook1_stills/t{t:05.2f}.png').resize((270,480)) for t in sorted(ts)]
        sh=Image.new('RGB',(270*6,520*2),'white'); dd=ImageDraw.Draw(sh)
        for i,(t,im) in enumerate(zip(sorted(ts),ims)):
            x,y=(i%6)*270,(i//6)*520; sh.paste(im,(x,y+40)); dd.text((x+135,y+20),f'{t:.1f}s',font=font(26),fill=(0,0,0),anchor='mm')
        sh.save(P+'out/hook1_contact.jpg',quality=88)
    else:
        lo='lo' in sys.argv; sc=0.5 if lo else 1
        out=P+('out/hook1_draft.mp4' if lo else 'out/hook1_video.mp4')
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{int(W*sc)}x{int(H*sc)}','-r',str(FPS),'-i','-',
            '-i',P+'out/hook1_mix.wav','-c:v','libx264','-crf','16' if not lo else '23','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-shortest',out],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)):
            f=frame(i/FPS)
            if lo: f=cv2.resize(f,(int(W*sc),int(H*sc)),interpolation=cv2.INTER_AREA)
            ff.stdin.write(f.tobytes())
        ff.stdin.close(); ff.wait(); print(out)
