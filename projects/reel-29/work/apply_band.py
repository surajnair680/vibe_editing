"""Final pass for reel-29: bulking series band (option A, his pick: video pushed down 200 px, bottom cut) over the
master, straight to the CRF 26 delivery file. python3 work/apply_band.py out/reel-29-master.mp4 out/reel-29-final.mp4"""
import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import band
src, outp = sys.argv[1:3]; W, H = 1080, 1920
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
    '-i', f'{P}/work/audio/mix.wav', '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '26', '-g', '30', '-keyint_min', '30', '-sc_threshold', '0',
    '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', outp], stdin=subprocess.PIPE)
n = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    enc.stdin.write(band.apply(np.frombuffer(b, np.uint8).reshape(H, W, 3)).tobytes()); n += 1
enc.stdin.close(); enc.wait(); print(outp, n, 'frames')
