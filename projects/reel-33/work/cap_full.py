import sys,subprocess,cv2,numpy as np; sys.path.insert(0,'work'); import overlays as o
from multiprocessing import Pool
def f(t):
    n=round(t*30); a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",f"{n/30-.005:.4f}","-i","out/reel-33-rough-cut.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout,np.uint8).reshape(1920,1080,3)
    g=o.compose(a.copy(),n/30)[...,::-1]; cv2.imwrite(f'out/stills/v11_{t:05.1f}.png',g); return g
if __name__=="__main__":
    with Pool(4) as p: G=p.map(f,[float(x) for x in sys.argv[1:]],chunksize=1)
    G=[cv2.resize(g,(540,960)) for g in G]; k=(len(G)+1)//2; G+=[G[0]*0]*(2*k-len(G)); cv2.imwrite('/tmp/claude-0/s/403308182169/scratchpad/h.png',np.vstack([np.hstack(G[:k]),np.hstack(G[k:])]))
