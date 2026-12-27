"""Timeline page data for reel-38: python3 work/plan_timeline.py  -> cut_plan.json, parts.json, timeline_extra.json, timeline/proxy.mp4 (cropped like the edit, silent)"""
import sys, json, subprocess, cv2, numpy as np; sys.path.insert(0, 'work'); from build import SHOTS; from build_v1 import C, FPS
POSE = ['Rear triceps', 'Turn, arm comes forward', 'Most muscular (DROP)', 'Side chest', 'Side triceps', 'Arm flex, arms forward', 'Most muscular, facing camera']
nf = {}
for c in 'AB':
    v = cv2.VideoCapture(f'raw/{c}.mp4'); t = 0
    while v.grab(): t = v.get(cv2.CAP_PROP_POS_MSEC) / 1000
    nf[c] = int(t * 30)
off = {'A': 0.0, 'B': nf['A'] / 30}; L = (nf['A'] + nf['B']) / 30
seg = [dict(src_in=round(off[s[0]] + s[1], 4), src_out=round(off[s[0]] + s[1] + (C[i + 1] - C[i]) / FPS, 4), text=f'{POSE[i]} (clip {s[0]}, {s[1]:.2f} s)', edit_in=round(C[i] / FPS, 4)) for i, s in enumerate(SHOTS)]
json.dump(dict(fps=30, length=C[-1] / FPS, segments=seg), open('work/cut_plan.json', 'w'), indent=1)
json.dump(dict(parts=['raw/A.mp4', 'raw/B.mp4'], offsets=[0.0, off['B']], length=L), open('work/parts.json', 'w'), indent=1)
it = lambda i, l, a, b, d: dict(id=i, label=l, start=round(a, 3), end=round(b, 3), anchor='edit', detail=d); E = C[-1] / FPS; D = C[2] / FPS
snaps = [round((60.92 - 53.63) + k * 1.2125, 3) for k in range(-6, 7)]
json.dump(dict(tracks=[
  dict(id='grade', label='HDR', items=[it('g1', 'HDR on muscles', 0, E, 'arms full strength, face 40 %, shirt 30 %, gym untouched')]),
  dict(id='music', label='Music', items=[it('m1', 'Killshot, build-up (song 0:53.6)', 0, D, 'bass cuts out at about 2.7 s'), it('m2', 'DROP, first chorus (song 0:57.9)', D, E, 'ends on a beat at song 1:09.4, so it loops')]),
  dict(id='beats', label='Beats', items=[it(f'b{k}', 'beat', max(0, t), min(E, max(0, t) + .12), 'strong beat; cuts look best here') for k, t in enumerate(snaps) if t < E - .05])]),
  open('work/timeline_extra.json', 'w'), indent=1)
W, Hh = 360, 640
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{Hh}', '-r', '30', '-i', '-', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '29',
  '-g', '15', '-keyint_min', '15', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '32k', '-movflags', '+faststart', 'work/timeline/proxy.mp4'], stdin=subprocess.PIPE)
for c in 'AB':
    v = cv2.VideoCapture(f'raw/{c}.mp4'); S = [(s[1], s[1] + (C[i + 1] - C[i]) / FPS, s[2:]) for i, s in enumerate(SHOTS) if s[0] == c]; ok, f = v.read(); nx = v.read(); tn = v.get(cv2.CAP_PROP_POS_MSEC) / 1000
    for k in range(nf[c]):
        t = k / 30
        while nx[0] and tn <= t + 1 / 60: f = nx[1]; nx = v.read(); tn = v.get(cv2.CAP_PROP_POS_MSEC) / 1000
        x, y, w = min(S, key=lambda q: max(q[0] - t, t - q[1], 0))[2]; h = min(720 - y, w * 16 // 9)       # crop of the nearest shot of this clip
        p.stdin.write(cv2.resize(f[y:y + h, x:x + w], (W, Hh), interpolation=cv2.INTER_AREA).tobytes())
p.stdin.close(); p.wait()
