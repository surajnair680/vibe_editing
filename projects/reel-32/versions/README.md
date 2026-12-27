# Day 78, five trial reel versions
Same script, cuts and mix as the posted reel. Original edit is untouched. His brief (2026-12-27): V1 1.00x red, V2 1.10x orange, V3 0.95x blue, V4 1.15x green, V5 0.90x dark yellow. V2 first, then wait for his yes.
Needs `out/reel-32-rough.mp4`, `work/matte/kw_cut_hair_ext.mp4`, `work/audio/mix.wav` (see ../RENDER.md). From `projects/reel-32`:
1. `python3 versions/work/caps.py` (original captions -> data.js); men-talking frames: `ffmpeg -ss 0.6 -i assets/reactions/ohh-i-under.mp4 -t 3.6 -vf fps=20 -q:v 2 versions/assets/meme/%03d.jpg`
2. `python3 versions/work/cut_food.py v2` (Codex foods on flat blue -> cut-outs)
3. `python3 versions/work/check_crop.py v2`, `python3 versions/work/build.py v2 stills 0,2.5,...`
4. `python3 versions/work/build.py v2 final versions/out/78_V2_1.10x.mp4`, `python3 versions/work/verify.py <file> 1.1`

V2 has its own page (`v2/panel.html`). V1, V3, V4, V5 share `work/page.js`; each `vN/panel.html` holds only places, sizes, colours and shapes. Him: `him_v1..v5` in `work/build.py`. `work/resound.py` replaces the sound under a finished picture. `work/stills.sh vN` makes a scene overview.
Status 2026-12-27: V2 approved; V1, V3, V4, V5 sent, waiting for his answer. Nothing posted.

2026-12-27, final: sides next to him are plain edge colour now (never mirrored), loudness matched. Scheduled as manual trial reels at 17:00 India time: V2 Dec 29, V4 Dec 31, V3 Jan 2, V5 Jan 4, V1 Jan 6. Captions and covers: `post/`, covers made by `work/covers.py`, all renders: `work/final.sh`.
