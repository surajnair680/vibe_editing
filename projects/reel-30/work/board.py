# storyboard: mid frame of each planned shot, cropped to 9:16
import subprocess,os
from PIL import Image,ImageDraw,ImageFont
FF=os.path.expanduser("~/.local/bin/ffmpeg");S="/Users/seraphae/Downloads/taycan"
shots=[("1 hook","4045",2.2),("2 wheel","4031",1.9),("3 light bar","4034",12.1),("4 front 3/4","4041",2.9),
       ("5 stack","STACK",0),("6 door sill","4046",1.8),("7 crest","4029",4.6),("8 headlight","4040",2.6),("9 close","4043",1.5)]
font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",34)
def grab(c,t,vf):
    subprocess.run([FF,"-v","error","-y","-ss",str(t),"-i",f"{S}/IMG_{c}.MOV","-frames:v","1","-vf",vf,"/tmp/_b.png"]);return Image.open("/tmp/_b.png").convert("RGB")
tiles=[]
for name,c,t in shots:
    if c=="STACK":
        im=Image.new("RGB",(1080,1920),"black");y=48
        for cc,tt in (("4020",3.6),("4023",2.1),("4022",5.6)):
            im.paste(grab(cc,tt,"scale=1080:608"),(0,y));y+=608+0
        y=0
    else:
        im=grab(c,t,"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920")
    im=im.resize((360,640));d=ImageDraw.Draw(im);d.rectangle((0,0,360,48),fill=(0,0,0));d.text((8,6),name,fill="yellow",font=font);tiles.append(im)
sh=Image.new("RGB",(5*364,2*644),"black")
for i,im in enumerate(tiles): sh.paste(im,((i%5)*364,(i//5)*644))
sh.save("../out/storyboard_v1.jpg",quality=88);print("ok")
