# reel-27 render notes

## Reaction part (0-10 s), rendered beat by beat
- `scene.py`: layout (Salman card top right behind him, cut-out, hook box), `EDIT` list with the measured sync
  (his video starts at react1 9.34 s = frame 280; react2 frame 0 = his 2.66 s; found by envelope correlation of his
  audio bleeding into the reaction mic).
- Mattes: `python3 work/matte.py raw/<clip>.mp4 work/matte/<clip> <times>` (not committed, rebuilt in ~15 min on 4 workers).
- Beats B1-B4 in `work/beats.py`. A note on one beat: `python3 work/beats.py render B3` then `python3 work/beats.py join`.
  Only that beat's file changes; the others are reused. Hook box and card span beats: changing them re-renders every beat.
- Low res `--res 540` for drafts, `--res 1080` for the final.

## Voiceover part (11.37-109.53 s), one beat per B-roll clip
- `work/broll.py`: `BROLL` = (clip, source in-point, length) in vlog order; the last clip is cut to end with the voice.
- Beats B6-B33 come from `broll.plan()`. Each file is named by its content (`out/beats/V<clip>_<inframe>_<n>[_crop]_<res>.mp4`),
  so a beat that only moves in time is reused. `python3 work/beats.py render` renders only missing files (4 workers,
  ~80 s for all 28 at 540); `render B12` forces that beat. Then `join` (picture + mix with the voice from 11.367 s) writes
  out/edit_<res>.mp4.
- Words track: `work/roman.py` romanises Scribe's Devanagari words roughly (timeline only, not captions).

## Timeline page
https://claude.ai/artifact/4CcuhZYr83sbxxgWiVEYo6 (private). `python3 work/beats.py timeline`,
`python3 ../../tools/timeline/export_timeline.py . --version <ver> --title reel-27`, `python3 ../../tools/timeline/build_page.py .`,
add the claude:search meta, publish work/timeline/index.html. Media urls in work/timeline/media.json.
