# Workflow and rendering

Read when: Before stills, drafts, renders and revisions.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Beat-by-beat renders for review [reel-27].** He wants a note on one beat to re-render only that beat ("the goal is
  to be time efficient"). Render each beat to its own file (`projects/reel-27/work/beats.py`), join by stream copy,
  keep mattes cached. Shortening an earlier beat needs no re-render of later beats when each beat's content is defined
  in source frames and the overlay clock (card time) is relative to its own start.
  B-roll beats: one beat per clip, the file named by its content (`V<clip>_<inframe>_<frames>[_crop]`), so a
  reorder or a length change elsewhere reuses every file and `render` with no names only builds what is missing
  (28 beats at 540 in 80 s on 4 workers). Voice runs separately in the mix, so B-roll notes never touch audio.
- **Parallel render workers must be started with `spawn`, not fork,** when the script opens videos with OpenCV at import: forked workers share the open files and
  hang with no output (reel-36 lost 7 minutes; with spawn the 28 s draft took 33 s). [r36]
- **Put the timeline page up with the first low-res, also for a clip with only music (reel-38).** He had to ask: "Give timeline". His one note there was exact and closed the edit in one round.
  No voice or words needed: `projects/reel-38/work/plan_timeline.py` writes the cuts, the HDR / Music / Beats tracks and a proxy cropped like the edit. Say that Live cut is silent and has no HDR. [r38]
- **A note on one shot = render that shot only:** `build.py draft 1` reuses the other cached shots. Then compare with the version before: only frames 73 to 128 had changed. [r38]
- **Sound-only revisions keep the picture:** mux the new mix over the approved draft with `-c:v copy` and check the video stream md5
  is identical. Seconds instead of a render. [r32]
- **Start the final render as soon as he moves on to scheduling,** then write the caption while it runs. 40 s at 1080x1920 in four parallel
  parts took about 2 minutes, 28.6 MB. `projects/reel-32/work/assemble.py`. [r32]
- Stills first, every time (contact sheet every 2.5 s + full-size changed frames), plus a short low-res draft clip when
  timing matters. For reel-03 the user approved from stills + a 2.6 s draft of the changed range. [all]
- Style the key moments first (hook word, flurry, the special effect, the punch word), send stills + a short motion
  sample, then style the rest. [r03]
- **Look at every still yourself before sending** and fix what you see (logo in frame, text on the beard, caption over
  glow, hard edges). Then list the remaining doubts for the user with times. [r03]
- Test a complex effect on the user's actual asset early (the light-snap test on his back photo) and send it. [r03]
- One ffmpeg input per cut piece; long `trim` chains get killed for memory. [r02]
- ffmpeg `fps=2` contact sheets can show frames about 0.25 s off their labels. For exact checks pull frames by number
  (`select=eq(n\,N)`) and compare to the renderer. [r03]
- Revisions: save the current master (`master_vN.mp4`), render only the changed whole seconds, splice into the previous
  master, re-encode, then SSIM per frame against the previous version: list the changed ranges and the minimum SSIM
  outside them (reel-03: >= 0.984 is just re-encode noise). [r01][r03]
- Keep a revision log `work/revisions.md` and `RENDER.md` with rebuild steps in every project. [all]
- Analysing a reference reel: 1 fps contact sheet with time labels, a few full-size key frames, a close-up of any
  custom type, and a Scribe transcript (costs a few credits; say so). [vlog]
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
- **Very short videos: the 2.5 s stills grid gives one frame.** For intros, send stills every 0.1 s (25 to 31 tiles)
  labelled with time, plus a half-size draft clip, because motion is the whole point. Labels: ffmpeg drawtext with
  image metadata did not render; `projects/reel-05/work/sheet.py` (cv2) does. [r05]
- Render speed (reel-05, numpy/cv2 layer compositing, 4 cores): 1920x1080 at about 1.2 s per frame (v1, 75 frames in
  about 1.5 min); stills about 0.8 s each. [r05]
- Before writing the beat sheet, test the riskiest step on the real asset first (here: can the logo be split into
  car, bike, letters?). The split worked in three passes and decided the whole plan. [r05]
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
- **Toolkit pass at the start of every video (2026-11-24):** sessions handed raw footage reached for one skill and
  forgot the rest; he once had to tell a session it had Lemo-Opuscar. Now `docs/playbook/toolkit.md` lists every skill,
  tool and proven recipe by what a moment needs. Read it with the lessons file, offer the best 3 to 5 ideas tied to
  times in the first summary, fill the beat sheet's tool column, and add every new tool to the menu the same day. [toolkit]
- **Timing from Whisper on a cut is not enough (reel-20).** Whisper on the cut put "Meh" 0.3 s early and a lone "a"
  before a cut (a one-word caption). Time rows and title words from speech runs measured on the source WAV, mapped
  through the cut pieces. A title word that lands under 1 s before its scene ends: move the scene boundary into the
  next pause instead (THINK DIFFERENT held to 23.25 s). [r20]
- **Low-res draft of a page-based edit (reel-20):** render the panel only where a segment uses it, every 3rd frame,
  plus 4 frames at every scene boundary (the PNG reader falls back to the previous frame, which crossed scene edges
  and flashed black or the wrong title for 2 frames until edge frames were added); delete panel frames older than the
  page before reusing them. Compose at full size, then scale to 540x960 crf 26: about 2.3 MB for 29 s, 4 to 6 minutes
  in all. Check every scene edge for near-black frames and the voice at 0 ms before sending. [r20]
- **Stock clips:** find the action by frame differences (the MacBook lid opens 1.7 to 3.5 s into the clip) and start
  the clip so the action fills the scene. 25 fps stock plays fine through compose's fps filter. [r20]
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
- **Rembg on every hook frame is the slow step [reel-23]:** about 1.8 s per frame single-process even at half res
  (567 frames, ~17 min). Start parallel matte workers at once (`projects/reel-23/work/matte_worker.py`, atomic rename
  into the cache) instead of after he asks how long. The palette swap of 1200 frames (MediaPipe + numpy) took ~3 min.
- **When the opening gets shorter late in the edit, keep the old clock** [r33]: the 3x camera move cut 14 frames after all the graphics were timed.
  One `SHIFT` in `compose()` moved everything, so no graphic was retimed by hand; only new things (captions, music) use the new clock. Write in RENDER.md which file uses which.
  `projects/reel-33/work/overlays.py`.
- **While a low-res render runs, don't stack the next request on it blindly** [r33]: the music and the band arrived during the v11 render, so it was thrown away
  and made again. If captions are being approved, ask for music, band and day number in that same message.
- **Full-size final in one command, about 2.5 minutes for 33.6 s (reel-37):** `work/make_base.py` (20 s) then `work/final.py` (skin HDR, scenes, captions, band, four workers). `final.py still t1 t2` gives
  exact full-size stills of the final in 20 s: check every scene type there before the render. The 720x1280 low res takes 18 s. [r37]
- **After a stopped command, look before doing it again (reel-37).** He stopped a merge half way; a read-only check showed that nothing had changed, and the merge went into the next yes / no question. [r37]
- **Faster next time (reel-21 retrospective, https://claude.ai/artifact/2BVxdTGn36g2D7YXan9xb3):** one brief at the
  start (topic or timestamp, style ref, entrances varied or consistent, music link or "send me links", SFX level, AE
  yes/no) saves about six round trips; scout long episodes by searching captions for a theme and download only the
  needed minutes (`yt-dlp --download-sections "*72:00-74:00"`); measure a reference with the tracker only when he
  asks for an exact match (frame sheet + spec is enough for "move like this"); let him pick music from links before
  licensing and mixing; muxing with `-shortest` dropped the final's last 3 frames: pad audio with
  `apad=whole_dur=<video length>` instead.
- **Parallel render workers raced on a disk cache [reel-29].** After deleting the recipe card cache, four workers rebuilt it at once and one read a half-written PNG ("image file is truncated"); 54 frames were missing and the wait loop hung. Build any cache once before starting workers, and write cache files to a temp name then `os.replace`.
