# How he works: notes, questions, approvals, uploads

Read when: When planning a round of questions, a review or a hand-in.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Draft before every full render, without being asked (reel-14).** He asked "why not show me the preview first, to
  save time?" A half-size 15 fps draft of the changed range takes about 3 minutes against 20 for the full render
  (`scene3.py draft a b out.mp4`, 4 ranges in parallel, voice mix muxed from the same start). Send it first, render
  full quality only after he approves the motion. [r14]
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
  that session yourself. Codex sign-in: only when a video needs it (2026-12-30; before that he wanted it every session). [codex]
- Before suggesting a workaround to a repeated chore (like saving the Codex login), he wants it looked up and the
  honest trade-off given; he accepted signing in again per session once he saw why the shortcut breaks. [codex]
- He gives free rein on taste calls ("make your own judgment") for sound design: propose a palette with a reason per
  sound, keep it subtle with one or two bold hits, and let him react to the result. [r04]
- **He may upload a reel with no message at all** (reel-07). Give a short breakdown (what it is, format, audio) plus 2 or 3
  options and wait; he answered with just the new caption line. Mention footage rights once at most: he uses meme
  templates as they are (the clip, the sound), so don't push "use your own footage" again. [r07]
- **Test runs with no footage (reel-08):** he said "This is just for testing. So no footage is present." I offered
  four ways in one question (AI stills + AI voice, placeholder cards, a Lemo animated explainer, plan only); he chose
  the animated explainer. When there is no footage, offer these right away instead of a footage list. [r08]
- **Defaults in brackets get one-word answers.** I listed the brief questions with my default in brackets ("5",
  "ElevenLabs female voice", "free music", "captions", "9:16 about 38 s"); he answered "Urban Sketch, defaults".
  Put a sensible default on every question so he can skip them all. [r08]
- **His gym's logos are fine on screen (reel-12):** "You dont have to hide the logo i dont mind" (the "cloud" sign and
  Hammer Strength machines in his gym B-roll). Don't crop or blur them; still check for other brands' logos. [r12]
- **B-roll clips are raw material, not fixed lengths (reel-12):** he said trimming is expected; use only the best part
  of each clip (one clean rep, the first clean second before someone walks in) without asking. [r12]
- **Rough cut notes he gave on reel-12:** voice cleaned with ElevenLabs isolation, every pause cut ("everything I say
  should be clearly heard, the gaps should be cut obviously"), long spoken lists after the first 2 items at 1.5x (pitch
  kept with ffmpeg `rubberband=tempo=1.5:window=short`, Scribe confirmed every word). He decides sound and graphics
  only after the cut is right. Code: `projects/reel-12/work/plan_cut.py`, `make_cut.py`. [r12]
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
- **Asked about the graphics style, he wants the repo's own menu (reel-12):** "Look at the repo you'll find premade
  motion graphics like lemo opuscar and more". List what the repo has (his reel-motion-graphics skill: Lab notebook /
  Stoic poster; Lemo-Opuscar's fitting styles; voxel, vlog overlays, reanimate) with what each would do for this
  script. He then named one himself ("manga panels"); give an honest fit verdict with the catch, then test frames. [r12]
- **He changes his mind on insert placement, so confirm it in one line before building (reel-12):** the ending meme
  went "after the last line", then "during the last sentence, ending at the same time", then "after the ending" again.
  Ask where an inserted clip sits (after / over which words / ending where) before rendering it. [r12]
- **Speed notes come as rules, not times (reel-12):** "play the first 2 list items at 1x and rest at 1.5x". Apply the
  rule to every list in the video and switch speed in the pause after item 2. [r12]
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
- **When he dislikes an element, give him options in the picker, not a suggestion (reel-13).** On the cursive accent
  font ("a bit too overly polished") he said "don't suggest an alternative, just put them within the artifact so that I
  can choose". Add 4 to 6 candidates to the style picker and let him pick (he chose Permanent Marker). The same for
  "make it look original" (he asked about the "3 % change" idea): list small concrete changes per element, not theory.
  He also cut decoration that carried no meaning: the 1 2 3 numbers in front of the excuse names ("completely
  unnecessary"), a cartoony 27 ("immature"), the red "blood break" crack. [r13]
- **He wants to see progress fast and asks "is it done?" / "how long?" [reel-23]:** give a real time estimate when a
  render starts (frames x seconds per frame), and report progress as frames done of total. He interrupts to clarify
  mid-task and says "if you don't understand, ask me questions": restate his layout idea in one line, then show one
  still instead of a long question list. "Make the low res preview" counts as his go for that preview.
  [reel-29] He asked "how long?" or "is it done?" on five renders. My estimates ran short because the graphics frames come last and are 2 to 3 times slower than the plain ones: estimate from the slow frames, and when he asks, answer with frames done of total and minutes left, then block on the render and send it the moment it is checked.
- **[r25] He doesn't want Scrapeatlas used** ("dont use scrapeatlas"). For Pinterest or other references, ask him for links or uploads instead.
- **He declined the After Effects project for a short gym clip (reel-28):** "I don't want AE project". The
  AE handover rule is an offer, not a default: ask in one line at the end and build only on a yes. [r28]
- **Quick one-off jobs (transcribe a clip, add captions, render for IG) don't need the project ceremony first:** he
  interrupted the reel-name claim during a caption job. Do the job in the scratchpad, and claim a `reel-NN` folder
  only once something needs the repo (a timeline page, a multi-step edit). [r28]
- **Show one still per option, then build exactly his pick [reel-29].** "Just show me stills of each option. Just one still for each option." He chose option 2 of the whisper meme and then added his own idea (speech bubble on the guy, arrows labelled You and Me) after "First tell me if you understand what I mean": restate the idea in a few lines, wait for yes, then make one still.
- **"Rough thingy" means literally that [reel-29].** For the confident-guy meme "on my face" he wanted the clip as a plain rectangle over his face in the comp, nothing inside the circle, no mask, no face swap. When a note could mean an AI effect or a plain overlay, offer the plain one first.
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
- **Before he sends assets he wants two short lists** [r33]: which assets his own notes promised ("first list the assets for me and I will keep them in the
  next chat"), then "a rough planning table of how you will use these clips and photos". Both as plain text in the chat: time, line, asset, what happens.
- **How to offer a visual for an idea** [r33]. Failed: six flat drawings of my own ideas ("the most stupid thing I've ever seen"). Worked: he explained the
  logic in words ("it has two options, either go to muscle or go to fat"), I turned exactly that logic into four options, two moments each, made
  of real photos and objects, and he answered "option 4" at once. So get the logic from him first, repeat it in one line, then draw options of that logic only.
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
- **Layout by hand beats rounds of notes** (reel-41): after three stills versions he asked for a still with draggable elements "so that I don't have to prompt you again and again".
  Put it on the timeline page itself (the Arrange tab, `timeline-editor` skill), not on a second page: he asked for exactly that, with typing that works like a normal text editor
  (Enter for a new line, colour on selected words) (reel-41).
- **Two questions would have saved three rounds on reel-35:** "what text hook goes on the opening, and where?" and "is there an instrumental
  of your song?". Both are in `new-video-brief.md` now, together with cleaning the voice before the first draft. [r35]
