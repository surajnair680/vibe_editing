# reel-39 final: version b (cosy piano), 27.9 s, 1080x1920, 30 fps, 63 MB, -14 LUFS
1. Put his four clips in `raw/` as door.mp4, tree.mp4, crib.mp4, walk.mp4 (not in git, ask him again).
2. `ffmpeg -i assets/music/b_cosy.mp3 work/cache/b_cosy.wav`
3. Real-ESRGAN weights (realesr-general-x4v3.pth and realesr-general-wdn-x4v3.pth, release v0.2.5.0) in `~/.cache/vibe/sr/`, CPU torch installed.
4. `python3 work/build.py b final` (about 45 minutes on 4 cores, resumes if stopped).
Status: he picked B and asked for the final on 2026-12-26; delivered the same day.
