"""Background picture for the reel: python3 work/bg.py <scale> <x> <y> <out>  (x,y = where the picture's top left lands). Dark enough for white text, a bit darker right behind it."""
import sys,cv2,numpy as np
sc,x,y=map(float,sys.argv[1:4]); im=cv2.imread("assets/bg/toji.jpg"); M=np.float32([[sc,0,x],[0,sc,y]])
b=cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
b=cv2.addWeighted(b,1.25,cv2.GaussianBlur(b,(0,0),3),-.25,0)
Y=np.arange(1920,dtype=np.float32)[:,None]; g=lambda c,w: np.exp(-((Y-c)/w)**2)
k=np.interp(Y,[0,85,165,300,350,425,486,486.1,1441,1470,1585,1700,1920],[.88,.88,.36,.34,.17,.17,.30,.6,.34,.28,.28,.80,.80]).astype(np.float32)   # dark behind the header, darkest behind the 95 kg line
cv2.imwrite(sys.argv[4],np.clip(b*k[...,None],0,255).astype(np.uint8))
