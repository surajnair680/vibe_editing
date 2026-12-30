# Mistakes made, so they never repeat

Read when: Before the final check, and before editing code with scripts.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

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
- reel-05: a scripted find-and-replace that cut from one marker to the next also deleted a whole function (`streak`)
  and broke a render. After any block replace, grep that the neighbouring functions still exist and render one still.
  Also: two parallel Bash calls run in different working directories (one edit failed with "no such file"); use
  absolute paths. `ffmpeg -ss <last time>` past the final frame gives no frame: use `-sseof -0.04`. First tries at
  filling open line art (closing + hole fill, "outside through wide channels") left stripes open or made bumps; a
  hand-traced polygon fixed it in one go. [r05]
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
- **"Vary the movement, not just fade"**: in the Pinterest blur-text reference the variety is in the
  entrances and holds (rise, slide left/right, punch from below, letter by letter, digits, then a slow
  drift during the hold); exits are all a quick 2 to 4 frame blur-fade. A blur-in in place reads flat.
- **reel-21 workflow notes (YouTube podcast clip, local Mac):** scout a long episode for free with YouTube's
  auto captions (`yt-dlp --write-auto-subs --sub-format json3`) and pick the moment before paying for any
  transcription. Pinterest links download with `yt-dlp --compat-options no-certifi` plus
  `SSL_CERT_FILE=~/.cache/vibe/mac-roots.pem` (Zscaler). Word snapping must never chain-push later words
  (it drifted "change" 0.2 s late); snap to a nearby onset or take the neighbours' median correction
  (`projects/reel-21/work/align_words.py`). Licensing through the Adobe connector needs his explicit yes to
  the exact ID or the app blocks it; for a track he already licensed, he can download it and drop it in.
- **He liked reel-21, especially the text animation (2026-12-01):** blur-in words timed to speech, varied entrances
  (rise, slide from either side, letter by letter, big Anton words rising straight up with outlined copies), a slow
  drift while each word holds, Helvetica Neue + Anton, white + amber #E9A440, all on the chest zone clear of the face.
  Reuse `projects/reel-21/work/text_fx.py` + `text_scene.py` as the starting kit for podcast clips in this look.
- **[reel-23] Red "10 YEARS YOUNGER" came out in a black box in preview 1:** the photo detector took red type for a
  photo. Before any preview of a recolour, check a full-res frame of every graphic type (red type, cards, photos,
  bars), not just a few sample frames.
- **reel-25 (2026-12-05): captions "too low" and "never on my biceps and forearms".** One fixed caption height can't
  work in gym clips where the arms swing through the frame. Place each caption line on its own: sample 5 frames
  across its time on screen, mask skin with MediaPipe (hair + body skin + face, dilated 31 px, in screen coordinates
  with any split push), and pick the y nearest 1300 whose box touches no skin (52 px font if 62 doesn't fit). When
  the arms block everything, put the line in the graphic panel's empty paper or on the divider, travelling and
  fading with the panel. Code: `projects/reel-25/work/caption_place.py` -> `cap_y.json`, `caption()` in `body_scene.py`.
- **[r25] Read his note against what's on screen before building.** "Day 62 to pop" meant the element in the series intro, not the band's chip; I started animating the band and he stopped me ("what I meant was the thing that comes on screen"). When a note could mean two elements, name both in one line and ask, or show a still of the one you picked first.
- **[r25] Scripted find-and-replace edits can swallow code.** A replace on one line turned `STEP = 10; BOX = 48` into a comment, and another dropped `N = len(v)`. After any scripted edit, run the script or grep the changed lines before rendering.
- **A lessons push to the default branch carried an unfinished video folder (reel-28):** the lessons commit was
  pushed from the session branch, so the in-progress `projects/reel-28/` went to the default branch too. Always
  cherry-pick only the shared-file commit onto `origin/<default>` in a temporary branch or worktree. [r28]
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
