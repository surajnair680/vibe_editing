"""Wrap work/timeline/index.html as a full document (doctype, viewport, search note) for the artifact server."""
p = "work/timeline/index.html"; h = open(p).read()
if not h.lower().startswith("<!doctype"):
    t = "</title>"; assert t in h
    h = h.replace(t, t + '\n<meta name="claude:search" content="Video editing timeline for reel-36, a talking-head reel about soy chunks. Plays the current rough cut and a live version of the cuts, shows cuts, voice waveform and words as tracks, and lets the editor trim, delete and pin notes. Dark multitrack editor, like a small web video editor.">', 1)
    h = '<!DOCTYPE html>\n<html lang="en">\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n' + h
    open(p, "w").write(h)
print(h[:120])
