# reel-31 render notes
Raw (not in git, ask the user again if lost): raw/flex.mp4 = VID20261218115334.mp4 (maroon tee flex), raw/train.mp4 = VID20261218194328.mp4 (wrist curls).
1. Audio: `ffmpeg -i raw/<c>.mp4 -vn -ar 48000 -ac 2 work/audio/<c>_48k.wav` for flex and train.
2. Cut: `python3 work/make_cut.py --preview` (540x960) or without the flag (720x1280). Cut list lives in CUTS in that file.
3. Timeline: `python3 work/plan_timeline.py`, then tools/timeline export / make_proxy / build_page.
Timeline page: https://claude.ai/artifact/RUPUoabEyYkQ3MPnFoyfct (slug c62e4355-eb55-4033-8365-bcdb30f24819)
4. HDR: `python3 work/hdr.py out/reel-31-rough-v4.mp4 out/reel-31-v5-hdr.mp4` (strength 1.0, approved from stills 2026-12-19).
5. Full build (HDR + 1080x1920 + text): `python3 work/build.py out/reel-31-rough-v4.mp4 out/reel-31-v6-master.mp4`, delivery `-crf 20 -preset slow -g 30` (28.7 MiB).
6. Music: `python3 work/mix.py out/reel-31-v7-master-nomusic.mp4 out/reel-31-v7-master.mp4` (song from 11.32 s, drop 19.72 s on edit 8.4, -14 LUFS). Cuts retimed in make_cut.py (v7). Delivery crf 20 = 28.5 MiB.
