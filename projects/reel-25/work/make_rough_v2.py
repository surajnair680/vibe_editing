"""Rough cut v2: hook 1 + body picks (order as sent) with the body voiceover.
Voice: voice v2 0-11.4 (hook 1, already in hook1_video) then voice v2 29.05-end (body) placed at 11.4.
Each pick is shortened by the same factor so the pictures end 0.6 s after the last word."""
import sys,subprocess,os,json; sys.path.insert(0,os.path.dirname(__file__)); from body_picks import PICKS
P='/home/user/vibe_editing/projects/reel-25/'; T=P+'work/rough/'; os.makedirs(T,exist_ok=True)
FPS=30; HOOK=11.4; B0,B1=29.05,102.77; TAIL=0.6
def run(a): subprocess.run(a,check=True)
target=(B1-B0)+TAIL; k=target/sum(p[2] for p in PICKS)
frames=[round(l*k*FPS) for _,_,l,_ in PICKS]
frames[-1]+=round(target*FPS)-sum(frames)          # exact total
segs=[P+'out/hook1_video.mp4']; log=[]; t=HOOK
for (c,s,l,n),nf in zip(PICKS,frames):
    d=nf/FPS; ss=s+(l-d)/2                        # keep the middle of the pick
    o=T+f'{c}_{ss:.2f}_{nf}.mp4'; segs.append(o); log.append(dict(clip=c,src=round(ss,2),len=round(d,3),at=round(t,3),note=n)); t+=d
    if os.path.exists(o): continue
    run(['ffmpeg','-v','error','-y','-ss',f'{ss:.3f}','-i',P+f'raw/{c}.mp4','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-frames:v',str(nf),
         '-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1','-map','0:v','-map','1:a','-shortest',
         '-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','1',o])
json.dump(log,open(P+'work/rough_v2_timeline.json','w'),indent=1)
open(T+'list2.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',T+'list2.txt','-an','-c:v','copy',T+'video_v2.mp4'])
# voice track (sample accurate from the WAV)
run(['ffmpeg','-v','error','-y','-i',P+'out/reel-25_voice_v2.wav','-filter_complex',
     f"[0]atrim=0:{HOOK},asetpts=N/SR/TB[a];[0]atrim={B0}:{B1},asetpts=N/SR/TB,afade=t=in:d=0.01[b];[a][b]concat=n=2:v=0:a=1,apad=whole_dur={HOOK+target}",
     '-ar','48000',P+'out/reel-25_rough_v2_mix.wav'])
run(['ffmpeg','-v','error','-y','-i',T+'video_v2.mp4','-i',P+'out/reel-25_rough_v2_mix.wav','-c:v','copy','-c:a','aac','-b:a','256k','-shortest',P+'out/reel-25_rough_v2.mp4'])
run(['ffmpeg','-v','error','-y','-i',P+'out/reel-25_rough_v2.mp4','-vf','scale=540:960','-c:v','libx264','-crf','24','-preset','veryfast','-c:a','aac','-b:a','160k',P+'out/reel-25_rough_v2_draft.mp4'])
print('ok',HOOK+target)
