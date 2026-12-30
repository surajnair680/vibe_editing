"""reel-41 picture. frame(n) -> 1080x1920 BGR for edit frame n (30 fps). Both sets start their first push on edit frame LEAD.
  python3 work/scene.py stills   -> out/stills/*.png + out/stills/sheet.jpg"""
import sys,os,re,json,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,"work")
from PIL import Image,ImageDraw,ImageFont
import band
FPS,LEAD,N=30,6,534                       # 17.8 s
R=json.load(open("work/reps.json")); 
F="/usr/share/fonts/opentype/inter/Inter-%s.otf"
INK,RED,GREY=(17,17,17),(224,16,42),(105,105,105)
BG=os.environ.get("BG","work/bg.png")
PAPER=cv2.imread(BG)[...,::-1] if os.path.exists(BG) else band._ground()   # v2 (his note): no band, series and days are part of the design, no end text
ZOOM={"a":1.0,"b":1.052}   # b: grows from the bottom right corner, only trims the bystander on the left edge and some ceiling
def ft(w,s): return ImageFont.truetype(F%w,s)
def ev(s,k): return R[s]["lockouts"][k]-R[s]["start"]+LEAD      # edit frame of lockout k+1
END=ev("b",4)
def count(s,n): return sum(n>=ev(s,k) for k in range(len(R[s]["lockouts"])))
def clip(s,n,w=None):                                      # w None = native pixels
    i=n-LEAD+R[s]["start"]; q=f"work/frames/{s}h/{i:04d}.png"
    if os.path.exists(q): f=cv2.imread(q); return f if w is None else cv2.resize(f,(round(w),round(w*16/9)),interpolation=cv2.INTER_AREA if w<f.shape[1] else cv2.INTER_CUBIC)
    import hdr_body as H
    g=lambda j: cv2.imread(f"work/frames/{s}/{min(max(j,1),600):04d}.jpg")
    f=g(i); a=np.mean([H.mask(g(i+d)) for d in (-2,-1,0,1,2)],0)
    z=ZOOM[s]; f=H.mix(f,a,1.0); h,W0=f.shape[:2]; f=f[h-round(h/z):,W0-round(W0/z):]
    if w is None: return f
    return cv2.resize(f,(round(w),round(w*16/9)),interpolation=cv2.INTER_AREA if w<f.shape[1] else cv2.INTER_CUBIC)
WN={600:"SemiBold",700:"Bold",800:"ExtraBold",900:"Black"}
def runs(e,t):
    """[(line, [(piece, weight, colour)])]: styled characters come from e['runs'] (a,b in UTF-16 units like the page)"""
    st=[]; u=0
    for ch in t:
        r=next((r for r in ([] if e.get("auto") else e.get("runs",[])) if r["a"]<=u<r["b"]),{}); st.append((ch,r.get("w",e["w"]),r.get("color"))); u+=1+(ord(ch)>0xffff)
    L=[[]]
    for ch,w,c in st:
        if ch=="\n": L.append([])
        elif L[-1] and L[-1][-1][1:]==(w,c): L[-1][-1]=(L[-1][-1][0]+ch,w,c)
        else: L[-1].append((ch,w,c))
    return L
_SH={}
def text(im,e,n):
    """sh = soft dark shadow so light text reads on a picture (page: text-shadow 0 .04em .16em #000c twice)"""
    if not e.get("sh") : return _text(im,e,n)
    from PIL import ImageFilter
    k=(json.dumps(e,sort_keys=True),count("a",n),count("b",n),e.get("t0",0)<=n/FPS<e.get("t1",1e9))
    if k not in _SH:
        g=Image.new("RGB",im.size); q={**e,"color":"#ffffff","color0":"#ffffff","runs":[{**r,"color":"#ffffff"} for r in e.get("runs",[])],"y":e["y"]+.04*e["size"]}; _text(g,q,n)
        a=np.asarray(g.convert("L").filter(ImageFilter.GaussianBlur(.08*e["size"])),np.float32)/255*.8; _SH[k]=Image.fromarray(((1-(1-a)**2)*255).astype(np.uint8))
    im.paste((0,0,0),(0,0),_SH[k]); _text(im,e,n)
def _text(im,e,n):
    """one text item, drawn at centre x,y. Live numbers and rep/reps come from the frame, the 28 Dec number only takes its accent colour once it is ahead"""
    if not e.get("t0",0)-1e-3<=n/FPS<e.get("t1",1e9)-1e-3: return
    t,col,au=e["text"],e["color"],e.get("auto"); sz=e["size"]; F0=lambda w: ft(WN[w],round(sz))
    if au in("a","b"):
        t=str(count(au,n))
        if au=="b" and count("b",n)<=3: col=e.get("color0","#111111")
    elif au: t=t if count(au[-1],n)!=1 else re.sub("reps","rep",t)
    d=ImageDraw.Draw(im); ls=e.get("ls",0)*sz; x,y=e["x"],e["y"]; lh=e.get("lh",1.15)*sz
    if au and au.startswith("unit"): x+=(F0(e["w"]).getlength(t)-F0(e["w"]).getlength(e["text"]))/2      # stays left aligned
    ln=runs(e,t); wd=[sum(F0(w).getlength(p)+ls*len(p) for p,w,_ in l)-(ls if l else 0) for l in ln]; W=max(wd)
    if e.get("bg"):
        p=.435*sz; h=len(ln)*lh+max(0,1.26*sz-lh); d.rounded_rectangle((x-W/2-p,y-h/2,x+W/2+p,y+h/2),radius=.3*sz,fill=e["bg"])
    for k,l in enumerate(ln):
        yy=y+(k-(len(ln)-1)/2)*lh; xx={"left":x-W/2,"right":x+W/2-wd[k]}.get(e.get("align"),x-wd[k]/2)
        for p,w,c in l:
            f=F0(w)
            if ls:
                for i,ch in enumerate(p): d.text((xx+f.getlength(p[:i])+ls*i,yy),ch,font=f,fill=c or col,anchor="lm")
            else: d.text((xx,yy),p,font=f,fill=c or col,anchor="lm")
            xx+=f.getlength(p)+ls*len(p)
LAY=os.environ.get("LAYOUT","work/layout.json")
def frame(n):
    im=Image.fromarray(PAPER.copy())
    for e in json.load(open(LAY)):
        if e.get("hidden"): continue
        if e["type"]=="img":
            c=clip(e["id"][-1],n,e["w"]); im.paste(Image.fromarray(c[...,::-1]),(round(e["x"]-c.shape[1]/2),round(e["y"]-c.shape[0]/2)))
        else: text(im,e,n)
    return np.array(im)[...,::-1].copy()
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
