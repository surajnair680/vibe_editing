"""v4 still, second round (his note: too crowded): weight on top, rep count below it, each stack centred under its clip; exercise between them; DAY 84 under the header; year in the dates."""
import json
from PIL import ImageFont
W=lambda t,w,s: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf",s).getlength(t)
RED="#ff2f45"; L=json.load(open("work/layout_v3.json")); o={e["id"]:e for e in L}
o["lift"].update(name="DAY 84 under the header",text="DAY 84",size=56,w=800,x=540,y=388,color=RED); o["lift"].pop("runs",None)
KS,XS,NS,US=52,44,104,44; base1,base2=1500,1606; mid=lambda b,s: round(b-.364*s,1)      # baselines; Inter's text centre sits .364 em above
x,n,u=W("×","ExtraBold",XS),W("5","Black",NS),W("reps","Bold",US); G=12; T=n+G+u
for s,c,nm in (("a",o["clip_a"]["x"],"14 Dec"),("b",o["clip_b"]["x"],"28 Dec")):
    L.append(dict(id="kg_"+s,name=nm+" 95 kg",type="text",text="95 kg",x=c,y=mid(base1,KS),size=KS,w=800,color=RED,sh=1))
    x0=c-T/2
    o["num_"+s].update(x=round(x0+n/2,1),y=mid(base2,NS),size=NS); o["unit_"+s].update(x=round(x0+n+G+u/2,1),y=mid(base2,US),size=US)
    d=o["date_"+s]; w0=W(d["text"],"SemiBold",34); d["text"]=nm+" 2026"; d["x"]=round(d["x"]+(W(d["text"],"SemiBold",34)-w0)/2,1)
L.append(dict(id="ex",name="Machine shoulder press",type="text",text="Machine\nshoulder\npress",x=540,y=1533,size=36,w=700,color="#ffffff",sh=1,lh=1.12))
print("stack width",round(T)); json.dump(L,open("work/layout.json","w"),indent=1)
