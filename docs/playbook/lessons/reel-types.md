# Recipes by kind of video

Read when: Cinematic, meme, podcast clip, reaction, posing, car, vlog, Kallaway, intro, montage, trial reel.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- Planning an Instagram **mini vlog series, mostly vertical 9:16**, in the camcorder overlay style of a reference reel he
  shared. Everything for it is in the skill `.claude/skills/vibe-mini-vlog/` (reel breakdown, overlay pack in horizontal
  and vertical, compositing helpers, episode template). Load it for any vlog / day in my life video. [vlog]
- **Cinematic edits of everyday footage open in the middle of the action.** In reel-04 (him working at his desk) he
  cut the walk-in and sit-down: "begin with me already sitting and working". Start on the activity already going;
  walk-outs at the end are fine. Learning pieces stay private, so no blurring of client names on screens. [r04]
- **Overlays on a cinematic edit: engaging but never distracting.** His brief for reel-04: overlays should keep it
  engaging "but not so overwhelming that the viewer feels distracted by the editing instead of connected to the
  subject's world". What he approved first time: only 4 moments (open, drop, breath, ending), small lowercase lines
  naming the feeling ("the quiet hours", "locked in.", "the world goes quiet", "same time tomorrow."), pack text that
  doesn't fit masked out (V4: kept WORKING + REC only), nothing over the fast montage, and the V12 REC iris closing
  to black as the ending (rebuild its mask: eroded lavender area, no blue fringe; clip the last line inside it).
  Code: `projects/reel-04/work/overlays.py`. [r04]
- **He may answer a first draft with a storyboard** (numbered AI frames, reel-05): treat it as the plan for order,
  look and staging, rebuild it in code (never just crossfade his frames), drop the number badges, and keep the end
  frame exactly his logo. Ask for sound in the same pass he asked for it. [r05]
- **reel-05 outcome:** shown both, he chose the first code-built logo reveal (v1, 2.5 s: night sky, white line-art
  car and bike lock together, flash to white, letters slam in, red A last) over the version rebuilt from his own
  storyboard (v2). Keep earlier versions alive and offer the choice; don't assume the newest wins. He noticed v1 had no
  sound: when sound is approved for one version, add it to every version you send. Reuse paid SFX by retiming
  (`projects/reel-05/work/mix_v1.py` imports `mix.py`). Intros: about -13 LUFS, peak -3 dB, engines panned with the
  vehicles. [r05]
- **He also makes brand intros** (reel-05: "Automance", a cars / bikes / road trips channel): 16:9, very short
  (2.5 s asked, 3 s for the storyboard version), used as a channel intro, the logo image he supplied is the last
  frame. He states the idea in a few lines (dark sky start, car right to left, bike left to right, dynamic text) and
  asks "first confirm if you understand": restate, propose how to get from dark to the white logo, ask format,
  length, sound and use in one message. [r05]
- **Reposting an Instagram reel on YouTube Shorts:** Bollywood songs get the Short blocked by Content ID. He wants the
  song swapped for an ElevenLabs track with the same energy, and the quiet beat under his talking replaced too, while
  the picture and his voice stay exactly as they were. Suggest a Private YouTube upload first: YouTube Studio's "Checks"
  step lists every matched range. [r06]
- **Meme template swaps (reel-07):** he sends a meme reel (caption on black above a funny clip, a brand logo below) and
  a new caption line. He wants the same clip and sound, only his caption; the other brand's logo removed and nothing in
  its place (he said no to a handle); proper brand spelling ("ChatGPT", not "chatgpt"); the footage's TV channel mark
  hidden with a small zoom (4.6%: crop 24 px off the left of the 720 wide band). Measure the template's bands (caption
  lines, video band, logo) with row maxima, re-render the caption crisp at 1080x1920 in Inter SemiBold sized to the
  original line width, copy the audio bit-exact. 12 s render takes seconds. Code: `projects/reel-07/work/`. [r07]
