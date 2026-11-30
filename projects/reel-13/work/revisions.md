# reel-13 revisions

- rough v1 (2026-11-23): cut and trim only. ElevenLabs voice isolation, every pause over 0.38 s cut, in-points
  moved past the mic being raised at 5.7, 10.1, 32.0, 56.3, 69.1 s (source). 85.1 s -> 53.9 s. Scribe check: every word kept.
- rough v2: user note "cut the part after 'supplements' where I reach out to pause the camera". Out-point 71.93 -> 71.70
  (source), 7 frames removed at 45.53 s of the edit. Every other frame unchanged (checked v1 vs v2). 53.67 s.

## Kallaway v1 draft -> v2 draft (2026-11-28)
Note: "The movement looks like typical AI. I want the movement to be fluidic, like Kallaway's videos. Also some
visuals are on screen for an extremely short time ... visuals and captions should flow in a cadence the viewer can
follow, but in perfect sync."
- Motion engine (`mg/panel/kallaway.js`): no overshoot pops; `soft` entrance (opacity, 26 px rise, blur, easeOutQuint),
  smootherstep camera and states, `data-keys` for elements that glide between positions, `data-pulse` for the REC dot.
- Scenes flow: Toji slides in beside "you" in the hook and carries on into the labels; the excuses are one canvas the
  camera glides along (DNA, clock, syringe), then pulls back for the strikes; you and Toji slide side by side.
- Time on screen: third strike now visible (SPLIT runs to 21.2); 27 from 27.95 to 29.25; carousel shows all three
  cards at once; both graphs up from the start; FULL beat "I don't know" dropped so "1 year?" holds 1.3 s; Toji at the
  end from 52.3 (was 0.3 s), end card at 53.95 (reel 55.95 s).
- Captions: 2 to 3 word phrases split evenly inside each sentence (`caption_phrases` in plan.json), not single words.
- 3D renders made truly transparent (`mg/panel/img/*.png`) so camera moves don't show black boxes.

## v2 draft -> v3 draft (2026-11-28/29): his assets in
- Hook: raw/hook_you.mp4 (gym flex, bystander OK per him) as a frame sequence in the card.
- Toji: toji_bw_dark (hook, "@dreambound_ai" cropped), toji_anime_shirtless (labels; "Wide back" points at the lats,
  no back photo exists), toji_fanart_hand (end; "Pyanyasha" signature inpainted). He asked for watermarks removed.
- Physique: physique_mirror.jpg, parallax push in scene 8 (dolly 0.09, focus 0.55,0.35 so the head stays in frame;
  0.22 cut his hair off), static beside Toji at the end.
- B-roll (compose broll layout, pre-cut to work/broll/): desk 7.6 s+, coaching chart 4.0 s+, insulin pen 6.0 s+
  (WhatsApp 478x850, lanczos + unsharp). Insulin tag drawn by compose on the plain shirt (y 1335), not over the face.
  B-roll captions on a soft dark pill.
- Timeline cards: db press, toast photo, pull-ups, chicken prep, cable (looped sequences). Scene 18: cable / chicken on
  the scale / scoop into the bowl.

## v4 draft -> v5 draft (2026-11-29)
- Insulin B-roll: only the real injection (source 25.5 to 29.0: skin pinched, pen pressed in and held), stretched
  5.7 % to fill 3.7 s; the old pick (6.0 s on) was him fiddling with the t-shirt ("most awkward part"). Tag moved to
  the top (on his hair, y 190), captions at y 1290, so face, pen and hands stay clear.
- Hook: both cards start fully below the screen on frame 0 and glide up with an ease-out (decelerate only,
  `data-ease="out"` in kallaway.js), Toji 0.1 s behind; no fade.
- Excuses pills: numbers dropped ("Bad genetics", "No time", "Not natural"), centred in a row (2026-11-29). Spliced 13-20 s only.

## Style picks (2026-11-29, from the style picker https://claude.ai/artifact/Wosn8HDx6VXnRVbvbeeLiL)
Accent Kallaway red; ground light grey #E2E2E1; text auto (#111); Instrument Serif Italic; Inter ExtraBold;
captions with the key word in red (compose.py `caption_accent`, key word = longest non-filler word); rounded white
image frames (now with a soft shadow); rounded strip; manga screentone background (`.k-scene.tone::before`); hard cut;
no badge. Codex renders (made on black) shown as dark rounded tiles (`img/*_black.png`). Dark page kept as
work/kal/index_v5_dark.html.
- Excuses and 27 redrawn in manga ink by Codex (work/plan/codex_manga.sh), keyed white to alpha, no tiles; DNA without the red crack (he read it as blood). 2026-11-29.

## Final (2026-11-30)
out/reel-13-final.mp4 (55.93 s, 1080x1920, crf 18, keyframe every 1 s, -13.9 LUFS, peak -1.0 dBFS, 40 MiB) sent as
two parts split at 29.0 s (video identical frame for frame to the full file, each part's audio at 0 ms vs the mix).
