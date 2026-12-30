"""Gym look: HDR-style local contrast (CLAHE) + clarity on luminance, a little more colour,
deeper blacks and a soft vignette. Brings out muscle definition. ~40 ms per 1080x1920 frame."""
import cv2, numpy as np
_cl=cv2.createCLAHE(clipLimit=1.8,tileGridSize=(8,8)); _vig={}
def vignette(h,w,k=0.22):
    if (h,w) not in _vig:
        y,x=np.ogrid[:h,:w]; r=np.sqrt(((x-w/2)/(w/2))**2+((y-h/2)/(h/2))**2)/1.414
        _vig[(h,w)]=(1-k*np.clip(r-0.25,0,1)**1.6/0.56)[...,None].astype(np.float32)
    return _vig[(h,w)]
def hdr(img,amt=1.0):
    h,w=img.shape[:2]
    lab=cv2.cvtColor(img,cv2.COLOR_RGB2LAB)
    L=lab[...,0]; Lc=_cl.apply(L)
    L2=cv2.addWeighted(L,0.45,Lc,0.55,0).astype(np.float32)
    s=cv2.resize(L2,(w//4,h//4),interpolation=cv2.INTER_AREA)
    bl=cv2.resize(cv2.GaussianBlur(s,(0,0),5),(w,h),interpolation=cv2.INTER_LINEAR)
    L3=L2+0.5*(L2-bl)                                    # clarity
    L3=(L3-128)*1.06+124                                  # a touch more contrast, slightly deeper
    ab=(lab[...,1:].astype(np.float32)-128)*1.12+128       # +12 % colour
    out=np.dstack([np.clip(L3,0,255),np.clip(ab,0,255)]).astype(np.uint8)
    out=cv2.cvtColor(out,cv2.COLOR_LAB2RGB).astype(np.float32)*vignette(h,w)
    if amt<1: out=img*(1-amt)+out*amt
    return np.clip(out,0,255).astype(np.uint8)
