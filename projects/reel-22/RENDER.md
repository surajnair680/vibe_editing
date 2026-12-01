# reel-22: rebuild steps
Raw parts (not in git, ask for them again): raw/ep1_part1.mp4, ep1_part2.mp4, ep1_part3.mp4 (36 / 36 / 20.1 s).
1. `python3 work/join.py` -> work/full.mp4, work/audio/full.wav, work/parts.json
2. Transcripts are committed (work/p1..p3/words.json, Scribe).
3. `python3 work/align_voice.py` (uses the committed assets/el/voice_isolated.mp3, never re-pay) -> work/audio/full_iso.wav
4. `python3 work/plan_cut.py` -> work/cut_plan.json
5. `python3 work/make_cut.py v1` -> out/reel-22-rough-v1.mp4 + -preview.mp4
6. Card frame sequences (not in git): rerun the make_seq.py lines logged in work/revisions.md (seq flex1, eat_hook, flex2,
   eat_dip, eat_s3, press, flex_now, me_par from work/broll/me_now_par.mp4 via ffmpeg -q:v 3).
7. Panel: `node ../../tools/seek_render.mjs mg/panel/index.html --size 1080x1920 --fps 30 --dur 65.5 --jpeg -o out/panel_vN.mp4`
   (check holds first: `python3 work/check_holds.py`), matte work/matte/cut_alpha.mp4 (vibe/matte.py in 3 chunks),
   then `python3 work/kal/compose.py work/kal/plan.json -o out/reel-22-draft-vN-full.mp4`.
8. Sound: `python3 work/sound/mix_sfx.py` (earshot sounds: `earshot make --sound <id>`, ids in the script), two-pass
   loudnorm -14 LUFS / -1 dBTP, mux with apad (never -shortest).
