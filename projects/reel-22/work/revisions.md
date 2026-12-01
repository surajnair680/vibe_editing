# reel-22 revisions

## rough v1 (2026-12-01)
- His note: keep all three hook takes in order for now, cut and trim only, low-res preview.
- Parts joined (work/join.py): seam overflow audio placed into the next part's gap, 5.3 ms and 9.3 ms phone-split
  silence holes at 0:36 / 1:12 filled with a crossfade. Voice: ElevenLabs isolation of the whole join
  (assets/el/voice_isolated.mp3), aligned within about 1 ms (work/align_voice.py).
- Cut (work/plan_cut.py, reel-14 rules): every pause over 0.38 s removed, in-points no earlier than 0.10 s before
  the first word (mic up), out-points before the mic drop. 92.1 s raw -> 65.5 s, 26 pieces.

## stills v1 (2026-12-01), placeholders for his B-roll and photos
- Panel page mg/panel/index.html (light-tone, episode 0 kit), 15 SPLIT scenes + 5 full-frame B-roll placeholders.
- Codex manga ink: jars, balance scale (assets/codex/manga, keyed by work/key_white.py into mg/panel/img).
- Stills made before the full matte/panel render exist: work/sparse_inputs.py builds stand-in panel and matte videos
  exact at the still times; compose copy work/kal/compose.py keeps only the pop-out piece joined to the head,
  popout_limit 96 (66 cut his hair flat). Sheets: out/stills_v1/sheet.jpg (every 2.5 s), out/stills_land/sheet_landed.jpg.
- Known: "Eat" label sat on the drawn food at 43.6 (moved down, shows in the next render).

## draft v1 (2026-12-01), low res 540x960
- Full matte (3 parallel chunks, about 50 min) work/matte/cut_alpha.mp4; panel render out/panel_v1.mp4 (2 min, --jpeg);
  compose 5 min. Voice at 0 ms vs rough v1, no black frames, every scene edge checked.
