"""reel-41 picture. frame(n) -> 1080x1920 BGR for edit frame n (30 fps). Both sets start their first push on edit frame LEAD.
  python3 work/scene.py stills   -> out/stills/*.png + out/stills/sheet.jpg"""
import sys,os,json,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,"work")
from PIL import Image,ImageDraw,ImageFont
import band
FPS,LEAD,N=30,6,534                       # 17.8 s
R=json.load(open("work/reps.json")); W2,CH,CY=540,960,496
F="/usr/share/fonts/opentype/inter/Inter-%s.otf"
INK,RED,GREY=(17,17,17),(224,16,42),(105,105,105)
PAPER=band._ground(); PAPER[:band.BAND]=band.BG[:band.BAND]; PAPER[band.BAND-14:band.BAND]=band._ground()[band.BAND-14:band.BAND]   # light paper all over, thin line under the band
PAPER[band.BAND:band.BAND+3]=17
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
    l1,l2=("Same weight.","14 days apart.") if n<END else ("+2 reps.","The bulk is working.")
    d.text((540,278),l1,font=ft("ExtraBold",76),fill=INK if n<END else RED,anchor="mm")
    d.text((540,366),l2,font=ft("ExtraBold",76),fill=RED if n<END else INK,anchor="mm")
    for x,date,day,s in ((270,"14 DEC","DAY 70","a"),(810,"28 DEC","DAY 84","b")):
        t=f"{date}  ·  {day}"; d.text((x,458),t,font=ft("Bold",36),fill=INK,anchor="mm")
        c=count(s,n); hot=s=="b" and c>3
        a,b=str(c),"rep" if c==1 else "reps"; fa,fb=ft("Black",150),ft("Bold",48)
        w=d.textlength(a,font=fa)+18+d.textlength(b,font=fb); x0=x-w/2
        d.text((x0,1590),a,font=fa,fill=RED if hot else INK,anchor="ls")
        d.text((x0+w,1590),b,font=fb,fill=GREY,anchor="rs")
    d.text((540,1650),"Machine shoulder press, 95 kg",font=ft("SemiBold",38),fill=INK,anchor="mm")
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
