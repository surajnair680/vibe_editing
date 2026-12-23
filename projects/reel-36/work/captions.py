"""Captions v5: one short line at a time, * = red key word. styles: video (white, key on a red box), light (ink, key in red letters), seam (black bar, key on red)"""
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scenes import fnt, INK, RED
W=1080
PH=[(-1,1.82,"If you eat *soy* *chunks* as a man,"),(1.82,2.95,"tumhara *female* *hormone*"),(2.95,3.48,"badh jaayega"),(3.48,4.6667,"aur tum *aurat* ban jaoge"),
(4.6667,5.66,"Ye cheez agar tumhare"),(5.66,6.70,"*trainer* ne tumhe bola,"),(6.70,8.1333,"then your trainer is a *piece* of..."),
(8.1333,9.40,"There was this *study*"),(9.40,10.58,"where they made this man"),(10.58,11.50,"consume *soy*"),(11.50,12.3667,"throughout the *year.*"),
(12.3667,14.35,"Unka na *testosterone* kam hua,"),(14.35,15.30,"na *estrogen* badha"),
(15.30,16.34,"Mere *transformation* ke"),(16.34,16.97,"starting se hi"),(16.97,17.66,"main bahut saara"),(17.66,18.46,"*soy* *chunks* kha raha hoon"),(18.46,19.38,"mera *protein* intake"),(19.38,20.3667,"fulfill karne ke liye"),
(20.3667,21.0,"In the end,"),(21.0,22.7,"did I turn into a *female?*"),(22.7,23.9667,"I mean, you can be the *judge*"),
(23.9667,24.9,"Let's just focus on"),(24.9,25.78,"more *important* things"),(25.78,26.54,"like *training* *hard*"),(26.54,27.5667,"and being *consistent*"),(27.5667,99,"See you in the *next* *one*")]
@lru_cache(None)
def layer(i,style,size):
    """RGBA strip 1080x200, text centred on y=100"""
    ws=PH[i][2].split(' '); f=fnt(size,'Bold'); sp=f.getlength(' ')*1.05
    runs=[]
    for w in ws:
        k=w.startswith('*'); w=w.strip('*')
        if runs and runs[-1][1]==k: runs[-1][0]+=' '+w
        else: runs.append([w,k])
    pad=14 if style!='light' else 0; ex=lambda k:2*pad if k else 0
    tw=sum(f.getlength(r)+ex(k) for r,k in runs)+sp*(len(runs)-1); assert tw<1040,(PH[i][2],tw)
    im=Image.new('RGBA',(W,200),(0,0,0,0)); d=ImageDraw.Draw(im); x0=(W-tw)/2; h=size*.66
    def text(d,col=None,boxes=True):
        x=x0
        for r,k in runs:
            w=f.getlength(r)+ex(k)
            if k and boxes and style!='light': d.rectangle((x,100-h,x+w,100+h),fill=col or RED+(255,))
            d.text((x+(pad if k else 0),100),r,font=f,anchor='lm',fill=col or ((RED if k else INK)+(255,) if style=='light' else (255,255,255,255))); x+=w+sp
    if style=='seam': d.rectangle((x0-22,100-h,x0+tw+22,100+h),fill=(0,0,0,255))
    if style=='video':
        g=Image.new('RGBA',im.size,(0,0,0,0)); text(ImageDraw.Draw(g),(0,0,0,235))
        for q in (10,4): im.alpha_composite(g.filter(ImageFilter.GaussianBlur(q)))
        d=ImageDraw.Draw(im)
    text(d); return np.array(im)
def at(t): return next((i for i,p in enumerate(PH) if p[0]<=t+.002<p[1]),None)
