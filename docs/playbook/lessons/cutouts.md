# Cut-outs (mattes)

Read when: He or an object is cut out of the picture.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Face visible throughout, as a head popping out of a circle (reel-11).** He showed a reference (a presenter in a
  rounded box whose head breaks out above it) and asked for a circle instead. His face may move around and change size
  between beats as long as it is always visible. Sample: pixel-stepped circle with a gold ring and warm dithered fill,
  head unclipped above the circle's centre line, rembg `u2net_human_seg` matte (clean on his room footage, mic and
  hand included). Code: `projects/reel-11/work/sample/sample_frame.py`.
- **No single model does it all.** Compare on the actual image before committing: [r03]
  - MediaPipe selfie_multiclass: good person region, rough edges, lumpy heads. Class 1 = hair (useful), 0 = background.
  - rembg `u2net`: cleanest body outline on stills, misses hands and hair above an arm.
  - rembg `u2net_human_seg`: good on video frames of a single person; merges people standing close behind.
  - rembg `isnet-general-use`: catches hands and fingers.
  - Best recipe for a still: max(u2net, isnet x dilated MediaPipe person) + MediaPipe hair and person in the head area,
    close, keep the largest component, soft edge. Draw props (a phone) in by hand as a polygon.
    Reference: `projects/reel-03/work/matte/make_c07_alpha.py`.
- **Never remove a background person with a straight cutting line.** It leaves a hard vertical edge on the subject.
  Fade the effect out with a smooth ramp on that side so it reads as shadow. [r03]
- Mirror selfies: hand and phone mix together, the arm over the head hides the head's top. Check those areas. [r03]
- Floral sofa (reel-01/02 home footage): rembg keeps the sofa; refine with MediaPipe:
  `projects/reel-02/work/refine_matte.py --grow 6 --thresh 0.3 --kill-florals --solid-below 0.68`. [r02]
- Per-frame mattes of a clip: cache to `work/matte/<clip>/NNN.png` so re-renders don't recompute. [r03]
- **His room talking-head footage (pink sheet, grey tee, mic in hand): rembg `u2net_human_seg` alone is clean**, hair,
  beard, mic and hand included, no MediaPipe refinement needed. Keep the largest component (dilated 9 px so the mic
  stays). 983 frames of 1080x1920 took about 10 minutes as two parallel jobs (about 1 s a frame each).
  `projects/reel-11/work/matte_frames.py`. [r11]
- **Hair edge on his room footage (reel-12):** rembg `u2net_human_seg` keeps bits of the beige wall at the top corners
  of his hair. Fix at compose time: inside the top 22 % of the matte and within 60 px of its edge, drop pixels with luma
  > 82, then darken what remains of the soft edge toward the hair tone (despill). A first version without the edge
  limit punched a hole in his forehead. `face_circle()` in `projects/reel-12/work/mg/manga.py`. [r12]
- **Cut-out of his room footage onto a new background (reel-14 v2):** the reel-12 hair-edge fix (drop pixels with
  luma > 95 within 40 px of the matte edge) must be limited to the hair band (matte top row + 300 px): run over the
  whole head it ate his ears and cheeks. Scaling him to 0.82 (bottom anchored) leaves room for titles above his head
  but cuts the shoulders in a hard vertical line at the old frame edge: fade the matte over the outer 170 px.
  `edge_fix()` and `his_layer()` in `projects/reel-14/work/build2/scene2.py`; mattes `work/matte_frames.py`. [r14]
- **rembg subject cut-outs fail on patterned clothes and backgrounds (reel-15).** A hanging embroidered coat came out
  with holes and a halo; an artisan on a patterned carpet and a woman with a boy left fringes. Only the hero (dark coat
  on a plain street) was clean. Check every parallax subject at full size; fall back to a slow push on the whole photo
  (`render_flat` in `projects/reel-15/scene.py`) when the edge isn't perfect. [r15]
