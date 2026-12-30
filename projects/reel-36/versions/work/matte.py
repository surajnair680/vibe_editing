"""V5: soft cut-out of him for every edit frame that has a picture behind him (0 to 139 and 244 to 858) -> versions/v5/alpha.mp4 (grey, 1080x1920). MediaPipe, averaged over 3 frames, edges refined on the picture."""
import cv2,numpy as np,os,subprocess,multiprocessing as mp
def run(a):
    i,f0,f1=a; cv2.setNumThreads(1); import mediapipe as M; from mediapipe.tasks import python as t; from mediapipe.tasks.python import vision as v
    s=v.ImageSegmenter.create_from_options(v.ImageSegmenterOptions(output_confidence_masks=True,base_options=t.BaseOptions(model_asset_path=os.path.expanduser('~/.cache/vibe/selfie_multiclass.tflite'))))
    c=cv2.VideoCapture('work/final/base.mp4'); lo,hi=max(0,f0-1),min(859,f1+1); c.set(1,lo); A=[];G=[]
    for f in range(lo,hi):
        b=c.read()[1]; q=b[380:1460]     # square around head and shoulders: finer mask
        m=[x.numpy_view().squeeze() for x in s.segment(M.Image(image_format=M.ImageFormat.SRGB,data=np.ascontiguousarray(q[...,::-1]))).confidence_masks]; A.append(1-cv2.resize(m[0],(1080,1080))); G.append(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY).astype(np.float32)/255)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt gray -s 1080x1080 -r 30 -i - -c:v libx264 -crf 8 -preset veryfast -threads 1 -pix_fmt yuv420p versions/v5/a{i}.mp4'.split(),stdin=subprocess.PIPE); B=lambda x,r:cv2.boxFilter(x,-1,(r,r))
    for f in range(f0,f1):
        k=f-lo; a=np.mean(A[max(0,k-1):k+2],0).astype(np.float32); g=G[k]; r=17; mg,ma=B(g,r),B(a,r); co=B(g*a,r)-mg*ma; va=B(g*g,r)-mg*mg; aa=co/(va+4e-4); bb=ma-aa*mg; z=B(aa,r)*g+B(bb,r)      # guided filter
        z=np.where(a>.97,1,np.where(a<.02,0,z)); z=np.clip((z-.22)/.6,0,1); n,l,st,_=cv2.connectedComponentsWithStats((z>.3).astype(np.uint8))
        if n>1: z=z*cv2.dilate((l==1+st[1:,4].argmax()).astype(np.uint8),np.ones((9,9)))
        p.stdin.write((z*255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    os.makedirs('versions/v5',exist_ok=True); e=[round(859*k/4) for k in range(5)]
    with mp.get_context('spawn').Pool(4) as P: P.map(run,[(i,e[i],e[i+1]) for i in range(4)])
    open('versions/v5/a.txt','w').write(''.join(f"file 'a{i}.mp4'\n" for i in range(4))); subprocess.run('ffmpeg -v error -y -f concat -i versions/v5/a.txt -c copy versions/v5/alpha.mp4'.split(),check=True); [os.remove(f'versions/v5/a{i}.mp4') for i in range(4)]; os.remove('versions/v5/a.txt')
