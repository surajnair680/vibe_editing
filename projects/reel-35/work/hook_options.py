import sys; sys.path.insert(0,'work')
import comp,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
rows=[]
for t in (1.0,4.0):
    r=[]
    for o in 'ABCD':
        comp.HOOK=o; f=comp.frame(t)
        if t==1.0: cv2.imwrite(f'out/hook/option-{o}.png',f[:,:,::-1])
        r.append(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA))
    rows.append(np.hstack([np.pad(x,((0,0),(10,10),(0,0)),constant_values=25) for x in r]))
bar=Image.new('RGB',(rows[0].shape[1],80),(25,25,25)); d=ImageDraw.Draw(bar); F=ImageFont.truetype('mg/panel/fonts/Inter-Variable.ttf',40)
for i,n in enumerate(('A  Top, over the food','B  Beside your face','C  Big, behind your head','D  Red strip on top')): d.text((22+560*i,40),n,font=F,fill='white',anchor='lm')
cv2.imwrite('out/hook/reel-35-hook-options.jpg',np.vstack([np.array(bar),rows[0],np.full((16,rows[0].shape[1],3),25,np.uint8),rows[1]])[:,:,::-1],[1,92])
