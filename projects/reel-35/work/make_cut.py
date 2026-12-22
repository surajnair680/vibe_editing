"""Rough cut preview: python3 work/make_cut.py v1 -> out/reel-35-rough-v1.mp4 (720x1280). Sound is the raw mic WAV."""
import json,subprocess,sys,os,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
V=sys.argv[1]; S=json.load(open('work/cut_plan.json'))['segments']; os.makedirs('work/cut',exist_ok=True)
x,sr=sf.read('work/audio/take1.wav'); N=[round((g['src_out']-g['src_in'])*30) for g in S]
def piece(k):
    f=f'work/cut/p{k:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f"{S[k]['src_in']:.4f}",'-i','raw/take1.mp4','-an','-vf','setpts=PTS-STARTPTS,fps=30,setsar=1,format=yuv420p','-frames:v',str(N[k]),'-c:v','libx264','-crf','14','-preset','veryfast',f],check=True)
    n=int(subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip(',\n')); assert n==N[k],(k,n,N[k])
with ThreadPoolExecutor(4) as p: list(p.map(piece,range(len(S))))
A=[]
for g,n in zip(S,N):
    a=round(g['src_in']*sr); s=x[a:a+n*sr//30].copy(); r=np.linspace(0,1,240); s[:240]*=r; s[-240:]*=r[::-1]; A.append(s)
sf.write('work/cut/voice.wav',np.concatenate(A),sr)
open('work/cut/list.txt','w').write(''.join(f"file 'p{k:02d}.mp4'\n" for k in range(len(S))))
o=f'out/reel-35-rough-{V}.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','work/cut/list.txt','-i','work/cut/voice.wav','-c:v','libx264','-crf','24','-preset','fast','-g','30','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',o],check=True)
print(o,sum(N),'frames',os.path.getsize(o)/2**20,'MiB')
# near-lossless picture for the compositor: same frames as the approved cut, constant 30 fps (take1 itself is VFR, never index it by fps)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','work/cut/list.txt','-an','-c:v','libx264','-crf','8','-preset','veryfast','-g','15','-bf','0','-pix_fmt','yuv420p','work/cut/him.mp4'],check=True)
