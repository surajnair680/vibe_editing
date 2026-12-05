import sys; sys.path.insert(0,'/home/user/vibe_editing/projects/reel-25/hooks'); sys.path.insert(0,'.')
import hook1, body_scene as b, band
from PIL import Image, ImageDraw, ImageFont
import numpy as np, os
P='/home/user/vibe_editing/projects/reel-25/'; os.makedirs(P+'out/v8_stills',exist_ok=True)
ts=[i*2.5 for i in range(35)]+[float(x) for x in sys.argv[1:]]
ims=[]
for t in ts:
    f=hook1.frame(t) if t<11.4 else b.frame(t,b.src_at(t))
    im=Image.fromarray(band.apply(f)); im.save(P+f'out/v8_stills/t{t:05.1f}.jpg',quality=88); ims.append((t,im))
grid=[x for x in ims if x[0] in [i*2.5 for i in range(35)]]
cw,ch=216,384; cols=9; rows=(len(grid)+cols-1)//cols
sh=Image.new('RGB',(cols*cw,rows*(ch+34)),'white'); d=ImageDraw.Draw(sh); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',24)
for i,(t,im) in enumerate(grid):
    x,y=(i%cols)*cw,(i//cols)*(ch+34); sh.paste(im.resize((cw,ch)),(x,y+34)); d.text((x+cw/2,y+17),f'{int(t//60)}:{t%60:04.1f}',font=f,fill=(0,0,0),anchor='mm')
sh.save(P+'out/reel-25_v8_contact.jpg',quality=85); print('ok')
