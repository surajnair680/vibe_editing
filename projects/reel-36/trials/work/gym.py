"""Gym part at the full 1080x1920 (no day bar): same clips and moments as work/gym/make.py, cut on the beats of this version. HDR on his muscles only. python3 trials/work/gym.py 81-4 -> trials/work/81-4/gym.mp4"""
import sys,os,subprocess,multiprocessing as mp; sys.path[:0]=['work','trials/work']
import cv2,numpy as np,versions as X
SHOTS=[("press",74.9,75.95,215,222,500),("dbpress",38.65,39.95,0,85,640),("curl",36.0,37.1,635,0,405),("row",76.45,77.4,262,250,455),("PHOTO",0,0,0,250,1080),("press",80.95,82.45,250,215,466)]
def shot(a):
    import hdr_body as B; v,i=a; c=X.V[v]['gym']; o=f'trials/work/{v}/gym'; n,t0,t1,x,y,w=SHOTS[i]; k=c[i+1]-c[i]
    if all(os.path.exists(f'{o}/{c[i]-c[0]+j:03d}.png') for j in range(k)): return
    h=int(w*1920/1080)//2*2; y=max(0,y-int(w*100/1080))
    src=["-loop","1","-framerate","30","-i","assets/photos/gym.jpg"] if n=="PHOTO" else ["-ss",str(t0),"-t",str(t1-t0+.5),"-i",f"raw/{n}.mp4"]
    vf=f"crop={w}:{h}:{x}:{y},"+("" if n=="PHOTO" else f"setpts=(PTS-STARTPTS)*{(1 if k<18 else k/30/(t1-t0)):.5f},fps=30,")+"scale=1080:1920:flags=lanczos,unsharp=5:5:0.5"
    r=subprocess.run(["ffmpeg","-v","error",*src,"-vf",vf,"-frames:v",str(k),"-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,check=True).stdout
    F=np.frombuffer(r,np.uint8).reshape(-1,1920,1080,3); assert len(F)==k,(n,len(F),k); A=[B.mask(f) for f in F]
    for j in range(k): cv2.imwrite(f'{o}/{c[i]-c[0]+j:03d}.png',B.mix(F[j],np.mean(A[max(0,j-2):j+3],0),1.))
if __name__=='__main__':
    v=sys.argv[1]; os.makedirs(f'trials/work/{v}/gym',exist_ok=True)
    with mp.get_context('spawn').Pool(4) as p: p.map(shot,[(v,i) for i in range(len(X.V[v]['gym'])-1)],chunksize=1)
    subprocess.run(f'ffmpeg -v error -y -framerate 30 -i trials/work/{v}/gym/%03d.png -c:v libx264 -crf 10 -preset veryfast -g 15 -pix_fmt yuv420p trials/work/{v}/gym.mp4'.split(),check=True)
    subprocess.run(['rm','-r',f'trials/work/{v}/gym'])
