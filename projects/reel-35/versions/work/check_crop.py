"""python3 versions/work/check_crop.py V2 : adapted from reel-36. For every clip and photo of him: how much of his skin, face and hair the box keeps, and where the phone itself cut him."""
import sys,cv2,numpy as np,os
n=sys.argv[1]; sys.argv=['x']; sys.path[:0]=['versions/work','work','../reel-36/work']; import v,comp as C,mediapipe as mp
from mediapipe.tasks import python as T; from mediapipe.tasks.python import vision as Q
S=Q.ImageSegmenter.create_from_options(Q.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite')),output_confidence_masks=True))
def look(f):
    m=[cv2.resize(np.squeeze(x.numpy_view()),(f.shape[1],f.shape[0])) for x in S.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(f))).confidence_masks]
    skin=(m[1]+m[2]+m[3])>.45; body=(1-m[0])>.5; k,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(body.astype(np.uint8),np.ones((9,9)))); me=l==1+st[1:,4].argmax(); return skin&me,body&me
def rep(name,frames,src):
    r=[]; e=set()
    for f,(x,y,w,h) in zip(frames,src if isinstance(src,list) else [src]*len(frames)):
        x=int(x)
        s,b=look(f)
        r.append((s[y:y+h,x:x+w].sum()/s.sum() if s.sum()>200 else 1.,b[y:y+h,x:x+w].sum()/b.sum())); e|={c for c,q in zip(('left','right','top','bottom'),(b[:,:3],b[:,-3:],b[:3],b[-3:])) if q.sum()>40}
    print(f'{name:22s} skin+face+hair kept {100*min(a for a,_ in r):5.1f} %   whole body kept {100*min(b for _,b in r):5.1f} %   raw edge touches him: {sorted(e) or "nowhere"}',flush=True)
V=v.VS[n]; p=V['pose']; c=v.C.clip('raw/broll-1218.mp4'); T_=np.linspace(0,5.16,18); rep('posing clip',[c.at(p['at']+t).copy() for t in T_],[v.pose_src(V,p['at']+t) for t in T_])
for j,q in enumerate(V['squat']):
    for a,b in q['reps']: rep(f'squat card {j+1} {a}',[v.squat_at(j,t).copy() for t in np.linspace(a,b-.01,7)],(0,0,720,1280))
for f in ('before','after'): i=cv2.imread(f'versions/panel/{f}.jpg')[:,:,::-1]; rep(f+' photo',[i],(0,0,i.shape[1],i.shape[0]))