- **People in Lemo animations: never use the urban-sketch engine's tube figure for a main character.** On reel-08 the
  user said "the human itself looks weird" (pipe arms, baggy hips, blank oval face). Fixed in one round with Codex:
  a 4-view character sheet first, then each pose with `--ref <sheet>` (mirror selfie, bent over out of breath, a
  4-frame walk cycle on one sheet, waving); all came out consistent on the first try, about 30 s each. Cut out with
  `projects/reel-08/work/cutout.py` (colour-to-alpha silhouette for a paper knock, black-hat ink lines so the pen can
  still draw her before the colour blooms, walk sheet split at column gaps, torso-centre anchor). Drawn by `her()`
  in `projects/reel-08/film/film.js`; a waving hand = the forearm region rotated a few degrees around the elbow. [r08]
- **People on screen must look like real people to him,** even in a sketch style: his only note on round 1 was the
  figure ("looks wierd"), not the story, captions or camera. [r08]
- **Form explainers for Telegram (reel-09):** he makes short "Current vs Correct" exercise clips (red vs green,
  15 s, 9:16) for clients who watch muted. He said **no sound effects** on this one: the house sound design rule
  gives way when he says so. He sends a full written brief (scenes with times, text, rules) and asks "first tell me
  what you understand": restate it, flag clashes, give defaults in brackets. [r09]
- **Home workout reel (reel-10):** he sends many phone clips split in parts (5 recordings, 21 parts, about 4 min) with
  no message: report each part in a few lines (what happens, best moments, problems like the waistband brand) and
  keep a running table. Then he answers in pieces: a reference reel for the hook, his own song, a look note.
- **Boxed visual hook (reel-10):** he liked a reference with a red scribble line-art head on black and the clip in a
  wide box in the middle, but "only for the visual hook, rest of the edit normal ratio". He chose a **generic head
  like the reference** (over his own silhouette) and no hook text. Built: Codex silhouette + code scribble lines
  (random walks steered back inside the shape, 170 strokes, mostly 1 px, 3 boil variants every 0.5 s), box at the
  reference's place (x 120 to 890, y 729 to 1125 at 1080x1920), song cued so the drop breaks the box out to full
  screen in 0.3 s. Code: `projects/reel-10/work/hook/` (`scribble.py`, `hook.py`). [r10]
- **"Flash band while posing":** shown two versions on the beats of the pose, he picked **strobe** (3 to 5 bright
  horizontal bands flickering on frames 0, 2, 3 of each hit, slight exposure lift) over a diagonal light sweep. Keep
  the first half second of a pose clean. `flash_band()` in `projects/reel-10/work/hook/hook.py`. [r10]
