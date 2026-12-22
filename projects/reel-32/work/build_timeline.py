"""Timeline page for reel-32 (run from the repo root): python3 projects/reel-32/work/build_timeline.py <version> [preview url]
The shared builder plus: length 40.5 s (the stare meme runs past the last cut) and the search meta."""
import subprocess, sys
P = "projects/reel-32"; v = sys.argv[1]; pre = ["--preview", sys.argv[2]] if len(sys.argv) > 2 else []
subprocess.run(["python3", "tools/timeline/export_timeline.py", P, "--version", v, "--voice", "work/audio/iso.wav", "--title", "reel-32 fast metabolism myth"], check=True)
subprocess.run(["python3", "tools/timeline/build_page.py", P, *pre], check=True)
p = P + "/work/timeline/index.html"; s = open(p).read(); a = "SEG[SEG.length - 1].len : 0; };"; assert s.count(a) == 1
s = s.replace(a, a[:-3] + ' if (S.mode !== "live") LEN = Math.max(LEN, 40.5); };')
META = '<meta name="claude:search" content="A video editing timeline for one short vertical reel. It plays the latest render or a live cut, shows cuts, voice waveform, words and graphics as tracks, and lets the viewer trim cuts and pin notes at exact moments. Similar to a mobile multitrack editor.">'
open(p, "w").write(s.replace("</title>", "</title>\n" + META, 1))
