# reel-37 revisions
- rough-v1: cut only (32.3 s).
- Hook options A to E shown on real frames. He picked B (Instagram chat on top, red "Top 9" strip).
- v1 low res: hook B, no captions while the chat is on screen ("I'm literally reading what is on the screen"), captions after it. No music or SFX yet.
- v2 low res: his confidence clip (raw/confidence.mp4, Jason Lewis at Gucci FW 1995) over "You can have low confidence because you look like", 0:10.8 to 0:13.57: walk (source frames 340 to 391) then smirk (476 to 506), muted. Cut back to him on "withering away".
- v3 stills (not rendered yet): he took the confident model out (he needs the opposite, a LOW confidence asset, and will send it for 0:10.8 to 0:15.0). The 8 other points get a split: Codex picture of
  an overweight, unfit person suffering that problem + the real paper with a yellow marker on top, him below, caption on the divider. Weak grip (Leong) and feel low (Gordon) not used. `work/scenes.py`, `work/img/gen.sh`.
- Confidence line (0:10.8 to 0:15.0): he sent a meme clip of a real stranger; not used (a real person's body as the joke). Replaced with an invented skinny man in two Codex pictures: shrinking in the gym, then slumped next to a dead plant (`work/img/conf.sh`).
- v3 low res: stills approved ("yes"), Day 80 instrumental with 4 stops and drops (`work/mix.py`), no SFX.
- v4 low res: explosion meme at the very end, 1.5 s ("keep it short"), first flash on frame 962 (0:32.067) right after "one." rings out, its own boom moved from 6.9 s onto that frame ("no latency"), music stops there. `load_boom()` in `work/render.py`, `BOOM` in `work/mix.py`.
- FINAL (from v4, 2026-12-23): bulking band DAY 82 (`work/band.py`), HDR on skin only (as Day 81), divider raised from 1060 to 960 so his whole face shows under the band. `python3 work/make_base.py; python3 work/final.py`. Cover `assets/cover.jpg` (his), post caption `caption.txt`. Slot he asked for: Sun 27 Dec 2026 12:00 IST.
- SCHEDULED through HyperProfile on his yes (2026-12-23): Sun 27 Dec 2026 12:00 IST, id 51aaffd8-984a-4d8e-b72e-2334cbee59f5.

## 2026-12-27: 5 fresh-visual versions for trial reels
See versions/README.md. Low-res previews and stills made, waiting for his go before the full renders.
