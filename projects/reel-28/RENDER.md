# reel-28: Day 73 belt squat (270kg x 5)

Timeline page: https://claude.ai/artifact/EKFgKd49JntejY6jCviXNS (version v3)

Raw (not in git, upload again if the session resets): the Day 73 clip (74.6 s, 720x1280, 30 fps) as raw/day73.mp4.

Edit (40.0 s, 1080x1920, 30 fps), source times in work/build/plan.json:
- c01 src 9.367-14.367 (weights 1.25 s, walk in, hook belt), c02 src 26.3-28.8 (stand up with the weight),
  c03 src 39.667-72.167 (set, 5 reps, rack, walk out).
- Music: assets/music/sukuna_devious_guitar_remix.mp3 from 30.055 s, 96 BPM, bar 2.5 s. Every cut on a bar line,
  "Domain expansion" at 3.3 s, "Malevolent Shrine" at 7.5 s, drop on the first rep at 10.00 s. 1 s fade out. Gym sound muted.
- Poster (assets/panel.jpg, 424x471 at x 80, y 194) sits BEHIND him and the machine handle: MediaPipe person matte per
  frame + handle mask (handle2.py: rest pose traced on ref_end.png, loaded pose traced separately, lift/rack tracked
  with track.py -> htrack.npy). Text (Saira Extra Condensed 500, white, 7 px red #E0161B stroke) on top.

Rebuild (inside work/build, with the scratch files cut1080.mp4 / music.wav made by build.py and comp.py):
1. cut1080.mp4: the three pieces at 1080x1920 (see comp step in session; build.py makes the drafts).
2. python3 comp.py video comp_v3.mp4  (about 6 min)
3. mux music: ffmpeg -i comp_v3.mp4 -ss 30.055 -t 40 -i music.wav ... afade out at 39 s for 1 s.

## Final (v4, 2026-12-16)
comp.py video -> comp_v4.mp4, then music.wav from 30.055 s for 40 s with a 1 s fade out at 39 s, two-pass x264
5500k (preset slow, bt709) + AAC 256k -> day73-final.mp4 (27.5 MiB, 1200 frames, audio offset 0 ms, no black frames).
