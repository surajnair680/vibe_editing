# reel-21 After Effects project

`reel-21.aep` (84 layers), built by `python3 ae/make_manifest.py` from projects/reel-21 with After Effects open.
Everything comes from the edit's own code: pieces and crop from work/make_cut.py, every text layer from
work/text_scene.py with its motion sampled frame by frame from work/text_fx.py (position, opacity, Gaussian Blur
keyframes; "BACKWARDS" one layer per letter with scale keys), music window and ducking from work/music_mix.py,
SFX cues, levels and pan from work/sfx_mix.py (each baked into ae/assets with its level and pan).

Needs: raw/huberman.mp4 (the build makes the H.264 copies ae/assets/huberman_4330.mov and huberman_4405.mov),
the Stock track in assets/stock/, Anton installed in ~/Library/Fonts (Anton-Regular), Helvetica Neue (system).

Checked 2026-12-01: aerender of 5 ranges frame by frame against out/reel-21-final.mp4: every cut on the same frame,
mean difference about 5 levels of 255 (After Effects scales the 608 px crop up with its own filter; text and timing
match). Audio: 0 ms offset, same loudness (-23.89 vs -23.90 dB), music and SFX gains 1.00.

Fixes found by the checks: piece C a frame ahead (After Effects drops the fraction of a positive layer start, aim
-0.4 frame away from zero), one black frame before the held last frame (hold must start at the clip's exact end),
voice 3 dB loud (the approved mix read the mono voice through ffmpeg as stereo at 0.7071; layer set to -3.01 dB).

His edit (2026-12-01): he set the MAIN comp to 30 fps by hand and chose to keep it (footage stays 23.976, so
After Effects repeats about one frame in four at 30). Don't rebuild or save over his project: any later addition goes
in with an add-only script (reel-20 pattern).
