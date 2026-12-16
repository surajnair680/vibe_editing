import cv2,numpy as np,subprocess
from handle import handle_mask
W,H=1080,1920; s=0.5
def grad(g):
    g=cv2.GaussianBlur(g,(0,0),1.2); gx=cv2.Sobel(g,cv2.CV_32F,1,0); gy=cv2.Sobel(g,cv2.CV_32F,0,1); return cv2.magnitude(gx,gy)
ref=cv2.cvtColor(cv2.imread('ref_end.png'),cv2.COLOR_BGR2GRAY).astype(np.float32)
x0,y0,x1,y1=165,535,425,750; cx,cy=(x0+x1)/2,(y0+y1)/2
hm=handle_mask((H,W))
m_full=cv2.dilate((hm>0.3).astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32)
angles=np.arange(-14,14.1,1.0)
tmpls=[]
for a in angles:
    M=cv2.getRotationMatrix2D((cx,cy),a,1.0)
    r=cv2.warpAffine(ref,M,(W,H)); mm=cv2.warpAffine(m_full,M,(W,H))
    T=grad(cv2.resize(r[y0-20:y1+20,x0-20:x1+20],None,fx=s,fy=s)); TM=cv2.resize(mm[y0-20:y1+20,x0-20:x1+20],None,fx=s,fy=s)
    tmpls.append((T,(TM>0.5).astype(np.float32)))
X0,X1,Y0,Y1=x0-20-60,x1+20+190,y0-20-140,y1+20+60
p=subprocess.Popen(['ffmpeg','-v','error','-i','cut1080.mp4','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
out=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    g=np.frombuffer(b,np.uint8).reshape(H,W).astype(np.float32)
    win=grad(cv2.resize(g[Y0:Y1,X0:X1],None,fx=s,fy=s))
    best=(-1,0,0,0)
    for a,(T,TM) in zip(angles,tmpls):
        r=cv2.matchTemplate(win,T,cv2.TM_CCORR_NORMED,mask=TM)
        _,mx,_,loc=cv2.minMaxLoc(r)
        if mx>best[0]: best=(mx,a,loc[0]/s+X0-(x0-20),loc[1]/s+Y0-(y0-20))
    out.append(best)
out=np.array(out); np.save('htrack.npy',out)
for i in list(range(0,1200,30)):
    print(i, round(i/30,1), np.round(out[i],2))
