import cv2, sys, os, numpy as np
sys.path.insert(0,"work"); import bubble
a,b=int(sys.argv[1]),int(sys.argv[2])
cap=cv2.VideoCapture("raw/grandma-part1.mp4"); cap.set(cv2.CAP_PROP_POS_FRAMES,a)
for k in range(a,b):
    ok,f=cap.read()
    if not ok: break
    p=f"work/matte/{k:05d}.png"
    if os.path.exists(p): continue
    m=bubble.matte.__wrapped__(f) if hasattr(bubble.matte,"__wrapped__") else None
    # compute without caching under the final name, then rename atomically
    tmpkey=f"tmp_{k:05d}"; m=bubble.matte(f,tmpkey); os.replace(f"work/matte/{tmpkey}.png",p)
