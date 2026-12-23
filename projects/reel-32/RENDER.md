# reel-32: how to rebuild

Raw: `raw/take1.mp4` (VID20261220163440.mp4, 2:40, 720x1280 portrait, 30 fps nominal; not in git, ask him to upload again).

1. Transcript: `python3 ../../tools/transcribe_elevenlabs.py raw/take1.mp4 -o work/words.json` (committed already).
2. Voice: `assets/audio/take1_isolated.mp3` (ElevenLabs isolation, paid, committed) ->
   `ffmpeg -i assets/audio/take1_isolated.mp3 -ar 48000 -ac 1 work/audio/iso.wav`
3. Cut: `python3 work/plan_cut.py && python3 work/make_cut.py && python3 work/check_sync.py` -> `out/reel-32-rough.mp4`
4. DM bubbles: `cd work/dm && node shot.js && python3 round.py` -> `bubbles_a.png`, `bubbles_b.png`

Timeline page: https://claude.ai/artifact/DaWagp6qzw2wBreNdQt4z9 (slug 65db702a-51c7-4a14-a4c7-19b861ddbe06)
Rebuild: `python3 tools/timeline/export_timeline.py projects/reel-32 --version <v> --voice work/audio/iso.wav`,
`make_proxy.py projects/reel-32 --voice work/audio/iso.wav --src raw/take1.mp4`, `build_page.py projects/reel-32`
(media urls in `work/timeline/media.json`), then add the claude:search meta and republish.

Explaining part (22.30 on): panel `node tools/seek_render.mjs projects/reel-32/mg/panel/index.html --size 1080x1920 --fps 30 --dur 17.8 -o projects/reel-32/out/panel.mp4`
(repo root), then in reel-32: `python3 work/kw_build.py memes`, `python3 work/hair_matte.py`, then hold the last frame: `ffmpeg -i work/kw_cut.mp4 -an -vf tpad=stop_mode=clone:stop=24 -crf 12 work/kw_cut_ext.mp4` (same for `matte/kw_cut_hair.mp4` -> `kw_cut_hair_ext.mp4`).
Foods: `python3 work/cut_food.py` (Codex originals in `assets/food/codex/`).
Sound: `python3 work/mix.py` -> `work/audio/mix.wav` (run before assemble.py).
Stills: `python3 work/sheet_v8.py`. Whole reel: `python3 work/assemble.py draft|final out/x.mp4` (add `--only a,b1` to re-render just those pieces).
Timeline page: `python3 projects/reel-32/work/build_timeline.py <version> <preview url>`.
