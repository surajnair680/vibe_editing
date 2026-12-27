"""python3 versions/work/look.py 80_V1_1.00x out.jpg : from the finished file, one frame every ~1.4 s plus both sides of every scene change and the last frame"""
import cv2,numpy as np,sys
sys.path[:0]=['work']; import json; f,o=sys.argv[1:3]; sys.argv=['x']; import comp as C
sp=float(f.split('_')[2][:-1]); c=cv2.VideoCapture(f'versions/out/{f}.mp4'); N=int(c.get(7)); E=set()
for b in C.BEATS[1:]: i=int(np.ceil(b[0]/sp*30-1e-6)); E|={i-1,i}
G=set(np.linspace(0,N-1,28).astype(int)); a,b=[],[]
for i in range(N):
    ok,g=c.read()
    if i in E or i in G or i==N-1:
        z=cv2.resize(g,(210,373),interpolation=cv2.INTER_AREA); cv2.putText(z,str(i),(4,366),0,.45,(0,0,255),1)
        (b if i in E else a).append(z)
def grid(L):
    while len(L)%10: L.append(L[0]*0)
    return [np.hstack(L[k:k+10]) for k in range(0,len(L),10)]
cv2.imwrite(o,np.vstack(grid(a)+grid(b)))
