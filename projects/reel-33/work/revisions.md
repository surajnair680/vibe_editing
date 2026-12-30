# reel-33 revisions
- v1 rough cut: retakes and gaps removed, ElevenLabs isolated voice, frames placed by timestamp (uneven phone frame rate).
- v2: his notes: keep the opening camera move toward his face (visual hook), cut now starts at 0.0; first line shown as an
  incoming Instagram DM bubble above his head (reel-32 kit), 1.30 to 3.83 s. Low-res preview on the timeline page.
- v3 (timeline note at 0.6 s): DM bubble on screen from frame 0 (no entrance), fades out on the cut at 3.63;
  camera move 0.0 to 1.0 s played at 1.25x (now 0.8 s). Cut 92.87 s. Stills + 5 s draft sent, waiting for go.
- v4: camera move at 1.5x (0.67 s, v3 was 1.25x). Cut 92.73 s. Low-res preview on the timeline page; note marked done.
- v5 (7 timeline notes, 2026-12-22): his assets on their lines, see BEATS in work/overlays.py. Split layout (asset raw on top
  760 px, him below), hard cuts; orange T-shirt guy full screen from "gaining" so the opening camera move stays; caption and
  Hard Aesthetics logo cropped off the meal photo; Doraemon head (cut from his picture) on a Codex fat statue. Stills sent.
- v5 render: guy at the table starts earlier, on "more than 1 kg of weight every month" (29.23 to 33.67); DM panel has square
  corners (reel-32 rule). Stills approved. Low-res preview on the timeline page, all 7 notes marked done.
- v6 ("the assets appear and disappear too quickly"): orange + DM 1.93 to 4.60, GTA to 7.50, shake 9.17 to 12.07, Greek god to
  14.43, Doraemon to 16.93 (2.4 to 2.9 s each, were 1.0 to 2.2). Table and mukbang clips unchanged (4.4 and 4.0 s).
- v7 (8 timeline notes + 4 gym clips, 2 photos): plan approved, stills sent. HDR on his body only (work/broll.py); cloud "I'm bulking bro"
  on the table guy; machine clip 52.0; selfie with tape 62.7, week 2/3/4 bellies (Codex) from 66.3; press 73.5; red tee photo
  78.9; side flex 88.9 to the end (front pose dropped: he is on his phone and a man crosses). Raw clips: ask him again if lost
  (VID_20261219_175756, VID20261211132126, VID20261211131403 spare, VID20261128194612 = raw/gym1..4.mp4).
- v7 stills, note: "HDR is not on my face at all, the skin looks different from my arm" (red tee photo). Face, hair and beard now get half
  the HDR strength (FACE = 0.5 in work/broll.py), in every HDR shot; soft edge at the neck.
- v7 rendered low-res (go given on the stills): machine 52.03-55.87, selfie 62.70 (tape 64.70), week 2/3/4 from 66.37/68.77/71.20,
  press 73.60-77.77, red tee photo 79.00-82.27, side flex 88.93-end. Red tee uses a plain slow push: the parallax cut-out gave halos, a
  double light tube and pushed his face out of frame. Rebuild: bake_clips.py machine|press|flex, bake_photo.py, render_preview.py v7.
- v8 in progress: light Kallaway scenes (spec kw/SPEC.md, page mg/panel, strip work/kw.py, stills work/stills_v8.py). His progress photos:
  1 = reel-29 before.jpg, 2 = sent 12-22, 3 = mirror selfie. First bulk photo full screen 7.00-9.40, no HDR (GTA guy now 4.60-7.00, shake 9.40).
