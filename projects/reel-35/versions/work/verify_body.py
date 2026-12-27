"""python3 versions/work/verify_body.py k n : k-th of n parts. Talking shots: hair top and beard bottom in the raw 1080x1920 picture on every 3rd frame. Squats: does he touch the top edge on any frame that is used."""
import sys,json; K_,N_=int(sys.argv[1]),int(sys.argv[2]); sys.argv=['x','V1']
exec(open('versions/work/check_crop.py').read().split('def rep(')[0])
R=[]
for i in range(0,1354,3):
    if i//3%N_!=K_: continue
    f=np.ascontiguousarray(v.himf(i/30).astype(np.uint8)); s=S.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.resize(f,(540,960)))).confidence_masks
    m=[cv2.resize(np.squeeze(x.numpy_view()),(540,960)) for x in s]; h=(m[1]>.5)|(m[3]>.5); h[700:]=0; c,l,st,_=cv2.connectedComponentsWithStats(h.astype(np.uint8)); j=1+st[1:,4].argmax(); x,y,w,g=st[j,:4]*2
    R.append([i/30,int(x),int(x+w),int(y),int(y+g)])
Q_=[]
for name,V in v.VS.items():
    for j,q in enumerate(V['squat']):
        s,e=next((b[0],b[1]) for b in v.BEATS if b[0]>40.8 and b[2]=='CLIP'); N=int((e-s)/V['speed']*30)
        for a in range(0,N,3):
            if a//3%N_!=K_: continue
            t=v.rep_t(q['reps'],a/N); _,b=look(v.squat_at(j,t).copy()); y=np.where(b.sum(1)>6)[0]; Q_.append([name,j+1,round(float(t),2),int(y[0]),float(b[:3].sum())])
json.dump([R,Q_],open(f'versions/work/tmp/body{K_}.json','w'))
