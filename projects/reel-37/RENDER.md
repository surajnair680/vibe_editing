# reel-37: rebuild
Raw take (not in git): `raw/take1.mp4` = VID20261221170242.mp4, 66.7 s, 720x1280, 30 fps.
Timeline page: https://claude.ai/artifact/Gj6bXdmWhuTRABpnTJQ7vz (rough-v1)
1. `work/audio/voice_iso.mp3` (ElevenLabs isolation, paid, committed) -> decode to `work/audio/iso_raw.wav` (48 kHz mono),
   pad to 66.7187 s = `full_iso.wav`, gain -2.28 dB (to -16 LUFS) + limiter 0.84 = `voice_norm.wav`.
2. From this folder: `python3 work/plan_cut.py` then `python3 work/make_cut.py` -> `out/reel-37-rough-cut.mp4` (32.3 s).
3. Timeline: export_timeline.py, make_proxy.py, build_page.py (see the timeline-editor skill).

## Preview v1 (hook style B, captions)
`node work/hook/chat.cjs` (chat panel frames), then `python3 work/render.py v1` -> `out/reel-37-v1-lowres.mp4`.
Chat and red strip 0:00 to 0:06.8, no captions there (he reads the screen aloud); captions from "Jaise ki" on (`work/captions.py`).

## v3 and later
`python3 work/mix.py` (music + voice), then `python3 work/render.py v3`. Study scenes: `work/scenes.py`; pictures: `work/img/gen.sh`, `work/img/conf.sh`.
