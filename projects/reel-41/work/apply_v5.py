"""v4 still, round 3 (his note): 95 kg inside each clip, bottom left, like the day tag on top; the rep count stays below the clip, moved up; exercise between them; DAY 84 under the header; year in the dates."""
import json
from PIL import ImageFont
W=lambda t,w,s: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf",s).getlength(t)
RED="#ff2f45"; L=json.load(open("work/layout_v3.json")); o={e["id"]:e for e in L}
o["lift"].update(name="DAY 84 under the header",text="DAY 84",size=56,w=800,x=540,y=388,color=RED); o["lift"].pop("runs",None)
KS,NS,US,G=46,124,46,12; base=1562; mid=lambda s: round(base-.364*s,1)       # one baseline; Inter's text centre sits .364 em above it
n,u=W("5","Black",NS),W("reps","Bold",US); T=n+G+u
for s,nm in (("a","14 Dec"),("b","28 Dec")):
    c=o["clip_"+s]; k=W("95 kg","ExtraBold",KS)+2*.435*KS                      # box size like the day tag, 22 px from the clip's corner
    L.append(dict(id="kg_"+s,name=nm+" 95 kg",type="text",text="95 kg",x=round(c["x"]-c["w"]/2+22+k/2,1),y=round(c["y"]+c["w"]*8/9-22-.63*KS,1),size=KS,w=800,color=RED,bg="#111111"))
    x0=c["x"]-T/2; o["num_"+s].update(x=round(x0+n/2,1),y=mid(NS),size=NS); o["unit_"+s].update(x=round(x0+n+G+u/2,1),y=mid(US),size=US)
    d=o["date_"+s]; w0=W(d["text"],"SemiBold",34); d["text"]=nm+" 2026"; d["x"]=round(d["x"]+(W(d["text"],"SemiBold",34)-w0)/2,1)
L.append(dict(id="ex",name="Machine shoulder press",type="text",text="Machine\nshoulder\npress",x=540,y=1519,size=36,w=700,color="#ffffff",sh=1,lh=1.12))
json.dump(L,open("work/layout.json","w"),indent=1)
