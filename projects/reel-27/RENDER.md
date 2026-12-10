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

## Lateral raise card (41.07-52.3 s, beats B15-B18)
- `work/overlay.py`: his GIF (assets/overlay/lateral_raise.gif, logo painted out) in a white card top left, slides in
  on "lateral", fades before "Second". Bump `VER` after a look change: B15-B18 file keys include it.
- Behind him: `python3 work/fg_matte.py 1232 1568` (4 workers: start 1232..1235, step 4; ~8 min) writes
  work/matte/fg/<edit frame>.png (not committed). Person cut-out x depth nearness (Depth Anything V2) + near objects.

## Captions (cap-v1)
- `work/captions.py`: Kallaway kit typography (compose.Captions: Inter Bold 56, white, dark pill), red key word
  #FF4655. Phrase breaks and the red word (*marked*) are hand-set in `work/transcripts/voice_clean/phrases.txt`
  (first line = Salman, then the context line, then his voiceover). Words: Roman transcript aligned to Scribe
  (`words_roman.json`). Position: centre, except reaction (y 1580), context (330), under the card, flexing (300).
- Every beat's file key carries `captions.sig()`, so editing phrases.txt re-renders only the beats it touches.
  Reaction beats B1-B5 are id-named: render them by name after a caption change there.

## Timeline page
https://claude.ai/artifact/4CcuhZYr83sbxxgWiVEYo6 (private). `python3 work/beats.py timeline`,
`python3 ../../tools/timeline/export_timeline.py . --version <ver> --title reel-27`, `python3 ../../tools/timeline/build_page.py .`,
add the claude:search meta, publish work/timeline/index.html. Media urls in work/timeline/media.json.

## Meme cards and the struggling rep (his notes on list-v1)
- `work/memes.py`: his four images (assets/memes/) as rounded cards, no white border (v2), centred, caption under them.
- Struggling rep: raw/extra/struggle_rep.mp4 (his upload VID_20261102_185423_1.mp4, not in git), linked as
  raw/new/part33.mp4; clip 33 in work/broll.py from 0.8 s for 3.96 s (97.47-101.43), zoom 1.22 to drop the file's black bars.

## Music
`work/music.py`: his track assets/music/the_box_instrumental.mp3 (committed). Drop (17.06 s in the track) on the first
B-roll cut at 11.37 s, intro lifted 8 dB under the reaction, ducked from the dialogue to about 19 dB under while he
talks, 3 dB dip at 1.5-4 kHz, fade over the last second. Mixed in `beats.mix()` (stereo now); `beats.py join`.

## Series band
`work/band.py`: reel-25's paper band (BULKING SERIES / DAY 67) applied as the last pass in `beats.join` (ffmpeg filter:
crop the bottom 200 px, pad 200 px on top, overlay band + shadow; the join now re-encodes). Square video corners (his
note). Captions sit in content coordinates: screen y = content y + 200 (reaction 1450, flexing 1250).

## Final (2026-12-10)
`python3 work/beats.py render B1 B2 B3 B4 B5 --res 1080`, `render --res 1080`, `join --res 1080` (master crf 16,
186 MiB, ~30 min in all). Delivery: crf 26 preset slow, keyframe every second, AAC 256k from the mix WAV =
out/reel-27-final.mp4 (49.75 MiB), split at 56 s into part1 (25.4 MiB) and part2 (24.4 MiB), video only split with
-c copy, audio muxed per part from work/audio/reaction_mix.wav. Checked: decoded framemd5 of the joined parts equals
the full file (3286 frames), audio lag 0 ms in both parts, no black frames.
