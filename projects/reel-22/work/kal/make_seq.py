"""Turn one of his clips into a frame sequence for the panel page (seek_render cannot seek <video> reliably).
    python3 work/kal/make_seq.py raw/hook_you.mp4 hook_you --w 920 --h 1400 [--y 0.13] [--x 0.5] [--start 0]
Writes mg/panel/seq/<name>/0001.jpg ... cropped to the card's shape (w:h), centred on --x, top at --y of the
spare height. The page draws it with <canvas data-seq="seq/<name>/,N,30,t0">. Frames are not committed (gitignore);
rerun this from raw/ to rebuild."""
import argparse, subprocess, os, glob
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("name")
ap.add_argument("--w", type=int, default=920); ap.add_argument("--h", type=int, default=1400)
ap.add_argument("--x", type=float, default=0.5); ap.add_argument("--y", type=float, default=0.5)
ap.add_argument("--start", type=float, default=0); ap.add_argument("--dur", type=float)
ap.add_argument("--out", default="mg/panel/seq", help="the page's seq folder (run from the project root)")
ap.add_argument("--ch", type=float, help="tight crop: crop height as a fraction of the frame height")
ap.add_argument("--cx", type=float, default=0.5); ap.add_argument("--cy", type=float, default=0.5)
a = ap.parse_args()
out = f"{a.out}/{a.name}"; os.makedirs(out, exist_ok=True)
for f in glob.glob(out + "/*.jpg"): os.remove(f)
r = a.w / a.h
if a.ch:   # tight crop around the subject (he should fill the card)
    vf = (f"crop='ih*{a.ch}*{r}':'ih*{a.ch}':'max(0,min(iw-ow,iw*{a.cx}-ow/2))':'max(0,min(ih-oh,ih*{a.cy}-oh/2))',"
          f"scale={a.w}:{a.h}:flags=lanczos,fps=30")
else:
  vf = (f"crop='if(gt(iw/ih,{r}),ih*{r},iw)':'if(gt(iw/ih,{r}),ih,iw/{r})':"
      f"'(iw-ow)*{a.x}':'(ih-oh)*{a.y}',scale={a.w}:{a.h},fps=30")
cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(a.start), "-i", a.src] + (["-t", str(a.dur)] if a.dur else []) + \
      ["-vf", vf, "-q:v", "3", out + "/%04d.jpg"]
subprocess.run(cmd, check=True)
print(out, len(glob.glob(out + "/*.jpg")), "frames")
