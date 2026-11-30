---
name: ae-export
description: Hand a finished edit over as an After Effects project (.aep) where every element is its own editable layer (each clip piece and punch-in, each caption word with its keyframes, cards as precomps, grade as an adjustment layer, music with ducking keyframes, each sound effect), built by script from the edit's own data and checked frame by frame against the delivered video. Use when the user asks for an "aep", "After Effects file", "After Effects project", "open it in After Effects", "edit it myself in AE", "project file I can tweak", "control every layer", or when a video is approved as final (the house rule offers it for every video). Works on the local Mac with After Effects installed; cloud sessions send a bundle he runs in After Effects.
---

# After Effects export

Tool: `tools/ae_export/` (read its `README.md` first: helpers, manifest, checks, cloud bundles, gotchas).
Reference build: reel-18 (`projects/reel-18/ae/make_manifest.py`, `compare.py`, `README.md`), the first video done
this way (2026-11-29), matched within 1 to 2 levels of 255 and identical audio.

## Steps
1. **When:** after the final is approved (or whenever he asks). Say in one line what he'll get and that changes made
   in After Effects don't come back into the code pipeline.
2. **Where it runs:** check `ls -d "/Applications/Adobe After Effects "*`. With After Effects (his Mac): build directly.
   Without (cloud): bundle with `collect="small"`, zip, send; tell him the raw files to drop into `media/` and to run
   `build.jsx` from File > Scripts > Run Script File.
3. **Before running on his Mac:** check the open project (a tiny `DoScript` that writes `app.project.file` and
   `app.project.dirty` to a file). The builder refuses to touch his unsaved work, but tell him first if a real
   project is open.
4. **Write `projects/<name>/ae/make_manifest.py`** from the video's own source of truth (never retype times):
   - one `ae.clip` per cut piece, split again at every punch-in so each framing is its own layer;
   - one `ae.word` per caption word with the same layout maths and timings as the video's caption code
     (reel-18 `block_words` shows how to turn a sprite compositor's geometry into baseline positions);
   - cards and inserts as precomps, the grade as an adjustment layer, code-only looks as baked stills
     (`ae/assets/`), music with `ae.thin_db` ducking keys, every SFX at its peak time, the end fade;
   - name every layer in plain words ("Clip p2 13.75-17.55 punch-in 1.14", "Gold gradient", "Music: ... ducked")
     and add a marker per spoken line.
   - Browser-made segments (Vox, Lemo, voxel, motion-effects pages) go in as rendered clip layers.
5. **Check, then tell him:** `CHECK=...` frames vs the video's own frames (`compare.py`), an `ae.aerender` of a short
   range compared frame by frame, audio cross-correlated with the master (0 ms, same loudness). Fit any code grade
   (Brightness & Contrast + Levels) on frames. Send a side-by-side still (approved | After Effects).
6. **Git:** commit `make_manifest.py`, `compare.py`, the project `ae/README.md`; ignore `ae/assets/`, `ae/check/`,
   `ae/*.aep`, `ae/build.jsx`, `ae/manifest.json`, `ae/build_log.txt`, `ae/Auto-Save/`, `ae/*Logs/`.
7. **Lessons:** anything new (an effect mapping, a gotcha) goes into `tools/ae_export/README.md` and
   `docs/playbook/lessons-learned.md` the same day.

## Telling him how to look at it
Project panel > Comps > the main comp (spacebar plays; the first pass builds the preview). Select a layer and press U
for its keyframes. Cards are in "Cards (precomps)". Toggle the grade layer's eye to see the raw footage.
