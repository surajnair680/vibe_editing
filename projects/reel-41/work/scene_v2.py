"""reel-41 picture. frame(n) -> 1080x1920 BGR for edit frame n (30 fps). Both sets start their first push on edit frame LEAD.
  python3 work/scene.py stills   -> out/stills/*.png + out/stills/sheet.jpg"""
import sys,os,json,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,"work")
from PIL import Image,ImageDraw,ImageFont
import band
FPS,LEAD,N=30,6,534                       # 17.8 s
R=json.load(open("work/reps.json")); W2,CH,CY=540,960,506
F="/usr/share/fonts/opentype/inter/Inter-%s.otf"
INK,RED,GREY=(17,17,17),(224,16,42),(105,105,105)
PAPER=band._ground()   # v2 (his note): no band, series and days are part of the design, no end text
ZOOM={"a":1.0,"b":1.052}   # b: grows from the bottom right corner, only trims the bystander on the left edge and some ceiling
def ft(w,s): return ImageFont.truetype(F%w,s)
def ev(s,k): return R[s]["lockouts"][k]-R[s]["start"]+LEAD      # edit frame of lockout k+1
END=ev("b",4)
def count(s,n): return sum(n>=ev(s,k) for k in range(len(R[s]["lockouts"])))
def clip(s,n):
    import hdr_body as H
    i=n-LEAD+R[s]["start"]
    g=lambda j: cv2.imread(f"work/frames/{s}/{min(max(j,1),600):04d}.jpg")
    f=g(i); a=np.mean([H.mask(g(i+d)) for d in (-2,-1,0,1,2)],0)
    z=ZOOM[s]; f=H.mix(f,a,1.0); h,w=f.shape[:2]; f=f[h-round(h/z):,w-round(w/z):]
    return cv2.resize(f,(W2,CH),interpolation=cv2.INTER_AREA)
def frame(n):
    im=Image.fromarray(PAPER.copy()); d=ImageDraw.Draw(im)
    k="BULKING SERIES"; f=ft("Bold",38); sp=7; w=sum(d.textlength(c,font=f)+sp for c in k)-sp; x=540-w/2
    for c in k: d.text((x,172),c,font=f,fill=INK,anchor="lm"); x+=d.textlength(c,font=f)+sp
    d.text((540,254),"Same weight.",font=ft("ExtraBold",80),fill=INK,anchor="mm")
    d.text((540,344),"14 days apart.",font=ft("ExtraBold",80),fill=RED,anchor="mm")
    for x,date,day,s in ((270,"14 Dec","DAY 70","a"),(810,"28 Dec","DAY 84","b")):
        fa,fb=ft("ExtraBold",46),ft("SemiBold",34); wa=d.textlength(day,font=fa)+40; w=wa+16+d.textlength(date,font=fb); x0=x-w/2
        d.rounded_rectangle((x0,427,x0+wa,485),radius=14,fill=RED if s=="b" else INK)
        d.text((x0+wa/2,456),day,font=fa,fill="white",anchor="mm"); d.text((x0+w,456),date,font=fb,fill=INK,anchor="rm")
        c=count(s,n); hot=s=="b" and c>3
        a,b=str(c),"rep" if c==1 else "reps"; fa,fb=ft("Black",150),ft("Bold",48)
        w=d.textlength(a,font=fa)+18+d.textlength(b,font=fb); x0=x-w/2
        d.text((x0,1604),a,font=fa,fill=RED if hot else INK,anchor="ls")
        d.text((x0+w,1604),b,font=fb,fill=GREY,anchor="rs")
    d.text((540,1664),"Machine shoulder press, 95 kg",font=ft("SemiBold",38),fill=INK,anchor="mm")
    o=np.array(im)[...,::-1].copy()
    o[CY:CY+CH,:W2]=clip("a",n); o[CY:CY+CH,W2:]=clip("b",n); o[CY:CY+CH,W2-3:W2+3]=226
    return o
def save(n): cv2.imwrite(f"out/stills/{n/FPS:05.2f}.png",frame(n)); return n
if __name__=="__main__":
    os.makedirs("out/stills",exist_ok=True)
    g=[int(i*2.5*FPS) for i in range(8)]; x=[ev("a",2),END,N-1]
    print("lockouts s:",{s:[round(ev(s,k)/FPS,2) for k in range(len(R[s]["lockouts"]))] for s in "ab"})
    with ProcessPoolExecutor(4) as p: list(p.map(save,g+x))
    T=[]
    for n in g:
        i=cv2.resize(cv2.imread(f"out/stills/{n/FPS:05.2f}.png"),(486,864),interpolation=cv2.INTER_AREA)
        i=cv2.copyMakeBorder(i,56,8,6,6,cv2.BORDER_CONSTANT,value=(30,30,30)); cv2.putText(i,f"{n/FPS:.1f} s",(14,40),0,1.1,(255,255,255),2,cv2.LINE_AA); T.append(i)
    cv2.imwrite("out/stills/sheet.jpg",np.vstack([np.hstack(T[:4]),np.hstack(T[4:])]),[1,92])
