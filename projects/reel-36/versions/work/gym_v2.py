"""V2 gym panel, 1080x980 (under him). Same clips, moments and cuts as the original montage, wider crops. HDR on his muscles only."""
import sys,os,subprocess,multiprocessing as mp; sys.path.insert(0,'work')
import cv2,numpy as np
O='versions/v2/gym'; CUTS=[719,737,757,777,794,814,839,859]; WH=(1080,980)
SHOTS=[("press",74.9,75.95,100,285,620),("dbpress",38.65,39.95,0,140,720),("curl",36.0,37.1,470,0,640),("row",76.45,77.4,220,262,500),("PHOTO",0,0,0,235,1080),("press",80.95,82.45,100,235,620),("curl",32.5,33.55,470,0,640)]
def shot(i):
    import hdr_body as B; n,a,b,x,y,w=SHOTS[i]; k=CUTS[i+1]-CUTS[i]; h=int(w*WH[1]/WH[0])//2*2
    src=["-loop","1","-framerate","30","-i","assets/photos/gym.jpg"] if n=="PHOTO" else ["-ss",str(a),"-t",str(b-a+.3),"-i",f"raw/{n}.mp4"]
    vf=f"crop={w}:{h}:{x}:{y},"+("" if n=="PHOTO" else f"setpts=(PTS-STARTPTS)*{k/30/(b-a):.5f},fps=30,")+"scale=1080:980:flags=lanczos,unsharp=5:5:0.5"
    F=np.frombuffer(subprocess.run(["ffmpeg","-v","error",*src,"-vf",vf,"-frames:v",str(k),"-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,check=True).stdout,np.uint8).reshape(-1,980,1080,3); assert len(F)==k
    A=[B.mask(f) for f in F]
    for j in range(k): cv2.imwrite(f'{O}/{CUTS[i]-719+j:03d}.png',B.mix(F[j],np.mean(A[max(0,j-2):j+3],0),1.))
if __name__=='__main__':
    with mp.get_context('spawn').Pool(3) as p: p.map(shot,range(7),chunksize=1)
    subprocess.run(f'ffmpeg -v error -y -framerate 30 -i {O}/%03d.png -c:v libx264 -crf 10 -preset veryfast -g 15 -pix_fmt yuv420p versions/v2/gym.mp4'.split(),check=True)
    subprocess.run(['rm','-r',O])
