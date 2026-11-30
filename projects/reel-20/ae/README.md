# reel-20 in After Effects

`reel-20.aep` is a normal After Effects project built by script from the same data as the delivered reel
(`out/reel-20-v4.mp4`). Every element is its own layer. Changes made in After Effects do not flow back into the code.

## Rebuild it (from `projects/reel-20`, After Effects open, nothing unsaved open)
```bash
python3 ae/make_manifest.py                                   # bakes ae/assets/, writes manifest + build.jsx, builds the .aep
CHECK=1.2,3.5,14,24.2 python3 ae/make_manifest.py && python3 ae/compare.py   # + test frames vs the video
```
Text positions come from `ae/text_measure.json`, measured from the rendered page by `mg/panel/measure.html`
(open it in headless Chrome with `--dump-dom` after any page change). Fonts: Instrument Serif and Inter must be
installed (Instrument Serif was installed to ~/Library/Fonts on 2026-11-29).

## What is in it
- **MAIN reel-20 (Start with why)**, 1080x1920, 29.97 fps, 28.95 s, one marker per caption line.
  - `Talk (9:16 crop)` precomp: 8 talk pieces from `ae/assets/talk_200s.mov` (H.264 copy of the YouTube source from
    200 s), the face-following crop as Anchor Point keyframes, Unsharp Mask, voice in the clip audio with 8 ms fades,
    last-frame hold under the fade.
  - Scene precomps (`Scenes (precomps)`): photo card (the talk precomp inside a masked card, shrink keys, name label,
    "how leaders inspire"), typed ad (one layer per letter on its typing beat, vignette), glow title (three yellow
    glow shadows on dark paper), status quo (Codex image push, vignette, grunge adjustment: Noise + Levels).
  - Stock clips: iPhone (6.30-10.15) and MacBook opening (23.25-25.20).
  - Titles: one text layer per line (or per word on the MacBook), Instrument Serif / Inter, with the soft entrance
    (opacity, 26 px rise, blur to sharp, 97 to 100 %) and a soft shadow; WHY YOU / DO IT in red #B4302F.
  - Captions: one Inter Bold 42 layer per word, fading in on its spoken time, soft drop shadow (dark ink on the card).
  - Audio: music with ducking keyframes, each sound effect baked with its low-pass and level, footsteps ambience,
    a +13.6 dB master gain on every layer.

## Checked (2026-11-29)
- aerender of the whole comp vs the delivered master: every talk piece frame-exact; paper and stock scenes 3 to 5 of
  255 mean difference, talking head about 7 (After Effects' 400 % upscale vs the video's Lanczos + sharpen).
- Audio cross-correlates at 0.2 ms. Loudness: about -19 LUFS here vs -14.5 delivered, because the delivered mix went
  through ffmpeg's dynamic loudness normalisation, which has no After Effects equivalent (raise the master or add a
  limiter on export if you need the same level).
- Not reproduced exactly: the status quo's dust specks and scratches (grain and faded blacks are there).
