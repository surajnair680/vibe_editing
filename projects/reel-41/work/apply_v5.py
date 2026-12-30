"""v4 still (his note): each side reads '95 kg x N reps', the exercise stands between them, DAY 84 where the exercise line was."""
import json
from PIL import ImageFont
W=lambda t,w,s: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf",s).getlength(t)
RED="#ff2f45"; L=json.load(open("work/layout_v3.json")); o={e["id"]:e for e in L}; Y=1520
o["lift"].update(name="DAY 84 under the header",text="DAY 84",size=56,w=800,x=540,y=388,color=RED); o["lift"].pop("runs",None)
KS,NS,US=54,124,42; a,n,u=W("95 kg ×","ExtraBold",KS),W("5","Black",NS),W("reps","Bold",US); G1,G2=14,10; T=a+G1+n+G2+u
base=Y+.364*NS                       # all three share one baseline (cap height .727 em)
mid=lambda s: base-.364*s            # Inter: text centre sits .364 em above the baseline
for s,x0 in (("a",22),("b",1080-22-T)):
    L.append(dict(id="kg_"+s,name=("14" if s=="a" else "28")+" Dec 95 kg ×",type="text",text="95 kg ×",x=round(x0+a/2,1),y=round(mid(KS),1),size=KS,w=800,color="#ffffff",sh=1,runs=[dict(a=0,b=5,color=RED)]))
    o["num_"+s].update(x=round(x0+a+G1+n/2,1),y=Y,size=NS); o["unit_"+s].update(x=round(x0+a+G1+n+G2+u/2,1),y=round(mid(US),1),size=US)
L.append(dict(id="ex",name="Machine shoulder press",type="text",text="Machine\nshoulder\npress",x=540,y=Y,size=36,w=700,color="#ffffff",sh=1,lh=1.12))
print("group width",round(T),"gap to the middle text",round(540-W("shoulder","Bold",36)/2-22-T)); json.dump(L,open("work/layout.json","w"),indent=1)
