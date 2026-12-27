"""Covers from the finished videos. V2 only: everything under the day bar moves down 70 px (the room above him comes from the raw frame), so the profile grid (y 240 to 1680) keeps his whole hair."""
import sys; sys.argv=['x','v2']; sys.path.insert(0,'versions/work'); import build as B,cv2,numpy as np
S=B.S
for v in('V1','V2','V3','V4','V5'):
    f=cv2.imread(S+f'cov_{v}.png')
    if v=='V2':
        D=70; t=1.2*1.1; r=next(B.frames([t]))[1].astype(np.float32); w,h=round(1080*.52),round(1920*.52); g=cv2.resize(r,(w,h),interpolation=cv2.INTER_AREA)[h-680-D:]; p=B.side(g,1080); x=(1080-w)//2; p[:,x:x+w]=B.over(p[:,x:x+w],g,B.feather(w,1,14))
        o=f.copy(); o[880+D:]=f[880:1920-D]; o[200:880+D]=np.clip(p,0,255); a=B.band[...,3:]/255.; n=len(a); o[:n]=o[:n]*(1-a)+B.band[...,:3]*a; f=o
    cv2.imwrite(f'versions/post/{v}.jpg',f,[cv2.IMWRITE_JPEG_QUALITY,95])
