# Trial versions of a posted reel

Read when: Making fresh looks of a reel that is already out.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Trial versions of a simple reel: send the list of variations first, before any stills;** he stopped a build to see it. Same photos and same words, only mirror, font and speed mixed. [r40]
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
