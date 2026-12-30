"""Files for Arrange on the timeline page: clean clips side by side (strip.mp4, edit time), paper, fonts, arrange.json.  python3 work/arrange.py"""
import sys,json,shutil,subprocess,cv2,numpy as np; sys.path.insert(0,"work"); import scene as S
D="work/timeline/"; W,H=540,960
if "strip" in sys.argv:            # only when the clips change
  p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {2*W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 24 -g 10 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart {D}strip.mp4".split(),stdin=subprocess.PIPE)
  for n in range(S.N):
    f=np.hstack([S.clip(s,n,W) for s in "ab"]); p.stdin.write(f.tobytes())
    if n==0: cv2.imwrite(D+"strip.jpg",f,[1,88])
  p.stdin.close(); assert p.wait()==0
subprocess.run(f"ffmpeg -v error -y -i {D}strip.mp4 -i work/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart {D}strip_sound.mp4".split(),check=True)   # upload this one
cv2.imwrite(D+"bg.jpg",cv2.imread("work/bg.png"),[1,90])
for f in [f"inter-{w}.woff" for w in (600,700,800,900)]: shutil.copy("work/editor/site/"+f,D+f)
json.dump(dict(layout=json.load(open("work/layout.json")),counters={s:[round(S.ev(s,k)/30,4) for k in range(len(S.R[s]["lockouts"]))] for s in "ab"},accentAfter=dict(b=3),
  clips=dict(clip_a=[0,0,.5,1],clip_b=[.5,0,.5,1]),paper="bg.jpg",poster="strip.jpg",sound=True,newText=dict(color="#ffffff",sh=1)),open(D+"arrange.json","w"),indent=1)
