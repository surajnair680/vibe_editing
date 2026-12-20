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
