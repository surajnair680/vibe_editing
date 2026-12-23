"""Opening hook options, stills only. Picture = fictional man made with Codex (assets/hook/pair.png)."""
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; F='../reel-35/mg/panel/fonts/Inter-Variable.ttf'; RED=(224,16,42,255); WH=(255,255,255,255)
c=cv2.VideoCapture('raw/take1.mp4'); f=None
while True:
    ok,x=c.read()
    if not ok or c.get(cv2.CAP_PROP_POS_MSEC)>3930: break
    f=x
him=Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB)).resize((W,H),Image.LANCZOS)
pair=Image.open('assets/hook/pair.png').convert('RGB'); P=pair.width
def fnt(s,b='Black'):
    x=ImageFont.truetype(F,s); x.set_variation_by_name(b); return x
def boxes(im,lines,y,s,gap=10):
    d=ImageDraw.Draw(im)
    for t,col in lines:
        w=fnt(s).getlength(t); h=int(s*1.3); x=(W-w)/2
        d.rectangle((x-26,y,x+w+26,y+h),fill=col); d.text((W/2,y+h/2),t,font=fnt(s),fill=WH,anchor='mm'); y+=h+gap
def cap(im,t,y,s=66,cx=W/2):
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((cx,y),t,font=fnt(s,'Bold'),fill=(0,0,0,235),anchor='mm')
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
    ImageDraw.Draw(im).text((cx,y),t,font=fnt(s,'Bold'),fill=WH,anchor='mm')
BK=(0,0,0,255); L=[('Soy chunks will',BK),('make you female',RED)]; C='If you eat soy chunks'
def base(col=(16,16,18)): return Image.new('RGBA',(W,H),col+(255,))
def pic(w,crop=(0,0,1,1)):
    q=pair.crop([int(P*v) for v in crop]); return q.resize((w,int(w*q.height/q.width)),Image.LANCZOS)
o={}
im=base(); im.paste(pic(W,(0,.03,1,.93)),(0,0)); im.paste(him.crop((0,430,W,1380)),(0,970)); boxes(im,L,845,92); cap(im,C,775); o['A']=im
im=him.convert('RGBA'); im.paste(pic(W,(0,.05,1,.45)),(0,0)); boxes(im,L,300,80,6); cap(im,C,1560,60,725); o['B']=im
im=pair.resize((H,H)).crop((420,0,1500,H)).filter(ImageFilter.GaussianBlur(40)).point(lambda v:int(v*.45)).convert('RGBA'); im.paste(pic(W),(0,560)); boxes(im,L,265,108); cap(im,C,1400); o['C']=im
sheet=Image.new('RGB',(3*540+80,1040),(30,30,32)); d=ImageDraw.Draw(sheet)
for i,(n,im) in enumerate(o.items()):
    im.convert('RGB').save(f'out/stills/hook_{n}.png'); x=20+i*560; sheet.paste(im.convert('RGB').resize((540,960),Image.LANCZOS),(x,70)); d.text((x+270,36),n,font=fnt(48),fill='white',anchor='mm')
sheet.save('out/stills/hook_options.png')
