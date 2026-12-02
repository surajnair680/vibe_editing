"""Full reel: new bubble hook (0 to 18.9 s) + white/red main section + original sofa ending, then 1.1x.
usage: python3 work/render.py preview|final"""
import cv2, numpy as np, subprocess, sys
sys.path.insert(0,"work")
import bubble, recolor
mode=sys.argv[1] if len(sys.argv)>1 else "preview"
OW,OH=(540,960) if mode=="preview" else (1080,1920)
HOOK_END=567; MAIN_END=1766           # frame numbers of the cuts in the original (18.9 s, 58.867 s)
OFFF=58                               # his reaction leads her clip by 58 frames
SPEED=1.1
orig=cv2.VideoCapture("raw/original.mp4"); her=cv2.VideoCapture("raw/video-7007.mp4"); me=cv2.VideoCapture("raw/grandma-part1.mp4")
for _ in range(OFFF): me.read()
tmp=f"work/{mode}_video.mp4"
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{OW}x{OH}","-r","30","-i","-",
    "-c:v","libx264","-crf","14" if mode=="final" else "23","-preset","veryfast","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
i=0
while True:
    ok,fo=orig.read()
    if not ok: break
    if i<HOOK_END:
        ok1,fh=her.read(); ok2,fm=me.read()
        if not ok1: fh=last_h
        last_h=fh
        out=bubble.compose_f(fh,fm,f"{i+OFFF:05d}")
    elif i<MAIN_END: out=recolor.recolor(fo)
    else: out=fo
    enc.stdin.write(cv2.resize(out,(OW,OH),interpolation=cv2.INTER_AREA).tobytes()); i+=1
    if i%100==0: print(i,flush=True)
enc.stdin.close(); enc.wait()
final=f"out/reel-23-{mode}.mp4"
subprocess.run(["ffmpeg","-v","error","-y","-i",tmp,"-i","raw/original.mp4","-map","0:v","-map","1:a",
    "-filter:v",f"setpts=PTS/{SPEED}","-r","30","-filter:a",f"atempo={SPEED}",
    "-c:v","libx264","-crf","20" if mode=="final" else "26","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest",final],check=True)
print("done",final)
