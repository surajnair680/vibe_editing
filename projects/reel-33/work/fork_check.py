import sys,cv2,numpy as np; sys.path.insert(0,'work'); import fork
U=[.1,.6,.9,1.1,1.5,3.3,3.45,3.55,3.65,3.8,4.0,4.2,4.4,6.5]; c=cv2.VideoCapture('work/frames/kw/s4.mp4'); O=[]
for i in range(205):
    f=c.read()[1]
    for u in U:
        if round(u*30)==i: g=fork.draw(f[...,::-1],i/30)[140:1260]; O.append(cv2.resize(g[:,60:1020],(300,350))); 
        if round(u*30)==i and u==4.4: cv2.imwrite('/tmp/claude-0/s/403308182169/scratchpad/f1.png',g[...,::-1])
cv2.imwrite('/tmp/claude-0/s/403308182169/scratchpad/f.png',np.vstack([np.hstack(O[:7]),np.hstack(O[7:])])[...,::-1])
