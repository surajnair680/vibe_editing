# reel-35

Talking head with handheld mic, 2:44 raw (VID20261221165449.mp4), started 2026-12-21.

Rough cut v2 (45.1 s; v1 was 45.3 s, joke cut tightened, 14 pieces, cut and trim only, raw mic sound). Rebuild with raw/take1.mp4 in place:
`ffmpeg -i raw/take1.mp4 -vn -ac 1 -ar 48000 work/audio/take1.wav`, `python3 work/plan_cut.py`, `python3 work/make_cut.py v2`.
Timeline page: https://claude.ai/artifact/H2abRAnfqhX6ewRdoBZfGN
The "no difference" line stays by his choice; the study (Trommelen 2023, 100 g beat 25 g) is stated correctly in the caption.

## Draft with graphics (v3)
1. `python3 work/make_cut.py v2` (also writes `work/cut/him.mp4`, the picture the compositor uses)
2. `python3 work/words.py` (captions) and render the three panel ranges with `tools/seek_render.mjs` to
   `out/panel_04.93.mp4` (4.9333 to 9.2667), `out/panel_12.40.mp4` (12.4 to 21.1667), `out/panel_33.67.mp4` (33.6667 to 37.3)
3. `for k in 0 1 2 3; do OMP_NUM_THREADS=1 python3 work/comp.py mattes $k 4 & done; wait` (about 5 min)
4. `sh work/draft.sh out/reel-35-draft-v3.mp4 .5` (scale 1 for the full size), then `python3 work/qa.py`
5. `python3 work/make_extra.py`, then export and build the timeline page

## Sound (final = v8)
Voice: `assets/voice/voice_iso.mp3` (paid clean-up, never redo). Music: `assets/music/life-is-good-instrumental.mp3`. `python3 work/mix.py` writes `work/audio/mix.wav`;
check with `python3 work/mix_check.py <older music stem>`. Versions: v3 graphics, v4 "rule" instead of "myth", v5 text hook, v6 vocal song, v7 instrumental, v8 clean voice and louder beats.

## Final
`sh work/final.sh` (full-size master in work/final/), then x264 crf 26 preset slow, keyframe every second, AAC 256k from work/audio/mix.wav -> `out/reel-35-final.mp4`.
Cover: `assets/cover.jpg` (his own). Caption: `caption.txt`. Scheduled in HyperProfile for Fri 25 Dec 2026, 12:00 IST (moved from 24 Dec at his request) (id bc24061e-2b4f-4790-afb9-7ed7f18ed211).
