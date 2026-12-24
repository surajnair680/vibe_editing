from PIL import Image, ImageDraw, ImageFont
import os
R=os.path.dirname(os.path.abspath(__file__))+"/../../out/hook/"
w,h=432,768; F=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf",40); S=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf",26)
T={"A":"Bubbles beside you","B":"Chat on top","C":"Big TOP 9 behind you","D":"Black boxes","E":"Phone notification"}
s=Image.new("RGB",(5*(w+20)+20,3*(h+50)+90),"white"); d=ImageDraw.Draw(s)
for i,o in enumerate("ABCDE"):
    x=20+i*(w+20); d.text((x,18),o,font=F,fill="#e0102a"); d.text((x+44,30),T[o],font=S,fill="black")
    for j,(m,t) in enumerate((("a","0:00"),("b","0:02.5"),("c","0:06"))):
        y=80+j*(h+50); s.paste(Image.open(f"{R}{o}_{m}.png").convert("RGB").resize((w,h),1),(x,y+34)); d.text((x,y),t,font=S,fill="#555")
s.save(R+"hook-options.png")
