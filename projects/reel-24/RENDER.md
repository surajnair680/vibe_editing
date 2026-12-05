# reel-24: how to rebuild

Source: "Confidence: How to Build It, Be It, and Own It with Roxie Nafousi" (A Really Good Cry with Radhi Devlukia),
https://www.youtube.com/watch?v=VFJwKU-o5dE, 44:09 to 44:43. 27.76 s, 1080x1920, 25 fps.

1. Raw (not in git): `yt-dlp --js-runtimes node -f "bv*[height<=2160][ext=mp4]+ba[ext=m4a]/bv*+ba" --download-sections "*42:25-46:05" --force-keyframes-at-cuts --merge-output-format mp4 -o raw/src_4225.mp4 <url>`
2. `ffmpeg -i raw/src_4225.mp4 -vn -ac 1 -ar 48000 work/audio/src_full.wav`
3. `python3 work/plan_cut.py` (cut.json from Scribe words + voice envelope), `python3 work/make_cut.py --size 1080x1920 --out out/cut_1080.mp4`
4. `python3 work/mix_final.py` (voice + violin B ducked 18 dB + 6 Openverse SFX; music in assets/music, paid, committed)
5. `python3 work/text_scene.py stills | draft | full` (text, cards, 2 light leaks, 1 paint burst, fade to black)

Credits for the sounds: assets/sfx/openverse/CREDITS.md. Music: ElevenLabs Music (violin-b-legato-swell).
