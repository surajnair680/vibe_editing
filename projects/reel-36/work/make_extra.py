"""Extra timeline tracks (visuals, music, captions) -> work/timeline_extra.json"""
import json,sys; sys.path.insert(0,'work'); from scenes import PH
g=[("Hook: before / after, soy bowl, arrow",0,4.6667),("Only you (joke)",4.6667,8.1333),("Study, full screen",8.1333,12.3667),("Study + no change, you below",12.3667,15.3),("Your soy video, you below",15.3,20.3667),("Before / after photos",20.3667,23.9667),("Only you",23.9667,28.6333)]
m=[("Life Is Good instrumental, opening",0,5.96),("Drop 1 on the study",8.1333,19.95),("Drop 2 on before / after",20.3667,28.6333)]
I=lambda p,L:[dict(id=f"{p}{i+1}",label=n,start=a,end=b,anchor="edit",detail=f"{b-a:.1f} s") for i,(n,a,b) in enumerate(L)]
c=[(t,max(a,0),min(b,28.6333)) for a,b,t in PH]
json.dump(dict(tracks=[dict(id="gfx",label="Visuals",items=I("g",g)),dict(id="cap",label="Captions",items=I("k",c)),dict(id="music",label="Music",items=I("m",m))]),open("work/timeline_extra.json","w"),ensure_ascii=False,indent=1)
