"""Whole reel from its three pieces (rendered in parallel), 1215 frames = 40.5 s:
  0-22.30 comp.py | 22.30-39.03 compose.py + kw_plan.json (four parts) | 39.03-40.50 the stare
  python3 work/assemble.py draft out/x.mp4   (720p)      python3 work/assemble.py final out/x.mp4   (1080p, crf 14)
Voice: work/audio/rough.wav, silence after the last word."""
import subprocess, sys
draft = sys.argv[1] == "draft"; out = sys.argv[2]; K = "../../.claude/skills/edit-like-kallawaymarketing/kit/compose.py"
N1, NK, N = 669, 502, 1215; B = [0, 132, 264, 384, NK]
crf = "16" if draft else "12"
run = [] if "--keep-a" in sys.argv else [["python3", "work/comp/comp.py", "draft" if draft else "render", "out/_a.mp4", str(N1)]]   # --keep-a: reuse the opening
run += [["python3", K, "kw_plan.json", "-o", f"out/_b{i + 1}.mp4", "--start", str(s / 30), "--end", str(e / 30), "--crf", crf]
        for i, (s, e) in enumerate(zip(B, B[1:]))]
P = [subprocess.Popen(c, stderr=subprocess.DEVNULL) for c in run]
assert not any([p.wait() for p in P])
sz = "720:1280" if draft else "1080:1920"
f = ";".join(f"[{i}:v]scale={sz}:flags=lanczos,setsar=1,fps=30,format=yuv420p[v{i}]" for i in range(6))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "out/_a.mp4", *sum([["-i", f"out/_b{i}.mp4"] for i in (1, 2, 3, 4)], []), "-loop", "1", "-framerate", "30",
    "-t", str((N - N1 - NK) / 30), "-i", "work/stare_full.png", "-i", "work/audio/rough.wav", "-filter_complex",
    f + ";[v0][v1][v2][v3][v4][v5]concat=n=6:v=1:a=0[v];[6:a]apad[a]", "-map", "[v]", "-map", "[a]", "-frames:v", str(N), "-t", str(N / 30),
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "23" if draft else "14", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
