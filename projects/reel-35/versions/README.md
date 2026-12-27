# Day 80 trial-reel versions (started 2026-12-27)
Same script, voice cuts and caption style as the posted reel; new places, colours and pictures. The original edit (`../work`, `../mg`) is untouched.
His brief: V1 1.00x red, V2 1.10x orange (him on top), V3 0.95x blue (graphics bigger), V4 1.15x green (him bigger, small cards), V5 0.90x dark yellow (pictures behind him).
Order: V2 first, wait for his yes, then the other four, each sent when ready. Nothing gets posted or scheduled from here.

Build one version (raw clips needed, see ../README.md for the base files and cut-outs):
`python3 versions/work/mattes.py k 4` (k 0..3), `sh versions/work/smooth.sh`, `python3 versions/work/v.py V2 panels`, `python3 versions/work/sound.py V2 1.10`,
`python3 versions/work/check_crop.py V2`, `sh versions/work/final.sh V2 80_V2_1.10x`, `python3 versions/work/qa.py V2 80_V2_1.10x`

Made with Codex in the original: nothing. New Codex pictures: `assets/codex/v2_plate.png` (prompt beside it).
Whole-body moments: posing clip 20.45 to 25.7 s. Squat clip: only 46.74-47.87, 51.02-52.2, 56.6-57.72, 61.58-62.84 (the phone cuts his head off whenever he stands up).

Status: V2 sent for his yes.
