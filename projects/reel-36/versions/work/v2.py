"""V2: him on top, pictures and graphics below, orange, 1.10x. Same script, cuts, captions and scene moments as the original edit.
python3 versions/work/v2.py still 1 5 9 ... (seconds of the ORIGINAL edit) | python3 versions/work/v2.py full"""
import sys,os,subprocess; os.environ['FULL']='1'; sys.path[:0]=['work','work/hook']
import cv2,numpy as np
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFilter
import render as R, scenes as C, captions as K, band
W,H=1080,1920; S=940; PH=H-S; ACC=(255,132,20); INK=(17,17,17); SPEED=1.10; L=859/30; N=int(round(L/SPEED*30)); A='versions/v2/'; OUT='versions/out/81_V2_1.10x.mp4'
ease,out3,over,fnt=R.ease,R.out3,R.over,C.fnt; K.RED=ACC
SOY=R.Seq(A+'soy.mp4'); R.P[id(SOY)]=A+'soy.mp4'; GYM=R.Seq(A+'gym.mp4'); R.P[id(GYM)]=A+'gym.mp4'
T_=('t140','t244','t371','t459','t611','t719')
# captions: original lines, timing, font and size; key word box orange with dark letters
@lru_cache(None)
def capimg(i,s):
    a=K.layer(i,'video',s).copy(); im=Image.fromarray(a); f=fnt(s,'Bold'); sp=f.getlength(' ')*1.05; runs=[]
    for w in K.PH[i][2].split(' '):
        k=w.startswith('*'); w=w.strip('*')
        if runs and runs[-1][1]==k: runs[-1][0]+=' '+w
        else: runs.append([w,k])
    x=(W-sum(f.getlength(r)+28*k for r,k in runs)-sp*(len(runs)-1))/2; d=ImageDraw.Draw(im); h=s*.66
    for r,k in runs:
        w=f.getlength(r)+28*k
        if k: d.rectangle((x,100-h,x+w,100+h),fill=ACC+(255,)); d.text((x+14,100),r,font=f,anchor='lm',fill=INK+(255,))
        x+=w+sp
    return np.array(im)
def cap(o,t,y,s=66):
    i=K.at(t)
    if i is not None: over(o,capimg(i,s),0,y-100)
def pill(d,box,fill,r): d.rounded_rectangle(box,radius=r,fill=fill)
@lru_cache(None)
def headline():
    im=Image.new('RGBA',(W,260),(0,0,0,0)); d=ImageDraw.Draw(im); s=98; h=118
    for i,(t,bg,fg) in enumerate((('Soy chunks will',INK,(255,255,255)),('make you female',ACC,INK))):
        w=fnt(s).getlength(t); y=i*(h+6); pill(d,((W-w)/2-34,y,(W+w)/2+34,y+h),bg+(255,),26); d.text((W/2,y+h/2),t,font=fnt(s),fill=fg,anchor='mm')
    return np.array(im)
# ---- hook panel: new Codex pair + new bowl + dashed arrow
@lru_cache(None)
def pair():      # whole hands and arms stay in the picture
    p=cv2.imread(A+'assets/pair.png')[...,::-1]; p=cv2.copyMakeBorder(p,60,0,0,0,cv2.BORDER_REPLICATE); o=np.zeros((PH,W,3),np.uint8)
    for x,cx in ((0,14),(540,939)): o[:,x:x+540]=cv2.resize(p[:,cx:cx+597],(540,PH),interpolation=cv2.INTER_CUBIC)
    o[:,536:544]=ACC; return o
@lru_cache(None)
def bowl():
    a=np.array(Image.open(A+'assets/bowl.png').convert('RGB')).astype(np.float32); m=np.maximum(a[...,0],a[...,2]); al=1-np.clip((a[...,1]-m-25)/90,0,1); a[...,1]=np.minimum(a[...,1],m*1.02)
    i=Image.fromarray(np.dstack([a,al*255]).astype(np.uint8),'RGBA'); i.putalpha(i.split()[3].filter(ImageFilter.MinFilter(3))); i=i.crop(i.split()[3].point(lambda v:255*(v>60)).getbbox()); w=430; i=i.resize((w,int(w*i.height/i.width)),Image.LANCZOS)
    c=Image.new('RGBA',(w+100,i.height+100),(0,0,0,0)); g=Image.new('L',c.size,0); g.paste(i.split()[3],(50,62)); g=g.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.5)); s=Image.new('RGBA',c.size,(0,0,0,0)); s.putalpha(g); c.alpha_composite(s); c.alpha_composite(i,(50,50)); return np.array(c)
