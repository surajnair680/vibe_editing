from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; R='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
def fit(d,text,box,font_path,maxs):
    s=maxs
    while s>10:
        f=ImageFont.truetype(font_path,s); w=max(d.textlength(l,font=f) for l in text.split('\n'))
        h=len(text.split('\n'))*s*1.15
        if w<box[2]-box[0]-16 and h<box[3]-box[1]-8: return f
        s-=1
def make(src,dst,title,box,caps,head):
    im=Image.open(src).convert('RGB'); W,H=im.size
    out=Image.new('RGB',(W,H+250),'white'); out.paste(im,(0,90)); d=ImageDraw.Draw(out)
    d.text((40,28),head,font=ImageFont.truetype(B,40),fill=(20,20,20))
    bx=(box[0],box[1]+90,box[2],box[3]+90); d.rectangle(bx,fill='white')
    f=fit(d,title,bx,B,60); d.multiline_text(((bx[0]+bx[2])/2,(bx[1]+bx[3])/2),title,font=f,fill=(20,20,20),anchor='mm',align='center',spacing=4)
    fc=ImageFont.truetype(R,22); 
    for i,c in enumerate(caps):
        x=30+i*(W//3); y=H+95
        for j,l in enumerate(c.split('\n')): d.text((x,y+j*30),l,font=fc,fill=(180,40,40) if j==0 else (40,40,40))
    out.save(dst)
make('package1.png','package1_board.png','Degree 4 years\nBody 0 years',(80,108,450,182),
 ['0:00 to 0:04\n"Jo college degree tumhe pasand\nbhi nahi thi, usko chaar saal de diye"\nSplit: degree (grey) over you training',
  '0:05 to 0:07\n"Lekin apni body ko chaar saal\nnahi de sakte"\nOn "lekin" the degree half slides away',
  '0:08 to 0:11\n"Jabki ye us degree se kahin\nzyada tumhari life badal degi"\nYou full screen, slow push in'],
 'Package 1: A vs B split screen')
make('package2.png','package2_board.png','Your degree\ngot 4 years',(42,75,490,240),
 ['0:00 to 0:04\n"Jo college degree tumhe pasand\nbhi nahi thi, usko chaar saal de diye"\nYou hold up your real degree',
  '0:05 to 0:07\n"Lekin apni body ko chaar saal\nnahi de sakte"\nOn "lekin" you toss it, grab the bar',
  '0:08 to 0:11\n"Jabki ye us degree se kahin\nzyada tumhari life badal degi"\nYou lift, plate sound, full body'],
 'Package 2: Holding the degree')
