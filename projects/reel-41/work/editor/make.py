"""Starting layout + the page's files (one still of each clip at rep 5, paper, fonts).  python3 work/editor/make.py
layout item: centre x,y in 1080x1920; text: size,w(eight),color,bg,ls(em); img: w (width). auto a/b = live rep number, unit_a/unit_b = rep/reps."""
import sys,json,cv2,subprocess
sys.path.insert(0,"work")
from PIL import Image,ImageDraw,ImageFont
import band
F="/usr/share/fonts/opentype/inter/Inter-%s.otf"; WN={600:"SemiBold",700:"Bold",800:"ExtraBold",900:"Black"}
L=lambda t,w,s: ImageFont.truetype(F%WN[w],s).getlength(t)
INK,RED,GREY="#111111","#e0102a","#696969"
it=[dict(id="clip_a",name="14 Dec clip",type="img",x=270,y=910,w=537),dict(id="clip_b",name="28 Dec clip",type="img",x=811.5,y=910,w=537)]
def T(id,name,text,x,y,size,w,color,**k): it.append(dict(id=id,name=name,type="text",text=text,x=round(x,1),y=round(y,1),size=size,w=w,color=color,**k))
T("title","Title","BULKING SERIES",540,262,72,800,INK,ls=.07)
for s,x,day,date,n,u in (("a",270,"DAY 70","14 Dec","3","reps"),("b",810,"DAY 84","28 Dec","5","reps")):
    wa=L(day,800,46)+40; wd=L(date,600,34); x0=x-(wa+16+wd)/2
    T("day_"+s,day+" tag",day,x0+wa/2,376,46,800,"#ffffff",bg=RED if s=="b" else INK)
    T("date_"+s,date,date,x0+wa+16+wd/2,376,34,600,INK)
    wn,wu=L(n,900,150),L(u,700,48); x0=x-(wn+18+wu)/2
    T("num_"+s,("14" if s=="a" else "28")+" Dec rep number",n,x0+wn/2,1473.4,150,900,RED if s=="b" else INK,auto=s)
    T("unit_"+s,("14" if s=="a" else "28")+' Dec "reps"',u,x0+wn+18+wu/2,1510.5,48,700,GREY,auto="unit_"+s)
T("lift","Exercise and weight","Machine shoulder press, 95 kg",540,1588,38,600,INK)
json.dump(it,open("work/layout.json","w"),indent=1)
import scene
for s in "ab": cv2.imwrite(f"work/editor/site/clip_{s}.jpg",scene.clip(s,scene.END,None),[1,92])
cv2.imwrite("work/editor/site/paper.png",band._ground()[...,::-1])
for w,n in WN.items():
    subprocess.run([sys.executable,"-m","fontTools.subset",F%n,"--unicodes=U+0020-007E,U+00A0-00FF,U+2013,U+2018-201D,U+2022,U+2026,U+20B9,U+2192,U+00D7","--layout-features=kern,mark,mkmk,ccmp,locl","--flavor=woff",f"--output-file=work/editor/site/inter-{w}.woff"],check=True)
t=open("work/editor/template.html").read(); open("work/editor/site/index.html","w").write(t.replace("/*LAYOUT*/null",json.dumps(it).replace("<","\\u003c")))
