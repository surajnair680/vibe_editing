"""His layout from the editor page (2026-12-30, db version 15) + his two notes: header formatted, 95 kg in colour -> work/layout.json"""
import json
from PIL import ImageFont
F="/usr/share/fonts/opentype/inter/Inter-%s.otf"
W=lambda t,w,s,ls=0: ImageFont.truetype(F%w,s).getlength(t)+ls*s*(len(t)-1)
def fit(t,w,target,ls):                 # biggest whole px size that keeps the line within target width
    s=20
    while W(t,w,s+1,ls)<=target: s+=1
    return s
I="#111111"; o={e["id"]:e for e in json.load(open("work/layout_his.json"))}
base=dict(type="text",w=800,color=I,x=540)
t1,t2="BULKING TILL I LOOK LIKE","AN ANIME VILLAIN"
s1,s2=fit(t1,"ExtraBold",900,.02),fit(t2,"ExtraBold",900,.0)
title=[dict(base,id="title",name="Header line 1",text=t1,y=140,size=s1,ls=.02),dict(base,id="title2",name="Header line 2",text=t2,y=222,size=s2)]
a,b,sz="Machine shoulder press -","95 kg",42
wa,wb,g=W(a,"SemiBold",sz),W(b,"ExtraBold",sz),W(" ","SemiBold",sz); x=540-(wa+g+wb)/2
lift=[dict(base,id="lift",name="Exercise",text=a,w=600,size=sz,x=round(x+wa/2,1),y=o["lift"]["y"]),
      dict(base,id="weight",name="95 kg",text=b,size=sz,color="#e0102a",x=round(x+wa+g+wb/2,1),y=o["lift"]["y"])]
L=[e for k,e in o.items() if k not in("title","lift")]+title+lift
json.dump(L,open("work/layout.json","w"),indent=1); print(s1,s2)
