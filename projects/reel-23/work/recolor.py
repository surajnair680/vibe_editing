"""Swap the main section's palette: black bg -> white, white/grey type -> near black, red stays red.
His cut-out and every photo/illustration stay untouched."""
import cv2, numpy as np
from scipy import ndimage as ndi
RED=np.array([40,40,205],np.float32)     # BGR of the reel's red at full strength (measured below)
INK=np.array([22,22,22],np.float32)
PAPER=255.0
_seg=None
def him_mask(f):
    """soft person matte (MediaPipe), only in the lower part where he sits"""
    global _seg
    import mediapipe as mp, os
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    if _seg is None:
        _seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=mpt.BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite")),
            output_confidence_masks=True))
    rgb=np.ascontiguousarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB))
    bg=_seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb)).confidence_masks[0].numpy_view()
    p=cv2.resize((1-bg).astype(np.float32),(f.shape[1],f.shape[0]))
    p[:int(f.shape[0]*0.6)]=0
    return np.clip((p-0.35)/0.3,0,1)
def photo_mask(f):
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)
    mu=cv2.blur(g,(9,9)); sd=np.sqrt(np.maximum(cv2.blur(g*g,(9,9))-mu*mu,0))
    tex=((sd>10)|(g>30)).astype(np.uint8)
    tex=cv2.morphologyEx(tex,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    n,lab,st,_=cv2.connectedComponentsWithStats(tex,8); out=np.zeros_like(tex)
    for k in range(1,n):
        x,y,w,h,a=st[k]
        if w>40 and h>40 and a>0.55*w*h and y+h<g.shape[0]-4:   # solid block, not his box at the bottom
            gg=g[y:y+h,x:x+w]; sat=hsv[y:y+h,x:x+w,1].mean()
            r=f[y:y+h,x:x+w].astype(int); red=(r[...,2]-np.maximum(r[...,0],r[...,1]))>25
            content=((gg>=25)&~red).mean()                     # red type on black has almost no other content
            if content>0.35 and ((gg<25).mean()<0.3 or sat>20): # photos/illustrations; type and dark cards get recoloured
                out[y:y+h,x:x+w]=1
    return out
def recolor(f):
    fl=f.astype(np.float32)
    mx=fl.max(2); mn=fl.min(2); sat=np.where(mx>1,(mx-mn)/np.maximum(mx,1),0)
    reddish=((f[...,2].astype(int)-np.maximum(f[...,0],f[...,1]))>25)
    s=np.clip(sat/0.45,0,1)*reddish                         # how much the pixel is "red ink"
    a_n=mx/255.0; a_r=np.clip(fl[...,2]/RED[2],0,1)
    a=a_n*(1-s)+a_r*s
    F=INK[None,None,:]*(1-s[...,None])+RED[None,None,:]*s[...,None]
    out=a[...,None]*F+(1-a[...,None])*PAPER
    ph=cv2.GaussianBlur(cv2.erode(photo_mask(f).astype(np.float32),np.ones((3,3),np.uint8)),(0,0),1.0)
    hm=him_mask(f)
    hm=cv2.GaussianBlur(cv2.erode(hm,np.ones((5,5),np.uint8)),(0,0),1.5)   # trim the rough dark fringe of the old key
    rows=np.where(hm.max(1)>0.5)[0]
    if len(rows):                                   # white caption words sitting on his hair stay type
        top=rows[0]; band=np.zeros_like(hm); band[max(0,top-40):top+90]=1
        cap=((f.min(2)>170)&(sat<0.12)).astype(np.float32)*band
        hm=hm*(1-cv2.dilate(cap,np.ones((5,5),np.uint8)))
    keep=np.maximum(hm,ph)[...,None]
    return np.clip(fl*keep+out*(1-keep),0,255).astype(np.uint8)
if __name__=="__main__":
    import sys
    c=cv2.VideoCapture("raw/original.mp4"); row=[]
    for t in [19.5,24,30,37,45,49,54,58]:
        c.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,f=c.read(); row.append(cv2.resize(recolor(f),(270,480)))
    cv2.imwrite(sys.argv[1],np.hstack(row))
