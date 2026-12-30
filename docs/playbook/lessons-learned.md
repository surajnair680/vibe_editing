# Lessons learned (the knowledge base that carries across sessions)

Read this whole file before starting any new video, and again before the stills step. Every entry came from a real
edit and cost a revision, a re-render or a question once. Newest videos at the bottom of each section. Tags say where
each lesson came from: [r01] reel-01, [r02] reel-02, [r03] reel-03, [vlog] the mini vlog style study (2026-10-30),
[codex] the Codex CLI setup session (2026-11-01), [r04] reel-04 (cinematic work-session edit, 2026-11-01), [r05] reel-05 (Automance logo intro, 2026-11-04), [openverse] the Openverse sound library setup (2026-11-06), [r06] reel-06 (YouTube Shorts music swap of a finished reel, 2026-11-06), [r07] reel-07 (meme template caption swap, 2026-11-11), [lemo] the Lemo-Opuscar setup (2026-11-13), [r08] reel-08 (Comeback Day 1, a test intro as a Lemo Urban Sketch animation, 2026-11-13), [r09] reel-09 (bicep curl "Current vs Correct" form explainer, 2026-11-14), [voxel] the voxel reels setup (2026-11-14), [reanimate] the reanimate skill setup (2026-11-15), [r33] reel-33 (Bulking day 79, "I just end up gaining fat when I am bulking", Hinglish talking head, 2026-12-20 to 12-23), [r10] reel-10 (home pull-up and ring dip reel, 2026-11-16), [r11] reel-11 (sarcastic reply to an "inspiring" English-speaking clip, 2026-11-18), [r12] reel-12 ("Ghar ka khaana" sarcastic reply reel, 2026-11-19), [r13] reel-13 (Bulking series ep 0, "bulk until I look like an anime villain", Kallaway look, 2026-11-23 to 12-01), [r14] reel-14 ("Successful people are not normal" reaction reel, 2026-11-23), [parallax] the Vox photo parallax lesson (2026-11-24), [toolkit] the toolkit menu (2026-11-24), [r18] reel-18 ("But I'll know" Hormozi podcast clip reel, first local Mac session, 2026-11-27), [style] the style-to-skill parent skill (2026-11-29), [r20] reel-20 (Simon Sinek "Start with why" TEDx clip in the cordia style, first full cordia edit, local Mac, 2026-11-29), [reel-23] reel-23 (trial-reel remake of his viral Hyrox grandma reaction reel, 2026-12-02), [r25] reel-25 (bulking series day 62, hook 1 + body, split push graphics, top series band, GRAILED soundtrack, 2026-12-04 to 12-10), [r28] reel-28 (Day 73 belt squat gym clip: Berserk poster behind him and the machine, cut to an anime guitar remix, 2026-12-16; the same session also captioned a Day 63 clip), [reel-29] reel-29 (Day 74 soya reply to a Reddit post: post card with circle head pop, recipe cards with Codex dish photos, raw reaction memes, Hinglish captions, trap track, series band, 2026-12-17), [r31] reel-31 (Day 76 forearm flex + wrist curl reel: walk-in flex, one take of clean reps, HDR clarity, static quote text, his trap song with the drop on the cut, straight-edge series band, scheduled with HyperProfile, 2026-12-19), [r32] reel-32 (Day 78 "fast metabolism is a myth": code-built Instagram DM, Reddit post with highlights, Kallaway light theme, bouncy trap, scheduled with HyperProfile, 2026-12-20 to 12-23), [r35] reel-35 (Day 80 "30 g of protein per meal" myth: chicken behind him with a text hook, study card with doses, before / after photos, "Life Is Good" instrumental with two drops, scheduled with HyperProfile, 2026-12-21 to 12-23), [r37] reel-37 (Day 82 "Top 9 alternatives to lifting weights" joke list: chat hook, real papers, Codex pictures, explosion ending, 2026-12-21 to 12-24), [r36] reel-36 (Day 81 "soy chunks make you female" myth: before / after hook with a soy bowl and arrow, study card, gym montage ending, muscle-only HDR, 7 low-res versions driven by timeline notes, scheduled with HyperProfile, 2026-12-21 to 12-23), [r38] reel-38 (gym posing clips cut to "Killshot": plain cuts on the beat, muscle HDR, whole physique in frame, 2026-12-25), [r39] reel-39 (Christmas at home: phone clips to generated music, no text, AI upscale and grade, 2026-12-26), [r41] reel-41 (Day 84 shoulder press race: Day 70 and Day 84 sets side by side with live rep counts, anime background, his Garou song, first use of the Arrange tab, posted with HyperProfile, 2026-12-30).

How this file grows: see "Learning loop" in CLAUDE.md. Add to it during every video, not only at the end.
Other docs and when to read them: `docs/README.md`.

---


## 1. The user (Suraj): taste, preferences, how he works
- Fitness coach on Instagram ("build your greatest physique"): training, muscle, fat loss, mindset. Audience judges
  real results, so **his physique is the product**. [r03]
- **Never let an effect eat the physique shot.** In reel-03 the back photo was shown for 0.16 s before the light-snap
  silhouette took over; he asked for more time on the back. Give the money shot at least 0.6 to 0.7 s of clear view
  before any effect, even when the reference does it faster. [r03]
- **Show the full physique** in payoff shots (both arms, the whole torso). Re-cropped the gym clip in reel-01 for this.
  Background people are acceptable if needed for the full physique. [r01]
- **Outlines of his body must be anatomically right.** He spotted a flat head (hair missing above his hand) and a hard
  vertical cut on the deadlift outline. Check every cut-out at full size, especially head, hands and edges. [r03]
- Long static holds bore him: a 4 s hold of one shot "becomes monotonous". Something must happen in its second half
  (in reel-03: a rim light builds, then the body fills with glowing grain on the key word). [r03]
- **HDR on his training clips when he asks (reel-14).** "Add HDR so my muscles look sharper" overrides the
  no-filter default for his training clips (not his photos unless asked). A plain CLAHE + sharpen boosted the phone's
  noise into gritty skin; the version that worked boosts a denoised layer: bilateral on lightness, CLAHE 2.0 (8x8),
  clarity 0.40 at sigma 18, detail 0.35 at sigma 2, add back half the noise, saturation x1.12. About 90 ms a frame.
  `hdr()` in `projects/reel-14/work/build3/scene3.py`. Always check a full-size crop of skin before sending. [r14] A second approved recipe, lighter and faster (about 40 s for 17 s at 720p): LAB clarity at sigma 22 weighted to the mid-tones, CLAHE 1.6 blended 35 %, unsharp sigma 1.4 x 0.8, saturation +12 %, `projects/reel-31/work/hdr.py`. [r31]
  On reel-17 (dim gym light, pull-ups from behind) he approved a stronger variant instead: L + 0.9 (L - blur 25)
  + 0.7 (L - blur 6) + 0.35 (L - blur 1.2), saturation x1.08, on his body only via the matte. Next to reel-14's
  recipe it gives deeper lat and spine separation; reel-14's is brighter and flatter. Offer both on a skin crop.
  `hdr()` in `projects/reel-17/work/render.py`. [r17]
- **Grainy Vox reels are huge at real quality (reel-14).** 1:42 at 1080x1920 with heavy grain: master crf 14 = 1.2 GB,
  crf 22 = about 8 MB a second (about 600 MB, 21 parts), 8 Mbps = about 120 MB (5 parts), 2-pass 2150k = 28 MB in one
  file (grain softened, face fine). Audio-only revisions remux the last review video with the new mix in a minute. [r14]
- **Music level for phone speakers (reel-14).** With his own track (Jake Chudnow "Turquoise") ducked 18 dB under the
  voice he "cannot hear it without earphones". About 10 dB under the voice while he talks (+4 dB in pauses) works for
  phone speakers. The reel-12 "18 dB under" figure was for a busy track; check on a phone-speaker basis. [r14]
- **Draft before every full render, without being asked (reel-14).** He asked "why not show me the preview first, to
  save time?" A half-size 15 fps draft of the changed range takes about 3 minutes against 20 for the full render
  (`scene3.py draft a b out.mp4`, 4 ranges in parallel, voice mix muxed from the same start). Send it first, render
  full quality only after he approves the motion. [r14]
- **Physique shots need time: at least about 2 s each (reel-14).** At 0.7 to 1.4 s his photos and training clips
  "just look like glimpses". Give every physique photo or clip 2 s or more (the ending 3 s), taking the time from the
  graphics around it, and keep graphics windows from running under a full-screen print. [r14]
- **Never caption an emotional image (reel-14).** Labels DISCOMFORT, GROW and NO OPTION on the statue photos were
  "fucking lame". Labels help abstract symbols (a scale = BALANCE); a strong image plus his voice needs nothing on it. [r14]
- **Emotion beats diagrams (reel-14).** He called the brain and bicep drawings "so boring" and sent two dark B&W
  statue photos instead: Sisyphus pushing the boulder (discomfort you push through) and the self-made man carving
  himself (building yourself). For feeling lines (struggle, growth, becoming stronger) use dramatic, symbolic real
  images like these as torn prints; keep diagrams for facts. Assets: `projects/reel-14/assets/photos/statue_*.jpg`. [r14]
- **Charts carry meaning by position (reel-14).** He caught Elon Musk placed on the LEFT end of the bell curve, which
  reads as below average. Outliers and "you" always sit on the right (high) end; check where each element sits on a
  chart, not just that it is visible. Also keep recognisable people big (Jobs about 520 px, not 300). [r14]
- **The child test (reel-14, 2026-11-24).** He asked: would a child understand every frame? Fixes that made abstract
  visuals readable: a word label on every symbol (NORMAL PEOPLE, BALANCE, MIND / BODY, COMFORT, JUDGING), name strips
  under celebrity photos, people instead of charts (a crowd labelled MOST PEOPLE inside a bell curve with you as a lone
  red YOU dot; grey figures stopping at a MOST PEOPLE STOP HERE line while one red figure carries on), a drawn arm that
  cracks then grows instead of abstract muscle fibres, and no text under about 40 px. Check this before sending stills. [r14]
- **Text is not a visual (reel-14, 2026-11-24).** He called the v2 look "awful... just a bunch of text, no visual
  element at all. For pizza you just wrote it on the screen". Every spoken line needs something to look at that shows
  it (a pizza for pizza), made in code or with Codex image generation; titles only support it. He wants Vox style
  (torn paper collage) for this kind of eye-opening talk reel. Plan the visual per line in the beat sheet. [r14]
- **His look: darker and grainier = "important" (brand intake, 2026-11-24).** He couldn't answer brand questions in
  the abstract; fill them from what you know and ask him to correct. Master look in `docs/playbook/brand/MOTION.md`:
  black and deep red (#4A0005 to #1C0202), heavy grain (about 2x the house default), bone titles, ash captions. [brand]
- He wants his face visible and recognisable. Pixelating half the face (reference style) works against him; the
  version he chose: start pixelated, resolve to the clear face. [r03]
- He likes to understand why an effect exists ("what is the point of pixelating half the face?"). Explain meaning
  briefly when proposing effects. Explain any decorative element (he had the "Rx" stamp and a barcode removed). [r02][r03]
- He asks "first tell me if you understand" before revisions: restate his note, propose the fix, wait. [r03]
  Same on reel-11 with a fault note: "this part is not cut properly. First tell me what you notice". List the causes
  you measured in plain words (here three: missing audio at a part seam, picture cut early, fades mid-word), propose
  the fix, wait for "yes fix it". [r11]
- **When he asks "do you get what I want?", answer that first, in two or three plain lines, before anything else.** On
  the Openverse request I replied with a plan, a network blocker and a domain list; he came back with "At least tell me
  if you understood what I want." Restate the goal in his terms, then (separately, or after he confirms) the blockers
  and plan. [openverse]
- He shares other creators' reels (pasted transcripts) about AI tools and means "add this to my system". Build it as a
  shared tool + CLAUDE.md rule + skill line, so every session has it. [openverse] Confirmed again on Lemo-Opuscar: he
  pasted only a transcript and caption, I looked the tool up and offered four options, and he picked "add it to our
  setup". Next time: look it up, then put "add it to the setup" first as the recommended option. [lemo]
- **He does not monetise his content** (2026-11-13). Non-commercial licences (CC BY-NC docs, prompts, styles) are fine
  to copy and use: mention a licence only when it would block him (ND, or a paid tool), not as a caveat. [lemo]
- Footage requests: give a list of **the kind of footage that fits each moment** (feel + examples), not exact shots
  to film; he may not be able to film exactly what is asked. Then a short "still needed" list, updated per upload. [r03]
- He sends clips one at a time and says "done" at the end. Report each clip in a few lines (length, shape, where it fits,
  issues) and wait. He may send clips "to use in place of" a list item: map it to the closest open item. [r03]
- He uses Google Flow (Veo) to generate clips and animates his own photos with it. When he says the physique is his and
  real, take it at face value. Don't repeat AI-label advice once he has answered. [r03]
- Learning projects: he remakes reference edits to learn, credits the original in the Instagram caption, keeps the
  original audio. No CTA unless asked. [r03]
- Quality matters to him: he asked why the one-file version "is not high quality" and then wanted the near-lossless parts.
  Lead with the best file when it fits; explain numbers plainly. [r03]
- Planning an Instagram **mini vlog series, mostly vertical 9:16**, in the camcorder overlay style of a reference reel he
  shared. Everything for it is in the skill `.claude/skills/vibe-mini-vlog/` (reel breakdown, overlay pack in horizontal
  and vertical, compositing helpers, episode template). Load it for any vlog / day in my life video. [vlog]
- **"Learn this permanently" means build it into the repo, not just remember it.** When he shares a reference reel
  plus assets for a future series, he wants a skill: the assets committed, a tool to use them, a written breakdown of
  the reference and reference stills. Do that, then tell him what was saved. He confirmed "same page" means future
  sessions must be able to edit in that style without being taught again. [vlog]
- He sometimes just says "watch this reel": give a short breakdown (what is said, the look, what works, what is weak)
  and ask what he wants to do with it. Don't start a project until he says. [vlog]
- Plain human language, no em dashes, short messages. [all]
- **Setup jobs: he wants it automatic and fixed at the root.** He gives exact steps ("check the domains, stop if one is
  blocked, install, device sign-in, add it to the hook") and wants short replies: what was done, what he does next.
  When another session gets something wrong, he shows it here: fix the shared rule so no session repeats it, and tell
  that session yourself. He asked for Codex sign-in to be requested at the start of every session, not when needed. [codex]
- Before suggesting a workaround to a repeated chore (like saving the Codex login), he wants it looked up and the
  honest trade-off given; he accepted "sign in each session" once he saw why the shortcut breaks. [codex]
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
- **He wants motion from the very first frame.** "When the video starts I want some sort of motion, zooming, so it
  looks dynamic." Approved first try: a snap pull-out 1.30 -> 1.08 in 1 s (ease-out, zoom blur) then a slow drift,
  a lateral slide past a foreground frame, and a push-in that accelerates into the drop; then a slow push or drift on
  every shot. Plan an opening move in every cinematic edit. Code: `projects/reel-04/work/build.py` (MOVES). [r04]
- He gives free rein on taste calls ("make your own judgment") for sound design: propose a palette with a reason per
  sound, keep it subtle with one or two bold hits, and let him react to the result. [r04]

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
- **He may upload a reel with no message at all** (reel-07). Give a short breakdown (what it is, format, audio) plus 2 or 3
  options and wait; he answered with just the new caption line. Mention footage rights once at most: he uses meme
  templates as they are (the clip, the sound), so don't push "use your own footage" again. [r07]
- **He asks for an Instagram post caption after the video** ("make a caption that explains the joke"). He turned down
  two versions before approving: the first read as AI (stacked short lines, "It can't X, it can't Y", a moral line,
  "tag the friend" CTA), the second as a rant (story details, lowercase slang, emoji). Approved: two short plain
  paragraphs, proper capitals, no emoji, no hashtags, no CTA. Line 1 names what the clip shows ("He has the saw, the
  wood and someone to copy, but he's not cutting anything."), line 2 maps it to the fitness problem in one or two
  sentences (no form checks, no progress tracking, no adjusting when you stall, so nothing changes). [r07]

- **People in Lemo animations: never use the urban-sketch engine's tube figure for a main character.** On reel-08 the
  user said "the human itself looks weird" (pipe arms, baggy hips, blank oval face). Fixed in one round with Codex:
  a 4-view character sheet first, then each pose with `--ref <sheet>` (mirror selfie, bent over out of breath, a
  4-frame walk cycle on one sheet, waving); all came out consistent on the first try, about 30 s each. Cut out with
  `projects/reel-08/work/cutout.py` (colour-to-alpha silhouette for a paper knock, black-hat ink lines so the pen can
  still draw her before the colour blooms, walk sheet split at column gaps, torso-centre anchor). Drawn by `her()`
  in `projects/reel-08/film/film.js`; a waving hand = the forearm region rotated a few degrees around the elbow. [r08]
- **Test runs with no footage (reel-08):** he said "This is just for testing. So no footage is present." I offered
  four ways in one question (AI stills + AI voice, placeholder cards, a Lemo animated explainer, plan only); he chose
  the animated explainer. When there is no footage, offer these right away instead of a footage list. [r08]
- **Defaults in brackets get one-word answers.** I listed the brief questions with my default in brackets ("5",
  "ElevenLabs female voice", "free music", "captions", "9:16 about 38 s"); he answered "Urban Sketch, defaults".
  Put a sensible default on every question so he can skip them all. [r08]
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
- **He wants grain on his footage** ("raw and authentic"): picked **medium** from a full-size none / light / medium /
  heavy comparison (strength 0.06, grain size 1.6 px, midtone weighted, 16-field bank). `projects/reel-10/work/look.py`. [r10]
- **"Flash band while posing":** shown two versions on the beats of the pose, he picked **strobe** (3 to 5 bright
  horizontal bands flickering on frames 0, 2, 3 of each hit, slight exposure lift) over a diagonal light sweep. Keep
  the first half second of a pose clean. `flash_band()` in `projects/reel-10/work/hook/hook.py`. [r10]
- **He supplies commercial songs** (The Box guitar remix): fine to use, keep out of git, map it (intro, build, drop)
  and cue the song so its drop lands on the edit's big moment. [r10]

- **Stylised edits keep real assets real (reel-11).** For a Pixel RPG treatment he said: the celebrity photo, his gym
  B-roll and his physique photos must be "properly visible" and "used as it is". Only what we make (world, menus,
  counters, sprites) takes the style; real photos and footage get at most a styled border or window, never a filter.
  Same for his face: real video, never pixelated.
- **Face visible throughout, as a head popping out of a circle (reel-11).** He showed a reference (a presenter in a
  rounded box whose head breaks out above it) and asked for a circle instead. His face may move around and change size
  between beats as long as it is always visible. Sample: pixel-stepped circle with a gold ring and warm dithered fill,
  head unclipped above the circle's centre line, rembg `u2net_human_seg` matte (clean on his room footage, mic and
  hand included). Code: `projects/reel-11/work/sample/sample_frame.py`.

- **Music from the first frame (reel-11).** I planned no music under the clip he reacts to; he wanted it "from the
  start even when I'm reacting to the video, so that the vibe is established from the start". Default: the edit's
  music starts at 0:00, ducked under every voice. He asked for "Mario like music": made an original 8-bit platformer
  track in code (pulse lead, triangle bass, noise drums, 152.5 BPM chosen so a bar lands on the key reveal), never
  the real melodies or sounds. Code: `projects/reel-11/work/music.py`, `sfx.py`, `mix.py`.
  Mix numbers that worked (measured, since I can't listen): bed 7 dB under the voice level in gaps, -10 dB duck keyed
  from the voice (15 ms attack, 300 ms release, 120 ms hold), the lead a further -5 dB under speech and a sparser line
  while he talks; voice 17 to 20 dB above the music under speech; her quieter clip +5 dB to match his takes; music
  gated during the PAUSED screen like a real game; -14.3 LUFS, -1.5 dBFS peak. Measure voice vs music RMS per section
  under the speech key before sending. [r11]

- **His gym's logos are fine on screen (reel-12):** "You dont have to hide the logo i dont mind" (the "cloud" sign and
  Hammer Strength machines in his gym B-roll). Don't crop or blur them; still check for other brands' logos. [r12]
- **B-roll clips are raw material, not fixed lengths (reel-12):** he said trimming is expected; use only the best part
  of each clip (one clean rep, the first clean second before someone walks in) without asking. [r12]
- **Rough cut notes he gave on reel-12:** voice cleaned with ElevenLabs isolation, every pause cut ("everything I say
  should be clearly heard, the gaps should be cut obviously"), long spoken lists after the first 2 items at 1.5x (pitch
  kept with ffmpeg `rubberband=tempo=1.5:window=short`, Scribe confirmed every word). He decides sound and graphics
  only after the cut is right. Code: `projects/reel-12/work/plan_cut.py`, `make_cut.py`. [r12]

- **Codex manga characters have an "AI slop" look to him (reel-12):** "codex generates generic looking manga
  characters that clearly have that ai slop look". Codex is still allowed; guard against the look: ask for a specific
  hand (G-pen ink, uneven tapered line weight, flat black spots, no glossy shading, no soft gradients, no big shiny
  anime eyes or symmetrical pretty faces), re-print every drawing through the code screentone step (threshold the
  lines, dot-screen the flats) so it reads as printed ink, prefer objects and props over faces, keep any drawn people
  small or partial (hands, silhouettes, backs), and reject and redo anything that looks generic before he sees it.
  The main people are his real footage and photos. [r12]

- **Physique pics always show his face (reel-12):** "whenever my physique asset is used my face should be visible too
  otherwise what the point". The sample cropped his mirror pic at the chin for "losing fat, not muscle"; he rejected it
  at once. Frame every physique photo or clip from the hair down (face + body together); make the panel taller rather
  than cropping the head; a photo without his face (back pose) needs his OK before use. [r12]

- **Talking-head reply reels (reel-11):** he reacts to someone else's clip, then answers it on camera with deadpan
  sarcasm (here: a village woman's "stop chasing perfection" English clip, then "I don't understand what is so
  inspiring about her" and a mock case FOR waiting for perfection, applied to fitness). He sends it as numbered parts
  ("1_part1..4" = her clip, "2", "3_part1..4" = his takes, retakes of the ending inside), then "That's it". Pick the
  strongest ending take (here "next Monday since 2020" + a sarcastic follow CTA) and say why. [r11]
- **First rough cut = cut and trim only (reel-11):** "For now just the cut and trim don't do anything else". No
  captions, music, zooms or effects in the first pass; graphics come after the cut is right (same on reel-12). [r11]
- **He picks the graphics style himself and comes back with constraints (reel-11):** asked for the look options, then
  "check if there is a pixel style animation in lemo opuscar", then "Tiger shroff should be properly visible and my
  broll and physique photo as well" (real assets stay real, above). Lemo-Opuscar styles work as the graphics layer of a
  talking-head reel: show the style list with what each would do for HIS script, line by line. [r11]
- **He asks where the files live (reel-11):** "Is the video stored in the server or gh?" Answer with a table: renders
  and raw footage only on the wiped cloud server, the delivered file in the chat, everything to rebuild on GitHub
  (raw footage must be re-uploaded). Tell him to save the delivered file to his phone. He then asked for the
  full-quality master in parts. [r11]
- **Blocked sound sources: he wants the honest options, then decides (reel-11).** On "Can the server block issue be
  solved?" I tested (tunnel established, then Freesound's own empty 403 on the site, the API and cdn), explained it is
  the site blocking cloud IPs, and offered: run downloads on his computer through Remote Control (none attached yet),
  download the links himself, ElevenLabs sound generation (credits), or keep code-made sounds. He chose the code-made
  ones for this reel. [r11]

- **Food stays in normal colour even in a manga/comic style (reel-12):** "make the food items normally... the viewer
  wont be able to tell what food it is" in black-and-white ink. Codex photo-style food (thali, protein spread, roti
  stack: `projects/reel-12/assets/codex/`) inside ink panels; only panels, stamps and lettering are manga. Same rule
  as his photos: anything the viewer must recognise stays real. [r12]
- **Sound brief for reel-12:** "dont make it ai sloppy, and dont let the viewer get distracted from the content".
  Built: ElevenLabs music from 0:00, about 18 dB under the voice while he talks (measure stems, not the mix:
  a -17 dB music gain first left it 30 dB under, inaudible), ink swish only on section panels, list photos change
  silently, low pen ticks per item, stamps on the big words, two booms (impact frames). `projects/reel-12/work/mix.py`. [r12]

- **Every spoken list item needs a visual that shows that item (reel-12):** in v1 the benefit lists just cycled his
  photos and clips; he said "the assets do not correlate with what is being listed... you have not used anything to
  portray the listed benefits". Map item by item: his physique / gym asset where it shows the benefit (back pic on
  "less back pain", mirror pic on "better looks", dumbbell pic on "strength"), a simple code-drawn illustration for
  abstract ones (sugar line, bone, moon). Show the mapping table before building. [r12]

- **reel-12 outcome and numbers:** approved at v2 after one note (list visuals). Manga hybrid kit worth reusing:
  `projects/reel-12/work/mg/manga.py` (screentone, focus lines, slam lettering, manga face circle with paper rim and
  hair-edge clean-up), `scene.py` (beats, captions with Hinglish transliteration table, list item box with counter
  and red tick), `benefits.py` (benefit illustrations: gauge, age chart, flame, sugar line, bone, shield, hourglass,
  mood, moon). Per-frame rembg mattes: about 2 frames/s per process, 3 processes for 1,800 frames in about 5 min. Full
  92 s render about 0.6 s a frame, 5 parallel parts about 8 min. Final: crf 18 slow = 89 MiB (4 parts), 2-pass
  2350k post file = 28 MiB (SSIM 0.979). Revisions spliced at keyframes and proved with framemd5. [r12]

- **Asked about the graphics style, he wants the repo's own menu (reel-12):** "Look at the repo you'll find premade
  motion graphics like lemo opuscar and more". List what the repo has (his reel-motion-graphics skill: Lab notebook /
  Stoic poster; Lemo-Opuscar's fitting styles; voxel, vlog overlays, reanimate) with what each would do for this
  script. He then named one himself ("manga panels"); give an honest fit verdict with the catch, then test frames. [r12]
- **He changes his mind on insert placement, so confirm it in one line before building (reel-12):** the ending meme
  went "after the last line", then "during the last sentence, ending at the same time", then "after the ending" again.
  Ask where an inserted clip sits (after / over which words / ending where) before rendering it. [r12]
- **Speed notes come as rules, not times (reel-12):** "play the first 2 list items at 1x and rest at 1.5x". Apply the
  rule to every list in the video and switch speed in the pause after item 2. [r12]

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

- **He dictates by voice, so read notes phonetically (reel-18).** "Houdini" meant Bodoni (the font), "Fear of work"
  meant the caption "Face of the work". Restate each note in one line and ask about anything ambiguous before building;
  he asked for exactly that ("confirm if you understand the feedback and we are on the same page"). [r18]
- **When a dictated note makes no sense, stop and ask, one short question [r32].** "2.4 decibels magnitude less increases the substrate
  stability model" was voice typing; the real note came next ("increase it such that it is clearly audible"). Don't act on the half you
  can guess. His own words for a level beat a dB figure: "clearly audible" means about +4 dB.
- **"Can you do X?" gets yes or no in the first word, about exactly X [r32].** He asked to share the reel to his story. I scheduled
  something else (the video as a separate story) and explained around it: "Are you dumb?". Right answer: "No, Instagram only allows that
  from the app. I can post the same video as a normal story instead. Want that?" Then wait.
- **He reviews on the timeline page and says "done" [r32].** Eight notes over three drafts came that way, some with assets attached.
  After every stills yes, put the low-res draft on the page without being asked.
- **Podcast clip reels (reel-18):** he sends a YouTube link of someone else's podcast and wants the best parts pitched
  first (a table: source time, speaker, line, why it earns its place, plus what was left out and why). He approved
  the five-part pitch at once. Credit the show in the caption. [r18]
- **He asks for a whole-reel preview before the final** ("make a preview of the whole reel (not final)"): a half-size
  540x960 draft with the real mix takes about 1 to 2 minutes here; send it after every revision round, then render
  the final only when he says "render the final". [r18]
- **Copying a reference's style:** when a reference is an editor's before/after showcase, he first wanted only the
  AFTER side's style on his reel, and later the showcase layout itself as a separate version. Ask which part first. [r18]

- **He wants to see the whole edit, not just input and output (2026-11-27, on reel-13).** "Can you make a video editor
  where I can see the complete timeline of everything." He asked "first tell me if you understand" and then "tell me
  your thoughts before building": restate, list the limits honestly (nothing renders in the page, the page cannot
  wake a session, footage is stored with the private artifact), propose an order, wait. He said yes to all three
  asks (see, edit, notes) as a web page for phone and laptop. Built: `timeline-editor` skill + `tools/timeline/`.
  Tested numbers: page 56 KB, proxy of 85 s of raw = 3.8 MiB (crf 30, keyframe every 0.5 s), live playback swaps
  between two video elements at each out-point; a timecode with frames after the dot ("0:53.17") reads as seconds,
  so the page shows hundredths. [r13]
