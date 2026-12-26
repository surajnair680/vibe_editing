# reel-39: Christmas at home
His ask (2026-12-26): "Make a Christmas edit. Use or generate christmas theme music. No text."
Vertical 1080x1920, 30 fps, about 28 s, no text, no voice, cuts on the beat.
raw/: door, tree, crib, walk (his phone clips, not in git).

## v1 drafts (540x960)
Story: arrive at the door, walk in, big tree lights up when the full band enters, star, flowers, crib, a family smile on the last chord.
Two music options, ElevenLabs, same shots, each cut to its own beat grid: a = magical orchestral (Deck the Halls), b = cosy piano + drums (We Wish You a Merry Christmas).
Build: `python3 work/build.py a|b draft|final`. Phone sound off. Waiting for: music pick, OK on the smile shot, original of the long clip (his upload is 478x850).

## v2 (2026-12-26)
His notes: remove the lady at the end; make the video look higher quality / higher resolution (grade or anything else).
- Ends on the whole crib (shot `wide`), no people anywhere. v1 build kept as `work/build_v1.py`.
- Final pipeline per frame: motion-aligned noise averaging -> crop -> Real-ESRGAN general x4v3 (`work/sr.py`) -> down to 1080x1920 -> new grade (`grade()`).
- `door` clip is real 1080p, so it is cleaned and graded but not upscaled. Drafts have the grade but not the upscale.
- Compare: `work/before_after.py`. Resume a stopped render: run the same command again.
Waiting for: music pick A or B, OK on the look.
