# reel-30 brief: Porsche Taycan 4S cinematic reel

- Footage: 32 iPhone clips in ~/Downloads/taycan (18 vertical 1080x1920, 14 horizontal 1920x1080, mostly 60 fps).
- Reference: Pinterest pin 912190099541432161 (refs/ref.mp4, refs/ref_sheet.jpg). 11.8 s, 9 locked-off shots,
  hard cuts, bookended by the same wide shot. "Move like it", not an exact match.
- Frame: 9:16, about 14 s, 30 fps output (60 fps sources give half-speed slow motion).
- Horizontal clips: stacked as 3 horizontal strips in the vertical frame (his idea), for one or two beats.
- Number plate (MH01EN6390): blurred everywhere it shows.
- No people in the background: crop them out.
- Grade: full premium look (clean whites, deep blacks, fluorescent green removed, red/magenta accents kept).
- After Effects project: NO (he cancelled it after the final, 2026-12-19).
- Music: NONE (his call, 2026-12-19). Sound = moderate real SFX + a low electric hum / garage room tone, so it never feels silent.
- Title: one clean "TAYCAN 4S" at the end.

## Beat sheet v1 (no music; cuts keep a steady 0.79 s pulse, 2 pulses per shot like the reference's 1.2 to 1.6 s holds)
| # | edit time | source (clip, in-out) | speed | picture | tool | audio |
|---|---|---|---|---|---|---|
| 1 | 0.00-2.36 | 4045 1.60-2.78 | 0.5x | front, headlights on, TIGHT and car centred (zoom 1.22 -> 1.30 on the car, his note), plate blurred by colour track (work/hook/hook_frame.py) | vidstab + grade | room tone, soft riser |
| 2 | 2.36-3.93 | 4031 1.50-2.29 | 0.5x | wheel + red caliper | vidstab | low impact |
| 3 | 3.93-5.51 | 4034 11.70-12.49 | 0.5x | rear light bar, zoomed to lose the person at top | vidstab, crop | swish |
| 4 | 5.51-7.08 | 4041 2.50-3.29 | 0.5x | front 3/4 wide | vidstab, plate blur | |
| 5 | 7.08-9.44 | stack: 4020 3.0 / 4023 1.5 / 4022 5.0 | 1x | 3 strips land on 7.08, 7.47, 7.87 | stack compositor | 3 soft clicks |
| 6 | 9.44-11.01 | 4046 1.00-2.57 | 1x | Taycan 4S door sill | grade | swish |
| 7 | 11.01-12.59 | 4029 3.40-4.97 | 1x | camera glides onto the bonnet crest | vidstab | glint shimmer |
| 8 | 12.59-14.16 | 4040 2.20-2.99 | 0.5x | rises from wheel to headlight | vidstab | |
| 9 | 14.16-17.30 | 4043 0.50-3.64 | 1x | wide bookend, "TAYCAN 4S" fades in | title, plate blur | soft hit, hum fades out |

- Auto Express signage: blurred (his note, 2026-12-19), red-region blur in work/build_cut.py `blur_sign`.
- Rough cut v1: work/build_cut.py -> out/rough_v1_master.mp4 (17.3 s, 519 frames).

## Style v1
- Grade: work/style.py (per-shot WB on the white paint, blacks down, S-curve, environment saturation x0.60, strong reds x1.05, vignette 0.40, fine grain).
- Title: TAYCAN 4S, Avenir Next Demi Bold 92 px, tracking 0.42 em, y 1400, in at 14.65 s over 0.9 s (blur clears, 24 px rise).
- Sound: work/mix.py, no music; riser (reversed impact) into 2.37, thump 2.37, swish 3.93, 3 clicks on the strips, swish 11.00, glint 11.75, whoosh 14.17, soft tone 14.95; code-made hum bed; about -21 LUFS.

## v2 (his notes 2026-12-19)
- Sound: ONLY the car sound (hum bed, made louder in the 220 Hz to 1.3 kHz range so phones play it); every other effect removed.
- Slower: 60 fps shots 0.5x -> 0.4x, 1x shots -> 0.6x, stack strips 0.5 to 0.75x, via minterpolate (motion-compensated). Length 17.3 -> 21.4 s.

## Final (approved 2026-12-19)
- v3 = v2 with no black flash at the stack cut (8.87 s). Rendered WITHOUT sound (his call). out/reel-30-final.mp4 (crf 17), out/reel-30-final-1file.mp4 (crf 19). 642 frames, no black frames.

## Alt version (his request, 2026-12-19)
- Signs visible, plate blurred, cleaner: `NOSIGN=1 python3 work/build_cut.py` then `STYLE_V=v2nosign CLEAN=1 python3 work/style.py` -> out/reel-30-final-signs-visible.mp4 (crf 17, 20 MiB, silent). CLEAN = no added grain, hqdn3d 2.5/3/5/5, sharpen 0.15 (noise 1.15 -> 0.36).
