"""Rough cut: hook 1 (rendered, with voice) + body picks in order, body silent until the voiceover."""
import sys,subprocess,os; sys.path.insert(0,os.path.dirname(__file__)); from body_picks import PICKS
P='/home/user/vibe_editing/projects/reel-25/'; T=P+'work/rough/'; os.makedirs(T,exist_ok=True)
def run(a): subprocess.run(a,check=True)
segs=[P+'out/hook1_video.mp4']
for i,(c,s,l,n) in enumerate(PICKS):
    o=T+f'{i:02d}_{c}.mp4'; segs.append(o)
    if os.path.exists(o): continue
    run(['ffmpeg','-v','error','-y','-ss',str(s),'-i',P+f'raw/{c}.mp4','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(l),
         '-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1','-map','0:v','-map','1:a',
         '-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000','-ac','2',o])
open(T+'list.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',T+'list.txt','-c:v','libx264','-crf','16','-preset','veryfast','-c:a','aac','-b:a','256k','-ar','48000','-ac','2',P+'out/reel-25_rough_v1.mp4'])
run(['ffmpeg','-v','error','-y','-i',P+'out/reel-25_rough_v1.mp4','-vf','scale=540:960','-c:v','libx264','-crf','24','-preset','veryfast','-c:a','aac','-b:a','160k',P+'out/reel-25_rough_v1_draft.mp4'])
print('ok')
