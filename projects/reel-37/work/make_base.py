"""Near-lossless picture of the cut for the final (same frames as make_cut.py, crf 8, no sound) -> work/final/base.mp4. Four groups of pieces at once."""
import json, subprocess
from multiprocessing.pool import ThreadPool
S = json.load(open("work/cut_plan.json"))["segments"]
def group(j):
    ins, parts = [], []
    for i, s in enumerate(S[j[0]:j[1]]):
        sp = s.get("speed", 1.0); d = s["src_out"] - s["src_in"]
        ins += ["-ss", f"{s['src_in']:.5f}", "-t", f"{d + 0.5:.5f}", "-i", "raw/take1.mp4"]
        parts.append(f"[{i}:v]fps=30:start_time=0:round=near,trim=end_frame={round(d * 30)},setpts=(PTS-STARTPTS)/{sp},fps=30:round=near,trim=end_frame={round(d / sp * 30)},scale=1080:1920:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709,setsar=1,format=yuv420p[v{i}]")
    n = len(parts); fc = ";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]"
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "8", "-preset", "veryfast", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-g", "15", "-threads", "1", f"work/final/b{j[0]}.mp4"], check=True)
e = [round(len(S) * k / 4) for k in range(5)]; J = list(zip(e, e[1:]))
with ThreadPool(4) as p: p.map(group, J)
open("work/final/b.txt", "w").write("".join(f"file 'b{a}.mp4'\n" for a, _ in J))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "work/final/b.txt", "-c", "copy", "work/final/base.mp4"], check=True)
