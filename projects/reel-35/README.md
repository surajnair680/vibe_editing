# reel-35

Talking head with handheld mic, 2:44 raw (VID20261221165449.mp4), started 2026-12-21.

Rough cut v2 (45.1 s; v1 was 45.3 s, joke cut tightened, 14 pieces, cut and trim only, raw mic sound). Rebuild with raw/take1.mp4 in place:
`ffmpeg -i raw/take1.mp4 -vn -ac 1 -ar 48000 work/audio/take1.wav`, `python3 work/plan_cut.py`, `python3 work/make_cut.py v2`.
Timeline page: https://claude.ai/artifact/H2abRAnfqhX6ewRdoBZfGN
Open question: the "no difference" line vs the likely study (Trommelen 2023, 36 men in 3 groups, 100 g beat 25 g).
