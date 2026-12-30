"""Final pass: top band over the whole reel. python3 apply_band.py <in.mp4> <mix.wav> <out.mp4> [--lo]"""
import sys, subprocess, numpy as np, cv2
sys.path.insert(0, '/home/user/vibe_editing/projects/reel-25/work'); import band
src, mix, outp = sys.argv[1:4]; lo = '--lo' in sys.argv; W, H = 1080, 1920; OW, OH = (540, 960) if lo else (W, H)
band.POP = float(sys.argv[sys.argv.index('--pop') + 1]) if '--pop' in sys.argv else None
MAXF = int(sys.argv[sys.argv.index('--frames') + 1]) if '--frames' in sys.argv else 10**9
SKIP = int(sys.argv[sys.argv.index('--skip') + 1]) if '--skip' in sys.argv else 0   # frames cut from the start
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'trim=start_frame={SKIP},setpts=PTS-STARTPTS', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', '30', '-i', '-', '-i', mix,
    '-c:v', 'libx264', '-crf', '24' if lo else '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k' if lo else '256k', '-shortest', outp], stdin=subprocess.PIPE)
i = 0
while i < MAXF:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    o = band.apply(np.frombuffer(b, np.uint8).reshape(H, W, 3), i / 30); i += 1
    if lo: o = cv2.resize(o, (OW, OH), interpolation=cv2.INTER_AREA)
    enc.stdin.write(o.tobytes())
enc.stdin.close(); enc.wait(); print(outp)
