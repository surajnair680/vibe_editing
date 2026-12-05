"""v8: snap every body cut to the GRAILED beat grid (quarter notes, 137.06 BPM, drop 1 on the hook's vest cut at 7.8 s).
Clip source starts stay; lengths change by at most half a beat. Rebuilds work/rough/video_v2.mp4 and the timeline."""
import json, subprocess, os
P = '/home/user/vibe_editing/projects/reel-25/'; R = P + 'work/rough/'; FPS = 30
BEAT = 45.09 / 206 * 2; G0 = 7.8; END = 85.72
tl = json.load(open(P + 'work/rough_v2_timeline.json'))
cuts = [x['at'] for x in tl[1:]]
snap = lambda t: G0 + round((t - G0) / BEAT) * BEAT
new = [11.4] + [round(snap(t) * FPS) / FPS for t in cuts] + [END]
segs = [P + 'out/hook1_video.mp4']
for i, x in enumerate(tl):
    nf = round((new[i + 1] - new[i]) * FPS); x['at'] = round(new[i], 3); x['len'] = round(nf / FPS, 3)
    o = R + f"{x['clip']}_{x['src']:.2f}_{nf}.mp4"; segs.append(o)
    if not os.path.exists(o):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{x['src']:.3f}", '-i', P + f"raw/{x['clip']}.mp4", '-frames:v', str(nf),
            '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1', '-an',
            '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', o], check=True)
    print(x['clip'], x['at'], x['len'])
json.dump(tl, open(P + 'work/rough_v3_timeline.json', 'w'), indent=1)
open(R + 'list3.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', R + 'list3.txt', '-an', '-c:v', 'copy', R + 'video_v3.mp4'], check=True)
