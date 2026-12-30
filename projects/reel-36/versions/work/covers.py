"""Covers for V4 and V5: the video's own frame at 1.6 s with the headline moved to the middle (the grid crops 240 px top and bottom). V1, V2, V3 use the plain frame. python3 versions/work/covers.py v4"""
import sys; sys.path[:0]=['work','versions/work']
import multi as M, numpy as np, cv2
from PIL import Image
V=sys.argv[1]; t=1.6*M.SPEED; f=int(t*30); o=M.band.BG.copy(); W,H=1080,1920
if V=='v4':
    M.him(o,f,(0,200,W,H),1.,0,-290); r=o[200:560].astype(np.float32); m=np.clip((330-np.arange(360))/80,0,1)[:,None,None]; o[200:560]=(cv2.GaussianBlur(r,(0,0),45)*m+r*(1-m)).astype(np.uint8)
    for x0 in (0,910): M.putcard(o,M._v4card(x0),20 if x0==0 else 1060-M._v4card(0).shape[1]+80,250)
    M.putbowl(o,330,540,262); M.putarrow(o,t,405,556); M.over(o,M.headline(),0,714)
else:
    up=330; b=M._v5bg(); o[200:H-up]=b[up:]; o[H-up:]=np.pad(b[-170:],((0,up),(0,0),(0,0)),'symmetric')[170:]; M.putbowl(o,390,543,880-up); M.putarrow(o,t,340,655-up); M.over(o,M.headline(),0,905)
    y0=1150; a=M.AL.at(f)[:H-y0].astype(np.float32)/255; h=M.R.HIM.at(f)[380:380+H-y0].astype(np.float32); o[y0:]=(o[y0:]*(1-a)+h*a+.5).astype(np.uint8)
o[:200]=M.band.BG[:200]; Image.fromarray(o).save(f'versions/covers/{V.upper()}.jpg',quality=95,subsampling=0)
