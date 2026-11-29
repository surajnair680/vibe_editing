# reel-18 in After Effects

`reel-18.aep` is a normal After Effects project built by a script from the same data as the delivered reel.
Every element is its own layer, so you can change anything by hand.

## Rebuild it (from `projects/reel-18`, After Effects open)
```bash
python3 ae/export_ae.py
osascript -e 'tell application "Adobe After Effects 2027" to DoScriptFile "'"$PWD"'/ae/build_reel18.jsx"'
```
`export_ae.py` bakes the stills into `ae/assets/` and writes `ae/build_reel18.jsx` (data + `build_lib.jsx`).
The script closes only its own earlier unsaved build or an untitled project with nothing but empty folders; any other
open project makes it stop (see `ae/build_log.txt`). Add `CHECK=0.5,21,41.5` to save test frames to `ae/check/`, then
`python3 ae/compare.py` compares them with the Python compositor. Needs After Effects' setting
"Allow Scripts To Write Files And Access Network" (already on here).

## What is in it
- **AFTER (reel-18):** the styled reel, 1080x1920, 30 fps, 63.6 s.
  - Clip layers: one per piece and punch-in (26), the 9:16 crop as anchor point and scale, voice from the clip audio
    with 12 ms fades at each cut, plus a frame hold for the fade out.
  - `Grade (warm look)`: adjustment layer (Brightness & Contrast 22, Levels per channel). Fitted to the Python
    grade, about 1 level of 255 off on average.
  - `Vignette` and `Lower third shade`: baked stills you can fade or turn off.
  - Captions: one text layer per word (100), each sliding in from the right with an eased fade, timed to the spoken
    word. Gold words are Bodoni 72 Book Italic with a stroke, a `Gold gradient` (Gradient Ramp + Set Matte),
    `Warm glow` and `Dark shadow`. White words are Helvetica Neue with a `Soft shadow`.
  - Six card precomps (`Cards (precomps)` folder): background still (halftone, gold wash or dark grade baked in) with
    a 100 to 105 % push, the gold cards' `Light sweep`, their word layers, and the original Codex image switched off.
  - Music layer with the ducking as Audio Levels keyframes, one layer per sound effect, `Fade to black`.
- **BEFORE (raw cut):** the raw crop in black and white (Tint + Levels), audio off.
- **SHOWCASE before-after (reel-18):** orange paper, shadows, both panels with rounded-corner masks, the AFTER and
  BEFORE labels as one layer per letter, fade to black.

## Checked (2026-11-29)
Test frames match the approved reel within 1 to 2 levels on average (halftone cards differ only in which pixels the
tiny dots land on during the push). An aerender of 0 to 4.5 s matched frame by frame (median 1.5 levels) and its audio
matched `work/audio/mix2.wav` exactly (0 ms offset, same loudness, difference at -59 dB).

Changes made in After Effects do not flow back into the Python pipeline.
