## v1-draft -> v2-draft (2026-12-20)
- His note: "The viewer is not getting enough time to register the DM part. You are bringing the Reddit screenshot too quickly."
  Reddit card now glides in on the word "r/fitnessIndia" (0:06.15) instead of at the sentence start (0:05.17).
  DM on screen 6.15 s (both messages 3.1 s). Reddit full view 6.15-9.0, zooms unchanged. Nothing else changed.
## v2-draft -> v3 (2026-12-22, in progress)
- Timeline notes: The Machinist photo at 0:02.33 (bottom half, 2.23-3.53); realization clip at 0:25.1 (25.02-26.42);
  stare meme at 0:39.03 (after "won't", held to 40.5; the GIF arrived as one still frame).
- "Don't put rounded corners in the image. keep them as it is. Images as well as GIFs": square corners on every image.
- Explaining parts (22.30 on) in the edit-like-kallawaymarketing look: spec in kw/SPEC.md, plan in kw_plan.json.

## v3 stills, round 2 (Dec 22)
- "Use the white theme from Day 60": explaining part moved from dark to the light-tone look of reel-13 (grey screentone, dark text, marker accents, red key word). Both memes sit on the same light ground.
- "+200 to 300" on one line. New hair matte `work/hair_matte.py` (light ground showed wall hooks stuck to the hair).

## v3 draft (Dec 22): out/reel-32-v3-draft.mp4, 40.5 s, on the timeline
- Stills approved. Fixed on the way: ghost hair at jump cuts (matte average crossed cuts), captions held past two cuts.
- Open: peanut butter and oats photos are placeholders; the stare is a still image; no music or SFX yet.

## v4 stills (Dec 22), his four timeline notes on v3-draft
- 0:00.8: Machinist photo from frame 1, beside the DM (narrower bubbles, same text size), never on his face, until 6.15.
- 0:25.6: realization clip 23.74 to 27.20 (3.5 s, was 1.4), starts on "tab hoga"; the 1,250 total stays above it.
- 0:31.8: peanut butter and oats made with Codex (his call), cut out, no squares.
- 0:39.2: the stare moved to "Your feelings", 37.10 to 40.00 (2.9 s, was 1.5), labels Feelings and Numbers land on their words. Total 40.0 s.
- v4 draft rendered (out/reel-32-v4-draft.mp4) and on the timeline. Fixed: doubled Total while gliding, photo and DM fade together, stray arrow dots.

## v5 stills (Dec 22)
- His note at 0:37.8 on v4: Feelings / Numbers and their arrows are static, there from the image's first frame.
- 2.4 s hold rule (my proposal, waiting for his yes): total only instead of the food log (4.9 s with the clip), Add 200 to 300 runs to 31.1 over the old full-screen shot, foods on screen from their first frame.
- Stills approved; v5 draft rendered (out/reel-32-v5-draft.mp4) and on the timeline.

## v6 stills (Dec 22)
- His note: "Put the day 78 band". Series band (reel-31 version, straight edge), DAY 78, whole reel: work/band.py -> assets/img/band_78.png, laid on in assemble.py.
- Not pushed down 200 px as on other days: that would cut his chin. He stays put; graphics are fitted under the band (panel scenes at 92.5 %, Machinist photo 680 px tall instead of 770, Reddit and DM cards lower, realization clip same size at y 590).
- Stills approved; v6 draft rendered (out/reel-32-v6-draft.mp4) and on the timeline. Music and SFX still open.

## v7 stills (Dec 22)
- His note: "put captions". The opening (0 to 22.3) had none: work/opening_captions.json, drawn by caption() in work/comp/comp.py. Inter Bold 70 px, white + highlighter yellow key word, centred at y 1046 (wall above his hair). The rest already had captions, unchanged.
- Stills approved; v7 draft rendered (out/reel-32-v7-draft.mp4) and on the timeline. Music and SFX still open.

## v8 stills (Dec 22)
- His note: "why yellow in the start?" then "use red throughout". Opening key words are now red (255, 45, 62), one step brighter than #E0102A for the dark wall (compared with the exact red and with a white outline). Reddit highlighter stays yellow.
- Stills approved; v8 draft rendered (out/reel-32-v8-draft.mp4) and on the timeline. Music and SFX still open.

## v9 (Dec 23): sound
- His pick: "bouncy_trap.mp3 for sound". work/mix.py: drop on 22.30 (two build-up bars repeated, join at 6.68), 13 dB under the voice before the drop, 10 after, -14 LUFS. Four light effects as proposed (he had not answered on them): 3.03, 6.24, 20.75, 28.13.
- Picture identical to v8 (same video stream).

## v10 (Dec 23)
- His note: voice up "such that it is clearly audible". Voice +4 dB (light compression first), music and effects sample-identical to v9: 17 dB under the voice before the drop, 14 after. -10.2 LUFS, true peak -1.3. Picture unchanged.
- Final 1080p rendered from v10 (out/reel-32-final.mp4, 28.6 MB, checked). Caption draft in caption.txt. To schedule on HyperProfile for Dec 23 12:00 IST once he sends the thumbnail and OKs the caption.
- Scheduled on HyperProfile: Wed Dec 23 2026 12:00 IST, id 1f8adc75-5540-45ff-bb01-bfe9fa513266, cover assets/img/cover_day78.jpg, caption.txt. Approved final.
- He asked to share it on his story too: story (same video) scheduled on HyperProfile for 12:10 IST.
- Story cancelled: he shares the reel to his story himself in the app (Meta's API can't share a reel to a story).
