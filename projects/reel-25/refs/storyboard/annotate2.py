from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; R='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
def boxtext(d,box,text,size,fg=(20,20,20),bg=(255,255,255)):
    d.rectangle(box,fill=bg,outline=(30,30,30),width=3)
    s=size
    while s>10:
        f=ImageFont.truetype(B,s)
        if d.textlength(text,font=f)<box[2]-box[0]-10: break
        s-=1
    d.text(((box[0]+box[2])/2,(box[1]+box[3])/2),text,font=f,fill=fg,anchor='mm')
def pill(d,cx,cy,text,size,fg,bg):
    f=ImageFont.truetype(B,size); w=d.textlength(text,font=f)
    d.rounded_rectangle((cx-w/2-16,cy-size*0.75,cx+w/2+16,cy+size*0.75),radius=12,fill=bg); d.text((cx,cy),text,font=f,fill=fg,anchor='mm')
def board(src,dst,head,edit,caps):
    im=Image.open(src).convert('RGB'); W,H=im.size; d0=ImageDraw.Draw(im); edit(d0)
    out=Image.new('RGB',(W,H+260),'white'); out.paste(im,(0,90)); d=ImageDraw.Draw(out)
    d.text((40,28),head,font=ImageFont.truetype(B,40),fill=(20,20,20)); fc=ImageFont.truetype(R,22)
    for i,c in enumerate(caps):
        for j,l in enumerate(c.split('\n')): d.text((30+i*(W//3),H+95+j*30),l,font=fc,fill=(180,40,40) if j==0 else (40,40,40))
    out.save(dst)
L1='0:00 to 0:03\n"Tumhari physique kabhi\nchange nahi hoti"\n'; L2='0:03 to 0:05\n"aur iska reason\ngenetics nahi hai"\n'; L3='0:05 to 0:08\n"Tum har baar results aane se\npehle hi quit kar dete ho"\n'
def e1(d):
    for b,t in [((75,287,180,328),'Jan'),((247,287,352,328),'Jun'),((421,287,527,328),'Dec')]: boxtext(d,b,t,30)
    pill(d,300,205,'Same body every year',34,(255,255,255),(200,40,40))
board('hook2_p1.png','hook2_p1_board.png','Hook 2, Package 1: clones (Jan = Jun = Dec)',e1,
 [L1+'Three of you, same clip, "=" between',L2+'DNA drops in, crossed out',L3+'Two clones walk out, one is left'])
def e2(d):
    for b,t in [((193,63,401,110),'Week 2'),((735,63,942,110),'Week 6'),((1274,63,1484,110),'You quit')]: boxtext(d,b,t,30)
    for x in (470,1010,1556): d.text((x,190),'Results',font=ImageFont.truetype(B,20),fill=(200,40,40),anchor='mm')
board('hook2_p2.png','hook2_p2_board.png','Hook 2, Package 2: progress bar that stops',e2,
 [L1+'Training cuts, week counter, bar fills',L2+'More cuts, bar at halfway',L3+'Freeze, grey, bar cracks, you walk out'])
def e3(d):
    for bl,br in [((58,137,255,203),(308,137,504,203)),((614,137,810,203),(864,137,1060,203)),((1168,137,1364,203),(1420,137,1616,203))]:
        boxtext(d,bl,'Before',34); boxtext(d,br,'After',34)
board('hook2_p3.png','hook2_p3_board.png','Hook 2, Package 3: Before = After',e3,
 [L1+'Same physique both sides, red "="',L2+'"=" turns into crossed-out DNA',L3+'After side goes grey'])
