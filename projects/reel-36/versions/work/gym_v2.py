"""V2 gym panel, 1080x980 (under him). His note: clips were cropped too tight. Upright clips now stand whole, two side by side (540x980 has the shape of the phone clip);
the sideways curl clip takes the full width and its full height. Changes land on the song's hits. HDR on his muscles only."""
import sys,os,subprocess,multiprocessing as mp; sys.path.insert(0,'work')
import cv2,numpy as np
O='versions/v2/gym'
# clip, source in/out, crop x y w, panel x, panel width, edit frames
SHOTS=[("press",74.9,76.17,100,155,620,0,540,719,757),("dbpress",39.62,40.89,0,0,704,540,540,719,757),("curl",36.0,37.23,350,0,792,0,1080,757,794),
("row",76.45,77.95,0,90,620,0,540,794,839),("PHOTO",0,0,0,150,1080,540,540,794,814),("press",80.95,82.45,100,155,620,540,540,814,839),("curl",32.5,33.55,350,0,792,0,1080,839,859)]
def shot(i):
    import hdr_body as B; n,a,b,x,y,w,px,pw,f0,f1=SHOTS[i]; k=f1-f0; h=int(w*980/pw)//2*2
    src=["-loop","1","-framerate","30","-i","assets/photos/gym.jpg"] if n=="PHOTO" else ["-ss",str(a),"-t",str(b-a+.4),"-i",f"raw/{n}.mp4"]
    vf=f"crop={w}:{h}:{x}:{y},"+("" if n=="PHOTO" else f"setpts=(PTS-STARTPTS)*{k/30/(b-a):.5f},fps=30,")+f"scale={pw}:980:flags=lanczos,unsharp=5:5:0.5"
    F=np.frombuffer(subprocess.run(["ffmpeg","-v","error",*src,"-vf",vf,"-frames:v",str(k),"-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,check=True).stdout,np.uint8).reshape(-1,980,pw,3); assert len(F)==k
    A=[B.mask(f) for f in F]; np.save(f'{O}/{i}.npy',np.array([B.mix(F[j],np.mean(A[max(0,j-2):j+3],0),1.) for j in range(k)]))
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    with mp.get_context('spawn').Pool(3) as p: p.map(shot,range(7),chunksize=1)
    out=np.zeros((140,980,1080,3),np.uint8)
    for i,s in enumerate(SHOTS): out[s[8]-719:s[9]-719,:,s[6]:s[6]+s[7]]=np.load(f'{O}/{i}.npy'); os.remove(f'{O}/{i}.npy')
    for a,b in ((719,757),(794,839)): out[a-719:b-719,:,536:544]=(20,132,255)
    os.rmdir(O); p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x980 -r 30 -i - -c:v libx264 -crf 10 -preset veryfast -g 15 -pix_fmt yuv420p versions/v2/gym.mp4'.split(),stdin=subprocess.PIPE); p.stdin.write(out.tobytes()); p.stdin.close(); p.wait()
