"""Day 78 crop check, adapted from projects/reel-36/versions/work/check_crop.py: finds the people in the FULL raw picture and measures what the box keeps.
python3 versions/work/check_crop.py v2  . Boxes are in raw pixels (x,y,w,h). First, middle, last frame plus more in between."""
import sys,os,cv2,numpy as np,mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite')),output_category_mask=True))
F=14/.52 # the soft edge fades this many raw px at each side; counted as half visible
B=lambda s,n,fe=14:(fe/s/2,1920-n/s,1080-fe/s,n/s)   # scale, rows shown, soft side edge
BOX={'v1':dict(open=B(.667,874),expl=B(.5,574+74)),'v3':dict(open=B(.447,590),expl=B(.46,544+64)),'v4':dict(open=B(.896,1720),expl=B(.896,1720)),'v5':dict(open=B(.5,655,0),expl=B(.5,655,0)),'v2':dict(open=(F/2,1920-680/.52,1080-F,680/.52),expl=(14,(960-580-95)*2,1080-28,1920-(960-580-95)*2))}[sys.argv[1]]   # expl: hair above the window is laid over by the matte up to y 205
def cat(f): return seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB).copy())).category_mask.numpy_view().squeeze()
def vid(p,idx):
    c=cv2.VideoCapture(p); i=0; o=[]
    while True:
        ok,f=c.read()
        if not ok: return o
        if i in idx:o.append(f)
        i+=1
def rep(name,fr,box):
    r=[];cut=set()
    for f in fr:
        H,W=f.shape[:2]; x,y,w,h=box or (0,0,W,H); x0,y0,x1,y1=[int(round(v)) for v in(x,max(y,0),x+w,y+h)]
        m=cat(f); s=(m>0)&(m<4); p=(m>0)&(m<5); r.append((s[y0:y1,x0:x1].sum()/max(s.sum(),1),p[y0:y1,x0:x1].sum()/max(p.sum(),1)))
        cut|={n for n,e in zip(('left','right','top','bottom'),(p[:,:3],p[:,-3:],p[:3],p[-3:])) if e.sum()>12}
    print(f'{name:28s} {len(fr):2d} frames  skin+face+hair kept {100*min(a for a,_ in r):5.1f} %  whole person {100*min(b for _,b in r):5.1f} %  raw itself ends at: {", ".join(sorted(cut)) or "nowhere"}')
R='out/reel-32-rough.mp4'
rep('him, 0 to 22.3',vid(R,set(np.linspace(0,668,16).astype(int))),BOX['open']); rep('him, 22.3 to end',vid(R,set(np.linspace(669,1178,14).astype(int))),BOX['expl'])
rep('skinny man photo',[cv2.imread('assets/reactions/skinny.jpg')],None); rep('men talking clip',[cv2.imread(f'versions/assets/meme/{i:03d}.jpg') for i in(1,14,28,42,56,69)],None); rep('feelings / numbers',[cv2.imread('assets/reactions/stare.png')],None)
