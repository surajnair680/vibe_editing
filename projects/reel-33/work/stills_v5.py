"""One still per asset beat -> out/stills/v5_assets.jpg (sheet) and v5_<n>_<name>.png (full size)."""
import sys,subprocess,numpy as np; sys.path.insert(0,'work'); import overlays as o
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.load_default(size=22)
def fr(t):
    r=subprocess.run(["ffmpeg","-v","error","-ss",f"{t+.005:.3f}","-i","out/reel-33-rough-cut.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(1920,1080,3)
c=Image.new("RGB",(4*410,2*770),"white");d=ImageDraw.Draw(c)
for i,(n,a,b) in enumerate(o.BEATS):
    t=round((a+b)/2*30)/30; im=Image.fromarray(o.compose(fr(t),t)); im.save(f"out/stills/v5_{i+1}_{n}.png")
    x,y=i%4*410,i//4*770; c.paste(im.resize((405,720)),(x,y+40)); d.text((x+6,y+8),f"{i+1}. {a:.2f} to {b:.2f} s",fill="black",font=F)
c.save("out/stills/v5_assets.jpg",quality=92)
