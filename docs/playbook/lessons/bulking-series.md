# Bulking series day reels

Read when: Any bulking day reel (band, day number, checklist, hooks, posting).
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Series label on every bulking reel [reel-27]:** he picked reel-25's paper band again from 5 mocked options (band,
  top pill, lower-left tag, corner badge, vertical edge label), with SQUARE video corners under it this time. Apply it
  as the last pass in the join (ffmpeg crop + pad + overlay, `projects/reel-27/work/band.py`) so beats never re-render
  for it, and move low captions up 200 px in content coordinates so they stay where he approved them on screen.
- **[r25] The hook starts on his first word, zero lead-in.** "Slight breathing space is risky since its the hook." Measure the voice envelope in 10 ms steps and start the reel 1 frame before the first word's onset (reel-25: onset 0.86 s, cut 25 frames). Music can already be running under it. Check this before the first stills, not at the end.
- **[r25] Contrast labels in a hook show from frame 1, not when he says them.** "I want this to appear from the start, not just when I'm saying it, so that the viewer can see the contrast from the start." He marked the exact spots on a screenshot (left of the certificate, left of his head). A label moves with what it belongs to (the degree card rides up with its panel, the body card follows his head when his clip goes full screen). `stack_label()` in `projects/reel-25/hooks/hook1.py`.
- **[r25] Series identity: a slim top band on the whole reel.** He wanted the series name and day fixed on screen. I showed mock-ups (full frame vs slim band) and renders of both; he picked the slim 200 px band ("BULKING SERIES" left, red "DAY 62" chip right). In the series intro line he also wants the red stacked card ("DAY" small over a big "62", the style of the hook's labels), popping in on the first word of "This is bulking...", above the title. A plain pill there was rejected. Code: `projects/reel-25/work/band.py`, the card in `series_title()` of `projects/reel-25/work/body_scene.py`.
- **Bulking series day reels get the series band: ask at the brief [reel-29].** He remembered "bulking series day 74 in the top" only after the final. Given the reel-25 band pushed down (cuts the bottom 200 px, here the bottom of his circle) vs shrunk to fit, he picked the push-down again: the series looks the same every day. Ask "series band, which day?" in the first message for any gym or diet reel.
- **Never reveal the bluff before the punchline.** He sets up a false claim with a straight face, then knocks it down
  ("If your trainer told you this, then he is a piece of..."). The first graphic said "The 30 gram myth" and "wasted?",
  which gave the joke away: "You just revealed the bluff, then what is the point of the joke?" Until his reveal line,
  every title, label, caption and sound plays the claim as true (no "myth", "false", question marks or crosses). [r35]
- **Every bulking day reel uses the same cover template** ("Bulking series", red marker "Day N", manga Toji): one command, `sh projects/reel-41/cover/make.sh 85 /path/cover_day85.jpg`, change only the number. Never use a video frame. Show it with the caption BEFORE posting, also when he says "post it now": he had to
  stop a post because the cover was never shown (reel-41, `projects/reel-41/cover/`).
- **Caption checklist for a bulking talking reel: have ALL of it in the first low-res** (reel-36 spent four of its seven versions on captions, one point at a time):
  (1) none while a big text hook or a DM says the same words, (2) never on his face, arms or physique, (3) split screen: on the divider, (4) full talking shot: on the wall just above his hair,
  (5) gym shots: just below the middle, about 1300 of 1920, never low, (6) one short line at a time, 58 to 66 px, (7) white with a soft shadow, key words on a red box, no black bar. [r36]
- **Series band when the usual 200 px push-down would cut his chin:** keep him where he is, lay the band over the top 200 px and fit the
  graphics under it (panel scenes scaled to 92.5 % from y 1230). He approved it. `projects/reel-32/work/band.py`. [r32]
- **His Kallaway look is the light "white theme" of bulking Day 60 (reel-13), not the dark one:** use `themes/light-tone.css`
  and `"accent_font": "marker"`, `"caption_accent": "#E0102A"` from the first still. He asked for the switch on reel-32. [r32]
- **The series band goes on after the shots are framed:** shots with a head at the very top move down 200 px under it, light graphics
  shrink to 92.5 %, normal shots only get covered. `finish()` in `projects/reel-33/work/band.py`. Ask for the band and the day number at the brief: on
  reel-33 they came at version 11 and every caption still had to be checked again. [r33]
- **On a full graphic layout the series name and day belong inside the design, not in the band** (reel-41): "BULKING SERIES" as the title, DAY 70 / DAY 84
  as tags over each clip. The separate top band stays for full-screen footage. `projects/reel-41/work/scene.py`.
- **Captions and labels must never sit on his arms or physique (reel-25).** In a split, captions on the divider were fine, but when the bottom clip went full screen they stayed at mid-height and covered his biceps, and a label covered his hands. He caught it at once ("You literally hid my biceps"). When a layout changes, move captions and labels with it: below the hands or above the head. Check every still for text over arms, chest or abs, not just the face. Code: `projects/reel-25/hooks/hook1.py` (CAP_LOW).
- **In a split screen his half must show his arms, not just his face (reel-25).** A 50/50 split cropped him to face and shoulders; he asked to be "more visible, especially my vascular biceps". Give him about two thirds (graphic on top at 620 px of 1920) and crop from the hair down past the forearms. `MID` in `projects/reel-25/hooks/hook1.py`.
- **Settle the finishing layers before v1: series band and day, captions on every part, accent colour, music, SFX [r32].** On reel-32
  each came as its own round (v6 "put the day 78 band", v7 "put captions", v8 "use red throughout", v9 music, v10 voice): five
  versions that one question would have saved. For a bulking day reel assume band + captions throughout + one red accent, show them in
  the first stills, and ask only the day number and the track. Now in `new-video-brief.md`.
- **Treat a talking reel as a bulking day reel until he says no (reel-37).** The day number was asked again and again and came only with "final". The band then moved everything down 200 px and the split
  scenes had to be laid out again. Build the low res with the band from the start (chip "DAY ?") so nothing moves later, and the HDR too, so the final holds no surprise. [r37]
- **Bulking day reel caption, his layout [r32]:** "Bulking till I look like an anime villain." / "Day N." / blank line / two short plain
  paragraphs explaining the video / a column of 13 dots / his keyword list, one per line (Muscle gains, Fat loss, Physique, Bodybuilding,
  Bulking, Coach, Transformation). The keywords are only for the algorithm, the dots keep them away from the viewer. Read his latest
  captions with `hp.mjs my-posts --json` first. Example: `projects/reel-32/caption.txt`. The cover: make it yourself from the series template (`text-captions.md`, `projects/reel-41/cover/make.sh`) and show it; he no longer has to supply it. [r32, r41]
- **Posting checklist for a bulking day reel [r41]:** final, full caption, the series cover and the HyperProfile queue around that time, all in ONE message, then one yes / no question. I offered to "get cover options ready",
  he said "just post it now", and I started posting with a video frame he had never seen; he stopped it seconds before it went out. If any piece was not shown yet, show it first, even when he says now.
  Look at the queue BEFORE asking: a trial reel sat 10 minutes after this one and I only said so once it was live. `--at now` takes about 2 minutes to go live; check `hp.mjs posts` until it says published. After an
  interrupted post, check `posts` and `my-posts` (reading only) and check again right before retrying, so nothing goes out twice.
- **Closing a bulking reel** (reel-35): "make the final, wait for the thumbnail, draft the caption, I'll tell you when to schedule" is one
  step: final file, caption in the r32 layout, his thumbnail saved as `assets/cover.jpg`, then stop. Schedule only when he gives the time.
  When a spoken line and the study on screen disagree and he keeps the line, the caption states what the paper really found. [r35]
- **Series band: straight edge, and ask the day number** (reel-31, 2026-12-19): he asked for the bulking series band only after the final, then said "I don't like the rounded corners" where the band meets the video: the frame now sits under a plain straight edge (`projects/reel-31/work/band.py`, use this version from now on). I guessed DAY 75 from the dates of reel-28/29 and it was DAY 76: never guess the day, ask it in the first message with the band question.
- **Series band** (reel-25): slim 200 px paper band on top for the whole reel ("BULKING SERIES" left, red "DAY 62" chip right), applied as a last pass (`projects/reel-25/work/band.py`, `apply_band.py`). Place captions in content coordinates (screen = y + 200), so the old screen 1300 becomes content 1100. Drop any in-video day pill so it doesn't repeat.
