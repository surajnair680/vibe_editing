import subprocess,os,re,sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
FF=os.path.expanduser("~/.local/bin/ffmpeg");SRC="/Users/seraphae/Downloads/taycan"
font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",20)
clips=sys.argv[2:]; out=sys.argv[1]; rows=[]
for c in clips:
    p=f"{SRC}/IMG_{c}.MOV"
    # decode at 4 fps, small
    raw=subprocess.run([FF,"-v","error","-i",p,"-vf","fps=4,scale=-2:240","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    info=subprocess.run([FF,"-hide_banner","-i",p],capture_output=True,text=True).stderr
    w,h=(136,240) if "rotation" in info else (426,240)
    n=len(raw)//(w*h*3); fr=np.frombuffer(raw,np.uint8)[:n*w*h*3].reshape(n,h,w,3)
    # motion: phase corr shift between consecutive frames
    g=[cv2.cvtColor(f,cv2.COLOR_RGB2GRAY).astype(np.float32) for f in fr]
    mot=[0]+[float(np.hypot(*cv2.phaseCorrelate(g[i-1],g[i])[0])) for i in range(1,n)]
    step=2 # every 0.5s
    idx=list(range(0,n,step)); per=max(1,1700//(w+4))
    for k in range(0,len(idx),per):
        chunk=idx[k:k+per]
        row=Image.new("RGB",(1700,h+26),"black");d=ImageDraw.Draw(row);d.text((4,3),f"{c}",fill="yellow",font=font)
        x=0
        for i in chunk:
            row.paste(Image.fromarray(fr[i]),(x,26));d.text((x+3,28),f"{i/4:.1f}",fill="white",font=font)
            m=mot[i]; d.text((x+3,h),f"m{m:.0f}",fill="red" if m>6 else "lime",font=font); x+=w+4
        rows.append(row)
W=max(r.width for r in rows);H=sum(r.height for r in rows);sh=Image.new("RGB",(W,H));y=0
for r in rows: sh.paste(r,(0,y));y+=r.height
sh.save(out,quality=80);print(sh.size)
