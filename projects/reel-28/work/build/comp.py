import cv2,numpy as np,subprocess,sys,json
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
from handle2 import handle_mask_i
import os
W,H=1080,1920; PX,PY=80,194   # poster top-left (moved down 60 px)
mode=sys.argv[1]  # 'stills' or 'video'
P=json.load(open('plan.json')); segs=P['segs']
sh=np.load('shift.npy'); ref=sh[int(round(72.1*30))][:2]
starts=[round(a*30) for a,b in segs]; lens=[150,75,975]
seg_shift=[]
for s,n in zip(starts,lens):
    r=sh[s:s+n]; good=r[r[:,2]>0.15] if (r[:,2]>0.15).sum()>5 else r
    seg_shift.append(np.median(good[:,:2],0)-ref)
print('segment shifts vs ref (dx,dy):',[np.round(x,1) for x in seg_shift])
def seg_of(i): return 0 if i<150 else (1 if i<225 else 2)
poster=cv2.cvtColor(cv2.imread('poster_424.png'),cv2.COLOR_BGR2RGB).astype(np.float32)
ph,pw=poster.shape[:2]
txt=cv2.imread('text_only.png',cv2.IMREAD_UNCHANGED); ta=txt[...,3:4].astype(np.float32)/255; tc=cv2.cvtColor(txt[...,:3],cv2.COLOR_BGR2RGB).astype(np.float32)
model=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite')
rm=vision.RunningMode.VIDEO if mode=='video' else vision.RunningMode.IMAGE
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=mpt.BaseOptions(model_asset_path=model),output_confidence_masks=True,running_mode=rm))
prev=None
def person_alpha(rgb,i):
    global prev
    img=mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(rgb))
    res=seg.segment_for_video(img,int(i*1000/30)) if mode=='video' else seg.segment(img)
    p=1.0-res.confidence_masks[0].numpy_view()
    p=cv2.resize(p.astype(np.float32),(W,H))
    p=np.clip((p-0.35)/0.3,0,1)
    p=cv2.dilate(p,np.ones((5,5),np.uint8)); p=cv2.GaussianBlur(p,(0,0),1.5)
    if mode=='video' and prev is not None and i not in (150,225): p=np.maximum(p,0.5*prev)*0+0.65*p+0.35*prev
    prev=p; return p
def u2(i):
    m=cv2.imread(f'u2m/{i:04d}.png',cv2.IMREAD_GRAYSCALE)
    full=np.zeros((H,W),np.float32)
    if m is None: return full
    m=m.astype(np.float32)/255; m=np.clip((m-0.25)/0.5,0,1)
    m=cv2.dilate(m,np.ones((3,3),np.uint8)); m=cv2.GaussianBlur(m,(0,0),1.0)
    full[120:820,0:700]=m; return full
def comp(rgb,i):
    f=rgb.astype(np.float32)
    front=np.maximum(np.maximum(person_alpha(rgb,i),u2(i)),handle_mask_i(i))[PY:PY+ph,PX:PX+pw,None]
    roi=f[PY:PY+ph,PX:PX+pw]
    f[PY:PY+ph,PX:PX+pw]=poster*(1-front)+roi*front
    f=tc*ta+f*(1-ta)
    return np.clip(f,0,255).astype(np.uint8)
def frames():
    p=subprocess.Popen(['ffmpeg','-v','error','-i','cut1080.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    n=W*H*3
    while True:
        b=p.stdout.read(n)
        if len(b)<n: break
        yield np.frombuffer(b,np.uint8).reshape(H,W,3)
if mode=='stills':
    want=set(int(round(t*30)) for t in [float(x) for x in sys.argv[2].split(',')])
    for i,fr in enumerate(frames()):
        if i in want: cv2.imwrite(f'comp_{i/30:05.2f}.png',cv2.cvtColor(comp(fr,i),cv2.COLOR_RGB2BGR))
        if i>max(want): break
else:
    out=sys.argv[2]
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i,fr in enumerate(frames()):
        enc.stdin.write(comp(fr,i).tobytes())
        if i%150==0: print('frame',i,flush=True)
    enc.stdin.close(); enc.wait()
