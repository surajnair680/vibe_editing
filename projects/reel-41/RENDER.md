# reel-41: Day 70 vs Day 84, machine shoulder press 95 kg (final 2026-12-30)
Files to ask him for again (not in git): `raw/dec14.mp4`, `raw/dec28.mp4`, `assets/bg/toji.jpg`, `assets/music/garou.m4a`.
1. Frames at 30 fps: `work/frames/a/%04d.jpg` from dec14 at 70 s, `work/frames/b/%04d.jpg` from dec28 at 36 s (600 each).
2. Background: `python3 work/bg.py 2.25 -196 -142 work/bg.png`. Layout: `work/layout.json` (made by `work/apply_v5.py`, editable in Arrange on the timeline page).
3. Song: decode to `work/audio/garou.wav` (48 kHz stereo), `python3 work/mix.py` (drop on rep 4 at 10.23 s).
4. `python3 work/render.py draft` or `final` (40 s, cached skin HDR), then `python3 work/arrange.py strip` and `python3 work/plan_timeline.py` for the page.
Timeline page: https://claude.ai/artifact/SV5pj9PNb28S2BZRMyo1ht
Final: 1080x1920, 30 fps, 534 frames, 25 MB, -14 LUFS.
