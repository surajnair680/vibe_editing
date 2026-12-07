"""reel-26 rough cut: one ffmpeg input per piece, audio cut from WAV decoded from the start."""
import subprocess, os, sys, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
from cut_plan import CUTS
FPS, SR = 30, 48000
W, H = (int(x) for x in (sys.argv[1] if len(sys.argv) > 1 else "1080x1920").split("x"))
os.makedirs("work/pieces", exist_ok=True); os.makedirs("work/audio", exist_ok=True)
def run(c): subprocess.run(c, check=True)
vids, auds = [], []
for i, (c, a, b, s, _) in enumerate(CUTS):
    wav = f"work/audio/clip{c}.wav"
    if not os.path.exists(wav):
        run(["ffmpeg","-v","error","-y","-i",f"raw/clip{c}.mp4","-vn","-ac","2","-ar",str(SR),wav])
    n = round((b - a) / s * FPS)
    out = f"work/pieces/p{i:02d}_{W}.mp4"
    run(["ffmpeg","-v","error","-y","-ss",f"{a}","-t",f"{b-a+0.5}","-i",f"raw/clip{c}.mp4","-an",
         "-vf",f"setpts=(PTS-STARTPTS)/{s},fps={FPS},scale={W}:{H}:flags=lanczos,format=yuv420p",
         "-frames:v",str(n),"-c:v","libx264","-crf","16" if W>=1080 else "22","-preset","veryfast",out])
    vids.append(out)
    x, sr = sf.read(wav, always_2d=True)
    seg = x[int(a*SR):int(b*SR)]
    if s != 1.0:
        tmp = f"work/audio/_seg{i}.wav"; sf.write(tmp, seg, SR)
        run(["ffmpeg","-v","error","-y","-i",tmp,"-af",f"atempo={s}",f"work/audio/_seg{i}s.wav"])
        seg, _ = sf.read(f"work/audio/_seg{i}s.wav", always_2d=True)
    L = round(n / FPS * SR); seg = np.pad(seg, ((0, max(0, L-len(seg))), (0, 0)))[:L]
    f = int(0.03*SR); ramp = np.linspace(0, 1, f)[:, None]
    seg[:f] *= ramp; seg[-f:] *= ramp[::-1]
    auds.append(seg)
XF = 4  # frames of blend at every cut
xs = XF / FPS; xa = round(xs * SR)
mix = auds[0]
for seg in auds[1:]:
    r = np.linspace(0, 1, xa)[:, None]
    mix = np.concatenate([mix[:-xa], mix[-xa:] * (1 - r) + seg[:xa] * r, seg[xa:]])
sf.write("work/audio/natural_mix.wav", mix, SR)
lens = [round((b - a) / s * FPS) for (c, a, b, s, _) in CUTS]
args, chain, last, off = [], [], "0:v", 0
for v in vids: args += ["-i", v]
for k in range(1, len(vids)):
    off += lens[k - 1] - XF
    lab = f"v{k}"
    chain.append(f"[{last}][{k}:v]xfade=transition=fade:duration={xs:.4f}:offset={off/FPS:.4f}[{lab}]")
    last = lab
out = f"out/rough_{W}.mp4"
run(["ffmpeg","-v","error","-y",*args,"-i","work/audio/natural_mix.wav","-filter_complex",";".join(chain),
     "-map",f"[{last}]","-map",f"{len(vids)}:a","-c:v","libx264","-crf","16" if W>=1080 else "22","-preset","veryfast",
     "-pix_fmt","yuv420p","-r",str(FPS),"-c:a","aac","-b:a","192k",out])
print(out, len(mix)/SR)
