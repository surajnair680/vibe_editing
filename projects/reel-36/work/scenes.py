"""reel-36 scenes in edit time (stills for now). STUDY 8.133 to 15.3 | BEFORE/AFTER 20.367 to 23.967. y is below the band."""
import sys; sys.path.insert(0,'work')
import cv2, numpy as np, band
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; B=band.BAND; F='../reel-35/mg/panel/fonts/Inter-Variable.ttf'; RED=(224,16,42); INK=(17,17,17)
_v=cv2.VideoCapture('out/reel-36-rough-v1.mp4')
PH=[(8.13,9.40,'There was this study'),(9.40,11.50,'where they made this man consume soy'),(11.50,12.37,'throughout the year.'),(12.37,14.35,'Unka na testosterone kam hua,'),(14.35,15.30,'na estrogen badha'),
    (20.37,21.0,'In the end,'),(21.0,22.7,'did I turn into a female?'),(22.7,23.97,'I mean, you can be the judge')]
def fnt(s,b='Black'):
    x=ImageFont.truetype(F,s); x.set_variation_by_name(b); return x
def him(t): _v.set(cv2.CAP_PROP_POS_MSEC,t*1000); return Image.fromarray(_v.read()[1][...,::-1]).resize((W,H),Image.LANCZOS)
def ground(): return Image.fromarray(band._ground()).convert('RGBA')
def cap(im,t,y,dark=False,s=66,maxw=980):
    x=next((p[2] for p in PH if p[0]<=t<p[1]),''); f=fnt(s,'Bold'); ls=['']
    for w in x.split():
        if f.getlength(ls[-1]+' '+w)>maxw: ls.append(w)
        else: ls[-1]=(ls[-1]+' '+w).strip()
    if len(ls)==2:      # even two-line split
        ws=x.split(); ls=min(([' '.join(ws[:i]),' '.join(ws[i:])] for i in range(1,len(ws))),key=lambda l:max(map(f.getlength,l)))
    for i,l in enumerate(ls):
        p=(W/2,y+(i-(len(ls)-1)/2)*s*1.18)
        if not dark:
            g=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(g).text(p,l,font=f,fill=(0,0,0,240),anchor='mm')
            for r in (10,4): im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r)))
        ImageDraw.Draw(im).text(p,l,font=f,fill=INK if dark else 'white',anchor='mm')
def study_card(p,w=1000):
    """p 0..1: the yellow marker sweeps over the finding"""
    c=Image.open('assets/study/pubmed-33383165.png').convert('RGB'); q=w/c.width; c=c.resize((w,int(c.height*q)),Image.LANCZOS)
    m=Image.new('RGB',c.size,'white'); d=ImageDraw.Draw(m)
    for (x0,y0,x1,y1),a in (((18,88,645,122),0),((18,124,332,158),.6)):
        k=np.clip((p-a)/(.6 if a==0 else .4),0,1)
        if k>0: d.rectangle([v*q for v in (x0,y0,x0+(x1-x0)*k,y1)],fill=(255,226,90))
    return Image.fromarray((np.array(c).astype(float)*np.array(m)/255).astype(np.uint8))
def paste_card(im,c,x,y):
    g=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(g).rectangle((x,y+12,x+c.width,y+c.height+12),fill=(0,0,0,70)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(22))); im.paste(c,(x,y))
def study(t):
    im=ground(); d=ImageDraw.Draw(im); paste_card(im,study_card((t-8.9)/.9),40,110)
    if t<12.367:
        cap(im,t,760,True)
        if t>=8.54: d.text((W/2,1080),'41 studies',font=fnt(168),fill=RED,anchor='mm'); d.text((W/2,1225),'testosterone tested in 1,753 men',font=fnt(54,'Bold'),fill=INK,anchor='mm')
        return im
    for i,(n,t0) in enumerate((('Testosterone',12.98),('Estrogen',14.54))):
        if t>=t0:
            y=640+i*120; d.text((60,y),n,font=fnt(70),fill=INK,anchor='lm'); w=fnt(54).getlength('NO CHANGE'); d.rectangle((W-60-w-48,y-46,W-60,y+46),fill=RED); d.text((W-84,y),'NO CHANGE',font=fnt(54),fill='white',anchor='rm')
    im.paste(him(t).crop((0,430,W,1300)),(0,850)); cap(im,t,1362,s=58); return im
def before_after(t):
    im=Image.new('RGBA',(W,H),(16,16,18,255)); h=1010
    for n,x,(cx,s) in (('before',0,(430,860)),('after',540,(590,855))):
        p=Image.open(f'assets/photos/{n}.jpg').convert('RGB'); ch=int(s*h/540); im.paste(p.crop((cx-s//2,p.height-ch-(0 if n=='before' else 0),cx+s//2,p.height)).resize((540,h),Image.LANCZOS),(x,0))
    d=ImageDraw.Draw(im); d.rectangle((537,0,543,h),fill='white'); im.paste(him(t).crop((0,430,W,1150)),(0,h))
    for x,n,c in ((270,'BEFORE',(0,0,0)),(810,'AFTER',RED)):
        w=fnt(50).getlength(n)/2+24; d.rectangle((x-w,h-72,x+w,h),fill=c); d.text((x,h-36),n,font=fnt(50),fill='white',anchor='mm')
    cap(im,t,1085); return im
def frame(t):
    im=study(t) if t<15.3 else before_after(t); o=band.BG.copy(); o[B:]=np.array(im.convert('RGB'))[:H-B]; return Image.fromarray(o)
if __name__=='__main__':
    ts=(8.6,10.8,12.1,13.8,15.0,20.7,21.9,23.5); S=Image.new('RGB',(4*560+20,2*1040),(30,30,32)); d=ImageDraw.Draw(S)
    for i,t in enumerate(ts):
        f=frame(t); f.save(f'out/stills/s_{t}.png'); x,y=20+i%4*560,i//4*1040+66; S.paste(f.resize((540,960),Image.LANCZOS),(x,y)); d.text((x+270,y-32),f'0:{t:04.1f}',font=fnt(42),fill='white',anchor='mm')
    S.save('out/stills/study_ba.png')
