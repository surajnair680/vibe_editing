# reel-33 render notes
Raw: `raw/take1.mp4` (VID20261220171119.mp4, 3:10, 720x1280 rotated, 30 fps nominal, uneven frame timing). Not in git: ask him to upload it again.
1. `python3 ../../tools/transcribe_elevenlabs.py raw/take1.mp4 -o work/words.json` (already done, committed)
2. Voice: `assets/audio/take1_isolated.mp3` (ElevenLabs isolation, paid, committed) -> `work/audio/voice.wav` -> `voice_norm.wav` (-16 LUFS)
3. `python3 work/plan_cut.py` -> `work/cut_plan.json`; `python3 work/make_cut.py` -> `out/reel-33-rough-cut.mp4`; `python3 work/check_sync.py`
4. DM bubble: `cd work/dm && node shot.js && python3 round.py`; overlay in `work/dm_overlay.py`
5. Assets: `python3 work/build_assets.py`; beats and times in `work/overlays.py`; needs `raw/kali.mp4` (mukbang clip, not in git: ask him again)
6. Light graphics (v8): `sh work/render_panel.sh` (30 s) makes `work/frames/kw/`; him in the strip needs `work/matte/kw_cut_hair.mp4` (`work/hair_matte.py`), geometry in `work/kw.py`
6b. Low res: `python3 work/render_preview.py v8` (80 s). `work/render.py` is the older v4 full render: switch it to `overlays.compose` for the final
Timeline page: https://claude.ai/artifact/WaSKA8xGGC8U8uXRPoy9tr (tools/timeline, media in work/timeline/media.json)

Two-glass scene (v11): cut new-clock frames 1377 to 1547 of the rough cut, `vibe/matte.py --scale 0.5`, then `python3 work/hair_matte.py work/matte/g/cut.mp4 work/matte/g/alpha.mp4 work/matte/g/hair.mp4 0,165`. One section only: `python3 work/render_range.py A B out.mp4` (55 s for 8.7 s).

Sound (v11): `python3 work/mix.py` writes `work/audio/mix.wav` from `work/audio/cut_voice.wav` and `assets/music/life-is-good-instrumental.mp3`. Drops and stops are the list `D` (new edit clock).
Whole reel in low res with that mix: `python3 work/render_preview.py v11` (about 4 minutes).

**Final:** `python3 work/mix.py`, `python3 work/make_base.py` (near-lossless cut), `sh work/final.sh` -> `out/reel-33-final.mp4` (1080x1920, crf 26 slow, AAC 256k). Matte clips and `work/frames/clip_*.mp4` must exist first (`bake_clips.py`, `bake_photo.py`).
