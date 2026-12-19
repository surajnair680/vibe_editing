import subprocess, re, sys, os
from PIL import Image, ImageDraw, ImageFont
FF=os.path.expanduser("~/.local/bin/ffmpeg"); SRC="/Users/seraphae/Downloads/taycan"
files=sorted(f for f in os.listdir(SRC) if f.endswith(".MOV"))
def dur(f):
    o=subprocess.run([FF,"-hide_banner","-i",f],capture_output=True,text=True).stderr
    h,m,s=re.search(r"Duration: (\d+):(\d+):([\d.]+)",o).groups(); return int(h)*3600+int(m)*60+float(s)
TH=260; font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",22)
rows=[]
for f in files:
    p=os.path.join(SRC,f); d=dur(p); ims=[]
    for frac in (0.1,0.4,0.7,0.95):
        out=f"/tmp/_t.jpg"
        subprocess.run([FF,"-v","error","-y","-ss",f"{d*frac:.2f}","-i",p,"-frames:v","1","-vf",f"scale=-2:{TH}",out])
        ims.append(Image.open(out).copy())
    w=sum(i.width for i in ims)+40*len(ims)
    row=Image.new("RGB",(max(w,800),TH+34),"black"); d2=ImageDraw.Draw(row)
    d2.text((6,4),f"{f[4:8]}  {d:.1f}s",fill="yellow",font=font)
    x=0
    for i in ims: row.paste(i,(x,34)); x+=i.width+8
    rows.append(row)
# two sheets
for k,chunk in enumerate([rows[:16],rows[16:]]):
    W=max(r.width for r in chunk); H=sum(r.height for r in chunk)
    sh=Image.new("RGB",(W,H)); y=0
    for r in chunk: sh.paste(r,(0,y)); y+=r.height
    sh.thumbnail((2000,6000)); sh.save(f"clips_{k+1}.jpg",quality=82); print(sh.size)
