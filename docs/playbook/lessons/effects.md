# Effects that worked

Read when: Picking or building an effect or graphic (copy the code, never import across projects).
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **He wants grain on his footage** ("raw and authentic"): picked **medium** from a full-size none / light / medium /
  heavy comparison (strength 0.06, grain size 1.6 px, midtone weighted, 16-field bank). `projects/reel-10/work/look.py`. [r10]
- **Poster "behind" him and the machine (reel-28, 2026-12-16):** a graphic placed on the wall behind him needs
  two front mattes. (1) Him: MediaPipe selfie_multiclass alone dropped his forearm at the bottom of every rep
  (thin, moving, low model resolution); he caught it on the timeline ("my left forearm is not looking proper").
  Union it with rembg u2net_human_seg run on a crop around the graphic (700x700, about 0.3 s a frame, 3 workers in
  parallel): that keeps the whole arm and hand. isnet-general-use broke the arm up. (2) Machine parts in front: a
  belt-squat handle is part of the lever and MOVES (rest pose, then about 115 px right and 65 px up once loaded),
  so trace each pose as a thick spline and track the lift and rack frames by template matching. Phone shake was
  only about 4 px. Move the graphic so a machine part clearly crosses it, or the overlap reads as a clipped corner.
  Code: `projects/reel-28/work/build/` (comp.py, handle2.py, track.py).
  The union is `max(MediaPipe, u2net crop mask, handle mask)` in `comp.py`; u2net runs once per frame in
  `u2run.py` (1200 frames, 3 workers). Check stills every 0.3 s across each whole rep, not only at his note
  times: they were "not very accurate" and the problem was on every rep. [r28]
All in `projects/reel-03/work/build/fx.py` (helpers) and `edit.py` (beats). Deterministic (seeded) so re-renders match.
- Light-snap silhouette from one photo: normal for a beat, flash to blown-out white with rays, body to black, one
  flicker, cool to blue. `back_layers`, `sil_frame`, `b_snap`. [r03]
- Rim light that builds on a moving person, then a glowing yellow-green grain fill with sparkles, scan bands and a few
  dark flicker frames, timed to words. `b_want`. [r03]
- Glowing outline of a moving person (dilate - erode of the matte, blurred glow). `b_ghost`. [r03]
- "Lightning" from footage: Canny edges of a lift, dilated and glowed white. `bolt`. [r03]
- Pixelated to clear: block size shrinks while random cells pop clear. `b_pixel`. [r03]
- Burnt film: framed picture with soft edges, dust and scratches, flicker, burn to warm then black. `b_okay`, `soft_frame`,
  `film_dirt`. [r03]
- Fluorescent tube flicker in a still: isolate the bright tube by luma, off frames = image x 0.22 without the tube. [r03]
- Two-colour ramps (`tint_bw`) give the green, teal, blue, orange flashes of a flurry fast and consistently. [r03]
- Ink illustrations, printed-paper look, Seneca posters, brush wipes: reel-01 / reel-02 `illus.py`, `reel_scene.py`. [r01][r02]
- Vlog overlay pack (REC, vlog titles, VLOG on blue, REC iris): `.claude/skills/vibe-mini-vlog/scripts/vlog_overlays.py`.
  White-on-black designs use Screen blend (1-(1-a)(1-b)); the blue VLOG (7) and the lavender REC circle (12) need a
  colour key with mode "normal" so their dark parts stay dark. Hold the last frame to stretch a design. [vlog]
- Making 16:9 overlays vertical: find the text blocks from the max of all frames, dilate (70x46 px; wider when spaced
  words must stay one row: 170 for the clocks, 300 for "a day in"), keep left/right/centre anchors, spread rows over
  y 230 to 1400, push colliding blocks down. A full-frame circle stretched to 1080x1920 becomes a nice tall oval iris,
  but paint over the stretched copy of its text before pasting the sharp one. [vlog]