- **"Why can't I see the elements in the live cut?" (reel-17).** Live cut plays the raw proxy, so graphics and
  effects are missing and he expects to see them. When the effects are rendered over the whole source 1:1 (no cuts
  yet, as in reel-17's panel-behind-body + HDR), build the proxy from the render instead:
  `make_proxy.py projects/<name> --src out/<name>-v1.mp4 --voice work/audio/full.wav`. Trims then play with the
  effects. Once the edit has real cuts the render no longer maps to source time, so say plainly which it is. [r17]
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
- **B-roll picks: the action itself, never the lead-up (reel-13).** For "type one diabetic" he wanted only the moment
  the insulin pen is in and held, not him adjusting his t-shirt before it ("the most awkward part"). Scrub the clip
  at 2 to 4 fps on the action area, pick the stretch where the thing named actually happens, and time-stretch a few
  percent rather than pad with lead-up. "Appear from below" means start fully off screen on frame 0 and decelerate
  into place (ease-out only, no fade), not a short rise. [r13]
- **Let him pick the look from a live style picker (reel-13).** He wanted to change Kallaway's look "just enough to be
  original". A one-page picker with a live 9:16 frame of his own reel and 4 to 6 options per element (accent, ground
  and text colour, accent and title font, caption style, image shape, strip, background, transition, badge; Kallaway's
  original first, a contrast warning, Save to the page db) got a decision in one pass:
  `projects/reel-13/work/stylepicker/` (template.html + imgs.py -> style-picker.html). His bulking-series pick: light
  grey ground, manga screentone, red key word in captions, rest Kallaway. Light ground: Codex renders made on black go
  on dark rounded tiles; white image frames get a soft shadow. [r13]
