from PIL import Image, ImageDraw, ImageFilter, ImageFont
import sys
W,H=1080,1920
F="../../.claude/skills/vox-explainer/example/fonts/"
anton=lambda s: ImageFont.truetype(F+"Anton-400.ttf",s)
inter=lambda s: ImageFont.truetype(F+"Inter-600.ttf",s)
her=Image.open("work/mock/her.png").convert("RGB").resize((1080,1920))
him=Image.open("work/mock/him.png").convert("RGB")
def cover(im,w,h,cx=.5,cy=.5):
    s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s+.5),int(im.height*s+.5)))
    x=int((im.width-w)*cx); y=int((im.height-h)*cy); return im.crop((x,y,x+w,y+h))
def rmask(w,h,r):
    m=Image.new("L",(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=255); return m
def paste_round(c,im,x,y,r,shadow=True):
    m=rmask(im.width,im.height,r)
    if shadow:
        sh=Image.new("RGBA",c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x+10,y+20,x+im.width+10,y+im.height+20),r,fill=(0,0,0,150))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(25)))
    c.paste(im,(x,y),m)
def label(c,t,y,size=64,fill="white",font=anton,stroke=0):
    d=ImageDraw.Draw(c); w=d.textlength(t,font=font(size)); d.text(((W-w)/2,y),t,font=font(size),fill=fill,stroke_width=stroke,stroke_fill="black")
out=[]
# A stacked split
c=Image.new("RGBA",(W,H),"black"); c.paste(cover(her,W,1100,cy=.45),(0,0)); c.paste(cover(him,W,820,cy=.35),(0,1100))
ImageDraw.Draw(c).rectangle((0,1094,W,1106),fill=(230,40,40)); out.append(("A  Stacked split",c))
# B circle bubble
c=her.copy().convert("RGBA"); d=420; face=cover(him,d,d,cy=.33); m=Image.new("L",(d,d),0); ImageDraw.Draw(m).ellipse((0,0,d-1,d-1),fill=255)
ring=Image.new("RGBA",(d+24,d+24),(0,0,0,0)); ImageDraw.Draw(ring).ellipse((0,0,d+23,d+23),fill="white"); c.alpha_composite(ring,(W-d-80,1280)); c.paste(face,(W-d-68,1292),m)
out.append(("B  Facecam bubble",c))
# C him full, her as floating phone card
c=cover(him,W,H,cy=.3).convert("RGBA"); card=cover(her,560,996); 
cc=Image.new("RGBA",(600,1036),(0,0,0,0)); ImageDraw.Draw(cc).rounded_rectangle((0,0,599,1035),48,fill=(20,20,20)); cc.paste(card,(20,20),rmask(560,996,32))
cc=cc.rotate(-6,expand=True,resample=Image.BICUBIC); c.alpha_composite(cc,(380,120)); out.append(("C  Him full, her on a phone",c))
# D duet cards on blurred bg
c=her.filter(ImageFilter.GaussianBlur(40)).point(lambda v:v*.45).convert("RGBA")
label(c,"59 KI AGE MEI HYROX?",120,84)
paste_round(c,cover(her,960,900,cy=.45),60,260,40); paste_round(c,cover(him,960,640,cy=.35),60,1200,40); out.append(("D  Two cards + title",c))
# E side by side then
c=Image.new("RGBA",(W,H),(245,242,236)); label(c,"HER AT 59",150,90,fill=(20,20,20)); 
paste_round(c,cover(her,500,900),30,330,30); paste_round(c,cover(him,500,900,cx=.5,cy=.3),550,330,30)
label(c,"ME AT 27",1300,90,fill=(180,40,40)); out.append(("E  Side by side, light",c))
th=[]
for n,im in out:
    t=im.convert("RGB").resize((360,640)); dd=ImageDraw.Draw(t); dd.rectangle((0,0,360,48),fill="black"); dd.text((12,8),n,font=inter(26),fill="white"); th.append(t)
sheet=Image.new("RGB",(360*5+16*4,640),"white")
for i,t in enumerate(th): sheet.paste(t,(i*376,0))
sheet.save("out/layout-options.jpg",quality=90)