- **Moody warm grade, approved from stills first time** (reel-04 `work/build.py`, `look()`): per-clip levels from a
  mid frame applied at half strength, curve with gamma 1.12, gentle S, highlight roll-off above 0.82, lifted blacks
  (0.035), split tone (teal shadows, warm highlights) as a per-channel LUT, saturation 0.82, halation from highlights
  above 205 at quarter res (the first try at 190 smeared orange on frame edges), vignette 0.42, grain 0.035 from a
  16-field bank. About 0.5 s per 1080x1920 frame including moves. [r04]
- Revision splice tool: `projects/reel-04/work/splice.py` swaps re-rendered ranges into the previous master frame by
  frame and prints which frames changed, so you can prove only the noted seconds moved. [r04]
- **Animating a flat logo image (reel-05):** split it into layers with connected components on the ink (threshold
  min(RGB) < 170, then grow labels 4 px for anti-aliased edges) plus a few hand rules (a seam line between merged
  shapes), and "colour to alpha" over white so the layers composite back to the exact logo. Solid white bodies: a
  hand-traced outline polygon beat every closing/hole-fill trick on open line art. Upsample layer crops 2x with a
  sharpened alpha so zoomed-in shots stay crisp. End by blending into the exact reference so the last frame matches
  pixel for pixel. Code: `projects/reel-05/work/layers.py`, `fills.py`, `scene2.py`. [r05]
- **Logo reveal kit (reel-05), copy from `projects/reel-05/work/`:**
  - Night line art: neutral ink recoloured white with a soft additive glow on the dark sky, red parts keep their red;
    a soft white bloom from the joint at the lock hides the switch to black ink on white (`scene.py`, `place`, `bloom`).
  - Speed: horizontal box blur sized from the per-frame displacement (about 0.5 x px per frame) on the layer.
  - Smooth motion: PCHIP keyframes for positions (continuous speed, add a duplicate end key so it lands at rest)
    and smootherstep for cameras (`scene2.py`, `BIKE_L`, `CAR_L`, `CAM_S`).
  - Parallax: two cameras, scenery zoomed 1.6 to 1.8 and vehicles 1.12 low on screen, both easing to identity on the
    lock, so the end frame is the logo exactly (`scene2.py`, `M_scenery`, `M_vehicle`).
  - Speed streaks smeared out of a vehicle's back at quarter resolution also hide a flat cut edge (the logo's bike
    is cut along the seam where it meets the car) (`scene2.py`, `streak`). Draw all streaks before all vehicles, or a
    streak paints over the other vehicle.
  - Sun rising behind mountains: clip the disc per column at the logo sun's own bottom edge, so it lands exactly as
    drawn. Red flash ring around a letter looked like a stray circle over the tagline; a short red glow behind the
    letter worked. A wide soft "sheen" on black letters reads as a smudge; a 14 px glint works.
  - Wordmark: letters slam or rise in 0.035 to 0.05 s apart, the red A lands last with a small hit; an orange light
    streak under the word that opens into the tagline (his storyboard idea). [r05]
- **Lemo Urban Sketch film kit (reel-08, `projects/reel-08/film/film.js`):** colour withheld as story (ink-only
  flashback strip, one coral dumbbell that lifts off line by line with `drawPen(..., from)` plus coral crumbs on
  "slowly disappeared", colour blooming back on "starting again"); a sticky-note week tracker ticked on the words
  "five days a week" then scribbled out on "then life happened"; breath drawn as ink curls; an empty thought bubble
  on "nothing." with a 0.4 s punch-in shake; a checklist written in the sky (ticks, coral strike-throughs) on the
  spoken words; a page turn to a blank "Day 2" page as the series ending. Camera = eased keyframes for designed moves
  and a pre-simulated spring (240 Hz) for the follow. [r08]
- **Colour arriving around a moving subject:** a colour front that trails just ahead of her left big white "holes"
  on screen. Sweep the colour across the whole view in about 2 s and keep it ahead of the camera. Text written in
  world space next to a walker must be placed ahead of her (about +330 px), or it scrolls off half written. [r08]
