"""Gym panels of V1, V3, V4, V5. Every clip whole (his rule). python3 versions/work/gyms.py v1 -> versions/v1/gym_K.npy per shot (uint8 RGB); check: python3 versions/work/gyms.py check
shot = clip, source in, source out, crop x, y, w, box x, y, w, h (screen px), edit frames from, to"""
import sys,os,subprocess,multiprocessing as mp; sys.path[:0]=['work']
import cv2,numpy as np
D=(39.62,40.89); C1,C2=(36.0,37.23),(32.5,33.55)
def P(a,k): return ("press",a,a+k/30)
SH={
'v1':[(*P(74.9,18),20,150,700,0,200,1080,1720,719,737),("dbpress",*D,0,110,720,0,200,1080,1720,737,757),("curl",*C1,340,0,904,0,200,1080,860,757,777),("curl",*C2,340,0,904,0,1060,1080,860,757,777),("row",76.45,77.4,0,130,650,0,200,1080,1720,777,794),("PHOTO",0,0,0,160,1080,60,200,960,1720,794,814),("press",80.95,82.45,20,130,700,0,200,1080,1720,814,839),("curl",36.3,36.97,340,0,904,0,200,1080,860,839,859),("curl",32.8,33.47,340,0,904,0,1060,1080,860,839,859)],
'v3':[(*P(74.9,38),100,3,608,40,225,496,1040,719,757),("dbpress",*D,0,3,608,544,225,496,1040,719,757),("curl",*C1,345,0,798,40,295,1000,900,757,794),("row",76.45,77.95,0,3,608,40,225,496,1040,794,839),("PHOTO",0,0,0,130,1080,544,225,496,1040,794,814),("press",80.95,82.45,100,3,608,544,225,496,1040,814,839),("curl",*C2,345,0,798,40,295,1000,900,839,859)],
'v4':[(*P(74.9,58),95,130,620,15,220,342,630,719,777),("dbpress",39.62,40.95,0,0,694,369,220,342,630,737,777),("row",76.45,77.12,0,90,620,723,220,342,630,757,777),("curl",*C1,0,0,1280,40,240,1000,562,777,814),("PHOTO",0,0,0,160,1080,154,220,352,630,814,859),("press",80.95,82.45,30,130,690,526,220,400,630,814,859)],
'v5':[(*P(74.9,38),30,120,690,0,200,540,900,719,757),("dbpress",*D,0,60,720,540,200,540,900,719,757),("curl",*C1,340,0,864,0,200,1080,900,757,794),("row",76.45,77.95,0,130,650,0,200,540,900,794,839),("PHOTO",0,0,0,235,1080,540,200,540,900,794,814),("press",80.95,82.45,30,130,690,540,200,540,900,814,839),("curl",*C2,340,0,864,0,200,1080,900,839,859)]}
def shot(a):
    import hdr_body as B; cv2.setNumThreads(1); v,i=a; n,t0,t1,x,y,w,bx,by,bw,bh,f0,f1=SH[v][i]; k=f1-f0; h=int(w*bh/bw)//2*2
    src=["-loop","1","-framerate","30","-i","assets/photos/gym.jpg"] if n=="PHOTO" else ["-ss",str(t0),"-t",str(t1-t0+.4),"-i",f"raw/{n}.mp4"]
    vf=f"crop={w//2*2}:{h}:{x}:{y},"+("" if n=="PHOTO" else f"setpts=(PTS-STARTPTS)*{k/30/(t1-t0):.5f},fps=30,")+f"scale={bw}:{bh}:flags=lanczos,unsharp=5:5:0.5"
    r=subprocess.run(["ffmpeg","-v","error","-threads","1",*src,"-vf",vf,"-frames:v",str(1 if n=="PHOTO" else k),"-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True); assert r.returncode==0,r.stderr
    F=np.frombuffer(r.stdout,np.uint8).reshape(-1,bh,bw,3); assert len(F)==(1 if n=="PHOTO" else k),(n,len(F),k); A=[B.mask(f) for f in F]
    np.save(f'versions/{v}/gym_{i}.npy',np.array([B.mix(F[j],np.mean(A[max(0,j-2):j+3],0),1.)[...,::-1] for j in range(len(F))]))
def check(a):
    import hdr_body as B; v,i=a; n,t0,t1,x,y,w,bx,by,bw,bh,f0,f1=SH[v][i]; h=int(w*bh/bw)//2*2; r=[]
    for t in ([0] if n=='PHOTO' else np.linspace(t0,t1-.03,4)):
        f=cv2.imread('assets/photos/gym.jpg') if n=='PHOTO' else cv2.imdecode(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f'raw/{n}.mp4','-frames:v','1','-f','image2pipe','-c:v','bmp','-'],capture_output=True).stdout,np.uint8),1)
        B.CLOTH=0; m=B.mask(f)>.2; B.CLOTH=1.; q=B.mask(f)>.4; k,l=cv2.connectedComponents(cv2.dilate(q.astype(np.uint8),np.ones((9,9)))); s=np.bincount(l[y:y+h,x:x+w].ravel(),minlength=k); s[0]=0; me=l==s.argmax(); m&=me; q&=me; r.append((m[y:y+h,x:x+w].sum()/m.sum(),q[y:y+h,x:x+w].sum()/q.sum()))
    return f"{v} {n:8s} frames {f0}-{f1} box {bw}x{bh}: skin+face+hair kept {100*min(q[0] for q in r):5.1f} %, whole person {100*min(q[1] for q in r):5.1f} %"
if __name__=='__main__':
    c=mp.get_context('spawn')
    if sys.argv[1]=='check':
        with c.Pool(4) as p: print('\n'.join(p.map(check,[(v,i) for v in SH for i in range(len(SH[v]))],chunksize=1)))
    else:
        with c.Pool(4) as p: p.map(shot,[(v,i) for v in sys.argv[1:] for i in range(len(SH[v]))],chunksize=1)
