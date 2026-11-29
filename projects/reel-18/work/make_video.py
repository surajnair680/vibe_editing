# reel-18 v1: cut + 9:16 crop, no graphics or captions.
#   python3 work/make_video.py stills   -> out/stills/sheet.jpg (one frame every 2.5 s, labelled)
#   python3 work/make_video.py render   -> out/reel-18-v1.mp4
import sys, json, subprocess, os
sys.path.insert(0, "work"); from cuts import PIECES, CROP_W, CROP_X
SRC = "raw/source.mp4"
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
edl = json.load(open("work/edl.json")); total = sum(e - s for _, s, e in PIECES)
vf = lambda n: f"crop={CROP_W}:1080:{CROP_X[n]}:0,scale=1080:1920:flags=lanczos,setsar=1"

def at(t):
    for (n, s, e), x in zip(PIECES, edl):
        if x["edit_in"] <= t < x["edit_in"] + (e - s): return n, s + t - x["edit_in"]
    n, s, e = PIECES[-1]; return n, e - 0.04

def stills():
    os.makedirs("out/stills", exist_ok=True); files = []
    ts = [i * 2.5 for i in range(int(total / 2.5) + 1)]
    for t in ts:
        n, src = at(t); f = f"out/stills/t{t:05.1f}.jpg"
        lab = f"drawtext=fontfile='{FONT}':text='{t:.1f}s  {n}':x=30:y=30:fontsize=64:fontcolor=yellow:box=1:boxcolor=black@0.6"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{src:.3f}", "-i", SRC, "-frames:v", "1",
                        "-vf", vf(n) + "," + lab, "-q:v", "3", f], check=True); files.append(f)
    cols = 9; rows = (len(files) + cols - 1) // cols
    ins = sum([["-i", f] for f in files], [])
    lay = "|".join(f"{(i % cols) * 270}_{(i // cols) * 480}" for i in range(len(files)))
    sc = ";".join(f"[{i}]scale=270:480[s{i}]" for i in range(len(files)))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex",
                    sc + ";" + "".join(f"[s{i}]" for i in range(len(files))) +
                    f"xstack=inputs={len(files)}:layout={lay}:fill=black", "out/stills/sheet.jpg"], check=True)
    print(len(files), "stills")

def render(out="out/reel-18-v1.mp4"):
    ins, fc = [], []
    for i, (n, s, e) in enumerate(PIECES):
        ins += ["-ss", f"{s - 0.004:.4f}", "-t", f"{e - s + 0.2:.3f}", "-i", SRC]      # one input per piece
        fc.append(f"[{i}:v]{vf(n)},setpts=PTS-STARTPTS,trim=end_frame={round((e - s) * 30)}[v{i}]")
    fc.append("".join(f"[v{i}]" for i in range(len(PIECES))) + f"concat=n={len(PIECES)}:v=1:a=0[v]")
    ins += ["-i", "work/audio/cut.wav"]
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fc),
                    "-map", "[v]", "-map", f"{len(PIECES)}:a", "-c:v", "libx264", "-crf", "17", "-preset", "slow",
                    "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-r", "30", "-movflags", "+faststart", out], check=True)
    print("wrote", out)

{"stills": stills, "render": render}[sys.argv[1]]()
