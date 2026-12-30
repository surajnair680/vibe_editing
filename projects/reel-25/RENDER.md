
## v8 final (2026-12-05)
1. `python3 work/retime_beats.py` (body cuts on the GRAILED beat grid -> work/rough/video_v3.mp4)
2. `python3 work/caption_place.py` (captions in content coords under the 200 px top band)
3. `python3 hooks/hook1.py render` and `python3 work/body_scene.py render <a> <b>` in 4 ranges (11.4 30 / 30 48.5 / 48.5 67 / 67 85.72), concat with `work/rough/list_v8.txt` -> `work/rough/v8_noband.mp4`
4. `python3 work/music_v8.py` (GRAILED instrumental, drops at 7.8 s and 53.77 s, voice about 13 dB over the music) -> out/reel-25_v8_mix.wav
5. Start on his first word: cut 25 frames (mix trimmed to out/reel-25_final_mix.wav), then `python3 work/apply_band.py work/rough/v8_noband.mp4 out/reel-25_final_mix.wav out/reel-25_master.mp4 --skip 25`
6. Delivery: crf 26, keyframe every second, split at 43 s, audio muxed per part from the mix WAV.
