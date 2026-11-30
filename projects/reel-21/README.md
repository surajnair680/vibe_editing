# reel-21: Huberman "behavior first" (30 s podcast clip)

Source: https://www.youtube.com/watch?v=SwQhKFMxmDY (Rich Roll Podcast, Dr. Andrew Huberman), 1080p, 23.976 fps.
Clip: 1:12:15 to 1:13:39, three pieces, Huberman only, fixed 9:16 crop (x 361, 608x1080).

Rebuild:
1. `yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b" --merge-output-format mp4 --write-auto-subs --sub-langs en --sub-format json3 -o "raw/huberman.%(ext)s" <url>`
2. `ffmpeg -i raw/huberman.mp4 -vn -ss 4300 -t 130 -ac 1 -ar 48000 work/audio/seg_4300.wav`
3. `python3 work/make_cut.py draft` (or `full` for 1080x1920)

Editing style not chosen yet; he is sending references.
