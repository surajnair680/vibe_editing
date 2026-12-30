"""after verify_body.py 0..3 4 : distances per version"""
import json,sys; sys.argv=['x']; sys.path[:0]=['versions/work','work']; import v
R=sorted(sum((json.load(open(f'versions/work/tmp/body{k}.json'))[0] for k in range(4)),[])); Q=sum((json.load(open(f'versions/work/tmp/body{k}.json'))[1] for k in range(4)),[])
print('talking frames',len(R),'hair top min',min(r[3] for r in R),'beard bottom max',max(r[4] for r in R),'left min',min(r[1] for r in R),'right max',max(r[2] for r in R))
for n,V in v.VS.items():
    h=V['him']; k=h['k']; y0=h['top']-(0 if h.get('cut') else h['hair'])-.225*1920*k; x0=(1080-1080*k)/2; w=[]; g=[]
    for t,a,b,y,z in R:
        s=next(q for q in v.BEATS if q[0]-1e-4<=t<q[1]-1e-4)[2]
        if s=='SPLIT' or (s=='CLIP' and not V.get('alone')): w.append((round(min(1920,h.get('bot',1920))-(y0+z*k)),round(t,1))); g.append((round(y0+y*k-V['cap_top']),round(t,1),x0+a*k-h.get('x0',0),h.get('x1',1080)-x0-b*k))
    q=[x for x in Q if x[0]==n]
    print(n,'under beard: min',min(w),sum(a<0 for a,_ in w),'of',len(w),'cut | hair top minus caption y: min',min(g)[:2],'| sides',round(min(q[2] for q in g)),round(min(q[3] for q in g)),'| squat',len(q),'frames, head to raw top edge min',min(x[3] for x in q),'px, touching',sum(x[4]>0 for x in q))
