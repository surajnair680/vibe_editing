# Day 80 trial-reel versions (started 2026-12-27)
Same script, voice cuts and caption style as the posted reel; new places, colours and pictures. The original edit (`../work`, `../mg`) is untouched.
His brief: V1 1.00x red, V2 1.10x orange (him on top), V3 0.95x blue (graphics bigger), V4 1.15x green (him bigger, small cards), V5 0.90x dark yellow (pictures behind him).
Order: V2 first, wait for his yes, then the other four, each sent when ready. Nothing gets posted or scheduled from here.

Build one version (raw clips needed, see ../README.md for the base files and cut-outs):
`python3 versions/work/mattes.py k 4` (k 0..3), `sh versions/work/smooth.sh`, `python3 versions/work/v.py V2 panels`, `python3 versions/work/sound.py V2 1.10`,
`python3 versions/work/check_crop.py V2`, `sh versions/work/final.sh V2 80_V2_1.10x`, `python3 versions/work/qa.py V2 80_V2_1.10x`

Made with Codex in the original: nothing. New Codex pictures: `assets/codex/v2_plate.png` (prompt beside it).
Whole-body moments: posing clip 20.45 to 25.7 s. Squat clip: only 46.74-47.87, 51.02-52.2, 56.6-57.72, 61.58-62.84 (the phone cuts his head off whenever he stands up).

All in one go: `sh versions/work/all.sh V1:1.00 V3:0.95 V4:1.15 V5:0.90`; look at every scene change with `python3 versions/work/look.py 80_V1_1.00x out.jpg`.
Plates: `assets/codex/v1..v5_plate.png` with their prompts. All five files have no AI tags inside.

Head check: `verify_body.py 0..3 4` side by side, then `verify_report.py` (beard, hair and squat distances). Covers: `covers.py V1 1.6`. Phone speaker level: `mono.py`.

Status (2026-12-27): all five sent and scheduled in HyperProfile as trial reels (manual), 17:00 IST, captions in `captions/`, covers in `covers/`:
V2 28 Dec (id 6a83b296), V4 30 Dec (fda4cbe8), V3 1 Jan (eb532a22), V5 3 Jan (75935daa), V1 5 Jan (0f2d420b).
