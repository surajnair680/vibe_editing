# Remaking a reference

Read when: Copying a reference edit, animation or text motion.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Measure the reference frame by frame.** `select='gt(scene,0.12)'` gives a first cut list; busy parts need sheets of
  every frame (`-ss a -t b`, `drawtext=%{pts}`), because shots can be 1 to 2 frames long (reel-03's reference: about
  45 shots in 22 s).
- **Use the reference's frame rate** (25 fps in reel-03, not 30) so every cut lands on the same frame and the audio can be
  reused unchanged. Edit time = reference time.
- **Caption timing comes from the reference picture, not the transcript.** Crop the caption band of every 0.08 s into a
  strip sheet and read when each phrase appears. Keep the reference's on-screen wording ("gotta", "you get a big",
  "it's from") even where it differs from the speech.
- **Measure text**: width as a fraction of the frame, centre height, colours sampled from full-size frames. reel-03:
  small captions Liberation Sans Bold sized so "something i read," is 312 px wide at 1080, centred at 0.494 H, white on
  black and pale warm white (#F0EBD6 area) over footage; "breathe." coral #DE585C 750 px wide; "okay?" mint #A8D4BC 305 px.
- **Reuse the audio bit-exact**: `-map 1:a -c:a copy` from the reference into the delivery; check it sample by sample.
- Few clips for many shots is fine: reuse each clip with a different crop, colour and effect. The references do this too.
- Make a **mapping sheet** (reference frame left, the user's clip right, per beat) for the beat-sheet approval.
- Typical "edit style" (moody motivational) vocabulary: black open with tiny words and closing bars; one big coloured
  word on the hook; slow hold; a fast flurry of 1 to 4 frame flashes with colour shifts and glitch; glowing silhouettes;
  pixelated face; warm framed film shots with soft edges; big coloured punch word; black close with tiny words.
- **Copying one animation (a title, card, caption pop, logo move) from a reference: use the `reanimate` skill**
  [reanimate setup, 2026-11-15]. It measures instead of eyeballing: colour tracking (`vibe/track_color.py`) +
  `easing.ts` named the hidden curve (easeOutBack, about 470 ms) of a test title, and three compare rounds took the clone
  from 5.9 % mismatch to 0.6 %. Compare with `--offset 0` (auto-align locked onto the wrong frame and hid a 0.33 s
  error), and watch `animation-fill-mode: both`, which shows the element before its delay. Example and numbers in the
  skill's `vibe/example/` and "Vibe editing house rules".
- **Rebuilding a motion graphic from a screen recording: measure, then denoise before you animate.** [r19]
  reel-19 rebuilt a 10 s "word wave" (pills on a thread, words dropping into a sentence, word grid) from a
  726x396 recording that only updated about 12 times a second. Word positions (template matching), pill boxes
  (colour mask) and the thread (traced pixels) were measured on every changed frame and drove the clone; a
  thread that runs through the pills is a Bezier chain with vertical handles fitted to the frames. He liked the
  result but saw "slight shakiness" and "sharp corners": raw measurements carry 0.5 to 1 px noise and pill sizes
  flick by whole pixels, and traced pieces joined to the pill centre with a straight line made corners. Fix:
  smoothing spline per continuous stretch (UnivariateSpline, s = n * noise^2), spline-smooth traced curves,
  join them to the pill with a tangent-matched Bezier, Catmull-Rom over time instead of linear. Jitter fell 7 to
  90x on pills, 40 % on the thread, with the same match to the reference (about 2 % of pixels).
  Code: `projects/reel-19/reanimate/wordwave/` (states.py `denoise`, render.py `_clean_piece`, jitter.py).
- **Kallaway reference frames by meaning, not just type (reel-22).** He asked to pick each planning row's reference
  from all ~20 Kallaway reels "since you might find a reference frame that is relevant to what is being said". The
  reels themselves are not in git and instagram.com is not on the network allowlist (its video CDN hosts change per
  request, so only a wildcard he adds in Settings would work). What worked: pair every committed frame
  (`references/frames/*/NN_sSSS_T.jpg`: reel NN at time T) with what Kallaway says there from
  `studies/kallawaymarketing/words/NN_*.json`, then match by meaning ("only one of four steps" -> his "those four
  steps combine" hub, "Step three is surplus" -> "Step three in the framework is called urgency"). Show his words
  under each frame. Episode look column: render the earlier episode's panel page with `tools/seek_render.mjs`.
  Builder: `projects/reel-22/work/plan/build_plan_page.py`. Also check the longest SPLIT run in the builder (a 19 s run
  slipped into the first draft; the rule is about 12 s). [r22]

### reel-21 (2026-12-01): measuring text animation in a reference reel
- **Template tracking measures blurred text**: a white-pixel threshold misses a word until it is
  nearly sharp (starts measured late). Matching the sharp word against each frame over scale x blur
  gives position, scale, blur and opacity per frame. Tool: `projects/reel-21/reanimate/text/track.py`
  (spec and pass bar in `spec.md` there). It needs one word alone in its box; groups and
  letter-by-letter builds still need the frame sheet.
- **Choppy text = whole-pixel rounding (reel-21).** Slow drifts (0.3 px a frame) rounded to whole pixels
  sit still 3 frames then jump; faster ones hitch 1-1-1-2 px. He felt it as "a little choppy". Draw text
  with `cv2.warpAffine` at float positions and scales on premultiplied RGBA (no dark blur fringes), and
  let blur fade to zero instead of switching off below a threshold. Code: `place()` in
  `projects/reel-21/work/text_fx.py`. Verify by drawing on black frames and checking the per-frame
  centroid steps are even.