- **Exercise figure in code (reel-09):** a small 3D rig (torso from cross sections, tapered limbs, ellipsoid head)
  projected orthographically and drawn flat with skia-python (preinstalled; pycairo is not). 0.04 s per 1080x1920
  frame, so a 15 s video renders in about 20 s. **A pure side view hides the elbow-to-ribs gap** (it points at the
  camera): use a front three-quarter view (55 deg) and curl with the far arm, so the arm sits outside the body
  outline and the gap shows as clear space; slim the waist (V-taper) so the gap reads. Pinned elbow = upper arm
  pulled in onto the ribs, shoulder raised with a trap line, hitchy 3-step lift + tremor, red glow and ring on the
  contact spot; free elbow = cosine 2 s up / 2 s down, elbow drifts 6 deg forward, dashed green dumbbell arc.
  Code: `projects/reel-09/work/fig.py`, `scene.py`. [r09]
- **Pixel RPG graphics layer over real footage (reel-11), approved from stills first time**, in plain Python, no
  library engine: native 216x384 grid scaled x5 nearest-neighbour; ENDESGA-style palette; 4x4 Bayer dither for every
  gradient; 16-bit blue windows (ink / white / silver border, dithered blue fill); Press Start 2P at 8 px native
  (`vibe/fonts.py "Press Start 2P:400"`, PIL draws it without anti-aliasing at that size) with a 1 px ink shadow; ASCII
  sprites with an automatic 1 px ink outline (hero with beard, friend with red cap, shield, hand cursor); a hand cursor
  that bobs 1 px at 4 Hz and stops when a choice is made; mosaic transitions (block size steps, never alpha fades);
  3-2-1 px screen shake; a glitch tear-away (row blocks shifted, RGB split, one inverted frame) into real footage; the
  physique photo shrinking into a pixel-framed card for the end card. Beats: quest window, calendar pages flying, day
  counter, CHOOSE PLAN menu with an undecided cursor, 99 % loading bar, SAVE GAME, couch + BODY FAT +1, item fanfare,
  [LISTEN] [SKIP], quest log. 0.35 s per 1080x1920 frame; render in 4 parallel ranges.
  Code: `projects/reel-11/scene.py`, `timeline.py`. [r11]
- **Face circle with the head breaking out (reel-11):** a pixel-stepped circle (mask drawn on the native grid, so its
  edge has pixel steps), 2 px gold ring + 1 px ink, warm gold-to-orange dithered fill so the face pops off the cool
  world; his matted frame scaled `0.62 * r / 60`, placed so the hair top sits about 105 px above the circle top; the
  alpha is clipped to the circle below the centre line and free above it. Move and resize it per beat so it never
  covers UI or real photos. `face()` in `projects/reel-11/scene.py`. [r11]
- **Manga hybrid over real footage (reel-12), copy `projects/reel-12/work/mg/`:** paper #F3F0E8, ink #121212, one
  red #F03C1E (stamps, ticks, anger marks only). Every grey is a dot screen (`dot_tone`), focus lines are tapered
  wedges re-seeded 10 times a second (boil), panels ink in right to left in 0.12 s with an 8 px border, shouts are
  three-layer slam lettering (`sfx`), impact = 2 inverted frames + a decaying shake. His head breaks out of a manga
  circle (ink ring, paper rim, screentone + focus lines inside) with a 12 px paper rim + ink outline where it leaves
  the circle; the circle moves and resizes between sections (`KEYS` in `scene.py`). Real photos, clips and Codex food
  stay full colour inside ink panels. Benefit illustrations in `benefits.py` (gauge, age chart, flame + kcal counter,
  sugar line smoothing, X-ray bone, shield, hourglass, cloud to sun, moon + Zzz); clip drawings to their panel
  (`Pen.done(clip=...)`) or sliding elements spill onto the page. [r12]
