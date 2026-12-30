"""How much of him each talking-video box shows. Finds him (MediaPipe) in the full raw-size cut, every 10th frame -> versions/work/him_box.json"""
import cv2,json,numpy as np,mediapipe as mp,os
from mediapipe.tasks.python import vision,BaseOptions
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite')),output_category_mask=True))
c=cv2.VideoCapture('out/reel-32-rough.mp4'); r=[]; i=0
while True:
    ok,f=c.read()
    if not ok: break
    if i%10==0:
        m=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB).copy())).category_mask.numpy_view().squeeze()
        p=(m>0)&(m<5); k,l,s,_=cv2.connectedComponentsWithStats(p.astype(np.uint8)); b=1+s[1:,4].argmax(); q=l==b; ys,xs=np.where(q)
        h=q&(m==1); hy=np.where(h.sum(1)>8)[0]; fa=np.where((m==3)&q); r.append([round(i/30,2),int(hy.min()),int(xs.min()),int(xs.max()),int(ys.max()),int(fa[0].min()),int(fa[0].max())])
    i+=1
json.dump(r,open('versions/work/him_box.json','w')); a=np.array(r)
print('frames',i,'hair top min',a[:,1].min(),'by part',a[a[:,0]<22.3][:,1].min(),a[a[:,0]>=22.3][:,1].min(),'x',a[:,2].min(),a[:,3].max(),'bottom',a[:,4].max(),'face y',a[:,5].min(),a[:,6].max())
