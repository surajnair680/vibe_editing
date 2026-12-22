"""Labelled frame strips around cut points, to spot mic and gaze moves. strips.py out.jpg t t t ..."""
import sys, subprocess, cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
def fr(t):
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i','raw/take1.mp4','-frames:v','1','-vf','scale=180:320','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(320,180,3).copy()
rows=[]
def row(c):
    s,k=c.split(':'); s=float(s)
    ts=[s+d*0.12 for d in (range(-3,6) if k=='i' else range(-5,4))]; o=[]
    for t in ts:
        f=fr(t); cv2.putText(f,f'{t:.2f}'+('<' if abs(t-s)<.01 else ''),(4,24),0,.75,(0,255,255),2); o.append(f)
    return np.hstack(o)
with ThreadPoolExecutor(4) as p: rows=list(p.map(row,sys.argv[2:]))
cv2.imwrite(sys.argv[1],np.vstack(rows))