- **Vox-style torn-paper explainer (motion graphics pack, 2026-11-24), copy `.claude/skills/vox-explainer/example/`:**
  red #B8312A, cream #F1E6D0, paper #FBF7EE, navy #14213D, yellow #F2C230, Anton for headlines, JetBrains Mono for
  labels. Torn sheets = a jagged path cached per seed (same paper every frame) with a 10 px white fibre fringe under it
  and a soft shadow; halftone = a 16 px dot pattern at 6 to 12 % inside big colour sheets; grain changes on twos.
  All motion goes through `twos(t) = floor(t*12)/12` at 24 fps (checked: consecutive frames differ only every second
  frame). Photo cards keep the photo unfiltered inside a torn white margin. The question's first line must already be
  landing on frame 0. Sound: Openverse CC0 paper flips on every landing, a swoosh on each paper wipe, a soft thud under
  the big word, a marker for the circle and highlighter, peaks placed on their frames (`example/mix.py`). Render with
  `tools/seek_render.mjs`: 14 s at 24 fps in 47 s, 24.7 MB at crf 14. [mg-pack]
- **Vox photo parallax (stills that feel like video), skill `photo-parallax`, tool `tools/parallax.py`:** learned from
  the reel "How Vox makes images look like videos". Split a deep photo (clear foreground / midground / background)
  into layers, patch what each layer hid, space them in depth, move the camera slowly. Here: Depth Anything V2 small
  (ONNX, CPU, from GitHub releases since Hugging Face is blocked) splits by depth; `--subject` (rembg isnet) gives the
  main subject its own crisp layer, ranked by its feet so it stands in front of its ground (the depth model alone
  lumped the cable car in with the rocks). Patch = Telea rim + push-pull inside + texture mirrored from the hole edge,
  faded to grain deep inside (mirrors of mirrors make streaks); ignore a 2 % border strip (old prints have dark edges
  that turned the fill black). Each layer reaches 10 % of the image size under the nearer one, or a dark seam shows
  above the bench at the end of a dolly. 6 s dolly-in 0.22: front +28 %, back +5 %, reads well on a phone. Layers
  in 3 to 8 s, a 6 s 1080x1920 render in about 33 s. Tested example: `.claude/skills/photo-parallax/example/`. [parallax]
  He reminded: "You have codex image generation don't forget". So the hidden areas are painted by Codex by default
  (`--plate codex --remove "<all the near things>"`, about 1 minute): it kept the framing to 0.1 px and painted real
  sand, crowd and shadows, far better than any code patch. Prompt with the image goes after the text: `codex exec ...
  "<prompt>" -i photo.jpg` (with `-i` first, Codex reads the prompt as another image path and waits on stdin). [parallax]
  He also reminded: "we use this for vox motion graphics". So parallax lives inside the Vox kit: `kit/parallax.js` in
  the photo-parallax skill, tested shot `.claude/skills/vox-explainer/example/parallax.html`, layers made with
  `--web 1600` (WebP + layers.js, 0.5 MB). Camera smooth on real time while graphics step on twos; `focus` on the face
  (a centred push hid his head under the headline strip); captions and strips off the face and off the nearest layer.
  When saving a new technique, wire it into every skill that would use it the same day, not just a standalone tool. [parallax]
- **Premium podcast caption look, from a Pinterest before/after reference (reel-18, approved).** Warm grade as one
  per-channel LUT (gentle S curve, R x1.05, B x0.86, brown shadows) plus a radial vignette and a darker lower third
  behind captions. Two-tier lower-third captions: small white Helvetica Neue Medium (50 px) setup words, then the key
  phrase in Bodoni 72 Book Italic with a 3 px stroke (faux bold), 150 px, gold gradient (255,236,184 to 226,166,74
  RGB) over a dark drop shadow and a soft gold glow. Full-screen cutaways every 4 to 6 s: halftone (10 px dot cell over
  a 38 % dimmed photo so the subject still reads), gold card (light-gold wash top left behind a Bodoni Bold
  headline, a classical Codex painting bleeding off the right, a diagonal light sweep), and a dark low-key photo with
  the key phrase in gold. Codex painted all six cutaways (Atlas, blacksmith, couch at night, empty gym, ovation,
  half-rep lifter). Code: `projects/reel-18/work/style.py` (`grade`, `sprite`, `card_base`, `draw_card`,
  `draw_block`), renderer `work/render2.py` (`stills`, `sheet`, `video a b out [half]`), spec `refs/style-spec.md`. [r18]
