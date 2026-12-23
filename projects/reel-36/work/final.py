"""Full-size final (needs work/final/base.mp4 from make_base.py). python3 work/final.py [part of 4] ; join with work/final.sh"""
import os,sys,subprocess; os.environ['FULL']='1'; sys.path.insert(0,'work'); import render as R
i=int(sys.argv[1]); a,b=round(R.N*i/4),round(R.N*(i+1)/4)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 12 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv work/final/p{i}.mp4'.split(),stdin=subprocess.PIPE)
for f in range(a,b): p.stdin.write(R.frame(f).tobytes())
p.stdin.close(); sys.exit(p.wait())
