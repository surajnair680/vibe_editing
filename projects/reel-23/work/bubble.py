"""Facecam bubble on the left, head breaking out of the top of the circle.
usage: python3 work/bubble.py stills  -> out/stills/*.png + contact sheet"""
import cv2, numpy as np, os, sys, subprocess
from rembg import new_session, remove
W,H=1080,1920
OFF=58/30            # part1 time = hook time + OFF (measured against the original)
CX,CY,R=360,1520,400 # big circle filling the bottom-left corner (runs off the left edge)
HS=0.90             # her clip scale, flush in the top-right corner
RING=12
SC=1.0; HX,HY=400,1150  # his nose in the source frame lands on...
TX,TY=CX-10,CY+40       # ...this screen point; his frame edge (arm) lands off-screen left
sess=None
def frame(path,t):
    cap=cv2.VideoCapture(path); cap.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,f=cap.read(); return f
def matte(img,key):
    global sess
    p=f"work/matte/{key}.png"
    if os.path.exists(p): return cv2.imread(p,0)
    sess=sess or new_session("u2net_human_seg")
    small=cv2.resize(img,(img.shape[1]//2,img.shape[0]//2),interpolation=cv2.INTER_AREA)   # half res: 4x faster, edges still fine
    a=np.array(remove(small,session=sess,only_mask=True,post_process_mask=True))
    a=cv2.resize(a,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_LINEAR)
    n,lab,st,_=cv2.connectedComponentsWithStats((a>128).astype(np.uint8))
    if n>1:                                    # keep only him (biggest blob): drops the wall photo and lamp
        keep=(lab==1+np.argmax(st[1:,cv2.CC_STAT_AREA])).astype(np.uint8)
        a=(a*cv2.dilate(keep,np.ones((9,9),np.uint8))).astype(np.uint8)
    a=(a*person(img)).astype(np.uint8)          # MediaPipe person gate: rembg keeps the wall photo
    os.makedirs("work/matte",exist_ok=True); cv2.imwrite(p,a); return a
_seg=None
def person(bgr,thresh=0.3,grow=6):
    global _seg
    import mediapipe as mp
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    if _seg is None:
        _seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=mpt.BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite")),
            output_confidence_masks=True))
    rgb=np.ascontiguousarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB))
    bg=_seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb)).confidence_masks[0].numpy_view()
    pm=cv2.resize((1-bg).astype(np.float32),(bgr.shape[1],bgr.shape[0]))
    pm=cv2.dilate((pm>thresh).astype(np.uint8)*255,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*grow+1,)*2))
    return cv2.GaussianBlur(pm,(0,0),grow/2).astype(np.float32)/255
yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt((xx+.5-CX)**2+(yy+.5-CY)**2)
circ=np.clip(R-d+.5,0,1)                       # anti-aliased disc
ring=np.clip(R+RING-d+.5,0,1)
free=(yy<CY).astype(np.float32)                # above the centre line the head is free (his arm runs off the left edge)
free=cv2.GaussianBlur(free,(0,0),3)
def compose(t):
    return compose_f(frame("raw/video-7007.mp4",t),frame("raw/grandma-part1.mp4",t+OFF),f"{int(round((t+OFF)*30)):05d}")
def compose_f(src,me,key):
    bg=cv2.GaussianBlur(cv2.resize(src,(W,H)),(0,0),40).astype(np.float32)*0.35   # dark blurred copy behind
    hw,hh=int(W*HS),int(H*HS); clip=cv2.resize(src,(hw,hh),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    m=np.zeros((hh,hw),np.float32); cv2.rectangle(m,(0,0),(hw,hh),1,-1)
    rr=40; m[-rr:,:rr]=0; cv2.circle(m,(rr,hh-rr),rr,1,-1,cv2.LINE_AA)            # rounded bottom-left corner
    her=bg.copy(); x0=W-hw
    sh=np.zeros((H,W),np.float32); sh[:hh,x0:]=m; sh=cv2.GaussianBlur(sh,(0,0),20)*0.6; her*=1-np.roll(np.roll(sh,-12,1),12,0)[...,None]
    her[:hh,x0:]=her[:hh,x0:]*(1-m[...,None])+clip*m[...,None]
    a=matte(me,key).astype(np.float32)/255
    M=np.float32([[SC,0,TX-HX*SC],[0,SC,TY-HY*SC]])
    me_s=cv2.warpAffine(me,M,(W,H),flags=cv2.INTER_AREA).astype(np.float32)
    a_s=cv2.warpAffine(cv2.GaussianBlur(a,(3,3),0),M,(W,H))
    out=her.copy()
    sh=cv2.GaussianBlur(ring,(0,0),18)*0.45; sh=np.roll(sh,10,0)  # soft drop shadow
    out*=1-sh[...,None]
    out=out*(1-ring[...,None])+255*ring[...,None]                 # white ring
    al=circ+(1-circ)*a_s*free                                      # his video inside + head/hand above the circle
    out=out*(1-al[...,None])+me_s*al[...,None]                     # one composite, so no ring line shows through
    return np.clip(out,0,255).astype(np.uint8)
if __name__=="__main__":
    os.makedirs("out/stills",exist_ok=True); ts=[i*2.5 for i in range(8)]
    for t in ts: cv2.imwrite(f"out/stills/hook_{t:05.1f}.png",compose(t))
    from PIL import Image, ImageDraw, ImageFont
    f=ImageFont.truetype("../../.claude/skills/vox-explainer/example/fonts/Inter-600.ttf",30)
    th=[]
    for t in ts:
        im=Image.open(f"out/stills/hook_{t:05.1f}.png").convert("RGB").resize((360,640)); dr=ImageDraw.Draw(im)
        dr.rectangle((0,0,110,44),fill="black"); dr.text((10,5),f"{t:.1f}s",font=f,fill="white"); th.append(im)
    sh=Image.new("RGB",(4*360+30,2*640+10),"white")
    for i,im in enumerate(th): sh.paste(im,((i%4)*370,(i//4)*650))
    sh.save("out/stills/hook_contact.jpg",quality=88)
