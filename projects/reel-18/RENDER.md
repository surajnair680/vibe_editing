# reel-18 render instructions

Raw (not in git): `raw/source.mp4` = H.264 copy of https://www.youtube.com/watch?v=zksgMtoEB3Y
(`yt-dlp -f "bv*+ba/b" --merge-output-format mp4 <url>`, then `ffmpeg -c:v libx264 -crf 18`).
Needs: Python 3 with numpy, opencv-python-headless, pillow, mlx-whisper; ffmpeg; Codex images in `assets/codex/`
(rebuild with `work/codex_images.sh`); Openverse audio in `assets/sfx/openverse/` and `work/audio/openverse/`
(`python3 tools/openverse_sfx.py get <id> --project projects/reel-18` for the music WAV).

From `projects/reel-18`:
1. `python3 work/make_audio.py` (voice cut from the source WAV, `work/cuts.py` holds the in/out points)
2. `python3 work/align_words.py` (word onsets for captions)
3. `python3 work/mix2.py` (voice + "Echoes" + SFX -> `work/audio/mix2.wav`)
4. Plain styled 9:16: `python3 work/render2.py video 0 63.6 out/master.mp4`
   BEFORE/AFTER showcase (the final): `SHOWCASE=1 python3 work/render2.py video 0 63.6 out/master-v5.mp4`
   (about 3 minutes on this Mac; add `half` for a 540x960 preview)
5. Delivery: mux `work/audio/mix2.wav`, libx264 crf 19 (26.9 MiB, one file) or crf 17 (34 MiB), `-g 30`.

Credits for the caption: Modern Wisdom podcast (Chris Williamson with Alex Hormozi); music "Echoes" by zero-project
(CC BY 3.0); SFX "Melee Combat Whoosh" by EminYILDIRIM (CC BY 4.0). Full list: `assets/sfx/openverse/CREDITS.md`.