@lru_cache(None)
def arrow(n):
    """dashed arc from the man to the woman: dashes appear one after another, the head last (n = 0..6)"""
    k=3; w,h=400,260; q=lambda t:tuple(k*((1-t)**2*a+2*t*(1-t)*b+t*t*c) for a,b,c in zip((40,215),(195,-20),(318,150))); m=Image.new('L',(w*k,h*k),0); d=ImageDraw.Draw(m)
    for j in range(min(n,5)):
        a=j*.175; r=11*k
        for t in np.linspace(a,a+.10,40): x,y=q(t); d.ellipse((x-r,y-r,x+r,y+r),fill=255)
    if n>5:
        import math; tx,ty=k*338,k*182; ang=math.atan2(ty-q(.8)[1],tx-q(.8)[0]); v=lambda f,s:(tx-f*k*math.cos(ang)-s*k*math.sin(ang),ty-f*k*math.sin(ang)+s*k*math.cos(ang)); d.polygon([(tx,ty),v(74,42),v(56,0),v(74,-42)],fill=255)
    m=m.resize((w,h),Image.LANCZOS); o=m.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1)); im=Image.new('RGBA',(w,h),(0,0,0,0))
    for q_,c in ((o,(255,255,255)),(m,ACC)): z=Image.new('RGBA',(w,h),c+(0,)); z.putalpha(q_); im.alpha_composite(z)
    return np.array(im)
