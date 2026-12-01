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

## draft v1 -> draft v2 (2026-12-01)
His note: "The viewer is not getting breathing space ... before the viewer has the time to register what is being shown,
the next thing appears." Measured on v1: 44 of 64 visual changes held under 1 s (median 0.75 s).
- One idea per scene: hook A = two cards, then the four steps with step 3 lit + "I'm here" (card shrink and drop-back
  cut); hook B = all four pills together, "skipped?" only; plates on the barbell cut; measuring + weigh-in cards together;
  one eating card in step 3 (food footage plays inside the same card).
- Everything on screen from the cut (data-in about 0.15 s before the scene), whole title lines, one title per scene
  where the line allows.
- work/check_holds.py: every change holds >= 0.95 s and the last lands >= 0.95 s before the scene end (all pass).
- Captions: phrases up to 4 words / 26 characters (was 3 / 20).
- v1 page kept as work/kal/index_draft_v1.html.

## draft v2 -> draft v3 (2026-12-01), his notes on four frames
- "Bulking has 4 steps / skipped?" held into "The first one isn't" (scene end 9.57 -> 10.6; FULL beat 10.6-12.17).
- "Did not start eating more" dip held to 16.9 (series card 16.9-19.73, entrances moved with it).
- Step 3: eating card on "surplus" (41.75) instead of "eating more"; scene to 44.1, "right now" B-roll 44.1-45.1 (1 s).
- Step 4 graph runs M0 to M9: after the month 6 dip it climbs again ("surplus" tag), drawn on "Then back to step
  three" (59.97), chart no longer dimmed, held to 61.8; "Let's see" B-roll 61.8-62.8.
- check_holds: all pass. Graphics run 49.63-61.8 is 12.2 s (rough guide 12 s) because of the requested hold.

## B-roll in (2026-12-01)
- b01 flex (gym mirror, 4.0 s) -> hook A left card: seq flex1 from 0.9 s, tight crop (--ch 0.62 --cy 0.40).
- b02 snacks (WA0008, 23.7 s) + b03 burger (WA0009, 6.1 s), his note "combine both, best moments": burger bun lifting
  1.95-3.35 then him eating a piece 11.6-13.05, hard cut, work/broll/eat_hook.mp4 (86 frames) -> hook A right card.
- Small copies of every B-roll kept in git for later episodes: assets/broll/ (720 wide, crf 22).
- Cut physique photo (his, 3000x4000 mirror selfie) -> rows 9 and 12 (mg/panel/img/me_cut_card.jpg, crop x 110, full height); small copy assets/photos/me_cut.jpg. Leader line now ends on the navel.
- Pull-up back photo (his, 1080x1920 inside phone bars) set as row 10 B-roll with a slow push (work/still_push.py -> work/broll/pullup_back.mp4); he is sending a video for this beat instead, photo kept in assets/photos/me_pullup_back.jpg.
- b04 pull-ups (16 Nov, 11 s, from behind) -> row 10 (22.57-24.5): src 4.35-6.28 (pulling up at the cut, full contraction at 4.9, next rep peaks at the end), body-only HDR (reel-17 recipe, work/hdr_broll.py) -> work/broll/pullups_hdr.mp4. Compare: out/hdr_compare.jpg.
- b05 flex, white vest, gym mirror (4.5 s) -> row 15 (36.38-38.53): src 1.2-3.37, the peak tensed pose (work/broll/flex_white.mp4). Bystanders walk behind (his rule: fine).
- b06 machine shoulder press (4.1 s, one grinding rep) -> row 19 card (45.1-47.57): seq press, src 0.4-3.05 (strain then lockout as the fuel gauge fills), crop --ch 0.68 --cx 0.42 --cy 0.42.
- b07 machine chest fly (9.1 s, full body, small in frame) -> row 20 (47.57-49.63): src 2.7-4.77 (one full rep), punch-in 1.18 around (0.44, 0.42) so the wide arms stay in frame (1.3 cut the hand off), body-only HDR -> work/broll/fly_hdr.mp4. hdr_broll.py now takes [zoom cx cy].
- Row 22 (his note: manga style for 0:53): Codex manga ink tape around a flexed arm + feet on a bathroom scale (assets/codex/manga/tape_manga.png, weighin_manga.png; work/plan/codex_manga_2.sh) in the two cards; a 300x450 white card behind the shrunk lift graph so the three cards match.
- Last scene (row 26): his physique photo (mirror, brick wall, 1080x1622) left and a Toji fan illustration (736x1104) right, both 2:3 cards (mg/panel/img/me_now_card.jpg, toji_card.jpg; small copies assets/photos/).
- Day 60 card (0:12.2): b01 flex clip from 1.9 s (seq flex_now, 61 frames, holds the last frame). Episode 1 card
  (0:16.9): the end card pair (his photo + Toji), his yes.

