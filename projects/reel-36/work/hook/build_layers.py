"""Hook A layers for the render: picture + bowl, text boxes, arrow growing in 25 steps -> work/hook/layers/ (rebuilt, not in git)"""
import sys,os; sys.path[:0]=['work','work/hook']
import arrow as A
from PIL import Image
O='work/hook/layers'; os.makedirs(O,exist_ok=True); E=lambda:Image.new('RGBA',(A.W,A.H),(0,0,0,0))
im=A.base(); A.put(im,A.bowl,400,540,640); im.crop((0,0,A.W,970)).convert('RGB').save(f'{O}/top.png')
b=E(); A.boxes(b,A.L,845,92); b.save(f'{O}/boxes.png')
p0,p1,p2=(392,215),(545,20),(712,222); l=lambda a,b,t:tuple(x+(y-x)*t for x,y in zip(a,b))
for i in range(25):
    p=.22+.78*i/24; c=l(p0,p1,p); q=l(c,l(p1,p2,p),p); z=E(); A.arrow(z,p0,c,q); z.crop((300,0,800,320)).save(f'{O}/arrow_{i:02d}.png')
