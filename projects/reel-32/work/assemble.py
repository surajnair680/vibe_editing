"""Whole reel from its three pieces (rendered in parallel), 1200 frames = 40.0 s:
  0-22.30 comp.py | 22.30-40.00 compose.py + kw_plan.json (four parts; his last frame holds from 39.3)
  python3 work/assemble.py draft out/x.mp4   (720p)      python3 work/assemble.py final out/x.mp4   (1080p, crf 14)
Voice: work/audio/rough.wav, silence after the last word."""
import subprocess, sys
draft = sys.argv[1] == "draft"; out = sys.argv[2]; K = "../../.claude/skills/edit-like-kallawaymarketing/kit/compose.py"
N1, NK, N = 669, 531, 1200; B = [0, 132, 264, 399, NK]
crf = "16" if draft else "12"
run = [["python3", "work/comp/comp.py", "draft" if draft else "render", "out/_a.mp4", str(N1)]]
run += [["python3", K, "kw_plan.json", "-o", f"out/_b{i + 1}.mp4", "--start", str(s / 30), "--end", str(e / 30), "--crf", crf]
        for i, (s, e) in enumerate(zip(B, B[1:]))]
# --only a,b1,b4: re-render just those pieces and reuse the others (same draft / final mode only)
if "--only" in sys.argv: run = [r for n, r in zip(("a", "b1", "b2", "b3", "b4"), run) if n in sys.argv[sys.argv.index("--only") + 1].split(",")]
P = [subprocess.Popen(c, stderr=subprocess.DEVNULL) for c in run]
assert not any([p.wait() for p in P])
sz = "720:1280" if draft else "1080:1920"
f = ";".join(f"[{i}:v]scale={sz}:flags=lanczos,setsar=1,fps=30,format=yuv420p[v{i}]" for i in range(5))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/_a.mp4", *sum([["-i", f"out/_b{i}.mp4"] for i in (1, 2, 3, 4)], []), 
    "-i", "work/audio/rough.wav", "-i", "assets/img/band_78.png", "-filter_complex",
    f + f";[v0][v1][v2][v3][v4]concat=n=5:v=1:a=0[c];[6:v]scale={sz.split(':')[0]}:-1:flags=lanczos[bd];[c][bd]overlay=0:0:format=auto,format=yuv420p[v];[5:a]apad[a]", "-map", "[v]", "-map", "[a]", "-frames:v", str(N), "-t", str(N / 30),
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "23" if draft else "14", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
