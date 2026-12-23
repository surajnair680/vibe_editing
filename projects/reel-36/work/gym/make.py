"""Gym montage 0:23.97 to 0:28.63 (edit frames 719 to 859): 7 shots, cuts on the song's hits. (file, source in, source out, crop x, y, w; height = w*1720/1080)"""
import subprocess
from concurrent.futures import ThreadPoolExecutor
CUTS=[719,737,757,777,794,814,839,859]
SHOTS=[("press",74.9,75.95,215,222,500),("dbpress",38.65,39.95,0,85,640),("curl",36.0,37.1,612,0,452),("row",76.45,77.4,262,250,455),("PHOTO",0,0,94,229,984),("press",80.95,82.45,250,215,466),("curl",32.5,33.55,672,28,410)]
def go(i):
    n,a,b,x,y,w=SHOTS[i]; k=CUTS[i+1]-CUTS[i]; h=int(w*1720/1080)//2*2; o=f"work/gym/s{i}.mp4"
    src=["-loop","1","-framerate","30","-i","assets/photos/gym.jpg"] if n=="PHOTO" else ["-ss",str(a),"-t",str(b-a+.3),"-i",f"raw/{n}.mp4"]
    vf=f"crop={w}:{h}:{x}:{y},"+("" if n=="PHOTO" else f"setpts=(PTS-STARTPTS)*{k/30/(b-a):.5f},fps=30,")+"scale=1080:1720:flags=lanczos,unsharp=5:5:0.5"
    subprocess.run(["ffmpeg","-v","error","-y",*src,"-vf",vf,"-frames:v",str(k),"-an","-c:v","libx264","-crf","12","-preset","veryfast","-pix_fmt","yuv420p",o],check=True); return o
if __name__=="__main__":
    with ThreadPoolExecutor(4) as e: L=list(e.map(go,range(7)))
    open("work/gym/l.txt","w").write("".join(f"file '{p.split('/')[-1]}'\n" for p in L))
    subprocess.run("ffmpeg -v error -y -f concat -safe 0 -i work/gym/l.txt -c copy work/gym/montage.mp4".split(),check=True)
    print(subprocess.run("ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 work/gym/montage.mp4".split(),capture_output=True,text=True).stdout)
