"""HDR on his muscles only (look from reel-33/31): skin 1.0, face + beard .4, clothes .3, room 0.  python3 work/hdr_body.py  -> work/gym/montage_hdr.mp4, assets/photos/hdr/*.png"""
import sys,os,cv2,numpy as np,subprocess,multiprocessing as mp
sys.path.insert(0,'work'); FACE,CLOTH=.4,.3; _s=None
def mask(bgr,dbg=False):
    global _s
    import mediapipe as M; from mediapipe.tasks import python as t; from mediapipe.tasks.python import vision as v
    if _s is None: _s=v.ImageSegmenter.create_from_options(v.ImageSegmenterOptions(output_confidence_masks=True,base_options=t.BaseOptions(model_asset_path=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite'))))
    m=[x.numpy_view().squeeze() for x in _s.segment(M.Image(image_format=M.ImageFormat.SRGB,data=np.ascontiguousarray(bgr[...,::-1]))).confidence_masks]
    h,w=bgr.shape[:2]; p=cv2.resize(np.clip(m[1]+m[2]+m[3]+m[4],0,1),(w,h)); a=cv2.resize(np.clip(np.clip(m[2]*2,0,1)+FACE*(m[1]+m[3])+CLOTH*m[4],0,1),(w,h))
    n,l,st,_=cv2.connectedComponentsWithStats((p>.3).astype(np.uint8))
    if n>1: a=a*cv2.dilate(np.isin(l,[i for i in range(1,n) if st[i,4]>.12*st[1:,4].max()]).astype(np.uint8),np.ones((25,25)))
    return a.astype(np.float32)
def mix(f,a,s):
    import hdr_look as H
    a=cv2.GaussianBlur(a,(0,0),8)[...,None]; return (H.hdr(f,s)*a+f*(1-a)+.5).clip(0,255).astype(np.uint8)
CUTS=[0,18,38,58,75,95,120,140]
def shot(i):
    c=cv2.VideoCapture('work/gym/montage.mp4'); F=[c.read()[1] for _ in range(140)][CUTS[i]:CUTS[i+1]]; A=[mask(f) for f in F]
    for k,f in enumerate(F):   # mask averaged over 5 frames of the same shot: no flicker
        a=np.mean(A[max(0,k-2):k+3],0); cv2.imwrite(f'work/gym/h/{CUTS[i]+k:03d}.png',mix(f,a,1.)); cv2.imwrite(f'work/gym/h/m{CUTS[i]+k:03d}.jpg',(a*255).astype(np.uint8))
if __name__=='__main__':
    os.makedirs('work/gym/h',exist_ok=True); os.makedirs('assets/photos/hdr',exist_ok=True)
    for n in ('before','after'):   # same strength on both, so the comparison stays fair
        f=cv2.imread(f'assets/photos/{n}.jpg'); cv2.imwrite(f'assets/photos/hdr/{n}.png',mix(f,mask(f),.7))
    with mp.get_context('spawn').Pool(4) as p: p.map(shot,range(7),chunksize=1)
    subprocess.run('ffmpeg -v error -y -framerate 30 -i work/gym/h/%03d.png -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p work/gym/montage_hdr.mp4'.split(),check=True)
