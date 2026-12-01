# After Effects export (shared tool)

Turns any finished edit into a normal After Effects project (`.aep`) where every element is its own layer, so the
user can keep editing by hand. A `.aep` can't be written directly (closed binary format): the tool writes an
ExtendScript, After Effects runs it, and it builds and saves the project.

Files: `ae.py` (helpers + bundle writer + runner), `build_lib.jsx` (the builder inside After Effects), `example.py`
(smallest end-to-end test). First used and checked on reel-18: `projects/reel-18/ae/make_manifest.py` is the
reference for a full edit (clips with punch-ins, word-by-word captions, card precomps, ducked music, showcase layout).

## How a video uses it
1. Write `projects/<name>/ae/make_manifest.py` that reads the video's own data (cut list, word timings, cards, SFX
   list, mix numbers) and describes the layers with the helpers:
   - `ae.clip(file, src_in, edit_in, edit_out, anchor=, position=, scale=, audio_db=, fade_in=0.012, fade_out=0.012)`
     one piece of footage; a 9:16 crop is anchor = crop centre in the source, position = frame centre, scale = 1080/crop_w.
   - `ae.hold(file, src_t, a, b)` frozen frame; `ae.image(png)`; `ae.audio(file, start, db= or db_keys=)`;
     `ae.solid(name)`; `ae.adjustment(name, [effects])`; `ae.precomp(comp_id, start=)`.
   - `ae.word(text, postscript_font, size, x, base, tin, tend)` one caption word: (x, base) = left end of the baseline,
     eased slide in from the right and out to the left (the house caption motion). Fonts by PostScript name
     (Bodoni 72 Book Italic = `BodoniSvtyTwoITCTT-BookIta`, Bold = `BodoniSvtyTwoITCTT-Bold`, `HelveticaNeue-Medium`,
     `HelveticaNeue-Bold`); the log reports any font After Effects doesn't have.
   - Outline-only text (ghost copies, reel-21): a text layer with `fill=None` (JSON null) and a `stroke`.
- Looks: `ae.drop_shadow`, `ae.gradient_fill` (gold text), `ae.effect(matchName, name, {prop: value})` for any
     effect, `ae.rounded_mask`, `blend="add"`, `ae.keys([[t, v], ...], "linear"|"bezier"|"hold")`,
     `ae.ease_out(t0, t1, v0, v1)` (exact cubic ease-out), `ae.thin_db(times, dB)` (ducking curve to few keyframes).
   - Anything only code can draw (halftone, paper, grain, vignette, a browser-rendered Vox/Lemo/voxel segment) goes in
     as a baked still or rendered clip layer: `ae.rgba_png` for flat colour + alpha maps.
2. Comps go in `m["comps"]` with their layers bottom to top; a precomp must be listed before the comp that uses it.
   `c["markers"] = [[t, "text"], ...]` adds comp markers (one per spoken line helps the user navigate).
3. `ae.write_bundle(m, "projects/<name>/ae")`, then `ae.run(...)` builds it in the newest After Effects installed and
   returns the log. Set `m["check"] = dict(times=[...], comps=[...])` to also save test frames to `ae/check/`.

## Checking it (always)
- Compare check frames with the video's own frames at the same times (reel-18: `projects/reel-18/ae/compare.py`;
  mean difference about 1 to 2 levels of 255 is a match).
- `ae.aerender(aep, comp_name, out.mov, start_frame, end_frame)` renders a short range with After Effects' renderer:
  compare every frame, and cross-correlate the audio with the master mix (expect 0 ms and the same loudness).
- Grades made in code (LUTs) have no scriptable equivalent: rebuild with Brightness & Contrast + Levels (Individual
  Controls), then fit the numbers on frames (reel-18: contrast 22, master black 0.012, about 1 level off).

## Cloud sessions (no After Effects)
`ae.write_bundle(m, folder, collect="small")` copies stills, audio and small clips into `<folder>/media/` with
relative paths; raw footage over 25 MB is listed in `MEDIA_NEEDED.txt` and becomes stand-in layers. Zip the folder and
send it (SendUserFile, under 30 MiB). On the Mac: unzip, put the raw files in `media/` (or relink the stand-ins later
with File > Replace Footage > File), then in After Effects File > Scripts > Run Script File > `build.jsx`.
`collect=True` copies everything (for moving a bundle between Macs).

