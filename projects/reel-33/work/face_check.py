import sys; sys.path.insert(0,"work"); import broll as b, cv2, numpy as np
from PIL import Image, ImageDraw
im=cv2.cvtColor(cv2.imread("assets/img/red_tee_cable.jpg"),cv2.COLOR_BGR2RGB)[200:2120]
g=cv2.cvtColor(b.H.hdr(cv2.cvtColor(im,cv2.COLOR_RGB2BGR),1.),cv2.COLOR_BGR2RGB)
c=Image.new("RGB",(2000,970),"white"); d=ImageDraw.Draw(c)
for i,(n,f) in enumerate((("No HDR",None),("Last version: face left out",0),("New: light HDR on face",.5),("Face 0.75",.75))):
    a=0 if f is None else b.body(im,f)[...,None]
    o=(g*a+im*(1-a)).clip(0,255).astype(np.uint8)
    c.paste(Image.fromarray(o).crop((60,20,1080,1980)).resize((495,951),Image.LANCZOS).crop((0,0,495,951)),(i*500,50)); d.text((i*500+6,10),n,font=b.FONT(26),fill="black")
    Image.fromarray(o).crop((560,0,1080,900)).save(f"out/stills/v7_f{i}.png")
c.save("out/stills/v7_red_tee_face.jpg",quality=94)
z=Image.new("RGB",(2080,900)); [z.paste(Image.open(f"out/stills/v7_f{i}.png"),(i*520,0)) for i in range(4)]; z.save("/tmp/claude-0/s/403308182169/scratchpad/z.jpg",quality=93)
