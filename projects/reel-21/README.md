# reel-21: Huberman "behavior first" (30 s podcast clip)

Source: https://www.youtube.com/watch?v=SwQhKFMxmDY (Rich Roll Podcast, Dr. Andrew Huberman), 1080p, 23.976 fps.
Clip: 1:12:15 to 1:13:39, three pieces, Huberman only, fixed 9:16 crop (x 361, 608x1080).

Rebuild:
1. `yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b" --merge-output-format mp4 --write-auto-subs --sub-langs en --sub-format json3 -o "raw/huberman.%(ext)s" <url>`
2. `ffmpeg -i raw/huberman.mp4 -vn -ss 4300 -t 130 -ac 1 -ar 48000 work/audio/seg_4300.wav`
3. `python3 work/make_cut.py draft` (or `full` for 1080x1920)

Style: blur-in text from the Pinterest reference (refs/, pin.it/7yuEmAia3), measured in reanimate/text/spec.md.
4. `python3 work/align_words.py` (word times on the cut), then
5. `python3 work/text_scene.py stills | draft | full` -> out/reel-21-text-v1.mp4 (master, crf 14)
6. Delivery copy (under 30 MiB): `ffmpeg -i out/reel-21-text-v1.mp4 -c:v libx264 -crf 16 -preset slow -g 24 -keyint_min 24 -sc_threshold 0 -c:a copy -movflags +faststart out/reel-21-text-v1-deliver.mp4`

7. Music: `python3 work/music_mix.py assets/stock/2186270898-a-moment-forever.wav D` (track: assets/stock/STOCK.md)
8. SFX: `python3 work/sfx_mix.py` -> out/reel-21-v1.mp4 (Openverse sounds in assets/sfx/openverse/, cues in the script)

Versions: text v1, music options A to D, **v1 approved as final 2026-12-01** (out/reel-21-final.mp4, 31.5 s, 1080x1920).
Caption credit: "BUBBLE POP .wav" by Ch0cchi (freesound.org), CC BY 3.0.
