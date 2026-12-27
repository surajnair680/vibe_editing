"""His rule (2026-12-27): no photo or clip may cut him off. Finds his body in the FULL raw picture and measures how much of it the crop keeps.
python3 versions/work/check_crop.py gym_v2   -> per shot: worst share of skin + face + hair kept, share of the whole person kept, sides where the raw itself cuts him"""
import sys,importlib,subprocess,cv2,numpy as np; sys.path[:0]=['work','versions/work']
import hdr_body as B
from concurrent.futures import ProcessPoolExecutor
G=importlib.import_module(sys.argv[1]); PH=980
def grab(n,t): return cv2.imread('assets/photos/gym.jpg') if n=='PHOTO' else cv2.imdecode(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f'raw/{n}.mp4','-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout,np.uint8),1)
def one(i):
    n,a,b,x,y,w,px,pw,f0,f1=G.SHOTS[i]; h=int(w*PH/pw)//2*2; r=[]; T=[0] if n=='PHOTO' else np.linspace(a,b-.03,6)
    for t in T:
        f=grab(n,t); cl=B.CLOTH; B.CLOTH=0; m=B.mask(f)>.2; B.CLOTH=1.; q=B.mask(f)>.4; B.CLOTH=cl
        k,l=cv2.connectedComponents(cv2.dilate(q.astype(np.uint8),np.ones((9,9)))); ins=np.bincount(l[y:y+h,x:x+w].ravel(),minlength=k); ins[0]=0; me=l==ins.argmax(); m&=me; q&=me   # only him: the body with the largest area inside the crop
        r.append((m[y:y+h,x:x+w].sum()/m.sum(),q[y:y+h,x:x+w].sum()/q.sum(),''.join(s for s,e in zip('LRTB',(m[:,:3],m[:,-3:],m[:3],m[-3:])) if e.sum()>25)))
    return f"{n:8s} crop {w}x{h}  skin+face+hair kept {100*min(v[0] for v in r):5.1f} %  whole person kept {100*min(v[1] for v in r):5.1f} %  raw cuts skin at: {sorted(set(''.join(v[2] for v in r))) or 'nowhere'}"
if __name__=='__main__':
    with ProcessPoolExecutor(3) as e: print('\n'.join(e.map(one,range(len(G.SHOTS)))))