- **Before/after showcase layout (reel-18 v5), measured from the reference at 720x1280 and scaled x1.5:** orange
  paper background (BGR top middle 48,150,232 to edges 10,64,188, fine grain std about 2), AFTER panel x402 y425
  626x1108 in front, BEFORE panel x52 y596 456x811 behind its left edge (raw cut, black and white, no captions, keeps
  showing the speaker during cutaways), 18 px rounded corners, soft drop shadows, labels in Helvetica Neue Bold
  (AFTER 84 px, BEFORE 62 px) in ink BGR 5,16,90 that fade in letter by letter (0.07 s stagger from 0.1 s) and erase
  right to left in the last 0.6 s. Code: `projects/reel-18/work/showcase.py`, render with `SHOWCASE=1`. [r18]
- **Palette swap of a finished reel without its project [reel-23]:** black-and-red graphics turned white-and-red on
  the rendered video: un-composite each pixel from black and re-composite on white (neutral ink -> near black, red ink
  keeps its red), but keep photos and his cut-out untouched. Photo detection: solid textured blocks that have real
  content (not just black + red, which is type) and few dark pixels or real colour. His old keyed cut-out gets a
  MediaPipe matte, eroded 2 px to drop the dark fringe; white caption words on his hair stay type.
  Code: `projects/reel-23/work/recolor.py`. He allows rebuilding an element when editing it directly looks bad.
- **Every meme or photo insert holds about 2.4 s or longer.** Inserts timed tightly to their words (1.0 to 2.2 s) got "the
  assets appear and disappear too quickly. The viewer is not getting any time to register what he is watching". Start
  the insert at the beginning of its line and let it run on into the next line, without touching the voice cut; chain
  neighbours directly instead of flashing back to him for under half a second. `BEATS` in
  `projects/reel-33/work/overlays.py`. [r33]
- **The same cadence rule covers motion graphics and the edit itself (said again on reel-35).** "The viewer is not getting
  the time to see anything"; graphics must also leave "time to see what is happening on the screen" and fit "with whatever
  I'm saying". So: count the hold from when the graphic has finished animating, give anything with text enough time to
  read it, start it with the line it illustrates, and use fewer, longer visuals. Write each hold in seconds in the beat
  sheet and check it before the stills. [r35]
- **Reaction memes and GIFs go on the plain video, raw [reel-29].** For a quick reaction asset (anime facepalm, a cooking GIF) he said: no cut-out, no circle, no rounded corners, "use them as it is", for "a natural raw feeling and not an overly edited feeling". Lay the asset straight on the normal talking-head frame in empty space clear of the face (top right there), hard cut in and out, GIFs at their own frame rate, looped. Crop off other sites' watermarks. `projects/reel-29/reactions.py`.
- **Recipe / screenshot cards with Codex dish photos [reel-29].** One card per recipe (1000x1020: Codex photoreal dish photo 1536x1024 cropped to 440 px, title, macro chips with the protein chip in the accent colour, Ingredients and Method columns in Inter Medium 25), switched on each spoken "this" with a 0.38 s slide (new card in from the right, old one out left), him in the circle below. Condense each recipe to 6 ingredients and 5 steps so it reads in a screenshot. Codex photos bring Instagram's "AI info" label (he was told, kept them). `projects/reel-29/recipes.py`.
- **Meme labels on a still: bubble and arrows [reel-29].** Speech bubble drawn as one shape (body plus tail, no seam) that grows from the tail tip (scale 0.55 to 1 with a fade), arrows that draw along a curve, white pill labels "You" and "Me". Use screen coordinates, not card coordinates. `projects/reel-29/meme.py`.
- **A meme clip over his face, rough [reel-29].** 340x434 rectangle centred on the head-pop position (top at y 1150, covers his hair), the clip's best 1.5 s (hands on head, grin) for the line, hard cut in and out. `conf_overlay()` in `projects/reel-29/reactions.py`.
- **Kallaway page scenes:** set `data-start` a little before the scene's first frame, or rounding gives one black frame. [r35]
- **A study on screen [r35]:** crop the PubMed page to journal, title, authors and PMID (no browser tabs), show it as a white card, highlight
  the two or three words that make the point, then move the card up and grow one bar per dose under it as he says each number. 8.8 s in all,
  approved without a note. Scene 2 of `projects/reel-35/mg/panel/index.html`.
