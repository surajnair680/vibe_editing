import cv2, numpy as np
def series(p, crop, n=None, fps=30):
    cap=cv2.VideoCapture(p); out=[]; prev=None
    while True:
        ok,f=cap.read()
        if not ok: break
        h,w=f.shape[:2]; x0,y0,x1,y1=crop; g=cv2.cvtColor(f[int(y0*h):int(y1*h),int(x0*w):int(x1*w)],cv2.COLOR_BGR2GRAY)
        g=cv2.resize(g,(48,48)).astype(np.float32)
        out.append(0 if prev is None else np.abs(g-prev).mean()); prev=g
    return np.array(out)
o=series("raw/original.mp4",(0.25,0.62,0.75,1.0))[:600]
m=series("raw/grandma-part1.mp4",(0.1,0.1,0.9,0.7))
h_o=series("raw/original.mp4",(0,0,1,0.55))[:570]; h_v=series("raw/video-7007.mp4",(0,0,1,0.55))
def best(a,b,rng):
    a=(a-a.mean())/a.std(); res=[]
    for k in rng:
        if k>=0: x=a[k:]; y=b[:len(x)]
        else: y=b[-k:]; x=a[:len(y)]
        L=min(len(x),len(y)); yy=(y[:L]-y[:L].mean())/y[:L].std(); res.append((np.mean(x[:L]*yy),k))
    return sorted(res)[-3:]
print("him: orig frame = part1 frame + k:",best(o,m,range(-60,61)))
print("her: orig = 7007 + k:",best(h_o,h_v,range(-30,31)))