def p_hook(t):
    k=1+.04*t/4.667; o=R.zoom(pair(),k,540,300,W,PH); over(o,arrow(int(np.clip((t-.05)/.12,0,6))),340,178); b=bowl(); over(o,b,540-b.shape[1]//2,350); return o
# ---- study panel: real screenshot, orange marker, rows as white cards
@lru_cache(None)
def paper(): return band._ground()[:PH].copy()
@lru_cache(60)
def study(st):
    c=Image.open('assets/study/pubmed-33383165.png').convert('RGB'); q=980/c.width; c=c.resize((980,int(c.height*q)),Image.LANCZOS); m=Image.new('RGB',c.size,'white'); d=ImageDraw.Draw(m); p=st/40
    for (x0,y0,x1,y1),a,l in (((18,88,645,122),0,.6),((18,124,332,158),.6,.4)):
        k=np.clip((p-a)/l,0,1)
        if k>0: d.rounded_rectangle([v*q for v in (x0,y0,x0+(x1-x0)*k,y1)],radius=9,fill=(255,190,110))
    c=Image.fromarray((np.array(c).astype(float)*np.array(m)/255).astype(np.uint8)); im=Image.new('RGBA',(W,c.height+80),(0,0,0,0)); g=Image.new('L',im.size,0); ImageDraw.Draw(g).rounded_rectangle((50,52,1030,52+c.height),radius=20,fill=90); s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(g.filter(ImageFilter.GaussianBlur(18))); im.alpha_composite(s)
    r=Image.new('L',c.size,0); ImageDraw.Draw(r).rounded_rectangle((0,0,c.width-1,c.height-1),radius=20,fill=255); im.paste(c,(50,40),r); ImageDraw.Draw(im).rounded_rectangle((50,40,1030,40+c.height),radius=20,outline=ACC+(255,),width=6); return np.array(im)
@lru_cache(None)
def row(n):
    im=Image.new('RGBA',(W,104),(0,0,0,0)); d=ImageDraw.Draw(im); pill(d,(50,2,1030,102),(255,255,255,255),24); d.rounded_rectangle((50,2,1030,102),radius=24,outline=(205,205,203,255),width=2); d.rounded_rectangle((50,2,86,102),radius=18,fill=ACC+(255,)); d.rectangle((70,2,86,102),fill=ACC+(255,))
    d.text((116,52),n,font=fnt(62),fill=INK,anchor='lm'); w=fnt(48).getlength('NO CHANGE'); pill(d,(1012-w-52,16,1012,88),ACC+(255,),36); d.text((1012-26,52),'NO CHANGE',font=fnt(48),fill=INK,anchor='rm'); return np.array(im)
def p_study(t):
    o=paper().copy(); c=study(int(40*min(max((t-8.9)/.9,0),1))); g=ease((t-12.3667)/.45); s=1-.10*g; e=out3((t-8.1333)/.4); y=(190+(44-190)*g); x=540*(1-s)-W*(1-e)
    over(o,cv2.warpAffine(c,np.float32([[s,0,x],[0,s,y]]),(W,PH)))
    for n,(nm,t0) in enumerate((('Testosterone',12.98),('Estrogen',14.54))):
        if t>=t0: r=row(nm); w=int(50+980*out3((t-t0)/.35)); over(o,r[:,:w],0,496+n*116)
    return o
def p_soy(t): return SOY.at(int((t-15.3)*60)).copy()
# ---- his real before / after
@lru_cache(None)
def ph(n,cx,w,top): a=np.array(Image.open(f'assets/photos/hdr/{n}.png').convert('RGB')); x=int(cx-w*1.64/2); return a[top:top+1607,x:x+int(w*1.64)].copy()   # the whole photo height
@lru_cache(None)
def tag(n,bg,fg): w=int(fnt(36).getlength(n)+40); im=Image.new('RGBA',(w,56),(0,0,0,0)); d=ImageDraw.Draw(im); pill(d,(0,0,w-1,55),bg+(255,),28); d.text((w/2,28),n,font=fnt(36),fill=fg,anchor='mm'); return np.array(im)
def p_ba(t):
    k=1+.012*(t-20.367)/3.6; o=np.zeros((PH,W,3),np.uint8); o[:,:500]=R.zoom(ph('before',430,500,57),k,250,420,500,PH,1/1.64); o[:,500:]=R.zoom(ph('after',594,580,15),k,290,420,580,PH,1/1.64); o[:,496:504]=ACC
    over(o,tag('BEFORE',INK,(255,255,255)),12,16); a=tag('AFTER',ACC,INK); over(o,a,W-12-a.shape[1],16); return o
GC=R.GC
def p_gym(f): return GYM.at(f-719).copy()   # no push-in: the clips stay whole
def wipe(a,b,p):
    """new picture wipes in from the left behind an orange edge"""
    x=int((W+12)*p); a[:,:min(x,W)]=b[:,:min(x,W)]; a[:,max(0,min(x,W)-12):min(x,W)]=ACC if x<W+12 else a[:,max(0,min(x,W)-12):min(x,W)]; return a
def frame(t):
    f=min(int(t*30+1e-6),858); o=band.BG.copy(); B=200
    if 140<=f<244:   # him alone, full picture under the bar
        a,b,k0=(140,201,1.03) if f<201 else (201,244,1.16); c=R.him(f,100,H,k0+.04*(f-a)/(b-a),850); cap(c,t,240,62); o[B:]=c[:H-B]; return o
    o[B:S]=R.him(f,430,S-B)
    if f<140: q=p_hook(t)
    elif f<459: q=p_study(t)
    elif f<611: q=p_soy(t); p=ease((t-15.3)/.32); q=wipe(p_study(15.299),q,p) if p<1 else q
    elif f<719: q=p_ba(t); p=ease((t-20.3667)/.32); q=wipe(p_soy(20.36),q,p) if p<1 else q
    else: q=p_gym(f)
    o[S:]=q
    if f<140: over(o,headline(),0,872)
    else: cap(o,t,892,62)
    return o
def tm(n): return min((n+.5)/30*SPEED,L-1e-4)
def part(j,a,b):
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 12 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {A}p{j}.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(frame(tm(n)).tobytes())
    p.stdin.close(); sys.exit(p.wait())
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2:]]; n=len(ts); I=Image.new('RGB',(min(n,7)*340,((n-1)//7+1)*600))
        for q,t in enumerate(ts):
            im=Image.fromarray(frame(t)); I.paste(im.resize((330,587),Image.LANCZOS),(q%7*340,q//7*600))
            if n<4: im.save(f'versions/stills/v2_{t}.png')
        I.save('versions/stills/v2_sheet.png'); sys.exit()
    c=[round(N*q/4) for q in range(5)]; ps=[R.Process(target=part,args=(q,c[q],c[q+1])) for q in range(4)]; [p.start() for p in ps]; [p.join() for p in ps]; assert all(p.exitcode==0 for p in ps)
    open(A+'l.txt','w').write(''.join(f"file 'p{q}.mp4'\n" for q in range(4)))
    subprocess.run(['ffmpeg','-v','error','-y','-i','work/audio/mix.wav','-af',f'rubberband=tempo={SPEED}:pitchq=quality,volume=0.9dB,apad,atrim=end_sample={N*1600}','-ar','48000','-c:a','pcm_s16le',A+'mix.wav'],check=True)
    subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {A}l.txt -i {A}mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 12M -bufsize 24M -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart {OUT}'.split(),check=True)
    [os.remove(f'{A}p{q}.mp4') for q in range(4)]; os.remove(A+'l.txt'); print('DONE',N)
