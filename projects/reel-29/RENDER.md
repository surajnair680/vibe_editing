# reel-29 render notes
Timeline page: https://claude.ai/artifact/3jNMNpDcczAgYCYBUEz9Fc (version v9-draft (music: work/mix.py, track from 0.61 s, drop on 18.85, 7 dB under voice; recipe captions on the card border; captions in captions.py; facepalm + cooking GIF raw overlays 25.62-28.83 in reactions.py, confident guy over face 40.96-42.51) post scene, before/now photos 36.03-42.51, whisper meme 42.51-47.31 (meme.py), sandwich ending; matte2)

Raw: raw/take1.mp4 (720x1280 after rotation, 30 fps, 120.6 s). Not in git; ask the user to upload it again if gone.
1. Voice: assets/voice/take1_isolated.mp3 (ElevenLabs audio isolation, paid, committed). Decode:
   ffmpeg -i assets/voice/take1_isolated.mp3 -ac 1 -ar 48000 work/audio/full_iso.wav  (in sync with the source, 2 ms)
2. Transcript: work/words.json (Scribe). Clean transcript approved 2026-12-17.
3. Cut plan: python3 work/plan_cut.py  (kept takes by word index, in/out from the voice envelope) -> work/cut_plan.json
4. Rough cut: python3 work/make_cut.py --height 960 --out out/rough_v2.mp4  (48.9 s at 1.25x; v1 was 63.0 s at 1x)
5. Timeline: tools/timeline/export_timeline.py / make_proxy.py / build_page.py (then add <!DOCTYPE html> + claude:search meta)
6. Post scene + draft: scene.py (stills: `python3 scene.py stills <t...>`), render.py
   (`render.py frames a b --h 960` in 4 parallel ranges, then `render.py encode --out out/v3_draft.mp4`; ~10 min on 4 cores,
   mattes cached in work/matte/).


## Final delivery (2026-12-17)
1. `python3 work/mix.py` (music mix -> work/audio/mix.wav)
2. `python3 render.py frames 0 1467 --h 1920` (split into 4 parallel ranges, about 15 min)
3. `python3 render.py encode --h 1920 --crf 14 --out out/reel-29-master.mp4`
4. Delivery: `ffmpeg -i out/reel-29-master.mp4 -c:v libx264 -preset slow -crf 26 -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p` + audio fresh from work/audio/mix.wav (AAC 256k) -> out/reel-29-final-noband.mp4.
5. Series band (option A, his pick: Bulking Series / DAY 74, video pushed down 200 px): `python3 work/apply_band.py out/reel-29-master.mp4 out/reel-29-final.mp4` (CRF 26 slow, audio from mix.wav, 14.3 MiB, about 1.5 min).
6. Voice +4 dB (his note after the final, music unchanged): work/mix.py compresses the voice stem (ratio 3), matches its average to +4 dB, keeps the approved master gain, alimiter with latency=1 at -1 dBFS; then remux: `ffmpeg -i out/reel-29-final.mp4 -i work/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k`.
