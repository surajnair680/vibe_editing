"""Study card crop (no browser tabs) and two stills with the DAY 81 band: hook A and the study at 0:08."""
import sys; sys.path.insert(0,'work')
import numpy as np, band
from PIL import Image, ImageDraw
s=Image.open('work/study_screenshot.png').convert('RGB'); print(s.size)
k=s.width/1920; card=s.crop([int(v*k) for v in (450,450,1200,785)]); card.save('assets/study/pubmed-33383165.png')
B=band.BAND; W,H=1080,1920
def banded(im):
    o=band.BG.copy(); o[B:]=np.array(im.convert('RGB'))[:H-B]; return Image.fromarray(o)
a=banded(Image.open('out/stills/hook_A.png'))
bg=Image.new('RGB',(W,H),(226,226,225)); c=card.resize((1000,int(1000*card.height/card.width)),Image.LANCZOS)
hl=Image.new('RGB',c.size,(255,255,255)); d=ImageDraw.Draw(hl); q=1000/750
d.rectangle([int(v*q) for v in (18,88,645,122)],fill=(255,226,90)); d.rectangle([int(v*q) for v in (18,124,330,158)],fill=(255,226,90))
c=Image.fromarray((np.array(c).astype(float)*np.array(hl)/255).astype(np.uint8)); bg.paste(c,(40,420)); b=banded(bg)
sh=Image.new('RGB',(1140,1000),(30,30,32)); sh.paste(a.resize((540,960)),(20,20)); sh.paste(b.resize((540,960)),(580,20)); sh.save('out/stills/day81_check.png')
