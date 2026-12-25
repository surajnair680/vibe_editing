Needs raw/A.mp4, raw/B.mp4 and raw/song.wav (`ffmpeg -i Killshot.mp3 raw/song.wav`); none are in git, ask him for them.
`python3 work/build.py draft` (720p, 50 s) or `final` (1080p). Add shot numbers to redo only some: `build.py draft 0,4`.
Timeline page: https://claude.ai/artifact/8eiJTQkQawwAYtBThUyaLj (slug 3df3f156-91f2-41a0-b066-53fbb3eee90c). New version: `python3 work/plan_timeline.py`, then tools/timeline export_timeline.py and build_page.py, then `sh projects/reel-38/work/timeline_meta.sh`, upload the new preview, publish.

Final approved 2026-12-25: v4, `python3 work/build.py final` (1 min 45 s), saved as out/reel-38-final.mp4.
