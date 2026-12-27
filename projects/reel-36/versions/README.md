# Day 81, 5 fresh-visual versions (his brief, 2026-12-27; replaces trials/, use nothing from there)
Same script, voice cuts, captions, fonts and day bar as the original; new pictures, places and colours. Speeds: V1 1.00 red, V2 1.10 orange (him on top), V3 0.95 blue (pictures bigger), V4 1.15 green (him bigger, cards), V5 0.90 dark yellow (pictures behind him).
- Codex in the original: man/woman pair, bowl of dry chunks. Code: arrow, headline boxes, marker, NO CHANGE rows, labels. Stock clip from him: cooked soy bowl. Real: study screenshot, before/after, gym clips.
- Build V2: `python3 versions/work/gym_v2.py`, soy panel (crop 2380:2160 mirrored, 60 fps, see decisions below), `python3 versions/work/v2.py full`, `python3 versions/work/check.py versions/out/81_V2_1.10x.mp4 1.10`.
- soy.mp4: raw/soy.mp4, `crop=2380:2160:'max(0,665-206*t)':0,hflip,scale=1080:980,setpts=PTS*1.5,minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:vsbmc=1`, 317 frames.
- Status: V2 sent, WAIT for his yes, then V1, V3, V4, V5, each sent when ready. No posting, no paid tools.