## draft v4 (2026-12-01), low res: his B-roll and photos in; placeholders left at 6.03 (flex 2), 41.8 (eating card),
44.1 and 61.8 (doing something). No black frames, 1965 frames.
- Row 11 (his note: bars made no sense): two Toji-style manga bodies by Codex, style from his Toji image (-i ref), faces like Toji (his OK), ripped + green tick, fatter + red cross at 25.47, no title or labels (assets/codex/manga/bodies_manga.png, work/plan/codex_bodies.sh).

## draft v4 -> draft v5 (2026-12-01), his notes on v4
- Hook cards held to 3.45 (was 2.6); hook B card = tripod flex (b01 from 0.3 s, seq flex2).
- Dip scene: his eating clip (b02 11.6 s) in a card above the dip, red cross drawn on "start" (15.0, 1 s after it
  appears so it reads); "first, a cut" removed.
- Insulin scene held to 30.9 (jars from 30.9, fills 31.2-33.5).
- Step 3 card: b02 eating from 1.5 s (seq eat_s3), continuing full screen 3.85-4.85 s for "That's where I am right now"
  (work/broll/eat_cont.mp4, upscaled from the 478x850 WhatsApp copy).
- Row 11: Toji-style manga bodies (see above). All holds pass. 1965 frames, no black frames.

## draft v5 -> draft v6 (2026-12-01), his note: last placeholder = the last physique photo with parallax, smooth into the end card
- me_now cropped to 9:16 (x 150, 912x1622), parallax layers with --subject + Codex plate (work/parallax/me_now),
  gentle dolly 0.06 toward (0.45, 0.45) over 1.6 s (0.12 cropped his head by the end) -> seq me_par.
- One section 61.8-65.5: photo full screen 61.8-62.8, then shrinks into the end card's left slot 62.8-63.4 (data-keys +
  new data-inset clip with rounded corners), Toji rises beside it, title behind the photo from 63.15, badge 64.3.
- Compose: 61.8-63.3 panel (no strip), strip from 63.3 once the photo is out of the way. All holds pass.

## sound effects pass (2026-12-01), his note: "add sound effects, music not yet"
- 44 cues on the event frames (work/sound/mix_sfx.py, cues.json): episode 0's Openverse CC0 whooshes and pops +
  earshot catalogue recordings (page flick for cards, marker for the crosses and tags, cloth rustle for line draws,
  rocker switch on/off for tick and cross, soft air swell for the gauges, low boom on 'the opposite' and Toji's glow,
  three-note chime on the green arrows, reverse cymbal swell into the end card). GAIN +17 as episode 0 ended; earshot
  made-from-words sounds failed `earshot match`, so catalogue ids were used. earshot critique: repeated card sounds
  -3 dB (too many salient hits); no music yet is expected. Master -14.0 LUFS, -1.0 dBTP. out/reel-22-draft-v7-sfx.mp4.

## music (2026-12-01), his track: Butterfly Effect (Travis Scott, Mike Dean version), raw/music (not in git)
- Measured: quiet intro to 26 s, beat in at 27.5, break near 79, bass pull-back 89.5-90.5, drop at 93.996 (highs +20 dB
  on a beat), full energy to about 150 s.
- His note: the 3 hooks become 3 reels later. Drop on the body's first frame (edit 16.9); each hook plays the build-up
  ending exactly at the drop (A 87.966, B 87.856, C 89.266 -> 93.996). work/sound/mix_music.py [all|A|B|C] writes the
  combined mix or one reel's own music. Bed 12 dB under the voice while he talks + 6 dB voice-keyed duck; master -14 LUFS.
  out/reel-22-draft-v8-music.mp4.
- His notes on the music draft: music fades in from silence over each hook (smoothstep, full at the drop) so the hook
  is clearly audible; voice +4 dB for the whole video with music and SFX unchanged (ducking keyed from the voice before
  the boost, master gain fixed to the previous preview's -3.73 dB, limiter 0.83 instead of re-normalising). Voice now
  16 dB over the music while he talks. -10.2 LUFS, peak -1.3 dBFS. Isolation was already applied (assets/el).
  out/reel-22-draft-v9.mp4.
- His note: lyrics clashed with his voice. ElevenLabs isolation on the used section (87.5-143.0) gave the vocal stem;
  work/music/remove_vocals.py masks it out of the song spectrum (beta 2.2, floor 0.02, 3x3 smoothing). Check by a
  second isolation on 20 s of the result: singing -17.1 -> -36.2 dB (19 dB less). Song derivatives stay in raw/music
  (not in git). out/reel-22-draft-v10.mp4 (-10.3 LUFS, peak -1.2).
- His instrumental replaces the song (raw/music/butterfly_effect_instrumental.mp3, 190.8 s, no vocals): intro without
  hi-hats, beat drops in at 11.25 s (hi-hats +20 dB, measured on a decode from the start), breaks 68-81 and 136-149.
  Drop on the body (16.9); hooks use the intro (A 5.22, B 5.11, C 6.52 -> 11.25); body 11.25-59.85 stays inside the
  first beat section. Fades, +4 dB voice and master gain unchanged. out/reel-22-draft-v11.mp4 (-10.3 LUFS, -1.4 peak).