- **Gym footage (pull-ups from behind, rings and straps on the rack behind him), reel-17:** rembg `u2net_human_seg`
  alone grabs the gymnastic rings and bar pieces near his hands and head. MediaPipe multiclass class 5 ("others")
  is what catches the rings, so build the person mask from classes 1-4 only (hair, body skin, face skin, clothes),
  threshold 0.5, dilate 9 px, then multiply with rembg. Fill holes inside the body (the neck gap at the top of a rep)
  by flooding the background from the frame border, erode 1 px, and push body colour into the 8 px edge band so the
  blurred hair loses its wall-coloured fringe. The bar knob inside his fist stays in the matte (a fist around nothing
  looks wrong). About 0.7 s a frame at 1080x1920. `matte()` and `decontam()` in `projects/reel-17/work/render.py`. [r17]
- **Facecam bubble with the head popping out [reel-23]:** circle in the bottom-left corner (it can run off the left and
  bottom edges), his video inside, his head and hand free above the circle's centre line. Composite once with
  `alpha = circle + (1 - circle) * matte * free`, never in two passes (two passes left a faint ring line through his
  hair). rembg alone kept the wall photo behind him: gate it with the MediaPipe person mask, then keep the biggest blob.
  **A hand that enters from the edge of his camera frame looks like "somebody else's palm stuck on my head"** when the
  arm ends inside the canvas: place his frame so that edge lands off-screen. Code: `projects/reel-23/work/bubble.py`.
  rembg at half resolution plus 2 parallel workers (`work/matte_worker.py`) took the hook from ~17 to ~7 min.
- **Screenshot on screen + circle pop: bottom centre beats the corner [reel-29]:** with a Reddit post in a card on top,
  he asked for the circle in the bottom centre (a bottom-left circle left a dead grey area on the right). Centred, his
  frame's edge lands inside the canvas, so limit the breakout to a column around the head
  (`free = (y < CY) & |x - head_x| < 215`), or a shoulder pokes out of the circle and ends in a hard line.
  Post card camera + marker highlights timed to his words: `projects/reel-29/scene.py`.
- **Head pop over a dark brick wall: rembg alone looks pasted on [reel-29].** He said "my head popping out of the
  circle is not looking proper": half-res u2net gave blobby hair with flat tops and notches, and lost the back of his
  head when he tilted it (dark hair on dark brick). Fix: max(rembg, MediaPipe person confidence), guided filter on the
  frame (`cv2.ximgproc.guidedFilter(img, comb, 8, 8e-4)`, keeps the real curls), never grow more than ~6 px past
  `comb > 0.5`, biggest piece only, 9 px opening for brick specks. `matte2()` in `projects/reel-29/scene.py`.
  Check head crops at full size across 6 to 8 moments before sending stills.
- **A fuzzy mic drops out of the cut-out** on some frames: close small holes below the hair (`matte()` in `work/comp.py`). [r35]
- **Centring a cut-out exposes edges the screen side used to hide:** check where the camera cut off his arm and any
  laptop he holds. `meal_matte()` strips the laptop rim and fades the wrist (reel-35). [r35]
- **[reel-23] First bubble still had his head too low:** I guessed the face position in his raw frame. Measure the face
  (eyes, chin, hair top) on a real frame first, then place it.
- **reel-25 (2026-12-04): cut-out over a graphic ("he pops in front of the panel").** Footage full screen, graphic
  over the top, him composited on top. Mistakes that made it "bad in places": rembg run on a thin crop loses his
  hair against a dark gym (always matte the whole frame, then crop); a wide matting band smears arms (use the
  closed-form band only around MediaPipe's hair class, keep rembg's sharp edge elsewhere); lone fists, bags and
  machine bits floated over the panel (pop out only when his head crosses the panel edge, keep the component with
  his head, drop islands, kill the machine's yellow stripes). Re-estimate foreground colours (pymatting) so no gym
  halo stays in the hair. Code: `projects/reel-25/work/matte.py`, `frame()` in `projects/reel-25/work/body_scene.py`.