- v8 stills sent. Kimi wrote the page, I fixed it: real food cut-out, no line, dots or dates under the progress photos (his note: "no year or
  timeline keep it open ended"), bigger glass, "Fat" label from 59.33 and "Mostly fat" from 85.33 (they were on under 1 s), graph without weeks.
- v8 approved at the stills, low res rendered and on the timeline. Title lines now fade in top to bottom (line 2 used to pop in first). Blur in the
  strip made at a quarter size, render in 12 even chunks: 128 s down to 79 s. Next: his notes, then captions, music, SFX, full res.
- v9 note: "I want the initial text message to stay on the screen a bit longer... even when CJ arrives". DM held 0:00 to 0:07 (was 4.6), on the vest
  over CJ so his face is clear, leaves on the cut with no fade. Opening clip and still sent (`out/reel-33-v9-opening.mp4`), timeline still v8.
- v9 approved from the opening clip and put on the timeline (only frames 116 to 209 differ from v8). Next: captions stills.
- v10 (timeline note at 0.2 s: camera hook "even faster so that the viewer is not kept waiting for too long until I start speaking"): opening move at
  3x over source 0 to 1.2 s (was 1.5x over 0 to 1.0), first word at 0.44 s (was 0.91). Cut 92.27 s, everything after is 14 frames earlier. `overlays.py`,
  `kw.py` and the panel page stay on the v9 clock (`cut_plan_v9.json`, `SHIFT`). Captions must use `cut_plan.json` (new clock).
- v10 note at 0:50 (open): "The visualization that you have used here and the same one that you use in the next parts, I don't really like it. I want
  you to suggest ways so that it is easier for the viewer to understand first, and then I will choose". Six mockups sent, A1 to A3 for 0:48 and
  B1 to B3 for 0:55 (`mg/options/`, `work/stills_options.py`). Waiting for his pick.
- All six options (A1 to B3) rejected ("most stupid thing"). He is thinking about his own idea: wait for it, build nothing until then.
- v11 in progress, his idea for the first part: two glasses, small surplus stops at "What muscles need", huge surplus leaks. On screen 45.90 to 51.57
  (5.67 s, was 3.5), finished at about 49.1 and holds 2.4 s. Code photos `assets/glass/` (Codex), `work/glasses.py`, own matte clip `work/matte/g/`
  (`hair_matte.py` with arguments), strip follows his head. Section clip sent. The training part (0:55, still the old glass) waits for his explanation.
- Two glasses approved ("this is good"). His brief for the training part (0:55): the surplus has two ways to go; train hard = muscle, don't = stored as fat.
  Four options as stills, two moments each (`work/fork_options.py`, `mg/options/fork.html`, photos `assets/fork/`, Codex): 1 pipe with a valve into two glass bodies,
  2 two big glass bodies, 3 two doors, 4 pipe into his own photos. Waiting for his pick. For the build: move the funnel a little lower, it touches the title.
- He picked option 4 ("option 4 Also do captions"). `work/fork.py`: funnel lower, the valve turns at 58.6, Fat side holds 2.4 s. Captions for the whole reel
  (`work/captions.py`), Roman Hinglish as spoken, none while he reads the DM. Sent: 17 s clip (45.0 to 62.3) and all caption stills. Waiting for his go for v11.
- His note on the clip: the Fat side of the pipe shows the orange T-shirt guy from the opening, not his own bulk photo (`FAT` in `work/fork.py`).
- "yes, render low res and put it on the timeline" (v11). Then, before it went up: soundtrack = the reel-35 instrumental (Life Is Good), beats timed to the edit, pauses
  before his big lines and the beat dropping as he says them (`work/mix.py`: 12 blocks, each starts a song bar on its word, music stops 0.6 to 1.7 s before, voice 10 to 12 dB
  over music). And the bulking series band on top, "this is day 79" (`work/band.py`: memes and photos move down 200 px under it, light graphics shrink to 92.5 %).
- v11 on the timeline. "no captions in the start?": captions added over the DM read as well, "Bro, I just end up" beside the mic, the rest on the orange guy shot. Stills sent, waiting for his go.
- v12 (his words): "The captions, can be in the middle. It's fine if it appears on my face, I don't mind. directly render the low resolution version, and update the timeline.
  You don't have to send me the stills". Opening captions (0:00 to 0:04) dead centre, y 1060. Only that piece was rendered again (`render_preview.py v12 0`). On the timeline.
- v12 approved: "yes, render the full quality version. wait for the thumbnail. Then draft the caption using previous reel as reference for the template." Full-size final from
  near-lossless parts (`make_base.py`, `final.sh`, `render_final.py`). His thumbnail saved as `assets/cover.jpg`. Post caption drafted in `caption.txt` (r32 / r35 layout). Not scheduled: he gives the time.
- **Final** (`out/reel-33-final.mp4`, 92.27 s, 27.5 MB, -14 LUFS). "caption is good, after the final render is ready I schedule for tomorrow 12:00 PM": scheduled with HyperProfile for
  Thu 24 Dec 2026, 12:00 PM India time, with his cover and `caption.txt` (id 3daf925b-6033-4710-8a04-bd1cf4311048).
- **5 trial reel versions** (his prompt, 2026-12-27, replaces the earlier plans): same script, cuts, fonts, captions and picture ideas; new pictures, places, colour and speed. All in `versions/`, the original edit is untouched.
  V2 first (`79_V2_1.10x`, orange, him on top), then his yes, then V1, V3, V4, V5. Build: `versions/work/v2.py` (scenes), `kit.py`, `caps.py`, `liquid.py`; `bake.py` (whole gym clips), `stills.py`, `check_crop.py`, `render.py`, `verify.py`.
  Needs `work/final/base.mp4` and `work/audio/mix.wav` from the original build. Press clip = gym3, because the phone cut his arm off in gym2.
- V2 sent (`79_V2_1.10x.mp4`, 83.87 s, 1080x1920). Checked: words, day bar on all 2516 frames, crops, voice pitch, loudness, end. Waiting for his yes before V1, V3, V4, V5.
- V2 approved: "yes, make V1, V3, V4 and V5". One engine for the four (`versions/work/vx.py`), one small file each (`v1.py`, `v3.py`, `v4.py`, `v5.py`) with its places, colour, looks and clips. New Codex pictures in
  `versions/gen/v1, v3, v4, v5` (`make_pics.py`): food, both statues, two glasses, pipe. V5: him in a yellow-lined window (not cut out: the phone cuts his shoulder at the picture edge), light opening, pictures full screen.
- V1, V3, V4, V5 sent (92.27, 97.13, 80.23, 102.53 s). Checked on the finished files: words, word timing (within 26 ms), day bar on every frame, no black frames, both sides of every scene change (`look.py`), crops, loudness -14 LUFS.
  Not checked: listening by ear. Nothing posted or scheduled. Waiting for his notes.
- "Now that the final render is created, all I want you to do is schedule the trial reels." Scheduled with HyperProfile, `--trial manual`, 9:00 AM India time: V2 30 Dec 2026, V4 1 Jan, V3 3 Jan, V5 5 Jan, V1 7 Jan 2027.
  His captions word for word (`versions/captions/`), covers from the first 3 seconds (`versions/covers/`; V4's message is 65 px higher on the cover only, `cover4.py`). Covers checked in the 3:4 grid crop: a split frame cut his face at the eyes, so V1, V3, V4 use the opening.