- **Two outcomes from one cause: a pipe with a valve** [r33]. Surplus runs from a funnel, first into the photo on the left, then the valve turns and it
  runs into the photo on the right; title, label and the grey side switch with it, and the second side holds 2.4 s. Codex photos of the pipe (left and right are edits of one image),
  liquid moved in code: `projects/reel-33/work/fork.py`. Good for any "do this or that happens" line.
- **His waist growing week by week** [r33]: his real mirror selfie, then Codex edits of that same photo for weeks 2 to 4, hard cut on each "week", and one
  yellow tape drawn in code that gets longer. The real photo gets HDR, face at half strength. `selfie()` and `tape()` in `projects/reel-33/work/broll.py`.
- **Parallax failed on the red tee gym photo** [r33]: halos, a doubled light tube and his face pushed out of frame. A plain slow push was right.
  Look at the parallax stills before planning it for a gym photo with lights behind him.
- **Gym montage ending** (reel-36, he asked for "a fast-paced portion that just keeps playing till the end"): 7 shots of 0.57 to 0.83 s over his last lines, every cut on a kick or snare, one full lifting
  phase per shot sped up about 1.4 to 2.2 times, his strongest face shot last, a 5 % push inside each shot, one short caption line at a time. Quick shots are right here; the 2.4 s rule is for graphics.
  `projects/reel-36/work/gym/make.py`. [r36]
- **Hook picture for a "this turns you into that" claim** (reel-36): person before on the left, after on the right, the food in a bowl between them, a red arrow drawing itself from left to right in
  0.75 s, the claim on the seam, him talking below. Approved from 4 placements shown as stills. `projects/reel-36/work/hook/` (`stills.py`, `soy.py`, `arrow.py`, `build_layers.py`). [r36]
- **Study scene** (reel-36): the paper alone and big while the highlighter runs, then it glides up, he comes in below, and "Testosterone / Estrogen NO CHANGE" land as he says them.
  `study_card()` in `projects/reel-36/work/scenes.py`, `content()` in `work/render.py`. [r36]
- **"Top N" joke list as split scenes (reel-37):** a Codex picture of the bad outcome + the real paper with a yellow marker on its title words on top, him below, caption on the
  divider. Under the bulking band put the divider at 960 (not 1060), or his mouth falls into Instagram's caption zone. `projects/reel-37/work/scenes.py`. Keep people in the pictures invented (Codex), never a stranger's clip as the joke. [r37]
- **Marker on a paper's title: snap to whole words (reel-37).** Boxes typed by hand started in the middle of words. Give the line's top and bottom plus first and last word number; `mark()` finds the
  words from the gaps in the ink. The marker runs .1 to .65 s after the cut, so scenes of only 1.2 to 1.4 s still read. `projects/reel-37/work/scenes.py`. [r37]
- **Codex pictures behind a paper card:** keep the point of the picture in the top 60 % of the frame (the skinny fat belly was hidden and had to be made again). If Codex says it could not save, the
  file is in `~/.codex/generated_images/`. Prompts: `projects/reel-37/work/img/gen.sh`. [r37]
- **Strength progress = a race [r41]:** the same lift from two days side by side (537 px wide each, uncropped), both starting on the same first push, real speed, no cuts, a live rep count under each side that goes up at the
  lockout. The newer count turns red only once it passes the old total. Same HDR strength on both sides so the comparison is fair. Approved without a change to the idea or timing; all revisions were text and layout.
  Rep and lockout frames come from tracking the weight plate with optical flow, not by eye (he thought +1 rep, it was +2): `projects/reel-41/work/reps.py`, layout and counters `work/scene.py`. No competitor in his list of
  82 had this format (caption search only). Two 720p uploads are enough for it, since each clip is shown smaller than it was filmed.
