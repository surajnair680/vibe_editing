# reel-22 revisions

## rough v1 (2026-12-01)
- His note: keep all three hook takes in order for now, cut and trim only, low-res preview.
- Parts joined (work/join.py): seam overflow audio placed into the next part's gap, 5.3 ms and 9.3 ms phone-split
  silence holes at 0:36 / 1:12 filled with a crossfade. Voice: ElevenLabs isolation of the whole join
  (assets/el/voice_isolated.mp3), aligned within about 1 ms (work/align_voice.py).
- Cut (work/plan_cut.py, reel-14 rules): every pause over 0.38 s removed, in-points no earlier than 0.10 s before
  the first word (mic up), out-points before the mic drop. 92.1 s raw -> 65.5 s, 26 pieces.
