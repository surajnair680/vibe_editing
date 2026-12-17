import os,sys,subprocess,numpy as np
os.environ['OMP_NUM_THREADS']='1'
from rembg import new_session, remove
from PIL import Image
k,n=int(sys.argv[1]),int(sys.argv[2])
s=new_session('u2net_human_seg')
W,H=1080,1920
p=subprocess.Popen(['ffmpeg','-v','error','-i','cut1080.mp4','-vf','crop=700:700:0:120','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
i=0
while True:
    b=p.stdout.read(700*700*3)
    if len(b)<700*700*3: break
    if i%n==k and not os.path.exists(f'u2m/{i:04d}.png'):
        im=Image.fromarray(np.frombuffer(b,np.uint8).reshape(700,700,3))
        remove(im,session=s,only_mask=True).save(f'u2m/{i:04d}.png')
    i+=1
