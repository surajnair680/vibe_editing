"""Where the soy chunks go in hook A (stills). 1 bowl between them | 2 three panels, man + soy = woman | 3 heap along the seam | 4 big bowl in front"""
import sys; sys.path[:0]=['work','work/hook']
import numpy as np, band
from PIL import Image, ImageDraw, ImageFilter
from stills import him,pair,pic,boxes,cap,fnt,L,C,W,H,P
B=band.BAND
def key(n):
    a=np.array(Image.open(f'assets/hook/{n}.png').convert('RGB')).astype(np.float32); m=np.maximum(a[...,0],a[...,2])
    al=1-np.clip((a[...,1]-m-25)/90,0,1); a[...,1]=np.minimum(a[...,1],m*1.02)
    i=Image.fromarray(np.dstack([a,al*255]).astype(np.uint8),'RGBA'); i.putalpha(i.split()[3].filter(ImageFilter.MinFilter(3))); return i.crop(i.split()[3].point(lambda v:255*(v>60)).getbbox())
bowl,heap,wall=key('bowl'),key('heap'),Image.open('assets/hook/wall.png').convert('RGB')
def put(im,q,w,cx,bottom,sh=.55):
    q=q.resize((w,int(w*q.height/q.width)),Image.LANCZOS); l=Image.new('RGBA',(W,H),(0,0,0,0)); l.paste(q,(int(cx-w/2),bottom-q.height),q)
    g=Image.new('RGBA',(W,H),(0,0,0,0)); g.putalpha(l.split()[3].filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*sh))); im.alpha_composite(g); im.alpha_composite(l)
def base():
    im=Image.new('RGBA',(W,H),(16,16,18,255)); im.paste(pic(W,(0,.03,1,.93)),(0,0)); im.paste(him.crop((0,430,W,1380)),(0,970)); return im
def sign(im,t,x,y,r=50):
    d=ImageDraw.Draw(im); d.ellipse((x-r,y-r,x+r,y+r),fill=(224,16,42,255),outline='white',width=6); d.text((x,y-3),t,font=fnt(78),fill='white',anchor='mm')
o=[]
im=base(); put(im,bowl,400,540,640); boxes(im,L,845,92); cap(im,C,760); o.append(im)
im=base(); ph=970
for i,x in ((0,.262),(2,.742)):
    w=360/970*.80; c=pair.crop([int(P*v) for v in (x-w/2,.03,x+w/2,.83)]).resize((360,ph),Image.LANCZOS); im.paste(c,(i*360,0))
im.paste(wall.crop((200,0,200+int(1536*360/ph),1536)).resize((360,ph),Image.LANCZOS),(360,0)); d=ImageDraw.Draw(im)
for x in (360,720): d.rectangle((x-3,0,x+3,ph),fill='white')
sign(im,'+',360,430); sign(im,'=',720,430); boxes(im,L,845,92); cap(im,C,760); o.append(im)
im=base(); put(im,heap,1130,540,960); boxes(im,L,845,92); cap(im,C,505); o.append(im)
im=base(); put(im,bowl,640,540,900); boxes(im,L,845,92); cap(im,C,1430); o.append(im)
S=Image.new('RGB',(4*560+20,1050),(30,30,32)); d=ImageDraw.Draw(S)
for i,im in enumerate(o):
    f=band.BG.copy(); f[B:]=np.array(im.convert('RGB'))[:H-B]; f=Image.fromarray(f); f.save(f'out/stills/soy_{i+1}.png'); S.paste(f.resize((540,960),Image.LANCZOS),(20+i*560,70)); d.text((290+i*560,36),str(i+1),font=fnt(48),fill='white',anchor='mm')
S.save('out/stills/soy_options.png')
