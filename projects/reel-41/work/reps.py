"""Track the weight plate in both clips: first push frame, lockout frame of each rep -> work/reps.json (frame numbers in work/frames/)"""
import cv2,numpy as np,json
out={}
for s in "ab":
    g0=None; pos=0; y=[]
    for i in range(1,601):
        im=cv2.imread(f"work/frames/{s}/{i:04d}.jpg",0)
        if im is None: break
        g=cv2.resize(im,(360,640))
        if g0 is None:
            m=np.zeros_like(g); m[190:265,35:120]=255; p=cv2.goodFeaturesToTrack(g,60,.01,4,mask=m)
        else:
            q,st,_=cv2.calcOpticalFlowPyrLK(g0,g,p,None,winSize=(25,25),maxLevel=3); k=st[:,0]==1
            pos-=float(np.median((q-p)[k,0,1])); p=q[k].reshape(-1,1,2)
        g0=g; y.append(pos)
    y=np.array(y); R=y.max(); start=int(np.argmax(y>.03*R))+1
    tops=[];i=0;up=True
    while i<len(y):
        if up and y[i]>.9*R:
            j=i
            while j<len(y) and y[j]>.6*R: j+=1
            seg=y[i:j]; tops.append(i+int(np.argmax(seg>=seg.max()-.03*R))+1); i=j; up=False
        elif not up and y[i]<.4*R: up=True
        i+=1
    out[s]={"start":start,"lockouts":tops}
json.dump(out,open("work/reps.json","w")); print(out)
