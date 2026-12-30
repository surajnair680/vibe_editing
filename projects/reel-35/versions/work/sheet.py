"""python3 versions/work/sheet.py V2 out.jpg t1,t2,... : labelled contact sheet from the stills folder"""
import cv2,sys,numpy as np
n,o,T=sys.argv[1],sys.argv[2],list(map(float,sys.argv[3].split(','))); c=6; I=[]
for t in T:
    i=cv2.resize(cv2.imread(f'versions/out/{n}_stills/{t:05.2f}.png'),(360,640),interpolation=cv2.INTER_AREA); cv2.putText(i,f'{t:.1f}',(8,632),0,.7,(0,255,255),2); I.append(i)
while len(I)%c: I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)]))