- **Codex in the background needs `< /dev/null`** (reel-13): a backgrounded `codex exec` waited on stdin ("Reading
  additional input from stdin...") and drew nothing for 15 minutes. **Illustrations must match the edit's look:**
  glossy 3D renders on black tiles in a light, screentone edit read as "lame" and "lazy" to him; manga ink drawings
  (black linework + screentone, one red element, white keyed to alpha) matched. No red cracks or shards: he read
  them as "blood" and dropped them. Prompts: `projects/reel-13/work/plan/codex_manga.sh`. [r13]
- **SFX level: soft but clearly audible (reel-13).** He wants effects "not obnoxious, satisfying, suiting the vibe",
  but pass 1 at 21 dB under his voice peak (effects peaking -23 dBFS, voice -1.5 dBFS) was "too low, I can barely hear
  it". Pass 2: +9 dB was "still too low"; pass 3 at +17 dB over pass 1 (`GAIN = 17.0` plus a tanh bus limiter so peaks never clip) was kept. Keep the 9 kHz low-pass so they stay soft. Start new edits near pass 3, not pass 1.
  Soft materials worked for his taste: cloth whooshes, paper card slides, marker strokes, soft ticks, one low boom on
  the two big words. Script: `projects/reel-13/work/sound/mix_sfx.py` (peak of each sound placed on its event frame).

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

- **When he dislikes an element, give him options in the picker, not a suggestion (reel-13).** On the cursive accent
  font ("a bit too overly polished") he said "don't suggest an alternative, just put them within the artifact so that I
  can choose". Add 4 to 6 candidates to the style picker and let him pick (he chose Permanent Marker). The same for
  "make it look original" (he asked about the "3 % change" idea): list small concrete changes per element, not theory.
  He also cut decoration that carried no meaning: the 1 2 3 numbers in front of the excuse names ("completely
  unnecessary"), a cartoony 27 ("immature"), the red "blood break" crack. [r13]
- **Words that could be misread get a tag (reel-13).** After the excuse "not possible naturally" with a syringe, the
  insulin B-roll could read as steroids, so it carries a red tag "Type 1 diabetic since age 12" from 0.1 s in. Think
  about what a viewer could wrongly assume on sensitive topics (injections, pills, money) and label it. [r13]
- **The ending reuses the hook's assets (reel-13).** He wanted the CTA card "Follow me on this journey" with the same
  photos of him and Toji, not text only, so the reel closes where it opened. [r13]

- **Trial reels of a viral reel [reel-23]:** he reposts a winner as an Instagram trial reel with a new layout so it
  isn't flagged as reused content: same reaction and clip, new layout (her clip at 90% in the top-right corner, his
  facecam bubble filling the bottom-left), inverted palette, 1.1x speed (`setpts` + `atempo`).

- **He wants to see progress fast and asks "is it done?" / "how long?" [reel-23]:** give a real time estimate when a
  render starts (frames x seconds per frame), and report progress as frames done of total. He interrupts to clarify
  mid-task and says "if you don't understand, ask me questions": restate his layout idea in one line, then show one
  still instead of a long question list. "Make the low res preview" counts as his go for that preview.

  [reel-29] He asked "how long?" or "is it done?" on five renders. My estimates ran short because the graphics frames come last and are 2 to 3 times slower than the plain ones: estimate from the slow frames, and when he asks, answer with frames done of total and minutes left, then block on the render and send it the moment it is checked.
- **Reaction hooks: the reacted clip starts the moment his camera lands [reel-27].** "I dont want a delay. This is
  short form content. Attention is money." A 1.0 s pull-out before the other creator's clip started was too long; cut
  as the camera lands (0.6 s) and let the card arrive on the cut. His phone pull-out is the visual hook; the turn to
  press play gets cut.
- **Beat-by-beat renders for review [reel-27].** He wants a note on one beat to re-render only that beat ("the goal is
  to be time efficient"). Render each beat to its own file (`projects/reel-27/work/beats.py`), join by stream copy,
  keep mattes cached. Shortening an earlier beat needs no re-render of later beats when each beat's content is defined
  in source frames and the overlay clock (card time) is relative to its own start.
  B-roll beats: one beat per clip, the file named by its content (`V<clip>_<inframe>_<frames>[_crop]`), so a
  reorder or a length change elsewhere reuses every file and `render` with no names only builds what is missing
  (28 beats at 540 in 80 s on 4 workers). Voice runs separately in the mix, so B-roll notes never touch audio.
- **Vlog-order B-roll [reel-27].** Over a voiceover answer he wanted the B-roll as his day in order (home, gym,
  flexing, then the gym pan, cake, walk, dinner), not matched to each line: "For that we can use motion graphics".
  Ask which he wants before mapping clips to lines.
- **Card "behind me and my bench" in a busy gym [reel-27]: he rejected it** ("image behind me thing is not working")
  and asked for a plain centred overlay that may cover the B-roll. A small top-left card mostly hidden by his body
  reads as broken, not as depth. Offer behind-the-subject only where the subject overlaps a small part of the card.
  The matte code still works if needed: `projects/reel-27/work/fg_matte.py` (person matte x depth nearness).
- **Exercise GIFs from fitness sites are often two poses with a fade, not motion:** check frame durations before
  promising smooth motion; rebuild at 30 fps from the two key poses with an eased fade. Copy each frame while
  iterating (`[f.convert("RGB") for f in ImageSequence.Iterator(g)]`): keeping the iterator's frames gives the same
  image every time, and his first version of the card never moved ("its just a static image").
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
- **HDR on his body only, but the face gets a little too.** He wants the gym left untouched ("otherwise it just looks overly
  edited"), yet a body mask that skips the face made the face skin look different from his arm. MediaPipe multiclass: body skin
  and clothes at full strength, face, hair and beard at 0.5, soft edge. `body()` / `grade()` in `projects/reel-33/work/broll.py`. [r33]
- **Same ask again on reel-36, so treat it as his default for physique shots:** "Just on my muscles. And a little bit on my face". Skin 1.0, face and beard .4, clothes .3,
  room 0, mask averaged over 5 frames of the same shot (no flicker), skin confidence doubled so arms are not patchy: `projects/reel-36/work/hdr_body.py`. Before / after photos: same strength on both. [r36]
- **Whole body in every crop, checked by script [reel-36 versions].** "Some of the training clips are not properly cropped... this problem should not happen again." A 1080x980 panel cut heads, arms and legs of upright clips.
  Fix that worked: two whole upright clips side by side with a divider, the sideways clip at full width and full height, no push-in on them. `versions/work/check_crop.py` reports the share of skin, face and hair kept (aim 98 % or more) and where
  the phone itself cut him (then pick another moment of the clip: his dumbbell press is only whole at the top of the rep). It needs the bystanders filtered out, which it does by keeping the body with the largest area in the crop. [r36]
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
- **HDR look on muscle shots only [reel-27]:** CLAHE on L blended 65 %, unsharp mask (sigma 2.2, 1.7/-0.7) and +8 %
  saturation makes muscle lines and veins pop on phone footage; he wanted it on the physique clips, the curl and the
  shirt-on clip, nowhere else. Start it on the first shot of a run of muscle shots: starting one cut late made the
  filter "too obvious". `hdr()` in `projects/reel-27/work/broll.py`.
- **Music under a reaction part [reel-27]:** about 29 dB under the voices while Salman's clip and his reaction play
  (13 dB under was "a bit too loud", 21 dB was "still loud": the viewer should focus on the clip; barely there), then the drop on the first B-roll cut
  and about 13 dB under his voiceover (stem RMS while talking). `projects/reel-27/work/music.py`.
- **Series label on every bulking reel [reel-27]:** he picked reel-25's paper band again from 5 mocked options (band,
  top pill, lower-left tag, corner badge, vertical edge label), with SQUARE video corners under it this time. Apply it
  as the last pass in the join (ffmpeg crop + pad + overlay, `projects/reel-27/work/band.py`) so beats never re-render
  for it, and move low captions up 200 px in content coordinates so they stay where he approved them on screen.
- **Final delivery default [reel-27]:** he expects the crf he chose before without being asked again: crf 26, preset
  slow, keyframe every second (109.5 s 1080x1920 = 49.75 MiB, 2 parts). Master crf 16 from the beat files.
- **[r25] The hook starts on his first word, zero lead-in.** "Slight breathing space is risky since its the hook." Measure the voice envelope in 10 ms steps and start the reel 1 frame before the first word's onset (reel-25: onset 0.86 s, cut 25 frames). Music can already be running under it. Check this before the first stills, not at the end.
- **[r25] Contrast labels in a hook show from frame 1, not when he says them.** "I want this to appear from the start, not just when I'm saying it, so that the viewer can see the contrast from the start." He marked the exact spots on a screenshot (left of the certificate, left of his head). A label moves with what it belongs to (the degree card rides up with its panel, the body card follows his head when his clip goes full screen). `stack_label()` in `projects/reel-25/hooks/hook1.py`.
- **[r25] Series identity: a slim top band on the whole reel.** He wanted the series name and day fixed on screen. I showed mock-ups (full frame vs slim band) and renders of both; he picked the slim 200 px band ("BULKING SERIES" left, red "DAY 62" chip right). In the series intro line he also wants the red stacked card ("DAY" small over a big "62", the style of the hook's labels), popping in on the first word of "This is bulking...", above the title. A plain pill there was rejected. Code: `projects/reel-25/work/band.py`, the card in `series_title()` of `projects/reel-25/work/body_scene.py`.
- **[r25] Kallaway graphics without hiding his footage: push, don't overlay.** He tried an overlay with him cut out on top, then chose a split where the graphic panel slides in from the top and pushes the footage down ("kind of like split screen"), with no wasted padding in the panel (panel 470 to 515 px of 1920). `frame()` in `projects/reel-25/work/body_scene.py`.
- **[r25] He doesn't want Scrapeatlas used** ("dont use scrapeatlas"). For Pinterest or other references, ask him for links or uploads instead.

- **He declined the After Effects project for a short gym clip (reel-28):** "I don't want AE project". The
  AE handover rule is an offer, not a default: ask in one line at the end and build only on a yes. [r28]
- **Quick one-off jobs (transcribe a clip, add captions, render for IG) don't need the project ceremony first:** he
  interrupted the reel-name claim during a caption job. Do the job in the scratchpad, and claim a `reel-NN` folder
  only once something needs the repo (a timeline page, a multi-step edit). [r28]
- **Book-font captions he picked (Day 63, reel-28 session):** yellow #FFD23F, EB Garamond 600 at 66 px with a soft
  shadow, centred low in the frame (top about 1290 px). Showing three font samples first got a one-letter answer. [r28]
- **Show one still per option, then build exactly his pick [reel-29].** "Just show me stills of each option. Just one still for each option." He chose option 2 of the whisper meme and then added his own idea (speech bubble on the guy, arrows labelled You and Me) after "First tell me if you understand what I mean": restate the idea in a few lines, wait for yes, then make one still.
- **"Rough thingy" means literally that [reel-29].** For the confident-guy meme "on my face" he wanted the clip as a plain rectangle over his face in the comp, nothing inside the circle, no mask, no face swap. When a note could mean an AI effect or a plain overlay, offer the plain one first.
- **Bulking series day reels get the series band: ask at the brief [reel-29].** He remembered "bulking series day 74 in the top" only after the final. Given the reel-25 band pushed down (cuts the bottom 200 px, here the bottom of his circle) vs shrunk to fit, he picked the push-down again: the series looks the same every day. Ask "series band, which day?" in the first message for any gym or diet reel.
- **Taste notes from reel-29:** recipe cards without credit lines ("not required"); reaction assets raw and unstyled; captions big and central; music clearly audible on a hard beat; voice still clearly on top.

- **[reel-30] Car reels: let the car breathe.** On a cinematic Porsche Taycan reel he removed every sound effect I placed ("only keep the car sound") and asked for slower shots. What he kept: no music, only a car hum bed; 60 fps clips at 0.4x (motion-compensated `minterpolate`), detail shots about 2 s, about 21 s total. Start product / car edits slow and near-silent, offer SFX as an option. Code: `projects/reel-30/work/build_cut.py`, `mix.py`.
- **[reel-30] Privacy blurs by colour:** green Indian EV plate found per frame by HSV + aspect 1.2 to 7 (angled plates are near square), with a track that falls back to the last box; dealer signage blurred as red regions above a height limit. `blur_sign`, `PlateTrack` in `projects/reel-30/work/build_cut.py`. A plate checker by sharpness flags blur edges too: look at the frame before believing it.
- **[reel-30] Grade check by numbers, not thumbnails:** my "premium" grade looked the same as the source in small side-by-sides and had actually raised saturation (pink ceiling counted as red). Print mean saturation / value before and after, and limit the red-keep mask to saturated pixels.

- **[reel-30] Grain vs dark phone footage:** on a dim garage shoot he asked to "reduce some of the noise" after the final. Added grain (0.012) plus sharpening 0.35 doubled the phone's own noise. For dark car / product footage default to no added grain, `hqdn3d=2.5:3:5:5` before the grade, sharpen 0.15 (`CLEAN=1` in `projects/reel-30/work/style.py`). He also preferred the dealer's signage visible in the end; blur only plates unless asked.

- **He reviews and answers in short pieces, and corrects misheard words [r35].** "Demo" in a voice note was "B-roll". An answer of
  "defaults" covers the whole question list. He sends assets one at a time over several messages and says "wait for the other assets":
  save each, say in one or two lines where it goes and what is still missing, and don't build until the last one is in.
- **Ask for assets with the line they belong to [r35].** After the rough cut he asked for "the assets that are pending". What worked: a
  numbered list by spoken line and time, split into still needed / nice to have / your call, then one table (time, what he says, what is on
  screen, seconds it stays) for his yes before the stills.
- **He reuses his own photos across reels [r35]:** the before / after pair is `projects/reel-35/assets/before.jpg` and `after.jpg` (first
  used on reel-29). Take them from git, don't ask again.
- **A deliberate half sentence is a joke, keep it [r35].** "Then he is a piece of..." is meant to be cut off: "cut carefully so that he looks
  a bit funny". End right after the last word, only his face on screen, no graphic, and let the next scene (here also the beat drop) slam in.
- **Facts: say once what the source really says, then follow his call [r35].** His line and the paper on screen disagreed; I flagged it with
  the quote and a re-record suggestion, he said "the difference doesn't matter much", so the line stayed. The caption carries the correct
  result, and he was told so again with the final.
- **Never reveal the bluff before the punchline.** He sets up a false claim with a straight face, then knocks it down
  ("If your trainer told you this, then he is a piece of..."). The first graphic said "The 30 gram myth" and "wasted?",
  which gave the joke away: "You just revealed the bluff, then what is the point of the joke?" Until his reveal line,
  every title, label, caption and sound plays the claim as true (no "myth", "false", question marks or crosses). [r35]

- **Before he sends assets he wants two short lists** [r33]: which assets his own notes promised ("first list the assets for me and I will keep them in the
  next chat"), then "a rough planning table of how you will use these clips and photos". Both as plain text in the chat: time, line, asset, what happens.
- **How to offer a visual for an idea** [r33]. Failed: six flat drawings of my own ideas ("the most stupid thing I've ever seen"). Worked: he explained the
  logic in words ("it has two options, either go to muscle or go to fat"), I turned exactly that logic into four options, two moments each, made
  of real photos and objects, and he answered "option 4" at once. So get the logic from him first, repeat it in one line, then draw options of that logic only.
- **Fat or "bad example" bodies are not his own body** [r33]: "instead of using my fat physique, use the starting asset of the fat person in the orange
  T-shirt". Bring back a character the viewer has already met. (The week 1 to 4 bellies were his own idea, so ask.)
- **He answers the schedule question in the same line as the approval** [r33]: "caption is good, ... I schedule for tomorrow 12:00 PM" was the answer to "what date
  and time?", so I scheduled it and said "you don't need to post it yourself", which avoids a double post.

- **"See notes" means the notes on the timeline page** (reel-36, three rounds). Read `notes` and `edits` with `db_list`, quote nothing back as a question, apply, send the new
  low-res and mark the notes done. "Same as the previous beat" means every scene of that kind: fix all of them, not only the two he pinned, and say so. Notes are dictated
  ("textbook" = text hook). Read the notes again just before finishing: one landed while a version was rendering and went into the same version. [r36]
- **Once a look is agreed he wants the low-res, not more options** (reel-36: "Render the low res version. No need to show any of the styles"). Check the stills yourself and send only the video. [r36]
- **He wants the date said back before a schedule:** "not tomorrow, not day after tomorrow, the day after that... tell me the date, that you understand so that I can confirm". Reply with
  weekday, date, time and India time in the first line, start the final render meanwhile, and schedule only after his yes. [r36]
- **He leaves some questions unanswered** (sound effects, AI hook pictures: asked five times on reel-36). Put a default with the question once ("no effects unless you say so"), then
  carry on with it and name it at the end, instead of repeating the same list under every version. [r36]

- **He answers one thing at a time, so don't resend the question list (reel-37).** I sent the same open questions (cut, hook, day number, song, effects) in about seven messages; he answered only what
  he cared about at that moment. What worked: say the defaults once ("I'll do this unless you tell me otherwise"), carry on, and show the next thing to look at. [r37]
- **He owns his mistakes and changes course fast (reel-37):** "I made a blatant mistake. I was supposed to use an asset that shows low confidence." Drop the old version, no defending it. [r37]

## 2. Remaking a reference edit shot for shot [r03]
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

- **Two-photo transformation meme (reel-40, final on v1):** a still before photo with a "pov" caption, a hard cut to a still after photo just before the beat returns, no zoom, effects or SFX.
  Copy the reference's cut frame and audio exactly and say which of his own photos fit (before: reel-29 `before.jpg`, after: the mirror photo). He kept the caption at the reference's height,
  even across his chest in the before photo. Code: `projects/reel-40/scene.py`, `render.sh`. [r40]
- **A transformation switches exactly ON the drop, in every version and at every speed (his rule, reel-40):** "the after photo appears exactly when the music drops". Measure the bass hit in each
  version's own audio; don't copy the reference's cut, which was 0.15 s early. `drop()` in `projects/reel-40/versions/make.py`. [r40]
- **Trial versions of a simple reel: send the list of variations first, before any stills;** he stopped a build to see it. Same photos and same words, only mirror, font and speed mixed. [r40]
- **Caption fonts must read at a glance (reel-40):** he rejected Playfair Display (thin strokes) and Permanent Marker as "not as readable"; Noto Sans, Courier Prime bold and Anton passed. For a different look use another clean bold font. [r40]

## 3. Footage handling
- **His phone films at an uneven frame rate even when ffprobe says 30/1**: 32.9 ms frames plus one 69 ms frame every
  3.6 s. Counting frames after `-ss` (`setpts=PTS-STARTPTS,trim=end_frame=N`) drifted the picture up to 2 frames
  ahead of the voice. Place frames by timestamp: `fps=30:start_time=0:round=near` before the trim. Also build the
  voice track sample-exact in numpy, not with `-ss` + `atrim` per piece (each piece came out ~3 ms long, 88 ms over
  26 pieces, and concat then duplicated video frames). Check pictures against the source decoded with
  `-fps_mode passthrough` and its real pts. Code: `projects/reel-33/work/make_cut.py`, `check_sync.py`. [r33]
- **Google Flow watermark**: small sparkle at about (0.93, 0.93) of the frame. A punch-in (zoom >= 1.15) hides it. [r03]
- Horizontal clips in a 9:16 edit: crop (fine from 4K, soft but OK from 1080p under grain), frame in the middle with
  soft edges on black, or use as background. Never stretch, never blurred copy behind. [r03]
- Stills (photos, Pinterest images) work as shots: slow push, breathing light, flicker, moving grain. [r03]
- Real gyms are busy: check every crop for logos ("the cloud" sign on the press machine), staff, people walking past,
  people behind the subject. [r01][r03]
- Check user clips for burned-in captions before planning them in; ask for the clean original. [r02]
- The user's phone clips often have no audio and are 1080x1920 at 30 fps; Flow clips are 1080x1920 at 24 fps, 4 s. [r03]
- **Gym footage vocabulary**: the user shared a cinematic gym shot list (Matt Nikishin), saved in
  `docs/library/cinematic-gym-shotlist.md`. Use its step and shot names when asking for gym B-roll or tagging clips; keep
  handheld shake, use foreground layers and low-angle flare as hero shots. [2026-10-30]
- **Google Drive links shared by someone else:** the Drive connector can open the folder's metadata but lists no files
  in a folder that is shared by link only, and this environment blocks drive.google.com, so it cannot be downloaded.
  Ask right away for a zip uploaded in the chat (Drive's "Download" gives one; under 30 MB) or a copy in his own
  Drive. A zip upload of the overlay pack (5.4 MB) worked first time. [vlog]
- Overlay / asset packs: probe every file (size, fps, audio), make a "max of all frames" composite per video to see
  everything it ever shows on one tile, and measure when it stops moving and whether it has sound. That one sheet
  answered every question about the pack. [vlog]
- **His filming knowledge (shared on reel-04):** a five-shot system for every scene: establishing wide, action shot
  with a foreground element, medium shot with the hands busy (repeat 1 to 2 actions from the wide for clean cuts),
  close-up detail, over-the-shoulder POV (focus on the background, shoulder soft). Also: record the same action from
  several angles, foreground layers for depth, golden hour light, focus lock on a stand-in object at about f/2.8, floor
  tape for frame edges when filming solo, shoot 4K for digital moves in a 1080 timeline. Map his clips to the five
  shots when planning; his phone clips are 1080 wide, so digital zooms stay under about 1.15 except on fast moves. [r04]
- His phone clips (reel-04): HEVC 1920x1080 with rotation -90, so they play as 1080x1920; ffmpeg auto-rotates on
  decode. Room audio is quiet (about -30 dB mean); a close typing shot peaked at 0 dB from key clicks. [r04]
- **Joining his split uploads of one clip (reel-11):** each part's audio starts at its own stream `start_time`
  (0, 0.010, 0.021, 0.009 s on her clip). Placing every decoded part's audio at `8*i + start_time` gave a seamless
  25.0 s track (no overlap, no gap); video joined with concat + `setpts=N/(60*TB)`, 1500 frames. Parts of HIS
  recordings instead hide audio before the picture (section 7). Code: `projects/reel-11/RENDER.md` step 2. [r11]

- **His reaction reels arrive as a ready-made composite + split takes (reel-12):** part 1 already held the other
  creator's reel with her burned-in banner and subtitles plus his reaction inset (the hook stays untouched), then his
  talking takes split into 4 phone parts (1080x1920, 60 fps, CFR, audio pre-roll only 5 to 9 ms this time, so the
  seams were clean). Join all parts first into one source (picture stream copy + audio placed at each part's
  start_time, padded to its picture length): `projects/reel-12/work/join.py`. Meme inserts can be odd sizes
  (1080x1316): framed full width on black, never stretched. [r12]

- **Client promos use the client's brand, not his (reel-15, ZAZI).** He said "take care of the vibe of the brand":
  pull the client site's own fonts (computed styles with Playwright: ZAZI = Tenor Sans uppercase 2px tracking +
  Outfit 300), colours and lines, keep product photos ungraded, no prices, slow dissolves. His dark grainy look
  (`docs/playbook/brand/`) is only for his own reels. [r15]
- **Tall photos in a 16:9 edit: Codex outpaint, then paste the original back (reel-15).** Pad the photo to 3:2 with
  grey bars, ask Codex to extend only the bars, then `projects/reel-15/work/make_wide.py`: ECC-align the original,
  blur Codex's sides to the original's softness, carry the low-frequency tone difference across the seam, feather
  110 px. People and products stay the real pixels. Trim the original's 4 px border first: Codex copies a thin white
  border line into its output as a visible stripe. Shopify sites block `/products.json` (403); scrape the home page. [r15]

- **Podcast clip reels from YouTube (reel-18).** He downloads a long podcast (yt-dlp, H.264 convert), asks for the
  best parts pitched first (table: source time, speaker, line, why), then "cut and merge, no captions or graphics".
  Pick one theme for his audience (discipline / doing the work maps to training), 5 parts, about 60 s, hook = the
  most quotable line. Multi-cam 16:9 -> 9:16: detect camera changes (`select='gt(scene,0.2)'` over the range), one
  static 608x1080 crop per piece placed on gridded frames. Code: `projects/reel-18/work/` (cuts.py, make_audio.py,
  make_video.py). [r18]
- **Whisper word times run 0.2 to 0.7 s early on podcast audio (reel-18, mlx large-v3-turbo).** Place cuts from the
  10 ms voice envelope (voiced regions above -40 dB, merged across gaps under 0.12 s), then re-transcribe the joined
  WAV to prove every word survived (it caught a stray "like" before "I've never"). [r18]

- **Old talks from YouTube (reel-20):** a 2009 TEDx upload exists only up to 654x480; take the highest-bitrate format
  (VP9 606 was 2.5x AV1's bitrate), say the resolution limit at once. A 9:16 crop of 480p is a 4x upscale: Lanczos plus
  a light unsharp (amount 0.35, sigma 1.4) looked fine on a phone. Follow the face with YuNet
  (`~/.cache/vibe/face_yunet.onnx`, `cv2.FaceDetectorYN`; the Mac's OpenCV 5 has no Haar cascades), smoothed over
  1.5 s (`projects/reel-20/work/build.py`). Check every line for a camera cut to the wide shot: the key line
  ("People don't buy what you do") sat on the wide shot, so the same line said later on a medium shot was used.
  Whisper word times on a long talk drifted up to 0.5 s: cut from speech runs on the WAV envelope, never from word
  times. [r20]

- **Re-syncing a reaction to the clip it reacts to [reel-23]:** correlate frame-difference motion series (48x48 gray
  crops of his face region in the old edit vs his raw take) over +-60 frames; 58 frames came out and a 4-frame visual
  check confirmed it. Find an old edit's cut points with a frame-diff jump detector (hook ended at frame 567).
  Code: `projects/reel-23/work/sync.py`.

- **Counting frames: count packets, not decoded frames (reel-24, 2026-12-03).** `ffmpeg -i x.mp4 -map 0:v -f framemd5`
  with the default vsync drops frames from the count (a 241-frame piece counted 221), which sent a session chasing a
  missing frame for many rounds. Count with `-c copy -f framemd5` (packets). For exact piece lengths, seek 1 s early
  and pick by index (`fps=25,trim=start_frame=25:end_frame=25+n,setpts=N/25/TB`), and split a piece that crosses a
  camera change into two inputs instead of `split` + `concat` in one graph. `projects/reel-24/work/make_cut.py`. [r24]

- **Syncing a reaction to the clip he watched [reel-27]:** his phone mic picks up the other video faintly. Correlate
  the 300-3000 Hz log envelope of each reaction clip against the clip's audio over lags in 10 ms steps (r 0.66-0.79);
  confirm with matching word times from a forced-Hindi Scribe pass on the bleed. His split clips turned out to be one
  continuous recording (react1 ends at 2.66 s of the clip, react2 starts there). Code: `timeline()` and notes in
  `projects/reel-27/RENDER.md`.

- **Never pick a frame of a phone take as `round(t * fps)`.** The take was 29.98 fps on average with uneven gaps, so by
  the middle the picture was up to 115 ms off and OpenCV seeks landed on other frames again. Compose from the approved
  cut re-encoded at constant 30 fps (`work/cut/him.mp4` from `projects/reel-35/work/make_cut.py`), key mattes by edit
  frame, and compare the talking shots with the approved cut at offsets of -4 to +4 frames (`work/qa.py`). [r35]

- **Someone else's photo in a joke: don't use it** (reel-36). He sent a stranger's before / after for the "soy makes you female" hook. Offer at once: his own two selfies, or a made-up
  person painted by Codex. He took the made-up one without fuss. [r36]
- **Finding the best moments in long gym clips fast** (reel-36: 4 clips, 348 s): one contact sheet per clip at 1 frame a second with the time burned in, then 5 frames a second around each picked rep.
  Start each piece at the bottom of the rep and end at the top or the squeeze. Look at bystanders in the crop. His clips are 720p, so a tight crop looks soft in full HD: tell him. [r36]
- **Read a photo's real size before typing crop numbers** (reel-36): the shown preview was 894 px wide, the file 1080, and the crop cut off his face. [r36]

- **An asset that shows the opposite of the line: say so before building (reel-37).** He sent a very confident model for the "low confidence" line. I built v2 with it without a word and it was thrown away.
  One sentence first: "He looks confident and the line says low confidence. Do you want the contrast, or someone who looks unsure?" [r37]
- **Screenshots of studies: match each one to a spoken line before using it (reel-37).** Of 10 abstracts one point was never said (weak grip) and one paper was about something else (depression, not
  confidence). Send him the table line / time / paper / what it really found, and never highlight words that claim more than the paper does. [r37]

## 4. Cut-outs (mattes)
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

## 5. Effects that worked (copy the code from the project, never import across projects)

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

- **"Make it higher quality / higher resolution" on dark or small phone clips: denoise, AI upscale, then grade [reel-39].** Per frame: average the neighbours along the motion (`clean()`), crop to 540x960, Real-ESRGAN
  general x4v3 with denoise .5 (`work/sr.py`, 5 MB weights from the project's GitHub releases, CPU torch), scale down to 1080x1920, then `grade()`. No added flicker (motion-compensated residual lower than without it) and sharpness
  up about 50 to 95 %. About 3.5 s a frame on 4 cores (28 s = 45 minutes): sell the look with a before / after sheet and a 3 s motion sample, and render the full file only after his pick. A clip already at 1080p skips the upscale.
  It cannot restore detail the phone never caught (dark branches look slightly painted very close up), so still ask for the originals. `projects/reel-39/work/build.py`, `before_after.py`. [r39]
- **Home / festival montage with no voice [reel-39]:** arrive at the door, walk in, the biggest light (the tree) on the bar where the full band enters, end on the calm wide. Two generated tracks, same shots, each cut to its own beat grid;
  he picked the cosy piano one (B). Leave family members out unless he asks: "Remove the lady part in the end". [r39]

- **Strength progress = a race [r41]:** the same lift from two days side by side (537 px wide each, uncropped), both starting on the same first push, real speed, no cuts, a live rep count under each side that goes up at the
  lockout. The newer count turns red only once it passes the old total. Same HDR strength on both sides so the comparison is fair. Approved without a change to the idea or timing; all revisions were text and layout.
  Rep and lockout frames come from tracking the weight plate with optical flow, not by eye (he thought +1 rep, it was +2): `projects/reel-41/work/reps.py`, layout and counters `work/scene.py`. No competitor in his list of
  82 had this format (caption search only). Two 720p uploads are enough for it, since each clip is shown smaller than it was filmed.

## 6. Text and captions
- **Captions must appear exactly as each word is spoken (reel-18 v4).** Hand-set item times and Whisper times
  were both off (Whisper early by 0.2 to 0.8 s, and once 0.8 s late across a pause), and he saw "But I'll know"
  land late and "Face of the work" flash by. What worked: slide Whisper's word pattern over the voice envelope per
  word (`projects/reel-18/work/align_words.py`), then check every key word by transcribing 0.9 s of audio starting
  at its measured time (and 0.9 s before it) and fix the outliers by hand from the envelope. Each word starts its
  slide 0.06 s before it is heard. A caption group starts on its first spoken word and holds until the next group
  starts; move a cutaway's start rather than cut a key phrase short (aim for about 1 s or more on a key phrase). [r18]
- **Caption and card text taste (reel-18 v3 notes).** He wants every word to slide in from the RIGHT with an
  eased fade as it is spoken (word by word, not whole lines), and groups to leave the same way to the left; tight
  line spacing (about 0.9 x the font size for the serif, 1.1 for sans); captions low enough to stay clear of the face
  (block centre about 1420 of 1920). Only two fonts in a reel (Bodoni + Helvetica Neue here): a third heavy
  condensed face for big words read as "the font changes". Polaroid frame transitions were too fast to register the
  next text, so he had both removed. Endings: no zoom on a frozen frame and no pause, just fade to black right after
  the last word. A literal visual (scissors cutting paper for "cut a corner") lost to one from his world (a lifter
  racking a half rep). He sends overall notes plus timed notes and wants "confirm you understand" before the build.
  Code: `draw_block()` in `projects/reel-18/work/style.py`. [r18]
- Captions sit on a handheld mic at about 1440 px; ask about caption height at the stills step when he holds a mic. [r01][r02]
- Keep text off his face and beard: move the picture (crop) rather than the text when a centred word lands on the face. [r03]
- A caption over the brightest glow is hard to read: move the picture so the glow sits below the caption line, and give
  captions over footage a soft dark halo. [r03]

- **Post captions (Instagram text under the reel):** explain, don't preach. Say what the clip shows, then the point in
  plain sentences. No rhetorical triplets, no "tag a friend", no emoji or hashtags unless he asks. See section 1. [r07]

- **Caveat's digit 5 reads as an S** at caption size ("no 5am punishment" read "Sam punishment"). In handwritten fonts,
  spell small numbers out ("five days a week") or space them ("5 a.m.") and check the line at full size. [r08]

- **Typed dialog-box captions: set the line breaks by hand (reel-11).** A greedy chunker (break on gaps, punctuation,
  line overflow) left orphans ("months", "Monday" alone) and joined "her Let's say". A hand-set list of words per
  line (`LINES` in `projects/reel-11/scene.py`) with asserts (word count matches, 25 characters a line at 8 px from
  x 9 on a 216 px grid) fixed it. Show a chunk from its first word's start, never earlier, or the box flashes empty.
  Words type at 40 characters a second, the spoken word in gold. [r11]
- **Check every real photo with a caption over it (reel-11):** the top caption box covered his face on the dumbbell
  photo; moved the photo 200 px down (pixel wall above). The FOLLOW button touched his face on the mirror photo;
  moved it to an end card. Both caught at my stills check. [r11]

- **Hinglish captions from a Hindi Scribe transcript (reel-12):** Scribe writes Hindi words in Devanagari; keep a
  hand-made transliteration table (`TR` + per-word `FIX` in `projects/reel-12/work/mg/scene.py`) and caption in
  Latin script. Chunking: sentences (punctuation or a pause over 0.28 s) split into near-equal chunks of at most
  4 words, so no orphan "hai." chunk. Narration box with the spoken word inverted (paper on ink). During spoken lists
  the item box (counter + text + red tick on its last word) is the caption. [r12]

- **cordia titles over a light shirt need a normal blend, not screen (reel-20).** cordia screen-blends off-white caps
  onto dark shirts; on a light salmon shirt they turned into grey ghosts. Luma-key the black "key" page and lay it OVER
  the A-roll with a soft dark shadow (blur 22 of the alpha, 72 %), titles #F7F4F2; coloured words (red WHY) keep their
  colour. Code: `overlay: "over"` in `projects/reel-20/work/compose.py`. On light paper set the caption `dark` colour to
  ink (#1B1A1A); white captions vanish there. [r20]
- **Word behind the speaker needs a head smaller than the frame (reel-20).** In a tight 9:16 crop of a 480p talk his
  head filled the width and hid half of DIFFERENT. Check this in the stills; it works when the head covers under about
  a third of the word. [r20]

- **Captions he wants (reel-20 v3 note):** the whole sentence (or a natural half of it) on one line, each word fading
  in as it is spoken, Inter Bold 42 with a soft drop shadow. Set the line breaks by hand (`caption.lines` in the plan,
  `reveal` mode in `projects/reel-20/work/compose.py`); automatic splitting broke lines like "Everything we do, we".
  Word starts must sit on the voice: after every pause, snap the word to the first speech run. [r20]
- **cordia "grunge" on stills/B-roll (reel-20):** moving grain, a few dust specks, an occasional faint scratch, lifted
  blacks, slight warm tint and desaturation (`grunge()` in `projects/reel-20/work/compose.py`). He asked for "slight". [r20]

- **Kallaway captions (reel-13):** 2 to 3 word phrases (`caption_phrases` max 3 words / 20 chars, split evenly per
  sentence and at every cut), one red key word per phrase (the longest word not on the STOP list; add fillers like
  "like", "until", "going" to STOP when they get picked). Silent end cards set `"captions": false` so the last line
  does not linger. `projects/reel-13/work/kal/compose.py` + `plan.json`. [r13]

- **Reel covers: design for the profile grid tile, not the 9:16 frame (thumb-bulking-day60, 2026-12-03).** Measured
  from his phone: the grid tile shows only about x 150-945, y 360-1420 of a 1080x1920 cover (the cover editor shows
  more, about x 130-950, y 230-1690). v1 and v2 lost the title on the grid. Keep all cover text inside about
  x 190-890, y 400-1380, leave the top right clear for the play icon, and send a grid-tile crop preview with every
  cover. Look and code: `projects/thumb-bulking-day60/thumb.html` (reel-22 light-tone type, `render.cjs`).
- **Every bulking day reel uses the same cover template** ("Bulking series", red marker "Day N", manga Toji): one command, `sh projects/reel-41/cover/make.sh 85 /path/cover_day85.jpg`, change only the number. Never use a video frame. Show it with the caption BEFORE posting, also when he says "post it now": he had to
  stop a post because the cover was never shown (reel-41, `projects/reel-41/cover/`).
- **Captions in the centre of the screen [reel-29].** Low captions (y 1640, then 1548) got "too much in the bottom" twice; a per-scene layout that dodged elements was overruled with "keep all the captions in the center". Default: y 960, big (78 px Inter Bold), white with a soft shadow; over text (recipe cards, a post paragraph) dark text on a white pill. On his talking shots the centre may cover his face: he said so on reel-33 (end of this section), so don't ask any more. `projects/reel-29/captions.py`.
- **Screenshot content stays clear of captions [reel-29].** Over recipe cards he wanted captions on the card's bottom border (y 1118, 60 px, white pill, between the last recipe line and his hair), "so that the viewer can at least screenshot the recipe".
- **Hinglish captions, chunking that never makes one-word lines [reel-29].** Roman script from a hand TR table (Scribe gives Devanagari). Split each sentence (punctuation or a 0.28 s pause) into the fewest lines of at most 4 words that fit the width, then the most even widths (small DP in `split()`); the first greedy split gave "I" / "think" / "my" one word at a time. Each word slides in 26 px from the right with an eased 0.18 s fade, drawn at sub-pixel positions. Over text use dark text on a white pill (a halo alone was not enough). `projects/reel-29/captions.py`.
- **Hook text in short gym reels: upper centre, black boxes, inside the Instagram safe zone** [r31]. He first said "first quadrant", then mid-build "put it in the center on the upper part of the screen, such that my biceps and forearms are visible... according to the safe zone". Text on his body is fine as long as the biceps and forearms stay clear. What he approved: Inter ExtraBold 64 px, one black rounded box per line (pad 26 x 14, radius 14, 8 px gap, alpha 240), top of the block at y 270 of 1920 (before the series band push), white for the quoted setup line, yellow (255, 211, 77) for the punchline. It covered his face for the first 0.8 s of the walk-in and he chose to keep it rather than move or delay it. Code: `projects/reel-31/work/text.py`.
- **Fake DM / chat screenshots: build them in code, show only the bubbles, hide the sender with a red markup
  scribble.** He picked a code-built Instagram DM over Codex to avoid the "AI info" label, then asked to drop the
  status bar, header and profile block ("just the message bubble"), and called a blurred profile photo fake: a sharp
  photo under a loose, tilted red pen scribble (seeded zigzag passes) reads like a real edited screenshot. His reply
  pops in as the purple-blue outgoing bubble with "Seen". Code: `projects/reel-32/work/dm/` (dm.html, shot.js,
  round.py). [r32]
- **Give the hook graphic time to register; bring the next card on its keyword, not at the sentence start.** The DM
  hook (2 messages) was up 5.2 s and he said "the viewer is not getting enough time to register the DM part"; the
  Reddit card now enters on the word "r/fitnessIndia" (+1.1 s). Hand cards over one after the other (old fades out
  in 0.15 s, new glides in), never see-through overlapping. `projects/reel-32/work/comp/comp.py`. [r32]
- **No rounded corners on images or GIFs, ever: "keep them as it is".** Said on reel-29 for reactions and again on
  reel-32 for all images (screenshots, photos, memes), even inside the Kallaway look, whose rules round everything.
  Whole picture, no crop, no frame, plain cut in and out. [r32]
- **One accent colour for the whole reel, captions included.** Reel-32's opening captions had yellow key words (picked for contrast on a
  dark wall) while the rest used red: "why yellow in the start?", "use red throughout". On dark footage brighten the same red a step,
  (255, 45, 62) instead of #E0102A, with a soft shadow; no outline needed. `caption()` in `projects/reel-32/work/comp/comp.py`. [r32]
- **Caption checklist for a bulking talking reel: have ALL of it in the first low-res** (reel-36 spent four of its seven versions on captions, one point at a time):
  (1) none while a big text hook or a DM says the same words, (2) never on his face, arms or physique, (3) split screen: on the divider, (4) full talking shot: on the wall just above his hair,
  (5) gym shots: just below the middle, about 1300 of 1920, never low, (6) one short line at a time, 58 to 66 px, (7) white with a soft shadow, key words on a red box, no black bar. [r36]
- **No captions while the big text hook already says the line** (reel-36: "remove the captions because the text hook itself says everything clearly"). Captions start with the first line after the hook. [r36]
- **Split screens: the caption sits exactly on the divider between the top and bottom halves,** white words with a soft shadow and the key words on a red box, **no black bar** (he had it removed); on light paper put it just under the divider, on the dark side; move tags like BEFORE / AFTER
  to the top corners so the divider stays free. **Never all-white captions on a bulking reel** (he had to ask again), and in a full-screen gym montage keep them near the
  middle, not low: shift the clip's crop up so arms stay clear. Code: `projects/reel-36/work/captions.py`, `work/gym/make.py` (montage cut on the song's hits). [r36]
- **Red key words on video: white text on a red box, not red letters.** Plain red (even brightened) vanished on a mauve wall, red tee, hair and
  dark gym shots; on light graphics red letters are fine. Captions as a per-shot spot table (seam of a split, chest, clear wall, bench pad),
  one written word per spoken word asserted in code, and one still per caption line to check: `projects/reel-33/work/captions.py`, `cap_sheet.py`. [r33]
- **Series band when the usual 200 px push-down would cut his chin:** keep him where he is, lay the band over the top 200 px and fit the
  graphics under it (panel scenes scaled to 92.5 % from y 1230). He approved it. `projects/reel-32/work/band.py`. [r32]
- **Opening camera move as a hook: he speaks within about 0.45 s.** He asked for faster three times (1.25x, 1.5x, then 3x). Speed up the whole
  silent lead-in to just before the voice onset, not only the visible move: the idle part after it settles is what feels slow. [r33]
- **An abstract idea needs a side by side comparison, not one drawing.** One flat glass filling up was unclear, and six plate / body /
  checklist options were "the most stupid thing". His own fix: two glasses, a small surplus that stops at the line, a huge one that leaks.
  Built from Codex photos of the same glass (empty, full, overflowing: edits of one image stay aligned), liquid level and spill revealed in
  code, one threshold line across both: `projects/reel-33/work/glasses.py`. When options miss, stop and let him think. [r33]
- **A hook message (DM, comment) stays on through the reaction shot after it,** not just its own line: gone at 4.6 s was "too early", he
  wanted it over CJ too (0:00 to 0:07). Move it off the face in the new shot, and let it leave on the cut, no fade. [r33]
- **Progress photos: no years, dates or timeline line under them, "keep it open ended".** Three photos side by side, earliest to latest.
  The earliest one is `projects/reel-33/assets/img/progress_1.jpg` (also reel-29 `before.jpg`): reuse it, don't ask again. [r33]
- **Kimi can't run the renderer unless the exact command form is allowed** (`Bash(node /home/user/vibe_editing/tools/seek_render.mjs:*)`,
  absolute path). It hung on the approval on reel-33: let it only write the page and check the stills yourself. [r33]
- **Kimi can build a whole Kallaway panel page from a spec** (scenes, exact times, positions, "read the kit first"):
  4 scenes right first time, about 10 minutes. Spec to copy: `projects/reel-32/kw/SPEC.md`. [r32]
- **His Kallaway look is the light "white theme" of bulking Day 60 (reel-13), not the dark one:** use `themes/light-tone.css`
  and `"accent_font": "marker"`, `"caption_accent": "#E0102A"` from the first still. He asked for the switch on reel-32. [r32]
- **Head pop-out on a light ground shows every matte flaw** (wall hooks, olive rim) that black hides. Zoom in on the hair in
  about 12 frames; fix with `projects/reel-32/work/hair_matte.py` (dark + neutral colour, thin shapes removed, 25 s). [r32]
- **A meme must land on the line it jokes about, and its characters get labels:** he asked for "Feelings" and "Numbers" with
  arrows on the stare meme so the contrast reads. Ask what the joke is, start the meme at the first word of that line.
  **The labels and arrows are static, on screen from the image's first frame:** landing them on their spoken words was tried and he
  had it removed (v5). Last scene of `projects/reel-32/mg/panel/index.html`. [r32]
- **Assets never cover his face:** put them beside the other graphic (photo next to the DM) or in the panel above him.
  Food and objects are cut out on the ground, no square cards; Codex on flat blue + `projects/reel-32/work/cut_food.py`. [r32]

- **The opening needs a text hook besides the caption** (reel-35): a caption alone was not clear enough. Offer the
  position as options on real frames. His layout for "food behind, him on top": caption at the top, food clear in the
  upper half, hook in two centred lines right above his head, him smaller (62 %) and centred at the bottom.
  `projects/reel-35/work/hook.py`, `meal()` in `work/comp.py`.
  Four positions shown as stills got one clear dictated answer. Reel-35 opened with the caption only and the hook cost its own round. [r35]

- **Captions start on his first word, even when a DM on screen shows the same words, and sit in the middle of the screen; over his face is fine**
  (reel-33, 2026-12-23: "It's fine if it appears on my face, I don't mind"). Keep them between the eyes and the mouth. His physique still stays clear.
  **Newer note, this one wins (reel-36, 2026-12-23): "captions appear on my face some places fix it".** Default: never on his face. On a full talking shot frame
  him about 100 px lower and put the caption on the wall just above his hair; in a split put it in the strip above his head, just under the seam. Code: `cap()` calls in `projects/reel-36/work/render.py`. [r36]
- **Parallel render workers must be started with `spawn`, not fork,** when the script opens videos with OpenCV at import: forked workers share the open files and
  hang with no output (reel-36 lost 7 minutes; with spawn the 28 s draft took 33 s). [r36]
- **For a small caption change he wants the low-res on the timeline directly, no stills** (reel-33). Re-render only the piece that changed
  (`python3 projects/reel-33/work/render_preview.py v12 0` = piece 0 only, the other 11 are reused), then compare with the version before. [r33]
- **The series band goes on after the shots are framed:** shots with a head at the very top move down 200 px under it, light graphics
  shrink to 92.5 %, normal shots only get covered. `finish()` in `projects/reel-33/work/band.py`. Ask for the band and the day number at the brief: on
  reel-33 they came at version 11 and every caption still had to be checked again. [r33]
- **No captions while he reads out a DM that is on screen (reel-37, 2026-12-23): "I'm literally reading what is on the screen".** This replaces the reel-33 rule for a chat hook
  where every spoken line is a message. Captions start with the first line that is not in the chat; cut from the chat to the full shot on that line. He picked "chat on top + red Top N strip"
  from five hook styles shown on real frames; N is the real count of items he says. Code: `projects/reel-37/work/hook/chat.html` (messages land as he reads them), `work/render.py`. [r37]

- **Don't write what the picture already says** (reel-41, 2026-12-30): on a two-set comparison with live rep counts he cut "+2 reps. The bulk is working." because the
  numbers are "self-explanatory". I then kept my own hook line ("Same weight. 14 days apart.") and he was annoyed: "I did not ask for
  same weight fourteen days apart". When he cuts one line I invented, cut every line I invented. Only facts on screen: series, day, date, lift, weight, reps.
- **On a full graphic layout the series name and day belong inside the design, not in the band** (reel-41): "BULKING SERIES" as the title, DAY 70 / DAY 84
  as tags over each clip. The separate top band stays for full-screen footage. `projects/reel-41/work/scene.py`.

- **Layout by hand beats rounds of notes** (reel-41): after three stills versions he asked for a still with draggable elements "so that I don't have to prompt you again and again".
  Put it on the timeline page itself (the Arrange tab, `timeline-editor` skill), not on a second page: he asked for exactly that, with typing that works like a normal text editor
  (Enter for a new line, colour on selected words) (reel-41).
- **Side by side comparison clips: labels live in the corners inside each clip** (day and date top left, weight bottom left, small boxes), and only the live count stays outside. He called
  weight, count and exercise in one row "very crowded". Dates carry the year (reel-41, `projects/reel-41/work/apply_v5.py`).
- **His picture as the background:** darken it only behind the text, switch the text to white with a soft shadow, and place it so the eyes show above the header (reel-41, `work/bg.py`).
- **"Pick the best part" of a song with speech:** transcribe it, find where the bass drops out and slams back under a strong line, put that hit on the biggest moment, then open on a whole sentence. When the
  start falls inside a sentence, take a short piece out of a pause without speech at the best matching splice (reel-41, `work/mix.py`: about 0.6 s out, 92 % match). **Put the drop by about 10 s at the latest in a short reel:** at 0:15 of 0:18 he said "the best part comes too late"; it moved to the rep that beats the old record.

## 7. Audio
- Cut audio from WAV decoded from the start, never by seeking an MP4/MP3 (up to 100 ms off). Verify sync by
  cross-correlation against audio decoded from the start. [r02]
- Cut points from the voice envelope (10 ms steps), not padded word times; start on the inhale; watch the frames for mic
  movements. `projects/reel-02/work/plan_cut.py`. [r02]
- Music: find tempo, grid phase and phrase length before looping; repeat whole phrases; check where the generated track
  really ends. `projects/reel-02/work/mix.py`. [r02]
- **Soundtrack for a finished edit that wasn't cut to music (reel-16, ZAZI editorial).** The cuts sit on no grid, so
  anchor the music on the one moment that matters (the cut to the end logo): a 30 s ElevenLabs request gave only 8 bars
  (18.4 s) of groove, so it was rebuilt as bars 2-3 + bars 0-3 + bars 4-7 + ending (splices 12 ms before downbeats,
  10 ms crossfade) and sped up 2.4 % with atempo so the ending chord hits the logo cut exactly. Subtle CC0 paper flips
  on the type cards, cloth on coat shots, soft chime on the logo; -14 LUFS. `projects/reel-16/work/mix.py`. [r16]
- "Voice louder, music the same": key ducking from the voice before the boost, fix master gain to the approved preview. [r02]
- SFX: place each so its peak lands on its frame (`work/sfx_cues.json`). Music ducked about 10.5 dB under voice;
  final about -14 LUFS, peak about -1.4 dB. [r01]
- Reused reference audio stays untouched: no isolation, no new music, no loudness change. [r03]
- **Openverse is the sound library (user rule, 2026-11-06).** He wants real sound design on every cut and asked for the
  free Openverse library (openverse.org, no key) so he never buys a sound pack. Tool: `tools/openverse_sfx.py`
  (search / pick / get / measure / credits). Facts found while building it: the API needs `format=json` (it serves
  HTML otherwise); multi-word searches match every word, so "cinematic hip hop" found nothing while "hip hop" found 17
  Jamendo tracks; `license_type=commercial` still includes by-sa, so the tool passes `license=cc0,pdm,by` itself;
  `category=sound_effect` returns nothing for Freesound sounds (their category is empty), so SFX are found with
  `length=shortest` plus a duration cap; Wikimedia's hits for "whoosh" are mostly people saying the word (Lingua Libre
  `LL-Q...`, category `pronunciation`), filtered out. From the cloud container: Jamendo downloads fine, Freesound
  answers 403 to everything (cloud IP block; the bulk of the SFX), Wikimedia comes and goes with 429. Do not spoof a
  browser to get round it (auto mode blocks it, rightly): give him the sound page links to download and upload, then
  run `measure`. Measured shapes: up to 50 ms attack = hit, 50 to 400 ms = swoosh, longer = swell. [openverse]
- Freesound re-checked on 2026-11-18 (reel-11): the proxy tunnel is established, then freesound.org, its `/apiv2/` and
  cdn.freesound.org answer 403 with an empty body. An API key would not help. Every Openverse SFX hit for "whoosh",
  "swish" and "glitch" was on Freesound. Code-made 8-bit cues (`projects/reel-11/work/sfx.py`) covered a game-styled
  reel. [r11]

- Downloaded overlay packs carry their own SFX, often mastered loud (the vlog pack peaks at -0.8 to -5 dB). Mix
  them as separate tracks under the voice, never at their original level. [vlog]
- ElevenLabs music ignores section timings in the prompt (asked for a dip at 18 s, got none; all three 36 s requests
  ended about 33 s). Generate, then map the real track (librosa beat_track for tempo/grid, per-beat sub/mid/hi energy
  for drops and fills, downbeats from where fills land) and fit the cuts to it. reel-04 moody track: 92.3 BPM,
  downbeats every 2.60 s from 2.56. Script: `projects/reel-04/work/el_gen.py` (music/SFX with 429 back-off). [r04]
- **Risers and swells from ElevenLabs come out bright and piercing** (riser_exit: 79% of its energy above 3 kHz;
  reverse swell 86%). He called them "harsh and ear piercing". Low-pass risers around 2.2 to 3.2 kHz (keep about 15%
  dry for air) and sit them 2 to 3 dB lower before he hears them. Code: `projects/reel-04/work/mix.py` (SOFTEN). [r04]
- Room sound under a no-voice edit: about 0.3 of the clip level, keys 0.55, bottle and cap 0.8, halved on the ending.
  Audio-only revisions: copy the picture stream (`-c:v copy`) from the previous preview, mux the new mix, check sync
  by cross-correlation (0 ms). [r04]
- ElevenLabs sound-generation for an intro (reel-05): 5 prompts, 2.5 s engine pass-bys (bike loudest 0.6 to 1.0 s
  into the clip, car 0.9 to 1.6 s), 1.5 s impact (peak at 0 s), 1.5 s swell (peak 0.88 s), 1.2 s shimmer (peak 0.3 s).
  Measure each clip's envelope in 0.1 s bins, then place the loud part on the motion. Pan engines from the vehicle's
  screen x (equal-power, 0.85 max). One request at a time went through with no 429. `work/gen_sfx.sh`, `work/mix.py`.
  [r05]
- **Swapping music in a finished, mixed video (reel-06):** ElevenLabs audio isolation gives his voice back, but it
  also keeps *sung* vocals (the song's singer) and drops every sound effect. So: use the isolated voice only where he
  speaks, put the new music in where the song was, and keep the original mix in gaps that hold only an effect (whoosh,
  explosion), where the old bed sits about 25 dB under it. Map the song's structure first (held intro, break on the
  cut, drop, stop) and pick the generated option whose shape matches; the one that matched (126.6 vs 126 BPM, drop
  at 7.76 s) needed only a 0.17 s offset. Measure the original bed in silent gaps: here a sub-heavy hum about 25 dB
  under the voice; the new bed sits 26 dB under. The original was mastered very loud (-7 LUFS, peaks 0 dB): match the
  talk level with make-up gain on voice + bed and a look-ahead limiter, not by scaling the whole mix.
  Code: `projects/reel-06/work/mix.py`. [r06]
- **Aligning an isolated voice: use the envelope, not the waveform.** Waveform cross-correlation on one 10 s window put
  the isolated voice 10.5 ms early, and the isolated file also drifts (about -0.12 ms per second). Band-passed RMS
  envelopes (300 to 3000 Hz) in 4 s windows, a linear fit of lag over time, then resampling brought every window
  within 0.25 ms. Code: `projects/reel-06/work/align_voice.py`. [r06]
- **Joining the user's split uploads:** the parts' seams carry odd timestamps (frame gaps of 26 and 35 ms). Copying
  them into a master works, but re-encoding that master dropped frames at the seams and the last 0.5 s (the payoff
  shot), and `-shortest` dropped the last 2 frames. Encode from the parts with `setpts=N/(60*TB)` and `-fps_mode
  passthrough`, no `-shortest`, then count packets against the source (3857 here) before sending. HEVC 2-pass
  3.5 Mbps for 64 s of 1080x1920 at 60 fps = 28.5 MiB, SSIM about 0.986 to the source. [r06]
- Original reel audio with a commercial song in it stays out of git (`full_src.mp3` ignored). [r06]
- **Split uploads hide audio before the picture starts (reel-11).** His phone-split parts 2, 3, 4 of one recording
  had their audio begin 0.24 to 0.26 s before the picture (negative audio pts; check with `ffprobe -select_streams a
  -show_entries packet=pts_time`). A normal decode to WAV silently drops that pre-roll, so a line that ran across the
  part boundary ("while sitting / on your ass") lost a quarter second of speech and sounded chopped; he caught it on
  the first rough cut. The previous part's picture also runs that much past its own audio. Fix: copy the raw stream
  (`-map 0:a -c copy x.aac`) and decode that (keeps the pre-roll; cross-correlate it with the normal WAV to measure the
  offset), then build the line as ONE piece: part A picture and audio to their real ends, part B's full audio + picture,
  picture frames fitted to the audio length, no fades at the seam. Check every seam a used line crosses: envelope
  stays up, no sample step, picture frame diff normal. Code: `projects/reel-11/work/make_cut.py`. [r11]

- ElevenLabs TTS on this account: `output_format=mp3_44100_192` is refused (403, Creator tier and up); use
  `mp3_44100_128`. One request for the whole script (voice "Jessica" `cgSgspJ2msm6clMCkdW9`, multilingual v2,
  stability 0.45, style 0.25) read naturally with good pauses, 75 words in 32.8 s, Scribe matched every word. [r08]

- **ElevenLabs on reel-12:** voice isolation on 86 s of his part came back 3.5 ms early with -0.11 ms/s drift
  (envelope fit fixed it: `projects/reel-12/work/align_voice.py`). Music: both 90 s requests ended about 84 s again;
  option A (pizzicato comedy, measured 161 = 80.7 BPM, steady) won over B (groove with frequent full stops, choppy
  under a voice). SFX generation quirks: "pop" came out at -45 dBFS, riser / swell / whoosh clipped above 0 dBFS,
  shimmer and tick are 94 to 98 % above 3 kHz: normalise and low-pass before placing. Measure generated sounds with
  `projects/reel-12/work/measure_sfx.py` (the Openverse `measure` needs an Openverse id). [r12]
- **Measure music against voice on separate stems, never on the mix (reel-12):** a -17 dB music gain looked fine
  until the stems showed it 30 dB under the voice (inaudible); -5 dB put it 17 to 19 dB under while he talks and about
  -25 dB in pauses. Write `_stem_music.wav` / `_stem_sfx.wav` from the mix script and compare RMS per section. [r12]

- **The last line of every split part ends with him reaching to stop the camera (reel-13).** The out-point walk
  (voice under -45 dB for 80 ms) ran 0.23 s past "supplements" into the reach sound, and the mic left frame; he asked
  for it cut. At every part's last line, end where the word has decayed (about -35 dB on the isolated voice) and check
  the frames for the hand going to the phone. Same for line starts where the mic is lifted into frame: start once it
  is up (`IN_FLOOR` / `OUT_CEIL` in `projects/reel-13/work/plan_cut.py`, motion check `work/mic_motion.py`). [r13]

- **He raises the mic before every line and drops it after (reel-14).** The inhale walk-back put most in-points
  0.3 to 0.5 s before the first word, with the mic still rising into frame. Automatic rule that fixed all 32 lines
  at once: start no earlier than 0.10 s before the first word (the mic is up by then), and if the lower half of the
  frame starts moving before the out-point, end at the later of the -35 dB decay + 1 frame and the first moving
  frame. Merge pieces whose gap is under 0.1 s so the out rule never leaves a 2-frame jump cut mid-sentence.
  `projects/reel-14/work/plan_cut.py` (`LEAD`, `first_motion`). [r14]

- **Freesound from the container, 2026-11-23 (reel-14):** some downloads worked (metal hit, boom, shield bash, shutter,
  riser) and others answered 403 from cdn.freesound.org on the same run; retrying with waits got 3 more. Try `get` a
  few times before asking him to download by hand. The project `.gitignore` ignores `*.wav`: add
  `!assets/sfx/openverse/*.wav` so the trimmed sounds are committed. [r14]

- **Choosing Openverse music without listening (reel-18).** Pick by the loudness curve per second, not the title:
  "Echoes" (zero-project, CC BY 3.0, 95 BPM) had a quiet start, a lift at 17 s, a dip and a rise at 37 s, which
  landed under "And the second one is: but I'll know" with the track started at 0:00. Ducked 10 dB under the voice
  while talking, 6 dB in pauses (`projects/reel-18/work/mix2.py`), SFX only on cutaway cuts (no repeated whoosh in a
  row) and a swell hit with its peak on the last line; -16.8 LUFS. [r18]

- **Start the voice louder: he asked for +4 dB on two reels (reel-29, reel-32).** On bouncy_trap, voice 13 dB (build-up) and 10 dB
  (after the drop) over the music was not "clearly audible" enough; v10 went to 17 and 14 dB. Boost only the voice stem (3:1
  compression, then level-matched), keep the master gain, music and effects as they were. `projects/reel-32/work/mix.py`. [r32]
- **Build-up too short for the drop to hit the cut: repeat 2 bars early in it** (bouncy_trap: 99 BPM, 4.848 s, waveform match 0.99,
  60 ms crossfade), so music still starts at 0:00 and the drop lands on the scene change. Same script. [r32]
- **His own music track: line the drop up with a scene cut (reel-13).** He sent a trap track and said "the beat
  drops at 15 seconds". Skip the intro so the drop lands on the first big change (`MUSIC_SKIP` 1.7 s, drop at edit
  13.0 s, the cut into the three excuses). The build-up plays 8 dB louder than the bed so it carries the hook; after the
  drop the bed sits 12 dB under the voice and ducks a further 6 dB while he speaks (50 ms attack, 350 ms release),
  fading out from 53.9 s under the silent end card. `projects/reel-13/work/sound/mix_sfx.py`. [r13]
- **Sound tool setup (reel-13, 2026-11-29): Openverse, real-sfx, earshot.** earshot needs the CPU build of PyTorch
  from download.pytorch.org AND download-r2.pytorch.org (both added to the environment; without them pip falls back to a
  2.5 GB GPU build) and its Hugging Face models fetched with `HF_HUB_DISABLE_XET=1` (xet transfer error otherwise).
  System Python lacks soxr, so run mix scripts that use it with `~/.local/earshot/bin/python`. Openverse items hosted
  on Freesound give 401 on the full download, so earshot made those sounds instead (card, marker stroke, soft whooshes,
  impact, tick, paper). An earshot critique of the SFX mix scored realness 0.95 and passed loudness and sync. [r13]

- **ffmpeg `alimiter` turns the level up on its own** [r22]: its `level` option (auto level) is on by default and pushes the output to full scale, so `volume=-3.73dB,alimiter=limit=0.83` came out at -8.9 LUFS / +0.2 dBFS instead of the approved -10.3 LUFS / -1.4 dBFS. Always write `alimiter=limit=0.83:level=disabled` and measure the final file's LUFS and peak against the approved preview before sending. `projects/reel-22/work/final/make_reels.py`.
- **Multi-hook reels: cut finals from one full-quality master by frame number** [r22] (`select=between(n,a,b)+between(n,507,1964)`), audio from each reel's own mix WAV; check every frame against the master and the voice at 0 ms. When checking split parts, take part 2's offset from part 1's video duration (the segmenter moves the cut to the next keyframe), never from part 1's decoded audio length.

- **A deep boom on a card change is "too jarring" (reel-24, 2026-12-03).** The black text card first came in on
  BOOM IMPACT 2 (dark, 1.5 s tail) 10 dB under the voice; he asked for "something a little softer". A soft airy
  whoosh (Openverse whoosh-01, cc0) 17 dB under the voice replaced it. Keep booms off card swaps. [r24]

- **Effects are spice, not on every cut or word (reel-24, 2026-12-03).** After a pass with a light leak on all 11
  cuts, a sound effect on 15 words and a paint texture on two punch words, he asked: light leaks "twice in the
  entire video", the texture "just once somewhere in between", and sound effects not on each word. Final: 2 full
  light leaks (into the black card, close-up to wide), 1 paint burst (hiding a jump cut before the card), 6 soft
  sounds (the 2 leaks, the texture, the grid card, the 2 glow punch words). Start every edit this sparse; add only
  if he asks. Light leak + paint burst code: `LightLeak`, `PaintBurst` in `projects/reel-24/work/text_scene.py`
  (paint burst: no ring or circle shapes, he disliked the ring; dots and rough patches at 40 to 80 % strength). [r24]

- **No fade to black on reel-24 (2026-12-03).** Earlier reels ended on a fade to black; here he said "Don't add
  fade to black at the end. Rest is good." The reel now ends on the frame after her last word decays, the music fading
  out over the last 1.2 s. Ask about the ending at the stills step instead of assuming the fade. Revision done without
  a re-render: the first 679 frames copied from v1 (framemd5 identical), audio remixed. Keep a music level fixed
  when the length changes (measure its RMS over the approved length, not the new one), or the whole mix shifts. [r24]

- **His ElevenLabs voice clone is `ieMhoNnQQsDsyJ5Xo8jX`** (he gave the ID; `/v1/voices` and `/v1/models` answer 401
  here, so the ID has to come from him). Models that work with it: `eleven_multilingual_v2`, `eleven_v3` and
  `eleven_v4` (v4 exists and is not in older notes; he asked for it). His plan allows `mp3_44100_128` only (192 is
  Creator tier, answers 403). Hinglish: write Hindi words in Devanagari, English words in English. Each TTS line is
  spliced in front of his real voice, loudness matched on active speech, so he judges the clone-to-real join.
  Code: `projects/reel-25/work/make_hook_tts.py`, `splice_hook.py`. Ask before every paid generation. [reel-25]

- **Captions and labels must never sit on his arms or physique (reel-25).** In a split, captions on the divider were fine, but when the bottom clip went full screen they stayed at mid-height and covered his biceps, and a label covered his hands. He caught it at once ("You literally hid my biceps"). When a layout changes, move captions and labels with it: below the hands or above the head. Check every still for text over arms, chest or abs, not just the face. Code: `projects/reel-25/hooks/hook1.py` (CAP_LOW).
- **In a split screen his half must show his arms, not just his face (reel-25).** A 50/50 split cropped him to face and shoulders; he asked to be "more visible, especially my vascular biceps". Give him about two thirds (graphic on top at 620 px of 1920) and crop from the hair down past the forearms. `MID` in `projects/reel-25/hooks/hook1.py`.
- **[r25] Fit his chosen song to the edit by its drops.** Measure the bass envelope (scipy; librosa isn't installed): GRAILED is about 137 BPM, intro 0 to 7.07 s, drop at 7.07, bass-out break 49.5 to 52.16, drop 2 at 52.16. Put drop 1 on the biggest scene cut (the vest flex at 7.8 s), stretch the break by whole beats (repeat a 2-beat slice that ends on the drop's grid) so drop 2 lands on a section start (the "One small step a week" scene), and snap every body cut to the beat grid (no cut moved more than half a beat). Verify each drop and cut frame by frame. Code: `projects/reel-25/work/music_v8.py`, `projects/reel-25/work/retime_beats.py`.
- **Land the song's drop on the biggest cut by offsetting its start [reel-29].** Find the drop to 10 ms in the low band (here the 808 at 19.46 s, with a pickup hit at 19.34), start the song at drop minus cut time (0.61 s) so it lands on the cut out of the post (edit 18.85) and the music still plays from 0:00. His trap track at 13 dB under the voice was "very feeble"; 7 dB under was the fix (reel-25 was 13 dB on a different song: measure, and lean louder for hard beats). `projects/reel-29/work/mix.py`.
- **Voice up after a music boost [reel-29].** After raising the music to 7 dB under the voice he asked "increase my voice volume" on the final: +4 dB (11 dB over the music) with the music and master gain untouched. A plain +4 dB pushed peaks 3 dB over the ceiling; compress the voice stem alone (ratio 3) and match its average, then alimiter with `latency=1` (without it the limiter shifts audio 3 ms). Measure limiter work on aligned signals (unaligned it falsely showed 25 %). So the balance he ends on for a hard beat: music about 11 dB under the voice. `projects/reel-29/work/mix.py`.

- **Music under his voice is instrumental, and from the song's most interesting part, not its intro** (reel-35: he swapped the
  vocal version for the instrumental and asked for "the later part where the beat gets more interesting"). Map the whole song first
  (`projects/reel-35/work/song_map.py`: levels, bass hits, every silence before a drop), then look for two drops whose spacing
  matches two cuts. A song's own silence under a joke works as the pause before the drop. A few ms of mismatch can be hidden
  inside a quiet break (`work/mix.py`). So before mixing a song with vocals, ask for the instrumental in the same message: the vocal mix (v6)
  was a wasted round. [r35]
- **Clean the voice before the first draft with music, and look at the spectrogram for horns** (reel-35): the quiet floor measured
  fine (-55 dB) but vehicle horns sat under his words, and he heard them. ElevenLabs audio isolation removed them with every word
  intact (check: spectrogram before / after, and transcribe both). One request for the 45 s cut voice, 2 s to run. Subtracting the clean file from
  the raw one tells nothing, the model changes the waveform: compare spectrograms and envelopes (it came back about 2 ms late, trimmed in the mix). [r35]
- **Louder beats without covering him** (reel-35): voice 12 dB over the music before the drop and 10 dB after, on an instrumental,
  with the music's 0.9 to 4.5 kHz range dipped only while he talks. Test by transcribing the finished mix: every word must come back.
  `projects/reel-35/work/mix.py`, `work/mix_check.py`.
  **Which level to start at:** the 17 / 14 dB of reel-32 was right for that track, but here 16 / 14 dB came back as "I want the beats to be a
  bit louder". On an instrumental or a hard beat start at 12 / 10 dB (reel-29 also ended near 11); keep 17 / 14 for a busy or melodic track. [r35]

- **Music that stops before his big lines and drops as he says them** (his ask on reel-33, 2026-12-23; the first version went to final with no change): find the
  song's bar length, start a bar exactly on the big word, and stop the music on a 16th note 0.6 to 1.7 s earlier with a short room tail so it sounds
  meant. Because every block starts on a bar, no crossfades are needed. About 11 drops in 92 s. Transcribe the finished mix to check that
  every word still reads. Code: list `D` in `projects/reel-33/work/mix.py`.


- **"Same soundtrack as Day 80, beats and drop and pause at the right time" (reel-37):** same start point and two big drops of the Life Is Good instrumental, music stops 0.6 to 0.9 s before
  a big line and drops on its cut, 12 / 10 dB under the voice. `projects/reel-37/work/mix.py`. [r37]
- **A meme's sound can be far off its picture:** the explosion clip's boom came about 6 s after the flash. Find both and put them on the same frame ("no latency"), starting on the frame
  after his last word has rung out, music off, 1.5 s only ("the entire clip does not have to be used"). `load_boom()` in `projects/reel-37/work/render.py`. [r37]

- **Check a meme clip's own sound before searching for one (reel-37).** An Openverse search for "explosion" hung for minutes while the clip already had a good boom, just later in the file. Print the
  loudness of the whole clip first. The boom sits 3 dB over his voice, and the mix level is set without it so his voice stays as approved. `BOOM` in `projects/reel-37/work/mix.py`. [r37]

- **Picking 16 s of a song for a posing edit (reel-38).** "Killshot" is 98.97 BPM with a snap every 1.2125 s. The bass drops out about 1.6 s before the drop (song 57.92), so the section
  runs 53.63 to 69.41 s: 4.3 s of build-up, drop on the best pose (most muscular), every cut on a snap, last frame on a snap so the reel loops. Song only, -4 dB, gym sound off: -12.8 LUFS, peak -0.9 dBFS.
  Times: `C` in `projects/reel-38/work/build_v1.py` (build.py imports it). Check: cross-correlate the final with the song (0 ms). [r38]

## 8. Workflow and process
- **Put the timeline page up with the first low-res, also for a clip with only music (reel-38).** He had to ask: "Give timeline". His one note there was exact and closed the edit in one round.
  No voice or words needed: `projects/reel-38/work/plan_timeline.py` writes the cuts, the HDR / Music / Beats tracks and a proxy cropped like the edit. Say that Live cut is silent and has no HDR. [r38]
- **A note on one shot = render that shot only:** `build.py draft 1` reuses the other cached shots. Then compare with the version before: only frames 73 to 128 had changed. [r38]
- **Settle the finishing layers before v1: series band and day, captions on every part, accent colour, music, SFX [r32].** On reel-32
  each came as its own round (v6 "put the day 78 band", v7 "put captions", v8 "use red throughout", v9 music, v10 voice): five
  versions that one question would have saved. For a bulking day reel assume band + captions throughout + one red accent, show them in
  the first stills, and ask only the day number and the track. Now in `new-video-brief.md`.
- **Sound-only revisions keep the picture:** mux the new mix over the approved draft with `-c:v copy` and check the video stream md5
  is identical. Seconds instead of a render. [r32]
- **Kimi instead of Sonnet when he says his weekly limit is low [r32];** he allowed private material to Kimi "for now", for that session.
  Ask again in a new one.
- **Start the final render as soon as he moves on to scheduling,** then write the caption while it runs. 40 s at 1080x1920 in four parallel
  parts took about 2 minutes, 28.6 MB. `projects/reel-32/work/assemble.py`. [r32]
- **Style skills come from the parent skill, not by hand (style-to-skill, 2026-11-29).** He wants any set of ~20 reels
  turned into an `edit-like-<creator>` skill. Run `style-to-skill`: tools in `tools/style_study/` measure what a hand
  study measured (re-uploads, another editor's cut, 29 % full screen, median scene 1.42 s) in minutes. Read reels from
  the overview sheets (one tile per scene). Settle layout numbers over many frames: one frame or a guess gave the
  FULL caption 100 px too high and the strip corner radius twice too big in the hand-made Kallaway skill. [style]
- **cordia study (2026-11-29), the second child, `edit-like-cordia`.** (1) A top account can be an *editor*: cordia's 19
  reels have 19 different speakers, so the style is the editor's toolbox; per-client choices (accent colour, light vs
  dark) must be fixed with him: he chose light paper as the default and one red accent #B4302F. (2) No fixed grid in
  this style: the only fixed element is the small caption, and its height is set per reel (y 1272 in 7 reels, ~980 in 5),
  so measure it per reel, not as one median. (3) Fonts: compare candidates at the measured cap height and width
  (Oranienbaum looked right but was 22 % too wide; Instrument Serif at scaleX .95 landed within 8 px). (4) Titles over
  the A-roll and words behind the speaker needed two new compose options (`overlay: "screen"`, `front: true`); the panel
  draws those scenes on pure black. (5) A page copied by `new_page.sh` keeps its own `style.css`: re-copy after editing
  the kit's CSS or the test renders the old look. (6) Sound was not measured in the study: do it on the first edit. [style]
- Stills first, every time (contact sheet every 2.5 s + full-size changed frames), plus a short low-res draft clip when
  timing matters. For reel-03 the user approved from stills + a 2.6 s draft of the changed range. [all]
- Style the key moments first (hook word, flurry, the special effect, the punch word), send stills + a short motion
  sample, then style the rest. [r03]
- **Look at every still yourself before sending** and fix what you see (logo in frame, text on the beard, caption over
  glow, hard edges). Then list the remaining doubts for the user with times. [r03]
- **New outside service: test reachability first with one small request,** then give him the exact hosts to allow
  (the API host plus every host the files are served from: for Openverse that was api.openverse.org, cdn.freesound.org,
  freesound.org, upload.wikimedia.org, ccmixter.org, Jamendo). He adds them himself in the environment settings and it
  works at once. Then check each file host honestly: a 403 or 429 from the site itself (tunnel established) is the site
  blocking the cloud IP, not the network policy, and must not be worked round by faking a browser. [openverse]
- Test a complex effect on the user's actual asset early (the light-snap test on his back photo) and send it. [r03]
- One ffmpeg input per cut piece; long `trim` chains get killed for memory. [r02]
- ffmpeg `fps=2` contact sheets can show frames about 0.25 s off their labels. For exact checks pull frames by number
  (`select=eq(n\,N)`) and compare to the renderer. [r03]
- Revisions: save the current master (`master_vN.mp4`), render only the changed whole seconds, splice into the previous
  master, re-encode, then SSIM per frame against the previous version: list the changed ranges and the minimum SSIM
  outside them (reel-03: >= 0.984 is just re-encode noise). [r01][r03]
- Keep a revision log `work/revisions.md` and `RENDER.md` with rebuild steps in every project. [all]
- Style studies (no video yet) go in a skill, not a project folder: `.claude/skills/<name>/` with `SKILL.md`,
  `assets/`, `scripts/`, `reference/`; add it to the router table in `vibe-editing-system/SKILL.md`, CLAUDE.md and
  `docs/README.md`. Committed as a shared-file change. [vlog]
- Analysing a reference reel: 1 fps contact sheet with time labels, a few full-size key frames, a close-up of any
  custom type, and a Scribe transcript (costs a few credits; say so). [vlog]
- Environment: `xxd` is not installed (use Python for pixel values); the sandcastles plugin failed to connect
  (proxy 403) on 2026-10-30. [vlog]
- Codex CLI (2026-11-01): installed by the start-up hook, signed in with the user's ChatGPT Go account via
  `codex login --device-auth` (never an API key), asked for at the start of every session; full rule in CLAUDE.md.
  `codex exec` generates images with no API billing (test: `codex-images/manga-laptop.png`, a clean manga panel with
  legible thought-cloud text on the first try). A new session once wrongly said Codex needed an API key because no rule
  existed yet: any tool the user sets up needs a CLAUDE.md rule the same day. [codex]
- Lemo-Opuscar (2026-11-13): he saw a YouTube short about it and asked to "add it to our setup". It is a Claude Code
  plugin with 99 code-made film styles (the video said 66; 33 were added on 2026-11-12). He does not monetise, so
  copying from its CC BY-NC docs is fine. Set up as the `lemo-opuscar` skill (vendored SKILL + setup.sh, house rules on
  top), `tools/lemo.sh` wrapper and a start-up hook step. Container facts found on the way: the library wants ffmpeg 7+
  (system is 6.1: `loudnorm` under-reports length and its `mux.sh` rejects the file), and imageio-ffmpeg already ships
  ffmpeg 9, so the wrapper puts that first on PATH; the global Playwright (1.63) matches the library's playwright-core,
  so its browser install is a no-op; WebGL is SwiftShader (software), so 3D and shader styles render slowly. Tested: a
  sparse clone is 33 MB, core packages install in about 5 s, watercolor demo stills render in about 0.1 s each, a 3 s
  1080x1920 film in 3.5 s. Pages outside the library import `/core/lib.js` fine. Codex is detected as the image
  generator for the ✦ styles. `HYPERFRAMES_BROWSER_PATH` in the start-up hook pointed at `chromium_headless_shell-1194`,
  gone from the image (now `-1243`, with a different inner folder name): the hook now globs for the newest. A demo's
  first still failed (`paper.jpg` 404, "source image cannot be decoded") until its `build.sh` step 0 ran (fonts, paper
  texture): demos are reference code, not ready to render. [lemo]
- **New shared tool: test the start-up hook from a wiped state before pushing** (delete the install, run
  `CLAUDE_CODE_REMOTE=true bash .claude/hooks/session-start.sh`, wait for the done marker, then render through the
  wrapper). That is what a new session gets; a tool that only works in the session that set it up is not set up. [lemo]
- Environment checks: curl on auth.openai.com / chatgpt.com returns 403 with `cf-mitigated: challenge` (Cloudflare,
  fine); a real proxy block fails the CONNECT instead (see `curl -sS "$HTTPS_PROXY/__agentproxy/status"`, recent relay
  failures). developers.openai.com is not on the allowed list, so OpenAI docs come only through web search. Codex login
  lives in `~/.codex/auth.json`; copying it between sessions breaks because the token rotates (about every 8 days, and
  whenever any copy refreshes). [codex]
- Codex image test, artwork on a product (2026-11-01, Berserk poster on a black tee): let Codex make only the blank
  product (shirt came out straight and clean in one try, 1024x1536) and put the user's artwork on in code, because
  Codex redraws art and mangles lettering. "Blend into a black shirt" = no box: inside dark panels light becomes ink,
  in the light margin flip it (black text prints white), keep white-filled lettering (katakana) as its own mask, and
  zero a 5 px band on panel borders or a thin outline appears. Fabric bend must be tiny (about 1.5 px; 30 px looked like
  water). He confirmed the two-step plan before generating, which he asked for. Code and result:
  `codex-images/tee-mockup/` (`print_on_tee.py`). [codex]
- Order that worked on reel-04 (no revisions to the cut beyond one note): clip-by-clip report, his guidelines mapped
  to the clips, cut list with source times, 3 music options, map the chosen track, refit the cut list to its bars,
  low-res rough cut, motion test of the opening, look stills + before/after, sound design + full v1, then overlays as
  stills + a joined draft of only the overlay moments, rendered as spliced ranges. [r04]
- **The project scaffold's `.gitignore` ignores `work/` and `*.mp3`,** so scripts and paid ElevenLabs audio were not
  committed at first in reel-04. At project start, rewrite it: keep raw/, out/, video, wav and heavy work files out,
  keep scripts and mp3 in; also ignore `work/*.log` and `*.mbtree` (x264 two-pass leftovers, 17 MB slipped in once). [r04]
- Never pipe a long build script into `head`: the broken pipe kills the script mid-render (reel-04 rough v2). Write the
  log to a file and `tail` it. [r04]
- Clear `out/stills/` (or use a fresh folder) before each stills round: old PNGs mixed into a new contact sheet and
  looked like a bug in the iris. [r04]
- Environment: librosa is not preinstalled (`pip install librosa` works). The Google Drive connector is connected
  (lists and reads his files) but uploads pass the whole file inside one call, so it can't carry videos (even a 27 MB
  preview); deliver big files in parts through SendUserFile. Full 32 s 1080x1920 picture render with the reel-04 look:
  about 8 minutes on 4 cores; four 2 to 4 s ranges rendered in parallel took about 3 minutes. [r04]
- **Very short videos: the 2.5 s stills grid gives one frame.** For intros, send stills every 0.1 s (25 to 31 tiles)
  labelled with time, plus a half-size draft clip, because motion is the whole point. Labels: ffmpeg drawtext with
  image metadata did not render; `projects/reel-05/work/sheet.py` (cv2) does. [r05]
- Render speed (reel-05, numpy/cv2 layer compositing, 4 cores): 1920x1080 at about 1.2 s per frame (v1, 75 frames in
  about 1.5 min); stills about 0.8 s each. [r05]
- Before writing the beat sheet, test the riskiest step on the real asset first (here: can the logo be split into
  car, bike, letters?). The split worked in three passes and decided the whole plan. [r05]

- **Lemo Urban Sketch on a tall vertical page (reel-08):** no need for the demo's 5120 px GL world. A 2D canvas page
  with half-res wash layers per scene (revealed by noisy clip shapes), ink strokes drawn per frame with `drawPen` in
  stroke order, and the engine's `figure()` rig renders a 1080x1920 still in about 0.15 s and a 540x960 15 fps draft
  of 36 s in 22 s. Pass `smooth: false` for boxes or `penStroke` rounds them into blobs. Code: `projects/reel-08/film/film.js`. [r08]
- **Codex for characters, speed and quality (reel-08):** a 4-view character sheet (16:9) took about 60 s, each pose
  with `--ref <sheet>` about 30 s, through `sh tools/lemo.sh .venv/bin/python core/image/gen_image.py "<prompt>"
  --aspect 2:3 --ref <sheet> --out <proj>/gen --name <pose>`. Ask for "plain white paper background, nothing else
  drawn, no cast shadow, full body" so the cut-out is clean. A 4-frame walk cycle in one image stays consistent;
  the gaps between frames can be only 15 px, so split on column gaps with a tiny merge threshold. Black-hat (9 px
  ellipse) on the grey image, minus 18, over 50, gives clean ink lines for a pen draw-on. [r08]
- **The library's `video.mjs` encodes drafts big** (36 s at 540x960, 15 fps = 31 MB). Re-encode drafts at crf 28
  (2.4 MB) before sending. [r08]

- **Voxel reels setup (2026-11-14).** He pasted only an artifact link (@heyalok.ai's "Claude 3D cartoon reels" guide);
  I read it, offered options with "add it to the setup" first, and he chose that. The guide's prompts were in the
  page's script (the read summary said they were missing): extract the script text when a guide page looks empty.
  Built as the `voxel-reels` skill with a tested kit instead of copying the 7 prompts. What the test showed: [voxel]
  - ElevenLabs `/v1/text-to-speech/<voice>/with-timestamps` works through the injected key and returns character
    timings with the audio: word-timed captions with no Scribe pass. One request per line costs the same (billed per
    character) and lets one line be redone alone. Word end times can run past the trimmed line: clamp them.
  - Software WebGL (SwiftShader) is fine for box-built 3D with soft shadows: about 0.25 s a still, 0.2 s a video frame
    with 3 workers (45 s reel about 5 min). Don't assume 3D is too slow here; measure.
  - Bugs caught only by looking at the stills: captions empty (a chunk's end read the next chunk's start before it was
    set), close-ups far too tight (a 0.7 unit push-in on a vertical frame), the CTA box over the face, the mouth lost
    in a dark beard, captions on the sidekick's face. Fixed values are in the skill's "Framing" section.
  - Freesound still answers 403 for every whoosh and pop; the kit ships code-made fallback cues
    (`kit/make_code_sfx.py`) for drafts, and real sounds still need his download.
  - `/v1/voices` is not reachable, so a second voice ID has to come from him; reel-08's "Jessica" is
    `cgSgspJ2msm6clMCkdW9`.
  - The guide's sidekick is Anthropic's Clawd: ask before drawing it.

- **A bare link with no instruction (a GitHub repo, a tool) = read it, say in plain words what it does and what it would
  do for his reels, then offer numbered options** (add as a shared skill / use it now on a clip / just your opinion).
  He answered "Add it as a shared skill" in one line. [reanimate]
- **Importing an outside Claude skill:** copy only its skill folder into `.claude/skills/<name>/` with its LICENSE,
  keep the upstream text, put a "Vibe editing house rules" section at the top (what overrides what, where work goes,
  the tested numbers), patch the code as little as possible and mark each patch in a comment, gitignore its
  `node_modules/`, install it from the start-up hook in the background with an `.ok` file, add a video-specific test
  example inside the skill, then rerun setup and the example from a fresh copy before pushing. Recipe:
  `.claude/skills/reanimate/` (setup.sh, lib.ts `chromiumExecutable()`, vibe/). [reanimate]
- **Tools that pin their own Playwright** (reanimate wants 1.64.1; the container has 1.63 and Chromium build 1243)
  fail with "Executable doesn't exist". Pass `executablePath: "/opt/pw-browsers/chromium"` (a symlink to the newest
  build) instead of downloading a browser. Bun 1.4 is preinstalled; npm packages that download binaries from GitHub
  releases (ffmpeg-static) install fine through the proxy. [reanimate]

- **Cut points: check the picture where the envelope walks back far (reel-11).** The walk-back from each onset found
  1 s of sound before two lines: a mic being raised (take 2) and a long breath with the mic already still. Frame strips
  around the in-point decided the override (`lo` in `projects/reel-11/work/plan_cut.py`). [r11]
- **The stop hook flags untracked files after every step (reel-11, five times).** Commit and push after each step, and
  put intermediates in the project `.gitignore` up front: `*.aac` (streams copied out of raw footage), `work/parts/`
  (split pieces), `work/**/*.png|jpg` (stills, mattes). [r11]

- **Check the stills against the beat sheet line by line (reel-12):** the anger mark at "yeh khud ko kya samajhti
  hai" was in the approved beat sheet but missing from the build; it was caught only while placing sounds. Tick off
  every beat-sheet row in the stills before sending them. [r12]
- **Revision ranges must start on the master's keyframes (reel-12):** parts rendered in parallel each restart the
  keyframe grid (keyframes at part start + 30k), so pick splice points on those frames, split the old master with
  `-f segment -segment_frames`, concat copy, and prove the rest unchanged with framemd5 per frame. [r12]
- **Guard "current item" lookups for the gap before the first item (reel-12):** a list branch that starts 0.05 s
  before item 1 crashed two render parts (`[...][-1]` on an empty list). Fall back to the first item. [r12]

- **Imported skills packs follow the reanimate recipe (2026-11-24):** he asked to import charlie947's whole
  motion graphics pack. Copy each skill with its LICENSE, put a marked "Vibe editing house rules" block at the top of
  every SKILL.md plus one long house-rules file (`docs/library/motion-graphics-skills/HOUSE-RULES.md`), replace their
  installs and renderers with ours (`tools/seek_render.mjs` for `window.seek` pages), build and render one tested
  example, and only then write the numbers into the rules. skills.sh pages don't resolve from this container; the
  GitHub repo behind them clones fine. [mg-pack]

- **Toolkit pass at the start of every video (2026-11-24):** sessions handed raw footage reached for one skill and
  forgot the rest; he once had to tell a session it had Lemo-Opuscar. Now `docs/playbook/toolkit.md` lists every skill,
  tool and proven recipe by what a moment needs. Read it with the lessons file, offer the best 3 to 5 ideas tied to
  times in the first summary, fill the beat sheet's tool column, and add every new tool to the menu the same day. [toolkit]

- **Local Mac sessions (2026-11-27).** No cloud proxy here: ElevenLabs calls get 401 until the user stores a key on
  the Mac. Built on reel-24 (2026-12-03): the key lives in `~/.config/elevenlabs/key` (chmod 600) or
  `$ELEVENLABS_API_KEY`, read by `tools/eleven_key.py` (`headers()`, `curl_config()` for `curl -K -`); Scribe uses it.
  Being signed in on the website is not enough: he must create an API key. Save it with a hidden `read -s` script
  run in a Terminal panel tab (a `!` command in the message box can't take typed input). His first paste went in
  twice (102 chars, "Invalid API key"): a real key is `sk_` + 48 chars. A key without user_read gets 401 on
  /v1/user/subscription but works for Scribe and Music, so test with the real call. [r24] Codex: the account has device code sign-in
  off, so use plain `codex login` (browser). Tools installed to `~/.local/bin` (codex, yt-dlp, ffmpeg from
  imageio-ffmpeg; there is no ffprobe, use `ffmpeg -i`) and `mlx-whisper`. The gh account signed in here (seraphae-frogg) could not push on reel-18; on reel-20 (2026-11-29) `git push` worked. [r18][r20]

- **Timing from Whisper on a cut is not enough (reel-20).** Whisper on the cut put "Meh" 0.3 s early and a lone "a"
  before a cut (a one-word caption). Time rows and title words from speech runs measured on the source WAV, mapped
  through the cut pieces. A title word that lands under 1 s before its scene ends: move the scene boundary into the
  next pause instead (THINK DIFFERENT held to 23.25 s). [r20]
- **Panel pages on the Mac without Node (reel-20):** headless Chrome per frame (`projects/reel-20/work/render_panel.py`,
  frames named by index, 8 in parallel, about 1 s per frame) and a compose copy that reads PNG frames (`panel_dir`,
  `matte_dir`). Matte only the frames a `behind` scene needs with `tools/style_study/mac_matte.swift` (92 frames, 16 s).
  `data-cam` / `data-keys` are JSON: write 0.98, never .98, or the whole page stays black. [r20]

- **Sound on the local Mac (reel-20):** Openverse downloads from Freesound work here (403 only from the cloud IP); run
  `tools/openverse_sfx.py` with `SSL_CERT_FILE=~/.cache/vibe/mac-roots.pem`. A TEDx source voice sat at about -32 dB
  speech RMS: mix at source level, then two-pass ffmpeg loudnorm to -14 LUFS / -1 dBTP. Mix code:
  `projects/reel-20/work/mix.py` (peaks on frames, ducking keyed from the voice, 9 kHz-ish low-pass + soft limiter). [r20]
- **Headless Chrome can hang on one frame (reel-20):** one screenshot stalled 10 minutes and held the whole panel render.
  Give every Chrome call a timeout and retry once (`projects/reel-20/work/render_panel.py`). [r20]

- **After Effects export of a cordia-style reel (reel-20).** Frame-exact talk pieces need whole-frame maths plus a
  +0.4 frame aim (AE read 29.97 footage at 29.97 and rounded two pieces a frame late); YouTube VP9/AV1 must be
  transcoded to H.264 first; page titles are measured from the page (`mg/panel/measure.html`), not retyped; the
  fonts must be installed for AE. Dynamic loudness normalisation can't be rebuilt in AE (about 4.5 LU quieter). Detail:
  `tools/ae_export/README.md`, project notes `projects/reel-20/ae/README.md`. [r20]

- **After he edits the .aep by hand, never rebuild it (reel-20).** Add new things with a small add-only DoScript
  (`projects/reel-20/ae/add_showcase.jsx`: checks the open file, wraps in an undo group, replaces only its own comp,
  never saves) so his unsaved timeline tweaks stay. Before/after showcase in his reference style: light grey paper
  (246 centre, 162 top-left, about 185 bottom corners), raw cut 360x640 at (51, 644) labelled "before", final 540x960
  at (451, 427) labelled "after" (Inter SemiBold 52 / 60, near black), 28 px rounded corners, handle centred at y 1521.
  `saveFrameToPng` works on an unsaved project (aerender needs it saved). [r20]

- **Low-res draft of a page-based edit (reel-20):** render the panel only where a segment uses it, every 3rd frame,
  plus 4 frames at every scene boundary (the PNG reader falls back to the previous frame, which crossed scene edges
  and flashed black or the wrong title for 2 frames until edge frames were added); delete panel frames older than the
  page before reusing them. Compose at full size, then scale to 540x960 crf 26: about 2.3 MB for 29 s, 4 to 6 minutes
  in all. Check every scene edge for near-black frames and the voice at 0 ms before sending. [r20]
- **Stock clips:** find the action by frame differences (the MacBook lid opens 1.7 to 3.5 s into the clip) and start
  the clip so the action fills the scene. 25 fps stock plays fine through compose's fps filter. [r20]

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
- **Phone split seams can hold 5 to 10 ms of digital silence (reel-22).** Each part's audio ran 16 / 4 ms past its
  picture and the next started that late, but the overflow tail itself ended in zeros (AAC padding), leaving a hole
  mid-word at a seam ("Every week / your lifts"). Fill the gap with the previous part's overflow, then crossfade any
  remaining zero run from the sound on both sides: `projects/reel-22/work/join.py`. [r22]

- **Breathing space (reel-22 draft v1).** "The viewer is not getting breathing space ... before the viewer has the
  time to register what is being shown, the next thing appears." Measured: 44 of 64 visual changes held under 1 s
  (median 0.75 s), hooks packed 8 changes into 6 s, titles built word by word and swapped mid-scene, scenes opened
  empty and filled late. Fix he approved: one idea per scene, content already on screen at the cut (data-in about 0.15 s
  before the scene start), whole title lines, captions up to 4 words, and a script check that every change holds at
  least 1 s and the last lands 1 s before the scene end (`projects/reel-22/work/check_holds.py`, run it before every
  stills or draft round of a panel page). [r22]

- **Manga drawings of people: give Codex a real manga illustration as the style reference (reel-22).** He said "AI
  generated manga characters look trash" and asked for inspiration from real panels, "in fact from Toji himself". Passing
  his Toji image with `-i toji_ref.jpg` (after the prompt) plus "draw in exactly the hand-drawn style of the attached
  reference: loose ink lines with tapered weight, flat grey washes, rough edges; NOT glossy, NOT 3D, no shiny anime eyes"
  gave two Toji-like figures (ripped vs fat, same pose, faces OK) that read as a real artist's work on the first try.
  Key white to alpha with `projects/reel-22/work/key_white.py`. Prompt: `projects/reel-22/work/plan/codex_bodies.sh`.
  Also: "no extra text apart from the caption" means drop titles and labels on that scene, only a tick and a cross. [r22]

- **Lyrics in his music clash with his voice: make an instrumental with ElevenLabs (reel-22).** "The music has some
  lyrics, can you remove that? See if elevenlabs can help." ElevenLabs audio isolation returns only the vocal stem, so
  send just the song section the edit uses (one request), then mask the vocal out of the song's spectrum (mask =
  1 - 2.2 |vocal| / |song|, floor 0.02, 3x3 smoothing; `projects/reel-22/work/music/remove_vocals.py`). Measure it with
  ElevenLabs as the ears: isolate 20 s of the result again (singing went from -17 to -36 dB). Overall energy only drops
  about 1 dB, so judge by the second isolation, not by loudness or earshot. Song derivatives stay out of git. [r22]
- **Music for one edit that becomes several reels (three hooks + one body, reel-22).** Put the song's drop on the body's
  first frame and give each hook the build-up that ends exactly at the drop, cut to its length; fade the music in from
  silence over each hook so the hook line is clearly heard. `projects/reel-22/work/sound/mix_music.py [all|A|B|C]`. [r22]

- **Rembg on every hook frame is the slow step [reel-23]:** about 1.8 s per frame single-process even at half res
  (567 frames, ~17 min). Start parallel matte workers at once (`projects/reel-23/work/matte_worker.py`, atomic rename
  into the cache) instead of after he asks how long. The palette swap of 1200 frames (MediaPipe + numpy) took ~3 min.

- **Two questions would have saved three rounds on reel-35:** "what text hook goes on the opening, and where?" and "is there an instrumental
  of your song?". Both are in `new-video-brief.md` now, together with cleaning the voice before the first draft. [r35]

- **When the opening gets shorter late in the edit, keep the old clock** [r33]: the 3x camera move cut 14 frames after all the graphics were timed.
  One `SHIFT` in `compose()` moved everything, so no graphic was retimed by hand; only new things (captions, music) use the new clock. Write in RENDER.md which file uses which.
  `projects/reel-33/work/overlays.py`.
- **While a low-res render runs, don't stack the next request on it blindly** [r33]: the music and the band arrived during the v11 render, so it was thrown away
  and made again. If captions are being approved, ask for music, band and day number in that same message.

- **Treat a talking reel as a bulking day reel until he says no (reel-37).** The day number was asked again and again and came only with "final". The band then moved everything down 200 px and the split
  scenes had to be laid out again. Build the low res with the band from the start (chip "DAY ?") so nothing moves later, and the HDR too, so the final holds no surprise. [r37]
- **Full-size final in one command, about 2.5 minutes for 33.6 s (reel-37):** `work/make_base.py` (20 s) then `work/final.py` (skin HDR, scenes, captions, band, four workers). `final.py still t1 t2` gives
  exact full-size stills of the final in 20 s: check every scene type there before the render. The 720x1280 low res takes 18 s. [r37]
- **After a stopped command, look before doing it again (reel-37).** He stopped a merge half way; a read-only check showed that nothing had changed, and the merge went into the next yes / no question. [r37]

## 9. Delivery and quality
- **Instagram "AI info" label = C2PA tags from Codex images.** Every Codex / ChatGPT image carries OpenAI Content
  Credentials (C2PA: "made with ChatGPT", trainedAlgorithmicMedia), and After Effects copies them into its renders
  (ffmpeg encodes drop them). Instagram reads them and labels the reel. The label is accurate, so never strip the tags;
  if he wants no label, replace the AI image with real footage (reel-20: the Codex crowd became Adobe Stock 563426743).
  Check a file: `grep -a -c -i -E 'c2pa|jumb|trainedAlgorithmic' file` (Codex PNG 26 hits, clean video 0). When a beat
  could use Codex for a photoreal scene, tell him up front that it brings the AI label; Adobe Stock or his own footage
  doesn't. [r20]
  **Check the finished file before warning him** (reel-33): the final and cover had 0 hits, because every frame is drawn in code and encoded by ffmpeg,
  yet I told him the label might come. He then asked "is it possible for you to change the metadata such that AI flag does not happen?" Say what the check shows,
  that Instagram may still judge the picture itself, that realistic AI shots of him (the fat bellies) carry the most risk, and offer real footage
  instead. Never edit a file to hide AI. [r33]
- File sizes with per-frame grain (1080x1920): reel-03, 22.2 s: crf 14 = 65 MB, crf 20 = 33 MB, crf 22 = 25 MB.
  reel-02 paper grain, 45 s: crf 18 = 435 MB, crf 25 = 57 MB. Grain is the size driver. [r02][r03]
- crf 20 vs 22 measured 98.6% vs 98.2% SSIM to the master: invisible on a phone. Instagram re-encodes to about 3 to 5 Mbps,
  so anything above about 9 Mbps doesn't change what followers see. Say this plainly; "Upload at highest quality" in
  Instagram settings matters more. [r03]
- Offer: one file under 30 MiB to post + the higher-quality version in parts. He may want the near-lossless parts (crf 14)
  to join himself: pick split points from cumulative packet sizes so each part is under 30 MiB; tell him to check the
  seams in his joining app. [r03]
- Split procedure (keyframe every second, video-only segment copy, fresh audio per part from WAV, framemd5 + 0 ms checks)
  is in CLAUDE.md. [r02][r03]
- When he asks how to get the video: resend the file card last in the chat and give phone save steps. [r03]
- reel-04 file sizes (32 s, 1080x1920, per-frame grain): crf 14 master 372 MB, crf 22 112 MB, crf 24 72 MB; two-pass
  6.6 Mbps = 27.4 MB, under the 30 MiB send limit, good enough for a phone preview. [r04]
- A 2.5 s 1920x1080 intro at crf 16, keyframe every second, AAC 256k = 1.1 MB: one send, no parts. [r05]
- **Splitting: read the real part lengths before muxing audio (reel-11).** `-f segment -segment_times 12.5,25` on a
  master with sparse keyframes cut at the next keyframes (15.67 and 33.33 s), not at the asked times, so audio cut
  for 12.5 s parts would have drifted. ffprobe each video part's duration first and cut the WAV for those ranges.
  Master render parts each start on a keyframe, so a split there needs no re-encode. 49.9 s master (52 MB) went as
  3 parts of 27.3 / 9.4 / 13.1 MiB, framemd5 identical to the master, audio at 0 ms. [r11]
- Pixel-art reel, 49.9 s 1080x1920 (reel-11): crf 14 master 52 MB; two-pass 4.5 Mbps, keyframe every second, AAC 192k
  = 28 MiB, SSIM 0.992 to the master, one send. [r11]

- **Snap every cut to the frame grid before rendering (reel-18).** Unsnapped in/out points left the video 0.15 s
  shorter than the voice (it would have clipped the last word). Round in/out to 1/30 s for picture and WAV alike, give
  each piece `-ss s-0.004 -t dur+0.2`, then `setpts=PTS-STARTPTS,trim=end_frame=N` (no `fps` filter: it duplicated
  each piece's first frame, 33 ms late). Verify frames against the source decoded from the START with
  `select=eq(n,N)`; a seeked `-ss t+0.001` probe reads one frame late and gives a false alarm. [r18]

- **Zscaler on the local Mac breaks TLS for Python tools (reel-18).** yt-dlp and Python urllib fail with "self-signed
  certificate in certificate chain". Export the Mac's trusted roots once (`security find-certificate -a -p` for
  `/Library/Keychains/System.keychain` and `SystemRootCertificates.keychain` into a .pem), then run with
  `SSL_CERT_FILE=<pem>` (and `--compat-options no-certifi` for yt-dlp). Never use `--no-check-certificate`.
  Pinterest pins download with yt-dlp at most 720x1280; YouTube best 1080p comes as VP9 (convert to H.264 for
  QuickTime and Premiere). [r18]
- **Codex image generation on the local Mac (reel-18).** The standalone `codex` binary also needs
  `codex-code-mode-host` from the same release next to it in `~/.local/bin`, or every image fails with "image tool
  host is unavailable". In background scripts give `codex exec` `< /dev/null`, or it waits forever on "Reading
  additional input from stdin". About 45 s per image. Script: `projects/reel-18/work/codex_images.sh`. [r18]
- **No Node on the local Mac:** `tools/seek_render.mjs` and the web kits can't run; a Python compositor (Pillow +
  OpenCV, `projects/reel-18/work/render2.py`) rendered 1080x1920 drafts at about 25 fps. [r18]
- **After Effects handover (reel-18, 2026-11-29).** He asked for an .aep he can edit by hand with control of every
  layer. A .aep can't be written directly: `export_ae.py` writes an ExtendScript that builds the project inside the
  running After Effects (`osascript ... DoScriptFile`) and saves it. One layer per clip piece and punch-in (crop as
  anchor + scale), one text layer per caption word (eased slide-in keys: start key leaves at 3x the average speed,
  end key arrives at 0, both 33.3 % influence = exact cubic ease-out), gold text as Gradient Ramp + Set Matte to itself
  + two Drop Shadows, cards as precomps, ducking as Audio Levels keyframes (thinned to 0.25 dB). Code-only looks
  (halftone, paper, vignette) go in as baked stills; the grade as Brightness & Contrast + Levels was fitted on frames
  (contrast 22, master black 0.012: about 1 level off). Checks: `saveFrameToPng` test frames vs the Python compositor,
  an aerender of a short range frame by frame, audio cross-correlated with the mix (0 ms, -59 dB residual). Gotchas:
  text layer positions are 3D (tangent arrays need 3 values); removing all time-remap keys fails (set values on the
  existing keys); AE writes Auto-Save folders and logs next to the .aep, so ignore them in git. A stand-in (placeholder) layer
  has no audio, so skip audio keys on it; if AE shows a dialog, osascript waits until it closes. Now the shared tool
  `tools/ae_export/` + `ae-export` skill (2026-11-29, he asked to make it shared); reel-18 build:
  `projects/reel-18/ae/make_manifest.py`. [r18]

- reel-20 sizes (1080x1920, 28.95 s, grain only on one 3 s shot): crf 18 = 40 MB; two-pass 7.5 Mbps + AAC 256k =
  28.0 MiB, SSIM 0.990 to the crf 18 file (the send version). Before/after showcase from After Effects: lossless 3.1 GB,
  crf 18 = 16 MB. A quiet TEDx voice (-32 dB speech) needed two-pass loudnorm to reach -14 LUFS. [r20]

- reel-13 sizes (1080x1920, 55.93 s, light screentone panel + room footage): crf 18 preset slow = 42.3 MB, sent as
  two parts split at 29.0 s (20.5 + 21.8 MB); -13.9 LUFS, peak -1.0 dBFS. **`seek_render.mjs` runs out of memory near the
  end of a long panel with many frame sequences** (canvas `data-seq` clips): render the panel in two halves
  (0 to 28 s and 28 s to the end) and join them with the concat demuxer. [r13]

- **Numbers [reel-23]:** 58.5 s 1080x1920 (main section upscaled from 720p) = 33.6 MiB at crf 20 preset slower,
  32.5 MiB at crf 20 veryfast, 35.7 MiB at crf 21 with a keyframe every second. Two parts (25.2 + 8.4 MiB) worked.
  `-force_key_frames 29` did not make the segment muxer split at 29 s (it split at the next keyframe, 37.3 s); read the
  real part length with ffprobe and cut the WAV from that. Compare parts with DECODED framemd5: `-c copy` framemd5
  hashes differ after segmenting even when every frame is identical.
- **[r25] Sizes for an 85 s 1080x1920 reel with grain:** crf 18 = 142 MB (5 parts), crf 22 = 84 MB (3 parts), crf 26 = 49 MB (2 parts). He asked "26 would still look good?"; I explained that Instagram re-encodes to about crf 26 anyway and showed a full-size crop at all three; he chose crf 26 in 2 parts. Split at 43 s, audio muxed per part from the mix WAV, checked with decoded framemd5 (a `-c copy` framemd5 differs after concat because of the bitstream format, so compare decoded frames).
- **[r25] A late note that falls inside one delivered part: re-render and resend only that part.** Render the changed body range, splice it, run the band pass for that part only, then compare decoded frames with the old part so only the noted range changed (reel-25: only 0:11.3 to 0:14.7 differed).

- **IG render of a phone clip (Day 63, 1154 frames, ~38 s):** crf 17 came out 62 MB, over the 30 MiB send limit.
  Two-pass about 5.8 Mbps from the source with the original audio copied landed at 27.8 MB, no visible loss.
  reel-28 (40 s, 1080x1920, music): two-pass 5500k, preset slow, bt709 + AAC 256k = 27.5 MiB. [r28]
- **Fonts in this container:** github raw and fonts.gstatic downloads failed; `npm pack @fontsource/<font>` gives
  the woff2 files. Node scripts load Playwright with `createRequire` from `$(npm root -g)`, and pages that use
  local fonts must be written to an html file and opened with `goto` (setContent with file:// URLs loads nothing). [r28]
- **Render times on reel-29 (48.9 s, 1467 frames, 4 workers):** full low-res draft about 9 to 10 min, a 7 s range 2 to 3 min, full 1080x1920 frames about 13 min (graphics frames are the slow ones, so progress looks fast then slows), CRF 14 master plus CRF 26 slow about 2 min. The series band as a last pass straight from the master to CRF 26: 1.3 min. Final 14.2 MiB, one file.
- **His delivery setting is already in this file: look it up, don't ask [reel-29].** He half-remembered "26 something" from another session; the reel-27 entry had it (CRF 26, preset slow, keyframe every second). Swap the audio in fresh from the mix WAV with `-c:v copy` instead of re-encoding it twice.
- **Size of a short HDR gym reel [r31]:** 17.9 s at 1080x1920 30 fps with the clarity filter: the first delivery encode was 38 MB (over 30 MiB); crf 20, preset slow, a keyframe every second = 25 to 28.7 MiB. Clarity sharpening adds detail, so expect about 1.5 MiB a second at crf 20.
- **Bulking day reel caption, his layout [r32]:** "Bulking till I look like an anime villain." / "Day N." / blank line / two short plain
  paragraphs explaining the video / a column of 13 dots / his keyword list, one per line (Muscle gains, Fat loss, Physique, Bodybuilding,
  Bulking, Coach, Transformation). The keywords are only for the algorithm, the dots keep them away from the viewer. Read his latest
  captions with `hp.mjs my-posts --json` first. Example: `projects/reel-32/caption.txt`. The cover: make it yourself from the series template (section 6, `projects/reel-41/cover/make.sh`) and show it; he no longer has to supply it. [r32, r41]
- **HyperProfile can't share a reel to a story, no outside tool can [r32].** It can only post the same video as a separate story, with no
  tap-through. For the real thing he opens the reel, share arrow, "Add to story": send him the link once it is live. Check at noon + 6 min
  with a scheduled reminder.
- **Songs through HyperProfile (checked 2026-12-29) [r40]:** Meta now has an Audio API for reels (since 2026: search a song, attach it with `audio_configuration`), but HyperProfile has no song
  option yet and posts with Instagram Login, which that API refuses. It needs Facebook Login with a connected Facebook Page. It has no field for which part of the song plays, so it can't line up a drop;
  not every app song is offered, and trial reels are not mentioned. For drop edits: song in the file, or add it in the Instagram app. I first said flatly "Meta doesn't offer it" from an old note: check Meta's docs before saying no.
- **HyperProfile scheduling [r31]:** `hp.mjs post` with the final, his own thumbnail as the cover and the approved caption scheduled the reel (Sun 20 Dec 2026 12:00 IST). He asked whether it shows in the Instagram app's scheduled list: it does not. HyperProfile keeps the post on its own Worker and publishes through the Meta API at that time; it shows only on the HyperProfile dashboard. Say this when you confirm a schedule. reel-31 was HyperProfile's first real publish: check it went live (`hp.mjs posts`) and retry with `edit <id> --at now` if it failed.

- **Final render recipe [r36]:** base from the raw take in 28 s (`work/make_base.py`), 4 full-size parts plus the join in 79 s (`work/final.sh`), crf 18 with maxrate 12M, a keyframe every second = 24 MB for 28.6 s, one file.
  The same `render.py` makes both sizes (`FULL=1` swaps the base), so the final can't drift from the approved low-res. Then compare every frame with that low-res (worst match 0.964) and the sound with the mix (0 samples off).
- **Show the post caption before scheduling, not after [r36].** He said "schedule it" while the caption was still unseen; it was scheduled with my draft and he approved it a message later ("caption is good, keep it").
  Draft it while the final renders and put it in the same message as the date. He also checks that his thumbnail is used: confirm the cover when you confirm the schedule.
- **Render the final from full-size parts in parallel** (reel-35): 45 s took about 2 minutes on 4 cores, crf 26 slow = 15 MB.
  Script to copy: `projects/reel-35/work/final.sh`. [r35]
- **Posting checklist for a bulking day reel [r41]:** final, full caption, the series cover and the HyperProfile queue around that time, all in ONE message, then one yes / no question. I offered to "get cover options ready",
  he said "just post it now", and I started posting with a video frame he had never seen; he stopped it seconds before it went out. If any piece was not shown yet, show it first, even when he says now.
  Look at the queue BEFORE asking: a trial reel sat 10 minutes after this one and I only said so once it was live. `--at now` takes about 2 minutes to go live; check `hp.mjs posts` until it says published. After an
  interrupted post, check `posts` and `my-posts` (reading only) and check again right before retrying, so nothing goes out twice.
- **Post captions: his opinion stays as strong as he says it [r41].** My soft line ("check your training, your sleep and how much extra you are eating") was replaced by his: weight up but lifts stuck for weeks means "your bulk
  is most likely not working". Point out any line that is my own claim about him so he can correct it. `projects/reel-41/caption.txt`.
- **Still first, then low-res on the timeline page, on his yes [r41]:** he set this rhythm himself ("just give me the still and then if I approve, render the low res"). Picture and song are separate rounds: with the
  picture approved, a new song version only needs the audio swapped in (`-c:v copy`), no render. The full 17.8 s final took 40 s, crf 15 = 25 MB.
- **"See the session called ..." works:** find it with `list_sessions` (`mine: true`, page back with `after_id`; it was on page 2) and read its branch and files. Read only, never write to it. [r41]
- **Closing a bulking reel** (reel-35): "make the final, wait for the thumbnail, draft the caption, I'll tell you when to schedule" is one
  step: final file, caption in the r32 layout, his thumbnail saved as `assets/cover.jpg`, then stop. Schedule only when he gives the time.
  When a spoken line and the study on screen disagree and he keeps the line, the caption states what the paper really found. [r35]

- **The working cut is compressed; rebuild it for the final** (reel-33): cut the base again from the raw take at crf 8 and the graphics from lossless
  frames, compare every frame with the approved low-res, then render in 16 parts. 92 s took 5.5 minutes on 4 cores, crf 26 slow = 27.5 MB.
  Code: `projects/reel-33/work/make_base.py`, `final.sh`, `render_final.py`. Look at the HyperProfile queue (`hp.mjs posts`) before
  scheduling, so two day reels never share a slot. [r33]

- **Files up to 300 MB can be sent now (he said so on 2026-12-23).** The 31 MB final went through in one piece; no smaller copy, no parts. 33.6 s at crf 18 = 32.7 MB. HyperProfile took the same file. [r37]
- **One closing question works (reel-37):** final video, then weekday + date + India time, his cover, the full caption and the AI label note, ending in one yes / no question. "yes proceed" covered it all.
  Caption approved at the first try: the r32 layout, "This list is a joke, but the studies are real", one paper with its true numbers, then what to do this week. `projects/reel-37/caption.txt`. [r37]

## 10. Mistakes made (so they never repeat)
- Scheduled a public story he hadn't agreed to: he had only asked if it was possible, and it was not the thing he asked about. Cancelled in
  time. A question is not a go for anything public. [r32]
- Added four sound effects he never answered on. He kept them, but say so in the same message, as was done here, or ask first. [r32]
- Copied the reference's 0.16 s photo beat literally; the physique deserved 0.7 s. [r03]
- Straight-line kill of background people cut through his hips. [r03]
- MediaPipe-only matte gave a lumpy head; first u2net matte lost the hair above the hand. [r03]
- Missed a gym logo in a flurry frame; "okay?" sat on his beard; caption over the glow. Caught at stills. [r03]
- Fixed word-time pads clipped words; seeking MP4 audio drifted lip sync. [r02]
- Decorative ornaments with no meaning ("Rx", barcode) were removed on request. [r02]
- First automatic vertical layout of the overlays scattered the 4 clocks (V6), reordered "a day in" (V9) and lost the
  REC circle's shape (V12); then the stretched copy of REC showed under the sharp one. Caught by checking the vertical
  contact sheet and a full-size crop before calling it done: always look at every converted asset. [vlog]
- My first wait-for-sign-in loop used `grep -i "logged in"`, which also matches "Not logged in", so it ended at once.
  Match the success text exactly ("Logged in using"). [codex]
- Set up Codex without writing a CLAUDE.md rule, so the next session told him it needed an API key. Write the rule the
  same day as any new tool. [codex]
- reel-04: scaffold `.gitignore` kept scripts and paid audio out of git until noticed; piped a build into `head`
  and killed it; reused a stills folder so old frames confused a check; let x264 pass logs into git. [r04]
- reel-05: a scripted find-and-replace that cut from one marker to the next also deleted a whole function (`streak`)
  and broke a render. After any block replace, grep that the neighbouring functions still exist and render one still.
  Also: two parallel Bash calls run in different working directories (one edit failed with "no such file"); use
  absolute paths. `ffmpeg -ss <last time>` past the final frame gives no frame: use `-sseof -0.04`. First tries at
  filling open line art (closing + hole fill, "outside through wide channels") left stripes open or made bumps; a
  hand-traced polygon fixed it in one go. [r05]
- Mixed units in `openverse_sfx.py`: the hit / swell thresholds compared 10 ms frames against millisecond numbers, so a
  1.6 s riser came out as "swoosh". Caught by testing the measurement on generated sounds of known shape (ffmpeg
  `anoisesrc` + `afade`: a sharp hit, a 0.2 s swoosh, a 1.6 s riser). Always test analysis code on synthetic inputs
  with a known answer before trusting it on real files. The BPM estimate can come out double (hip hop read as 154,
  really about 77): read it as "or half". [openverse]
- reel-07: `cd dir; rm -f out/stills/*` was blocked by the safety check (relative glob after a cd can't be resolved):
  use a fresh folder or absolute paths, never a glob removal after cd. Scene detection on a meme reel found no cuts
  because the static black bands dominate the frame: crop to the video band first. A `git log --grep` with the
  wrong capitalisation returned nothing, so `cherry-pick` got no commit: take the hash from `git log --oneline`.
  Scribe on a music-only clip returns 0 words (costs a few credits): check for speech by ear-level loudness and
  frames first when the clip is a meme. [r07]
- reel-08: used an array (`NOTES`) in a scene block before its `var` declaration (hoisted as undefined, page error);
  declare shared lists at the top. `still.mjs` names explicit times `t_20.jpg` but `--range` names them `t_20.00.jpg`,
  so re-rendering a few times into the grid folder doubled tiles in the contact sheet: render fixes with `--range`
  names or into a fresh folder. The first seawall reveal and the first punch-in (bubble cropped) were caught at the
  stills check, before the user saw them. [r08]
- reanimate setup: patched `setup.sh` with Python `s.replace(old, new)` where `old` came out as an empty string, which
  inserts `new` between every character and wrecked the file. For small files, rewrite the whole file with a heredoc;
  when replacing in Python, `assert old in s and old` first. A frame comparison's auto-align also hid a 0.33 s timing
  error by shifting the clone 15 frames: when both sides start at t = 0, compare with a fixed offset and always read
  the offset the report prints. [reanimate]
- reel-11: a line crossing a split-part boundary came out chopped because part 2's audio pre-roll (negative pts)
  was dropped on decode, part 1's picture was cut early and 5 ms fades dipped mid-word. Check packet pts of every
  part before cutting across a seam (lesson in section 7). [r11]
- reel-11: planned no music under the clip he reacts to (he wanted it from 0:00); an automatic caption chunker left
  orphan words; text and a button over his face on two real photos and the face circle over his arm (caught at my
  stills check). Pushed the session branch HEAD to the default branch with a lessons commit, which carried the
  unfinished reel-11 folder along: push lessons by cherry-picking the lessons commit onto the default branch in a
  temporary worktree (vibe-wrap-up step 5). [r11]
- reel-12: the stills claimed "every beat" but the 27.3 s anger mark was missing (caught later, fixed before v1);
  a chained `cd && mkdir && cd && nohup ... &` backgrounded the whole chain, so the next line ran before the folder
  existed; `sed` with a `\u2713` pattern never matched the literal tick (grep showed 0) and a Python replace on the
  escaped text failed too: find the line with grep -n and replace by line number; `rm -f dir/*` after `cd` was blocked
  again (use explicit file names); an interrupted tool call still wrote its edit, so check and revert after any stop;
  a stale still from an earlier run sneaked into a contact sheet folder again. [r12]
- **reel-18:** a background Codex run hung for 10 minutes waiting on stdin before I looked (check a long job's log
  within a minute or two). Gold words looked badly spaced because each word sprite was 20 px wider than its centre
  assumed; check spacing on a full-size crop. My caption matcher treated "is" as "I" and an item time clamped words
  late; match words exactly and never clamp a word to a hand-set time. BSD `sed` does not take GNU `0,/re/`
  addresses on the Mac. [r18]
- **reel-20 mistakes.** (1) Measured page text before the web fonts loaded (hidden scenes don't request fonts), so
  every serif width was wrong: `document.fonts.load('400 100px "Serif"')` first, with the family quoted. (2) Wrote
  `.98` in a `data-cam` JSON and the whole page rendered black. (3) An entrance (WHAT YOU DO, 0.6 s from 26.62) still
  fading when its scene ended at 27.18: every `data-in + dur` must end at least 0.3 s before its scene ends. (4) Draft
  frames reused across scene edges flashed a wrong frame (fixed with edge frames). (5) After Effects talk pieces a
  frame late (fractional starts, 29.97 vs 30000/1001): whole-frame maths + 0.4. (6) Placed a caption word before a
  cut (a lone "a"): words that cross a cut belong to the next line. [r20]

### reel-21 (2026-12-01): measuring text animation in a reference reel
- **"Vary the movement, not just fade"**: in the Pinterest blur-text reference the variety is in the
  entrances and holds (rise, slide left/right, punch from below, letter by letter, digits, then a slow
  drift during the hold); exits are all a quick 2 to 4 frame blur-fade. A blur-in in place reads flat.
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
- **His taste on punch words (reel-21):** big caps words come straight up from below like the small
  words, never diagonally from a corner and never scaling in, even when the reference does that.
  Outlined ghost copies under them are fine.
- **"Keep the sfx subtle" (reel-21):** over a talking clip with music, impacts about 10 dB under the voice
  and whooshes, pops and risers about 13 to 16 dB under (measured over each cue's stretch). A first pass
  with impacts 3 to 4 dB under the voice was too present. Code: `projects/reel-21/work/sfx_mix.py`.
- **reel-21 workflow notes (YouTube podcast clip, local Mac):** scout a long episode for free with YouTube's
  auto captions (`yt-dlp --write-auto-subs --sub-format json3`) and pick the moment before paying for any
  transcription. Pinterest links download with `yt-dlp --compat-options no-certifi` plus
  `SSL_CERT_FILE=~/.cache/vibe/mac-roots.pem` (Zscaler). Word snapping must never chain-push later words
  (it drifted "change" 0.2 s late); snap to a nearby onset or take the neighbours' median correction
  (`projects/reel-21/work/align_words.py`). Licensing through the Adobe connector needs his explicit yes to
  the exact ID or the app blocks it; for a track he already licensed, he can download it and drop it in.
- **reel-21 After Effects export:** 84 layers, text motion sampled per frame from the code (position, opacity,
  Gaussian Blur keys; letters with scale keys), outline copies as fill-less stroked text. Checks found three real
  mismatches, each now in `tools/ae_export/README.md`: positive layer starts round toward zero, the held last frame
  must start at the clip's exact end, a mono voice is 3 dB louder in After Effects than in an ffmpeg stereo mix.
  Code: `projects/reel-21/ae/make_manifest.py`.
- **AE preview sounded "chipmunky" (reel-21):** not the export. After Effects' Spacebar preview had a fixed
  Frame Rate of 30 left from the 29.97 reel-20, so the 23.976 comp played 25 % fast with sped-up audio. Each preview
  shortcut keeps its own setting; set Spacebar's Frame Rate to Auto. I first blamed Bluetooth headphones: read the
  preview prefs first next time (`tools/ae_export/README.md`).
- **His rule (reel-21): After Effects projects match the video's frame rate.** He fixed the chipmunk preview by
  setting the comp to 30 to match the preview; the clean fix is the other way (comp at the footage's 23.976, preview
  Auto). The builder now sets both preview shortcuts to Auto on every build (`previewFollowsComp()`), and the
  handover message states the comp's frame rate.
- **Faster next time (reel-21 retrospective, https://claude.ai/artifact/2BVxdTGn36g2D7YXan9xb3):** one brief at the
  start (topic or timestamp, style ref, entrances varied or consistent, music link or "send me links", SFX level, AE
  yes/no) saves about six round trips; scout long episodes by searching captions for a theme and download only the
  needed minutes (`yt-dlp --download-sections "*72:00-74:00"`); measure a reference with the tracker only when he
  asks for an exact match (frame sheet + spec is enough for "move like this"); let him pick music from links before
  licensing and mixing; muxing with `-shortest` dropped the final's last 3 frames: pad audio with
  `apad=whole_dur=<video length>` instead.
- **He liked reel-21, especially the text animation (2026-12-01):** blur-in words timed to speech, varied entrances
  (rise, slide from either side, letter by letter, big Anton words rising straight up with outlined copies), a slow
  drift while each word holds, Helvetica Neue + Anton, white + amber #E9A440, all on the chest zone clear of the face.
  Reuse `projects/reel-21/work/text_fx.py` + `text_scene.py` as the starting kit for podcast clips in this look.

- **[reel-23] First bubble still had his head too low:** I guessed the face position in his raw frame. Measure the face
  (eyes, chin, hair top) on a real frame first, then place it.
- **[reel-23] Red "10 YEARS YOUNGER" came out in a black box in preview 1:** the photo detector took red type for a
  photo. Before any preview of a recolour, check a full-res frame of every graphic type (red type, cards, photos,
  bars), not just a few sample frames.

- **reel-25 (2026-12-04): cut-out over a graphic ("he pops in front of the panel").** Footage full screen, graphic
  over the top, him composited on top. Mistakes that made it "bad in places": rembg run on a thin crop loses his
  hair against a dark gym (always matte the whole frame, then crop); a wide matting band smears arms (use the
  closed-form band only around MediaPipe's hair class, keep rembg's sharp edge elsewhere); lone fists, bags and
  machine bits floated over the panel (pop out only when his head crosses the panel edge, keep the component with
  his head, drop islands, kill the machine's yellow stripes). Re-estimate foreground colours (pymatting) so no gym
  halo stays in the hair. Code: `projects/reel-25/work/matte.py`, `frame()` in `projects/reel-25/work/body_scene.py`.
- **reel-25 (2026-12-05): captions "too low" and "never on my biceps and forearms".** One fixed caption height can't
  work in gym clips where the arms swing through the frame. Place each caption line on its own: sample 5 frames
  across its time on screen, mask skin with MediaPipe (hair + body skin + face, dilated 31 px, in screen coordinates
  with any split push), and pick the y nearest 1300 whose box touches no skin (52 px font if 62 doesn't fit). When
  the arms block everything, put the line in the graphic panel's empty paper or on the divider, travelling and
  fading with the panel. Code: `projects/reel-25/work/caption_place.py` -> `cap_y.json`, `caption()` in `body_scene.py`.


- **Exercise clips show at least one full rep** (reel-25, 2026-12-05): he called a pec deck clip that cut from squeeze to stretch "abrupt". Pick the window from a 6 fps strip of the raw clip so it runs stretch -> squeeze -> stretch (his fly reps take about 2.1 s). If the slot is shorter than one rep, ask to lengthen it rather than cut mid-rep.
- **Rep footage = one continuous take of a few clean reps, never a montage of rep pieces** (reel-31, 2026-12-19): a rough cut that picked three short pieces of a wrist curl set (start, middle, end) read as "just abrupt cuts". He wants "a few clean reps" in one take, cut bottom to bottom (3 wrist curl reps = 9 s, `projects/reel-31/work/make_cut.py`). Find rep boundaries on a 4 fps close-up strip of the working limb. Also on reel-31: show the walk-in to camera before a flex, keep the flex short but give the most muscular moment its own hold (final: 5.1 s walk-in into the clench + 3.3 s of the closest clench; a 2 s clench got "show my forearms a little more, just a little more"), and drop setup (sit-down) and the dumbbell drop at the end.
- **Short gym reels: static text, one line per clip** (reel-31, 2026-12-19): "You don't have to put any text animation. The text should be there directly." The slide-in default (reel-18 taste) is for talking-head captions; for a two-clip gym reel with a quoted hook he wanted plain text that is simply there, cut with the picture. He also wanted the setup line ("Training forearms directly is a waste of time", in quotes) only on clip 1 and the punchline ("is something only a fool would say.") only on clip 2, not both stacked. Ask "animated or static?" at the stills. HDR / clarity look that he approved: `projects/reel-31/work/hdr.py` (LAB clarity sigma 22 + mild CLAHE + fine sharpen + 12 % saturation).
- **Tempo of trap / phonk songs: check the bass-hit spacing, not just autocorrelation** (reel-31, 2026-12-19): kick-onset autocorrelation said 136 BPM; the real grid was 126 BPM (beat 0.477 s, bar 1.906 s), seen from 808 hits spaced 1.43 s (3 beats) + 2.38 s (5 beats) = two bars. Find the drop as the biggest 100 ms rise of the low band at 10 ms steps (19.72 s here), offset the song so the drop lands on the biggest cut, nudge other cuts by up to 0.15 s onto beats, and size the last section to whole bars ending on a rep bottom. Mute the raw gym sound (the gym's own music clashes). Code: `projects/reel-31/work/music_analyse.py`, `mix.py`, CUTS in `make_cut.py`.
- **Series band: straight edge, and ask the day number** (reel-31, 2026-12-19): he asked for the bulking series band only after the final, then said "I don't like the rounded corners" where the band meets the video: the frame now sits under a plain straight edge (`projects/reel-31/work/band.py`, use this version from now on). I guessed DAY 75 from the dates of reel-28/29 and it was DAY 76: never guess the day, ask it in the first message with the band question.
- **Series band** (reel-25): slim 200 px paper band on top for the whole reel ("BULKING SERIES" left, red "DAY 62" chip right), applied as a last pass (`projects/reel-25/work/band.py`, `apply_band.py`). Place captions in content coordinates (screen = y + 200), so the old screen 1300 becomes content 1100. Drop any in-video day pill so it doesn't repeat.
- **Music level with his own track** (reel-25, 2026-12-05): with a song he picks, he wants the music clearly audible, not buried. Voice about 13 dB over the music while he talks (not 18), about 5 dB more in the pauses. Instrumental versions of a song keep the same arrangement but can sit about 0.1 s later in the file: find the offset by cross-correlating the bass envelopes and move every edit point by it. Code: `projects/reel-25/work/music_v8.py`.
- **[r25] Read his note against what's on screen before building.** "Day 62 to pop" meant the element in the series intro, not the band's chip; I started animating the band and he stopped me ("what I meant was the thing that comes on screen"). When a note could mean two elements, name both in one line and ask, or show a still of the one you picked first.
- **[r25] Scripted find-and-replace edits can swallow code.** A replace on one line turned `STEP = 10; BOX = 48` into a comment, and another dropped `N = len(v)`. After any scripted edit, run the script or grep the changed lines before rendering.
- **A lessons push to the default branch carried an unfinished video folder (reel-28):** the lessons commit was
  pushed from the session branch, so the in-progress `projects/reel-28/` went to the default branch too. Always
  cherry-pick only the shared-file commit onto `origin/<default>` in a temporary branch or worktree. [r28]
- **Parallel render workers raced on a disk cache [reel-29].** After deleting the recipe card cache, four workers rebuilt it at once and one read a half-written PNG ("image file is truncated"); 54 frames were missing and the wait loop hung. Build any cache once before starting workers, and write cache files to a temp name then `os.replace`.
- **A sed edit on a line holding two settings deleted one of them [reel-29]** (`UNDER = 13.0; GAP_UP = 4.0` became `UNDER = 7.0 ...`, then NameError). One setting per line, and edit with a Python replace plus `assert old in s`.
- **Guessed the series day number [r31].** I read DAY 75 off the dates of earlier reels; it was DAY 76 and the final render was redone. Ask the day number, never infer it.
- **The unfinished reel-31 folder reached the default branch early [r31]** because a shared-file push went out with the session branch merged in. Same rule as reel-28: shared-file commits go to the default branch by cherry-pick in a worktree only.

- **reel-35:** (1) Titled the false claim "myth" in draft v3 and gave the joke away. (2) Trusted the quiet-floor number and called the voice
  clean; the horns sat under his words and he found them. (3) Mixed the vocal song without asking for an instrumental. (4) Added five sound
  effects he had not answered on, the same as on reel-32; said so in the message both times and he kept them, but ask in the brief. (5) A
  scripted edit put a comment in the middle of a one-line settings row in `mix.py` and commented out `GAP_UP` (the reel-25 and reel-29 mistake
  again): one setting per line. (6) Appended lessons to the end of this file during the video instead of the right section. [r35]

- **reel-33:** (1) Captions, band, day number and music came one by one at version 11 and 12, although the notes from reel-29, reel-31 and reel-32 already say to have
  them in the first stills. This session had started before some of those notes: re-read the CLAUDE.md lessons before every new step, not only at the start.
  (2) Left the first 3 seconds without captions because the DM showed the same words; he noticed at once. (3) Placed the talking-shot captions at chest height, although
  "captions in the centre" was already written down. (4) Warned about the AI label without checking the finished file. (5) Cut out the camera move
  toward his face as dead time; it was his visual hook. Before trimming a silent start, ask if the movement is meant. [r33]

- **reel-36:** (1) Captions came right one note at a time, although "off the physique", "in the centre" and "red key words" were already written down; the first drafts were all white, then low in the montage. Use the
  caption checklist in section 6. (2) Put a black bar behind captions on my own idea and he had it removed: match the last approved reel, don't add a new element. (3) Render workers started with fork hung for 7 minutes.
  (4) Chained the filter, the render and all checks into one command, so nothing could be seen until the end: render first, then run the checks side by side. [r36]

- **reel-41:** (1) Put my own lines on screen ("Same weight. 14 days apart.", "The bulk is working") and, when he cut one, kept the other: "Can you not listen to my instructions?" (2) Asked the brief again after he had only
  answered "Signed in"; his real message then answered it all. (3) Put weight, count and exercise in one row without saying it would be crowded. (4) Set the drop at 0:15 of 0:18. (5) Nearly posted with an unseen cover. (6) Mentioned the
  clash with the next trial reel only after posting. (7) `librosa` is not installed here: do song analysis with numpy, scipy and soundfile (`work/song.py`, `work/mix.py`). [r41]

- **reel-38:** (1) Read "make an amazing edit" as a go for effects and built a whole v1 he had not asked for. (2) Over-corrected on "only my physique should be visible" and cropped his arms in v2: when a note
  asks for a tighter crop, measure his body over the whole shot before choosing the crop. (3) Did not make the timeline page until he asked. (4) Asked the bulking day and band question once, got no answer and did not say
  with the final that it has no band: name the default used. [r38]

- **reel-37:** (1) Built v2 with a confident model on the "low confidence" line instead of questioning it. (2) Put captions under the chat he was reading out; he had it removed. (3) Sent the same question list about
  seven times. (4) Left the band out until the final although this file already said it always comes late. (5) Hand-typed marker boxes cut words in half. [r37]

- **reel-33 trial versions (2026-12-27), five fresh looks of one reel:** (1) One engine plus one small table per version (places, colour, shapes, pictures, clips): `projects/reel-33/versions/work/vx.py` + `v1.py`, `v3.py`, `v4.py`, `v5.py`. Render at `t = frame / 30 * speed`, so every graphic is drawn at its exact time at any speed.
  (2) Filling the sides of a talking shot: never mirror it (his head and hand appeared twice). Stretch only the outer wall strip, softly (`kit.py` `him`). Same for photos: continue the edge colours (`ext` in `vx.py`).
  (3) Before choosing his size in a small box, find the biggest scale where his whole head AND beard fit over the entire scene (`fit_s`); a fixed scale cut the beard in some frames.
  (4) Parallel Codex runs copied each other's newest picture: each run may only copy from its own session folder (`make_pics.py`), and look at every picture after.
  (5) Rubberband makes the mix about 2.6 dB quieter: measure and match the loudness to the approved mix afterwards (`render.py`).
  (6) White words on a coloured box: the box must arrive with the word, or the word is invisible on white paper. Check a still at each word's first moment, not only when everything has landed.
  (7) A joke statue must not look like a holy figure: ask Codex for "an ordinary man, short hair, no jewellery".
  (8) Covers: in the grid crop (y 240 to 1680) a split frame with him below cuts his face at the eyes. Take a cover where his whole face is inside that crop. [r33]
- **reel-36 trial versions (2026-12-27):** (1) A headline at the very top of the video is cut by the Instagram grid (it hides 240 px at the top and bottom). Make the cover with the headline moved to the
  middle: `projects/reel-36/versions/work/covers.py`. (2) Mirroring a picture to fill a gap can copy shoes or lamps: look at the full cover at full size. (3) Several trial reels: schedule one, confirm `posts`
  says "trial reel (manual)", then the rest, and compare saved captions with the text files. (4) One script for many versions of a reel: `versions/work/multi.py`, `gyms.py` (crop check built in). [r36]
- **reel-32 trial versions (2026-12-27):** (1) Speeding a finished mix with ffmpeg `rubberband`: always add `channels=together`. Without it left and right drift apart and the voice drops about 6 dB on a phone's
  single speaker (it hit "mujhe" in the hook). Compare the level in mono every 100 ms with the original: `projects/reel-32/versions/work/resound.py`. (2) His phone frame cuts his sleeve, so a talking shot narrower than
  the screen shows a hard line there: carry the frame's own edge on as a mirrored blur (`side()` in `versions/work/build.py`) or use an upright box. A cut-out of him would show a sliced arm. (3) Five looks from one page: only places,
  colours and shapes change per version (`versions/work/page.js` + `vN/panel.html`). (4) Codex sometimes says it could not save a picture: it is in `~/.codex/generated_images/<session id>/`. [r32]

- **reel-35 trial versions (2026-12-27), five looks of one posted reel:** (1) One settings block per version plus one script: `projects/reel-35/versions/work/v.py`, all renders in a row with `all.sh`.
  (2) Look at both sides of every scene change in the finished file (`versions/work/look.py`): it showed a study card and a "Before" label peeking out for one frame, which the number checks missed.
  (3) A cut-out of him never fades out at the arm: put the raw picture's edge on the screen edge. (4) Measure his highest hair over the whole take before placing a caption above him (he raises his head).
  (5) Belt squat clip `broll-1216`: the phone cuts his head off when he stands; whole-body moments are listed in `versions/README.md`. (6) After rubberband speed changes give every stem its level back (it came
  out 3 dB quieter). (7) A graph that builds up keeps its last number on screen to the end of the line, not under a second. [r35]

- **reel-37 trial versions (2026-12-27), five looks scheduled as trial reels:** (1) A study card laid over a picture's lower edge can hide a hand: check hands as well as faces at full size, and where one is
  near the card, make that picture smaller or higher (`PICX` in `projects/reel-37/versions/work/ver.py`). (2) Trial versions each run at their own speed (1.00, 1.10, 0.95, 1.15, 0.90): build the speed in before the low-res,
  so the previews already play as the finals will. (3) Finish every fix before scheduling; one check of the finished file covers format, every frame, sound, spoken words and caption times: `versions/work/final_check.py`.
  (4) Covers: a headline at the very top is lost in the grid, so move it nearer the middle on the cover only (`covers.py`). [r37]

- **reel-35 trial versions, scheduling day (2026-12-27):** (1) "Whole head" includes the beard: contact sheets hid a beard cut 30 px by the screen edge. Measure hair top and beard bottom over the whole take
  (`projects/reel-35/versions/work/verify_body.py`, `verify_report.py`) before the first render, not after sending. (2) Look at every cover twice, full and cropped to y 240 to 1680: the grid cut his beard on three, and a
  mirrored background put a second plate at the edges. [r35]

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