## Safety and gotchas
- **Frame rates always match (his rule, 2026-12-01):** every comp is built at the edit's own frame rate (the manifest's
  `fps` = the delivered video's rate, never a round 30), and the builder sets both preview shortcuts' Frame Rate to
  Auto (`previewFollowsComp()` in build_lib.jsx), so the preview plays at the comp's rate. The log prints each comp's
  rate. When handing over, say the comp's frame rate in one line.
- **"Chipmunk" voice in the After Effects preview (reel-21):** the Preview panel remembers a fixed Frame Rate per
  shortcut (Spacebar and Shift+Spacebar each have their own). Left at 30 from a 29.97 reel, a 23.976 comp plays
  25 % fast with the audio sped up. Renders are unaffected. Tell him when handing over a project whose frame rate
  differs from the last one: Window > Preview > Shortcut: Spacebar > Frame Rate: Auto. Check it in
  `~/Library/Preferences/Adobe/After Effects/<ver>/... Prefs.txt`, section "Unified Preview Options Spacebar"
  (written when After Effects quits).
- The script replaces only its own earlier build, the target `.aep`, or an untitled project holding nothing but empty
  folders. Any other open project makes it stop with "ABORT" in `build_log.txt`: ask the user to save or close it.
- Needs Settings > Scripting & Expressions > "Allow Scripts To Write Files And Access Network" (on, on this Mac).
- If After Effects shows a dialog, `osascript` waits until it's closed (seen once: a 10 minute stall).
- Text layer positions are 3D (handled); effect values: Levels 0..1, Drop Shadow opacity 0..255 (handled in helpers);
  `Set Matte` to its own layer uses `"$self"`.
- After Effects writes `Auto-Save/` and `<name>.aep Logs/` next to the project: keep them out of git.
- Changes made in After Effects don't flow back into the Python pipeline.
- **Frame-exact footage (reel-20):** After Effects reads 29.97 clips at exactly 29.97 while 30000/1001 maths drifts, and a
  layer start that is not a whole number of frames rounds either way (piece 1 and the last piece came out a frame late).
  Work in whole source frames and aim at the middle of the frame: `src_in = (frame - offset_frames + 0.4) / fps`.
  Verify with `aerender` of the whole comp against the video (k-1, k, k+1 per piece), not only the check stills (those
  round the time down to a frame and can look a frame off when nothing is).
- **Layer starts round toward zero (reel-21):** After Effects drops the fraction of a layer's start frame. reel-20's
  +0.4 aim only works for layers that start before 0 (-142.4 -> -142); a piece that starts after 0 came out a frame
  ahead (408.6 -> 408). Aim 0.4 frame away from zero: `start = S + 0.4 if S >= 0 else S - 0.4` (S = whole start frame).
- **A held last frame starts at the clip's exact end** (the clip's whole-frame out point), not at the edit's rounded
  end time, or one black frame shows between them (reel-21).
- **Mono voice level (reel-21):** a mix made in code that reads a mono WAV through ffmpeg as stereo puts each side at
  0.7071 (-3.01 dB), while After Effects plays a mono layer at full level on both sides: match with `db=-3.01`.
  Split the AE render's audio into voice / music / SFX gains by least squares to find which layer is off.
- **AE can't open VP9/AV1/MKV** (YouTube downloads): transcode the used range to H.264 + PCM `.mov` and keep the
  offset a whole number of frames.
- **Browser-made titles (reel-20):** measure every text node from the page itself (`projects/reel-20/mg/panel/measure.html`:
  box, baseline from canvas `fontBoundingBoxAscent`, font, colour, data-in) instead of retyping positions. Load the
  web fonts first with `document.fonts.load('400 100px "Serif"')` (quote the family: unquoted Serif is the generic
  font and loads nothing). Install the reel's fonts for After Effects (`~/Library/Fonts`), then check names with a
  tiny DoScript (Inter's static names: Inter-Bold, Inter-SemiBold, Inter-Medium).
- Ask before closing an open project of his; a saved one can be closed with `app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES)`.
