"""Trial version renderer, 1080x1920, no day bar. python3 trials/work/render.py 81-4 still 0 2.5 .. | python3 trials/work/render.py 81-4 full  (needs mix.py and gym.py first)
The clock of pictures and captions is the ORIGINAL edit's frame f, so every picture stays with its words."""
import sys,os,subprocess; os.environ['FULL']='1'; sys.path[:0]=['work','work/hook','trials/work']
import cv2,numpy as np,versions as X
from functools import lru_cache
from PIL import Image,ImageDraw
import render as R, scenes as C, captions as K, caps
W,H=1080,1920; ease,out3,over,zoom=R.ease,R.out3,R.over,R.zoom
v=sys.argv[1]; CF=X.V[v]; M=X.fmap(v); ST=X.starts(v); N=len(M); GY=f'trials/work/{v}/gym.mp4'
G=None
def gymf(i):
    global G
    if G is None: G=R.Seq(GY); R.P[id(G)]=GY
    return G.at(i)
def cap(o,t,y,style='video',s=66): R.cap(o,t,y,style,s)
# ---- headline
@lru_cache(None)
def headline():
    """2 lines, black box + red box, same look as the original hook text"""
    L=CF['head']; s=100
    while max(C.fnt(s).getlength(l) for l in L)+44>1010: s-=1
    h=int(s*1.38); im=Image.new('RGBA',(W,2*h+8),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(L):
        w=C.fnt(s).getlength(l); y=i*(h+8); d.rectangle(((W-w)/2-22,y,(W+w)/2+22,y+h),fill=(0,0,0,255) if i==0 else C.RED+(255,)); d.text((W/2,y+h/2),l,font=C.fnt(s),fill='white',anchor='mm')
    return np.array(im)
# ---- before / after with body crops: name, x, width on screen, centre in the photo, source px per screen px
@lru_cache(None)
def ph(n,cx,w,h,s):
    p=Image.open(f'assets/photos/hdr/{n}.png').convert('RGB'); a=int(round(cx-w*s/2)); return np.array(p.crop((a,p.height-round(h*s),a+round(w*s),p.height)))
@lru_cache(None)
def tag(n,c):
    w=int(C.fnt(40).getlength(n)+32); im=Image.new('RGBA',(w,58),c+(255,)); ImageDraw.Draw(im).text((w/2,29),n,font=C.fnt(40),fill='white',anchor='mm'); return np.array(im)
def photos(o,y,h,spec,k,ty):
    for n,x,w,cx,s in spec: o[y:y+h,x:x+w]=zoom(ph(n,cx,w,h,s),k,w/2,h*.45,w,h,1/s)
    x=spec[1][1]; o[y:y+h,x-3:x+3]=255; over(o,tag('BEFORE',(0,0,0)),0,ty); t=tag('AFTER',C.RED); over(o,t,W-t.shape[1],ty)
# ---- the picture of the first line (man, bowl, woman), without the old headline
@lru_cache(None)
def hookpic():
    import arrow as A; im=A.base(); q=A.pic(W,(.01,.014,.99,.9578)); im.paste(q,(0,0)); A.put(im,A.bowl,400,540,700); return np.array(im.convert('RGB'))[:1040]
def content(i):
    f=M[i]; t=f/30; o=np.zeros((H,W,3),np.uint8)
    if f>=719: 
        g=CF['gym']; j=max(q for q in range(len(g)-1) if g[q]<=i); u=(i-g[j])/(g[j+1]-g[j]); o[:]=zoom(gymf(i-g[0]),1.01+.05*u,540,800,W,H); cap(o,t,1300)
    elif f<140:
        o[:1040]=zoom(hookpic(),1+.045*t/4.667,540,460,W,1040); o[1040:]=R.him(f,430,880); over(o,R.png(R.LY+f'arrow_{int(round(24*ease((t-.05)/.75))):02d}.png'),300,34); cap(o,t,1040,s=64)
    elif f<244:
        a,b,k0=(140,201,1.) if f<201 else (201,244,1.13); o[:]=R.him(f,0,H,k0+.04*(f-a)/(b-a),850); cap(o,t,345 if f<201 else 300,s=66)
    elif 371<=f<459:
        o[:]=R.ground(); cut=i==0 or M[i-(f-371)-1]!=370 if i>f-371 else True   # joined straight onto another scene: open already settled, no empty page
        g=1. if cut else ease((t-12.3667)/.45); y=450+(170-450)*g; c=R.card(40); over(o,cv2.warpAffine(c,np.float32([[1,0,0],[0,1,y-60]]),(W,H)))
        for n,(nm,t0) in enumerate((('Testosterone',12.98),('Estrogen',14.54))):
            if t>=t0: e=out3((t-t0)/.35); over(o,cv2.warpAffine(R.row(nm),np.float32([[1,0,90*(1-e)],[0,1,0]]),(W,110)),0,645+n*112,e)
        y=960 if cut else int(round(960+960*(1-out3((t-12.3667)/.4)))); h=R.him(f,440,960); o[y:]=h[:H-y]; cap(o,t,y+46,s=62)
    elif 611<=f<719:
        k=1+.035*(f-611)/108
        if i<ST[1] and M[0]==611:      # opening of 81-4: him on top, headline on the seam, photos big underneath
            o[:880]=R.him(f,425,880); photos(o,880,1040,(('before',0,494,430,1.6),('after',494,586,593,1.56)),k,938); cap(o,t,880,s=64)
        else: photos(o,0,1010,(('before',0,540,430,860/540),('after',540,540,590,855/540)),k,205); o[1010:]=R.him(f,385,910); cap(o,t,1010,s=64)
    else: raise SystemExit(f'scene for frame {f} not built yet')
    if i<CF.get('headf',90): over(o,headline(),0,CF.get('heady',602))
    return o
def part(j,a,b):
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 12 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv trials/work/{v}/p{j}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(content(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
if __name__=='__main__':
    if sys.argv[2]=='still':
        fs=[min(N-1,int(round(float(x)*30))) for x in sys.argv[3:]]; n=len(fs); S=Image.new('RGB',(min(n,6)*340,((n-1)//6+1)*600))
        for q,i in enumerate(fs):
            im=Image.fromarray(content(i)); S.paste(im.resize((330,587),Image.LANCZOS),(q%6*340,q//6*600))
            if n==1: im.save(f'trials/stills/{v}_{i}.png')
        S.save(f'trials/stills/{v}.png'); sys.exit()
    c=[round(N*q/4) for q in range(5)]; ps=[R.Process(target=part,args=(q,c[q],c[q+1])) for q in range(4)]; [p.start() for p in ps]; [p.join() for p in ps]; assert all(p.exitcode==0 for p in ps)
    open(f'trials/work/{v}/l.txt','w').write(''.join(f"file 'p{q}.mp4'\n" for q in range(4)))
    subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i trials/work/{v}/l.txt -i trials/work/{v}/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 12M -bufsize 24M -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart trials/out/{v}_1.00x.mp4'.split(),check=True)
    [os.remove(f'trials/work/{v}/p{q}.mp4') for q in range(4)]; print('DONE',v,N)