- **Talking-head reply reels (reel-11):** he reacts to someone else's clip, then answers it on camera with deadpan
  sarcasm (here: a village woman's "stop chasing perfection" English clip, then "I don't understand what is so
  inspiring about her" and a mock case FOR waiting for perfection, applied to fitness). He sends it as numbered parts
  ("1_part1..4" = her clip, "2", "3_part1..4" = his takes, retakes of the ending inside), then "That's it". Pick the
  strongest ending take (here "next Monday since 2020" + a sarcastic follow CTA) and say why. [r11]
- **reel-12 outcome and numbers:** approved at v2 after one note (list visuals). Manga hybrid kit worth reusing:
  `projects/reel-12/work/mg/manga.py` (screentone, focus lines, slam lettering, manga face circle with paper rim and
  hair-edge clean-up), `scene.py` (beats, captions with Hinglish transliteration table, list item box with counter
  and red tick), `benefits.py` (benefit illustrations: gauge, age chart, flame, sugar line, bone, shield, hourglass,
  mood, moon). Per-frame rembg mattes: about 2 frames/s per process, 3 processes for 1,800 frames in about 5 min. Full
  92 s render about 0.6 s a frame, 5 parallel parts about 8 min. Final: crf 18 slow = 89 MiB (4 parts), 2-pass
  2350k post file = 28 MiB (SSIM 0.979). Revisions spliced at keyframes and proved with framemd5. [r12]
- **Asset answers on reel-14 (reaction reel in Text Flash Cuts):** faceless *training* clips (pull-ups from behind,
  a press filmed from behind his head) are fine, unlike faceless physique photos; another brand's poster in his gym
  (INJA collagen) can stay, no crop; no extra held lines under celebrity photos. He adds famous people as proof
  ("Elon Musk and Steve Jobs to showcase people who dont live like normal people", then "Arnold too") and sends the
  photos himself, since Wikimedia Commons is unreachable from the container (connection refused, 000). Small photos
  (365 px wide) go in a framed card, never stretched full screen. He remembers clips from older sessions ("you have
  clips of me bench pressing"): raw video is never in git, so say so and ask for a re-upload; photos are in git on
  other branches (`git ls-tree -r origin/<branch>` + `git show`). [r14]
- **Flash cards are "a stun grenade" to him (reel-14 v1).** Text Flash Cuts cards held 2 to 9 frames (the style's
  own rule) plus 3 to 7 frame clip flashes: "several parts are so brief that the viewer doesn't know what the hell is
  going on". Every word, photo or clip must stay readable, about 0.8 s at least, whatever a style guide says. He then
  dropped the style for a reference he supplied (a premium dark red motion-graphics reel: cut-out subjects on deep
  red with drifting hairlines, condensed titles whose letters fade in scattered, captions that build word by word
  with a blur-in, a light grey section with red circles) and asked for the reanimate skill to copy it. Build of that
  look: `projects/reel-14/work/build2/` (fx2.py, scene2.py), spec `projects/reel-14/reanimate/spec.md`. [r14]
- **Podcast clip reels (reel-18):** he sends a YouTube link of someone else's podcast and wants the best parts pitched
  first (a table: source time, speaker, line, why it earns its place, plus what was left out and why). He approved
  the five-part pitch at once. Credit the show in the caption. [r18]
- **Kallaway planning: real B-roll beats motion graphics for "who I am" lines; every list item gets a visual.**
  On reel-13's Kallaway plan he asked for pictures, not text-only pills, on both lists: the three excuses got one
  glossy 3D Codex render each (DNA cracking red, spinning clock, syringe + question mark; prompt and style line in
  `projects/reel-13/work/plan/codex_excuses.sh`), and for "I work full time in tech, and I'm also a fitness coach"
  he wanted his own B-roll full screen ("gives more connection than just motion graphics"). Plan personal facts as
  type-20 B-roll from the start and ask for the clips with the plan. Hook: he wanted only two assets (him, then
  Toji), not a card per word. The planning table as a page with a Kallaway reference frame and a frame of his cut
  per row worked well for review: `projects/reel-13/work/plan/build_plan_page.py`. [r13]
- **Kallaway look on his vertical room footage: two compositing fixes (reel-13).** (1) The kit's FULL caption
  height (y 1165) lands on his nose: his face and beard fill the middle and the handheld mic sits on the chest, so
  FULL captions go on the wall above his head (`full.caption_y` 400 in `projects/reel-13/work/kal/compose.py`).
  (2) u2net also mattes the wall photo frame and lamp behind him, which pop out above the strip as a square. Limit
  the pop-out to 66 px above the strip and to dark (hair) pixels only (`popout_limit`, `popout_dark` in the same
  file). Check the strip top edge at full size on several stills before sending. Placeholders: dashed grey cards
  labelled with the asset (`.ph` in `projects/reel-13/mg/panel/index.html`) let him approve layout and timing
  before he sends any footage; he asked for this ("use a placeholder frame"). [r13]
- **"Movement looks like typical AI" = overshoot pops and hard swaps; he wants fluid motion and time to look (reel-13).**
  What fixed it: no easeOutBack pops; entrances fade, rise 26 px and unblur with easeOutQuint over 0.5 to 0.6 s;
  camera and state changes on smootherstep; elements glide to new positions instead of cutting (Toji slides in beside
  him, one canvas the camera glides along for a list, cards slide apart for a comparison). Every visual stays at least
  about 1 s after it lands: start a visual on the first word of its line, show all list cards at once and light each in
  turn, drop sub-second FULL beats, never let a scene end before its last element is readable (check with a script:
  `data-in` vs scene end). Captions as 2 to 3 word phrases split evenly per sentence, not single words.
  Kit changes: `projects/reel-13/mg/panel/kallaway.js` (`soft`, `data-keys`, `data-pulse`), phrase captions in
  `projects/reel-13/work/kal/compose.py`. Codex renders on black: convert to real alpha (brightness -> alpha,
  un-premultiply) instead of `mix-blend-mode: screen`, which shows black boxes inside a moving or filtered parent. [r13]
- **Kallaway look, his taste (reel-13):** (1) Photos in a graphic must be BIG: two cards side by side fill the width
  (490x735 each at 1080 wide) in the hook and the ending; 460x700 single cards were "too small, the viewer won't even
  notice". (2) Crop his own clips tight so he fills the card ("I am a very small subject in my own video"): head to
  hips, arms just inside (`make_seq.py --ch 0.56 --cx 0.465 --cy 0.44` in `projects/reel-13/work/kal/`). (3) Cards
  enter by rising from below with a soft fade, staggered ~0.2 s, already moving on frame 0. (4) Red strike-throughs
  over a list = "typical AI slop": never use them; end a list on its last item and put the turn line ("So I am going
  to show you what is possible") on his face as a FULL beat. [r13]
- **Let him pick the look from a live style picker (reel-13).** He wanted to change Kallaway's look "just enough to be
  original". A one-page picker with a live 9:16 frame of his own reel and 4 to 6 options per element (accent, ground
  and text colour, accent and title font, caption style, image shape, strip, background, transition, badge; Kallaway's
  original first, a contrast warning, Save to the page db) got a decision in one pass:
  `projects/reel-13/work/stylepicker/` (template.html + imgs.py -> style-picker.html). His bulking-series pick: light
  grey ground, manga screentone, red key word in captions, rest Kallaway. Light ground: Codex renders made on black go
  on dark rounded tiles; white image frames get a soft shadow. [r13]
- **reel-20 v2 notes (cordia style on a TEDx clip).** He swapped every drawn diagram (the golden circle as the spine)
  for literal visuals: someone on an iPhone, a crowd vs one red coat for "status quo", a MacBook whose screen spells the
  spoken line word by word. Typed text goes straight on the paper with a vignette, no box. A two-part punch line
  ("people don't buy what you do, they buy why you do it") gets two scenes, the key phrase of each big. Captions: white
  with a soft drop shadow on all footage and photos (an auto dark caption over his light shirt was unreadable). He
  reminded again to use Codex for images. [r20]
- **How he ran reel-20 (a clip of someone else's talk):** "download and transcribe this video" (a YouTube link), then
  "pick the best parts" with a hard length (30 s), raw cut first with no captions. He chose the full-screen 9:16 crop
  over the whole 16:9 frame in the middle. For a style edit he asked for the planning table as an artifact with a
  real reference frame from the style for every scene (`projects/reel-20/plan/build_page.py`), then gave notes per
  draft time ("at 5 seconds...", "on the 18-second..."). He asks for a **low-res draft after every round of notes**
  before the full render: offer it by default. He says "use whisper" when he wants it (overrides the Scribe rule for
  that session; local Mac has no ElevenLabs key). He sends his own stock clips (Adobe Stock 1080x1920 .mov) for
  B-roll beats and expects them used as the beat's whole picture. [r20]
- **Trial reels of a viral reel [reel-23]:** he reposts a winner as an Instagram trial reel with a new layout so it
  isn't flagged as reused content: same reaction and clip, new layout (her clip at 90% in the top-right corner, his
  facecam bubble filling the bottom-left), inverted palette, 1.1x speed (`setpts` + `atempo`).
- **Reaction hooks: the reacted clip starts the moment his camera lands [reel-27].** "I dont want a delay. This is
  short form content. Attention is money." A 1.0 s pull-out before the other creator's clip started was too long; cut
  as the camera lands (0.6 s) and let the card arrive on the cut. His phone pull-out is the visual hook; the turn to
  press play gets cut.
- **Vlog-order B-roll [reel-27].** Over a voiceover answer he wanted the B-roll as his day in order (home, gym,
  flexing, then the gym pan, cake, walk, dinner), not matched to each line: "For that we can use motion graphics".
  Ask which he wants before mapping clips to lines.
- **Card "behind me and my bench" in a busy gym [reel-27]: he rejected it** ("image behind me thing is not working")
  and asked for a plain centred overlay that may cover the B-roll. A small top-left card mostly hidden by his body
  reads as broken, not as depth. Offer behind-the-subject only where the subject overlaps a small part of the card.
  The matte code still works if needed: `projects/reel-27/work/fg_matte.py` (person matte x depth nearness).
- **Hinglish captions in the Kallaway kit [reel-27]:** use his approved Roman transcript aligned to Scribe's word
  times (skeleton match after rough romanising: 339/339 words), never the auto romanisation. compose.py's automatic
  red key word picks Hindi fillers ("jaise", "nikalna" over "Panvel"): hand-set phrase breaks and mark the red word
  per phrase (`projects/reel-27/work/transcripts/voice_clean/phrases.txt`, `work/captions.py`). On footage the kit
  red #E0102A on the dark pill is too dark; #FF4655 reads. He wanted captions centred, and on Salman's clip too
  even though it has burned-in captions; the centre moves only off his face, the card and his physique.
- **Running list for a "3 things" explanation [reel-27]:** he asked for a list with nested sub-points "so that the viewer
  is not lost". What he approved: transparent (white text + strong soft shadow, no box), in the TOP LEFT corner under the
  Reels top bar (y 190), showing only the current point and its sub-points (all three points stack while he names
  them), each line slides in on its spoken word, the old point fades out over 0.3 s as the next slides in. A full list
  down the left half covered his face in selfie B-roll and pushed the captions and card aside; he asked for the
  compact top-left version everywhere. Captions stay centred. `projects/reel-27/work/listicle.py`.
- **Meme and clip cards over B-roll [reel-27]:** his taste: no white border, no rounded corners (square picture + soft
  shadow only). Memes over a shot of him go SMALL in the top right ("first quadrant") so he and his physique stay
  visible; memes over neutral B-roll can be big and centred with the caption under them. A training clip that
  illustrates a line plays as a card over the vlog B-roll, not full screen ("so the viewer still feels the mini vlog").
  `projects/reel-27/work/memes.py` (images, GIFs and a video card) He also wants them to cut straight in and out on their word (no rise, no fade).
- **Posing / flexing clips: only what he asked for [reel-38].** He asked for the best poses, his song and HDR; v1 added black and white, flashes, slow motion, a split screen and SFX and
  he rejected it: "I did not ask for the special edits... I just want some cuts and the HDR filter". "Make an amazing edit" is not a go for effects: plain cuts on the beat at normal speed, offer effects in one line.
  Crop tight from the hair to the thighs so only his physique shows: no tripod, phone, rack or machine at the edge (measure them on a pixel grid first, start the crop just past them, pick the moments
  where he stands clear). `SHOTS` in `projects/reel-38/work/build.py`. [r38]
  **Then v2 was too tight:** "Some places my body has been cut out. It's okay if the tripod comes in the camera sometimes... my physique should be completely visible." The full body beats a clean background:
  measure his left and right extent over the whole shot (`work/extents.py`), crop just outside it, check every frame (`work/check_edges.py`; people in the mirror can give false alarms, so look at those). A double biceps
  is about 610 px wide in a 1280x720 clip and cannot fit 9:16 (405 px) without bars: use a pose that fits, and tell him. [r38]
  Start a posing shot on the movement that brings the muscle into view (his timeline note: "I turn around and my arm gets exposed, that is the part where this part should start"), not on the held pose.
  Approved final: v4, 15.8 s, 7 shots of 1.8 to 3 s, cuts on the song's snaps, most muscular on the drop. 22 MB at crf 17, 1 min 45 s to render. [r38]
  His uploads were 1280x720, so a 9:16 crop is at most 405 px wide and looks soft at 1080x1920. Ask for the original 1080p or 4K files at the first message, not with the final. HDR is the reel-36 mask with `hdr_look.hdr(f, 1.15)`. [r38]
- **Music under a reaction part [reel-27]:** about 29 dB under the voices while Salman's clip and his reaction play
  (13 dB under was "a bit too loud", 21 dB was "still loud": the viewer should focus on the clip; barely there), then the drop on the first B-roll cut
  and about 13 dB under his voiceover (stem RMS while talking). `projects/reel-27/work/music.py`.
- **[r25] Kallaway graphics without hiding his footage: push, don't overlay.** He tried an overlay with him cut out on top, then chose a split where the graphic panel slides in from the top and pushes the footage down ("kind of like split screen"), with no wasted padding in the panel (panel 470 to 515 px of 1920). `frame()` in `projects/reel-25/work/body_scene.py`.
- **[reel-30] Car reels: let the car breathe.** On a cinematic Porsche Taycan reel he removed every sound effect I placed ("only keep the car sound") and asked for slower shots. What he kept: no music, only a car hum bed; 60 fps clips at 0.4x (motion-compensated `minterpolate`), detail shots about 2 s, about 21 s total. Start product / car edits slow and near-silent, offer SFX as an option. Code: `projects/reel-30/work/build_cut.py`, `mix.py`.
- **[reel-30] Privacy blurs by colour:** green Indian EV plate found per frame by HSV + aspect 1.2 to 7 (angled plates are near square), with a track that falls back to the last box; dealer signage blurred as red regions above a height limit. `blur_sign`, `PlateTrack` in `projects/reel-30/work/build_cut.py`. A plate checker by sharpness flags blur edges too: look at the frame before believing it.
- **[reel-30] Grade check by numbers, not thumbnails:** my "premium" grade looked the same as the source in small side-by-sides and had actually raised saturation (pink ceiling counted as red). Print mean saturation / value before and after, and limit the red-keep mask to saturated pixels.
- **[reel-30] Grain vs dark phone footage:** on a dim garage shoot he asked to "reduce some of the noise" after the final. Added grain (0.012) plus sharpening 0.35 doubled the phone's own noise. For dark car / product footage default to no added grain, `hqdn3d=2.5:3:5:5` before the grade, sharpen 0.15 (`CLEAN=1` in `projects/reel-30/work/style.py`). He also preferred the dealer's signage visible in the end; blur only plates unless asked.
- **Two-photo transformation meme (reel-40, final on v1):** a still before photo with a "pov" caption, a hard cut to a still after photo just before the beat returns, no zoom, effects or SFX.
  Copy the reference's cut frame and audio exactly and say which of his own photos fit (before: reel-29 `before.jpg`, after: the mirror photo). He kept the caption at the reference's height,
  even across his chest in the before photo. Code: `projects/reel-40/scene.py`, `render.sh`. [r40]
- **A transformation switches exactly ON the drop, in every version and at every speed (his rule, reel-40):** "the after photo appears exactly when the music drops". Measure the bass hit in each
  version's own audio; don't copy the reference's cut, which was 0.15 s early. `drop()` in `projects/reel-40/versions/make.py`. [r40]
- **Gym clip to music (reel-28):** find the BPM and drop, cut on bar lines, and put the drop on the frame the first
  rep starts going down; an intro line in the song ("Domain expansion") lands on the setup. `work/build/build.py`.
  No librosa here: numpy/scipy onset envelope gave 96 BPM, grid phase 0.055 s and the drop at 40.055 s; running
  Scribe on the song's intro found the spoken lines and their times. Start the song 10 s before the drop so the
  drop lands at edit 10.00 s, then verify the drop offset in the draft (0 ms). [r28]
- **Gym progress reel structure he asked for (reel-28):** about 1.5 s of just the loaded machine, then he walks in,
  does every rep, walks away. Shorten the long wait before the first rep by cutting it out, not by speeding it up.
  Progress panel: the reference image as a panel with "Day N of Bulk / exercise / weight x reps" and last time's
  number in parentheses underneath ("(Day 63: 260kg x 5)"). Keep that bracket line at about 90 % of the main size:
  smaller read as "too small". Text: Saira Extra Condensed 500, white with a 7 px red stroke (#E0161B,
  paint-order stroke fill), `work/build/ov_final.mjs`. [r28]
- **Home / festival montage with no voice [reel-39]:** arrive at the door, walk in, the biggest light (the tree) on the bar where the full band enters, end on the calm wide. Two generated tracks, same shots, each cut to its own beat grid;
  he picked the cosy piano one (B). Leave family members out unless he asks: "Remove the lady part in the end". [r39]
- **"Pick the best part" of a song with speech:** transcribe it, find where the bass drops out and slams back under a strong line, put that hit on the biggest moment, then open on a whole sentence. When the
  start falls inside a sentence, take a short piece out of a pause without speech at the best matching splice (reel-41, `work/mix.py`: about 0.6 s out, 92 % match). **Put the drop by about 10 s at the latest in a short reel:** at 0:15 of 0:18 he said "the best part comes too late"; it moved to the rep that beats the old record.
- **Exercise clips show at least one full rep** (reel-25, 2026-12-05): he called a pec deck clip that cut from squeeze to stretch "abrupt". Pick the window from a 6 fps strip of the raw clip so it runs stretch -> squeeze -> stretch (his fly reps take about 2.1 s). If the slot is shorter than one rep, ask to lengthen it rather than cut mid-rep.
- **Rep footage = one continuous take of a few clean reps, never a montage of rep pieces** (reel-31, 2026-12-19): a rough cut that picked three short pieces of a wrist curl set (start, middle, end) read as "just abrupt cuts". He wants "a few clean reps" in one take, cut bottom to bottom (3 wrist curl reps = 9 s, `projects/reel-31/work/make_cut.py`). Find rep boundaries on a 4 fps close-up strip of the working limb. Also on reel-31: show the walk-in to camera before a flex, keep the flex short but give the most muscular moment its own hold (final: 5.1 s walk-in into the clench + 3.3 s of the closest clench; a 2 s clench got "show my forearms a little more, just a little more"), and drop setup (sit-down) and the dumbbell drop at the end.
- **Short gym reels: static text, one line per clip** (reel-31, 2026-12-19): "You don't have to put any text animation. The text should be there directly." The slide-in default (reel-18 taste) is for talking-head captions; for a two-clip gym reel with a quoted hook he wanted plain text that is simply there, cut with the picture. He also wanted the setup line ("Training forearms directly is a waste of time", in quotes) only on clip 1 and the punchline ("is something only a fool would say.") only on clip 2, not both stacked. Ask "animated or static?" at the stills. HDR / clarity look that he approved: `projects/reel-31/work/hdr.py` (LAB clarity sigma 22 + mild CLAHE + fine sharpen + 12 % saturation).

### Photo to manga character (2026-12-29)
- **Likeness and manga feel pull against each other.** Prompting for exact likeness gave "an animated version of her", not manga. Redrawing from
  scratch (style picture first, 1 to 3 photos, 5 or 6 signature features) got "Yes, I like the result". Never feed the too-realistic try back in.
- **Check the pose before recommending it:** he spotted an over-the-shoulder head that "looks abnormally turned" in the take I had picked.
- **One tilted photo is not enough for a likeness;** ask for straight on, side and full body up front.
- **"First tell me what you understand" = words only,** then wait for his yes before generating.
- **A face that is "not her" came from three things:** the reference's scowl was copied, the features were described vaguely, and the drawing was judged
  alone. The tool now demands `proportions` and `resting`, keeps the reference's expression out, and saves `check/<name>.jpg` (photos beside the
  drawn face) on every run. Tested on the case that failed: right on the first take. Rules pushed too hard on likeness give a portrait, not
  manga, so the prompt pairs exact proportions with very few lines; an asked-for expression goes in with `--expression`.
- The repo is public, so people's photos and drawings stay in a git-ignored project folder. Method and tool: `.claude/skills/photo-to-manga/`.
