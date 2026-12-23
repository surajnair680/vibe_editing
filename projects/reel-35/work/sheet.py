import cv2,glob,numpy as np
o=[]
for f in sorted(glob.glob('out/stills/*.png')):
    t=float(f[-9:-4])
    if t%2.5: continue
    i=cv2.resize(cv2.imread(f),(360,640),interpolation=cv2.INTER_AREA); b=np.full((44,360,3),25,np.uint8); cv2.putText(b,f'{t:.1f} s',(10,32),0,.9,(255,255,255),2,cv2.LINE_AA); o.append(np.vstack([b,i]))
while len(o)%5: o.append(np.full_like(o[0],25))
cv2.imwrite('out/reel-35-stills-v1.jpg',np.vstack([np.hstack(o[k:k+5]) for k in range(0,len(o),5)]),[1,90])
