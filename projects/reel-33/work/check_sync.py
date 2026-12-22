"""Strict picture check: every cut's first and last frames vs the source frame nearest in time (source decoded from
the start, passthrough timing). Prints the worst offset in ms between where the picture is and where it should be."""
import json, subprocess, numpy as np
pts = np.array([float(x) for x in subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries",
      "frame=pts_time","-of","csv=p=0","raw/take1.mp4"],capture_output=True,text=True).stdout.replace(",","").split()])
def dec(f, extra):
    r = subprocess.run(["ffmpeg","-v","error","-i",f]+extra+["-vf","scale=90:160","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1,160,90).astype(float)
src, cut = dec("raw/take1.mp4", ["-fps_mode","passthrough"]), dec("out/reel-33-rough-cut.mp4", [])
assert len(src) == len(pts), (len(src), len(pts))
worst = 0
for g in json.load(open("work/cut_plan.json"))["segments"]:
    for off in (0.1, g["src_out"]-g["src_in"]-0.1):   # source seconds into the piece
        sp = g.get("speed", 1.0); off = min(off / sp, (g["src_out"]-g["src_in"]) / sp - 0.1)
        ci = round((g["edit_in"]+off)*30); t = g["src_in"] + (ci/30 - g["edit_in"]) * sp
        si = int(np.argmin(np.abs(pts-t)))
        e = {k: np.abs(cut[ci]-src[si+k]).mean() for k in range(-2,3) if 0 <= si+k < len(src)}
        b = min(e, key=e.get); ms = (pts[si+b]-t)*1000; worst = max(worst, abs(ms))
        if abs(ms) > 20: print(f"edit {ci/30:.2f}: picture {ms:+.0f} ms")
print(f"worst picture offset {worst:.0f} ms (under 17 ms = nearest frame)")
