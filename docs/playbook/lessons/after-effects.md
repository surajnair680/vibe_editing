# After Effects

Read when: He wants the .aep.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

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
