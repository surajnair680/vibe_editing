"""His pick: soy option 1 (bowl between them) + a curved arrow from the left man to the right one."""
import sys; sys.path[:0]=['work','work/hook']
import math
from soy import *
def arrow(im,p0,p1,p2,w=26,head=78,k=3):
    l=Image.new('L',(W*k,H*k),0); d=ImageDraw.Draw(l)
    q=lambda t:tuple(k*((1-t)**2*a+2*t*(1-t)*b+t*t*c) for a,b,c in zip(p0,p1,p2))
    ts=[i/300 for i in range(301)]; tip=q(1); end=next(t for t in ts if math.dist(q(t),tip)<head*k*.8)
    for t in ts:
        if t<=end: x,y=q(t); r=w*k/2*(.55+.45*t/end); d.ellipse((x-r,y-r,x+r,y+r),fill=255)
    bx,by=q(end); a=math.atan2(tip[1]-by,tip[0]-bx); n=(-math.sin(a),math.cos(a)); h=head*k*.62
    d.polygon([tip,(bx+n[0]*h,by+n[1]*h),(bx-n[0]*h,by-n[1]*h)],fill=255)
    l=l.resize((W,H),Image.LANCZOS); o=l.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1))
    g=Image.new('RGBA',(W,H),(0,0,0,0)); g.putalpha(o.filter(ImageFilter.GaussianBlur(12)).point(lambda v:int(v*.5))); im.alpha_composite(g)
    for m,c in ((o,(255,255,255,0)),(l,(224,16,42,0))): z=Image.new('RGBA',(W,H),c); z.putalpha(m); im.alpha_composite(z)
if __name__=='__main__':
    im=base(); put(im,bowl,400,540,640); arrow(im,(392,215),(545,20),(712,222)); boxes(im,L,845,92); cap(im,C,760)
    f=band.BG.copy(); f[B:]=np.array(im.convert('RGB'))[:H-B]; Image.fromarray(f).save('out/stills/hook_final.png')
