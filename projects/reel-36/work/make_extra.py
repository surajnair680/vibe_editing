"""Extra timeline tracks (visuals, music, captions) -> work/timeline_extra.json"""
import json,sys; sys.path.insert(0,'work'); from captions import PH
g=[("Hook: before / after, soy bowl, arrow",0,4.6667),("Only you (joke)",4.6667,8.1333),("Study, full screen",8.1333,12.3667),("Study + no change, you below",12.3667,15.3),("Your soy video, you below",15.3,20.3667),("Before / after photos",20.3667,23.9667),("Shoulder press",23.9667,24.5667),("Dumbbell press",24.5667,25.2333),("Preacher curl",25.2333,25.9000),("Chest supported row",25.9000,26.4667),("Gym photo",26.4667,27.1333),("Shoulder press, close",27.1333,27.9667),("Preacher curl squeeze",27.9667,28.6333)]
m=[("Life Is Good instrumental, opening",0,5.96),("Drop 1 on the study",8.1333,19.95),("Drop 2 on before / after",20.3667,28.6333)]
I=lambda p,L:[dict(id=f"{p}{i+1}",label=n,start=a,end=b,anchor="edit",detail=f"{b-a:.1f} s") for i,(n,a,b) in enumerate(L)]
c=[(t.replace("*",""),max(a,0),min(b,28.6333)) for a,b,t in PH]
json.dump(dict(tracks=[dict(id="gfx",label="Visuals",items=I("g",g)),dict(id="cap",label="Captions",items=I("k",c)),dict(id="music",label="Music",items=I("m",m))]),open("work/timeline_extra.json","w"),ensure_ascii=False,indent=1)
