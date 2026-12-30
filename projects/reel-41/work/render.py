"""python3 work/render.py draft|final   draft = 720x1280 -> out/draft.mp4, final = 1080x1920 -> out/master.mp4 (sound: work/audio/mix.wav from mix.py)"""
import sys,os,cv2,subprocess,numpy as np,multiprocessing as mp
sys.path.insert(0,"work"); import scene as S
def cache(j):                            # skin mask per frame, averaged over 5 frames
    import hdr_body as H
    s,a,b=j; g=lambda i: cv2.imread(f"work/frames/{s}/{min(max(i,1),600):04d}.jpg"); F={i:g(i) for i in range(a-2,b+2)}; M={i:H.mask(F[i]) for i in F}; z=S.ZOOM[s]
    for i in range(a,b):
        f=H.mix(F[i],np.mean([M[k] for k in range(i-2,i+3)],0),1.0); h,w=f.shape[:2]; f=f[h-round(h/z):,w-round(w/z):]
        cv2.imwrite(f"work/frames/{s}h/tmp{i:04d}.png",f,[16,1]); os.replace(f"work/frames/{s}h/tmp{i:04d}.png",f"work/frames/{s}h/{i:04d}.png")
def part(j):
    k,a,b,W=j; p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{W*16//9} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -crf {21 if W<1080 else 15} -preset {"veryfast" if W<1080 else "medium"} -g 30 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 out/p{k}.mp4".split(),stdin=subprocess.PIPE)
    for n in range(a,b):
        f=S.frame(n); p.stdin.write((f if W==1080 else cv2.resize(f,(W,W*16//9),interpolation=cv2.INTER_AREA)).tobytes())
    p.stdin.close(); assert p.wait()==0
if __name__=="__main__":
    W=720 if sys.argv[1]=="draft" else 1080; out="out/draft.mp4" if W==720 else "out/master.mp4"; J=[]
    for s in "ab":
        os.makedirs(f"work/frames/{s}h",exist_ok=True); a=S.R[s]["start"]-S.LEAD; b=a+S.N
        need=[i for i in range(a,b) if not os.path.exists(f"work/frames/{s}h/{i:04d}.png")]
        J+=[(s,i,min(i+45,b)) for i in range(a,b,45) if any(i<=q<i+45 for q in need)]
    with mp.get_context("spawn").Pool(4) as p:
        p.map(cache,J,chunksize=1); c=[round(S.N*i/4) for i in range(5)]; p.map(part,[(k,c[k],c[k+1],W) for k in range(4)],chunksize=1)
    open("out/list.txt","w").write("".join(f"file p{k}.mp4\n" for k in range(4)))
    subprocess.run(f"ffmpeg -v error -y -f concat -safe 0 -i out/list.txt -i work/audio/mix.wav -map 0:v -map 1:a -t {S.N/30} -c:v copy -c:a aac -b:a 256k -movflags +faststart {out}".split(),check=True)
