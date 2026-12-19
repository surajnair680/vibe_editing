"""Hook shot (4045 1.60-2.78 at 0.5x): tighter crop that keeps the car centred, green plate found by colour and blurred.
Car centre measured by eye from gridded frames (full-res px): it slides down as the camera rises."""
import subprocess, os, numpy as np, cv2, sys
FF=os.path.expanduser("~/.local/bin/ffmpeg"); SRC="/Users/seraphae/Downloads/taycan/IMG_4045.MOV"
T0,T1=1.60,2.78
KEYS=[(1.6,570,792,860),(2.0,558,860,840),(2.4,575,942,830),(2.8,585,1017,810)]  # t, cx, cy, car width
ZOOM0,ZOOM1=1.22,1.30   # tighter than the source, slow push through the shot
def key(t):
    ts=[k[0] for k in KEYS]; return [np.interp(t,ts,[k[i] for k in KEYS]) for i in (1,2)]
raw=subprocess.run([FF,"-nostdin","-v","error","-ss",str(T0),"-i",SRC,"-t",str(T1-T0),"-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,1920,1080,3); n=len(fr); print("frames",n)
def plate_blur(img):
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    m=cv2.inRange(hsv,(45,80,60),(90,255,255)); m[:900]=0  # plate sits in the lower part
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cs=[c for c in cs if cv2.contourArea(c)>3000]
    if not cs: return img,None
    x,y,w,h=cv2.boundingRect(max(cs,key=cv2.contourArea)); p=14
    x0,y0,x1,y1=max(0,x-p),max(0,y-p),min(1080,x+w+p),min(1920,y+h+p)
    roi=img[y0:y1,x0:x1]; b=cv2.GaussianBlur(cv2.resize(roi,(max(1,(x1-x0)//12),max(1,(y1-y0)//12))),(3,3),0)
    b=cv2.resize(b,(x1-x0,y1-y0),interpolation=cv2.INTER_LINEAR)
    mask=np.zeros(roi.shape[:2],np.float32); cv2.rectangle(mask,(6,6),(x1-x0-6,y1-y0-6),1,-1); mask=cv2.GaussianBlur(mask,(13,13),0)[...,None]
    img=img.copy(); img[y0:y1,x0:x1]=(b*mask+roi*(1-mask)).astype(np.uint8); return img,(x0,y0,x1,y1)
out=[]
for i,f in enumerate(fr):
    t=T0+i/60; cx,cy=key(t); z=ZOOM0+(ZOOM1-ZOOM0)*i/max(1,n-1)
    f,_=plate_blur(f)
    # affine: scale z about the car centre, car centre -> frame centre (540,960)
    M=np.float32([[z,0,540-z*cx],[0,z,960-z*cy]])
    out.append(cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
os.makedirs("hook/out",exist_ok=True)
for k in (0,n//2,n-1): cv2.imwrite(f"hook/out/hook_{k:02d}.jpg",out[k],[cv2.IMWRITE_JPEG_QUALITY,90])
p=subprocess.Popen([FF,"-nostdin","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-vf","scale=540:960","-c:v","libx264","-crf","20","-pix_fmt","yuv420p","hook/out/hook_draft.mp4"],stdin=subprocess.PIPE)
for o in out: p.stdin.write(o.tobytes())
p.stdin.close(); p.wait(); print("done", n/30, "s")
