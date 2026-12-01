# reel-22: rebuild steps
Raw parts (not in git, ask for them again): raw/ep1_part1.mp4, ep1_part2.mp4, ep1_part3.mp4 (36 / 36 / 20.1 s).
1. `python3 work/join.py` -> work/full.mp4, work/audio/full.wav, work/parts.json
2. Transcripts are committed (work/p1..p3/words.json, Scribe).
3. `python3 work/align_voice.py` (uses the committed assets/el/voice_isolated.mp3, never re-pay) -> work/audio/full_iso.wav
4. `python3 work/plan_cut.py` -> work/cut_plan.json
5. `python3 work/make_cut.py v1` -> out/reel-22-rough-v1.mp4 + -preview.mp4
