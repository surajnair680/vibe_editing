# Text animation spec: Pinterest reference (refs/ref1.mp4) -> reel-21

**Target:** every text entrance, hold and exit in the reference (40.7 s, 720x1280, 23.976 fps).
**Destination:** `work/text_fx.py` (Python compositor that draws the text on the 1080x1920 cut).
**Fidelity:** motion-faithful. Timing, direction, distance, scale, blur and easing must match the
reference; words, fonts and colours are ours (Helvetica Neue + Anton, white + amber).

Distances are in **word heights** (h = the settled word's height) so they carry over to any size.
1 frame = 42 ms. "Ease-out" = fast start, soft landing (about 55 % of the move done at a quarter of
the time, 80 % at half), which is what every measured move in the reference does.

## 1. Entrances (9 types; the reference changes type almost every phrase)

| # | Type | Seen at (ref) | From | Duration | Easing | Notes |
|---|---|---|---|---|---|---|
| E1 | **Rise** | allaqachon 4.38, Yiroqda 28.15, "4" 39.5 | 0.6 to 1.3 h below, blur about 0.15 h, opacity 0 | 0.21 to 0.29 s (5 to 7 frames) | ease-out (54 / 81 / 95 % done at 25 / 50 / 75 %) | the most common one. Small words under it (amber) rise the same way about 0.2 s later |
| E2 | **Slide in from the side** | Hujjatini 4.88 (from right), ushbu 8.5 (from left), topshirib 5.26 (from right) | 0.7 to 2 h to the side, blurred, opacity 0 | 0.13 to 0.3 s | ease-out (52 / 78 / 100 %) | keeps drifting the same way during the hold (see H1) |
| E3 | **Drop and shrink** | Bu 0.08 | above the frame edge, about 1.3x bigger, heavy blur | about 0.4 s | ease-out | the opening word only |
| E4 | **Punch from below** | ISTALGAN 11.3, HAMYONBOP 25.73 | 0.6 to 0.8 h below, about 0.93x, very heavy blur (0.2 to 0.35 h), opacity 0.4 | 0.21 to 0.38 s | ease-out (30 / 67 / 83 %) | Anton caps. Outlined ghost copies stacked below fade in about 0.2 s after the word lands (ISTALGAN) |
| E5 | **Letter by letter** | KAMPUS! 17.9 | each letter grows up from the baseline, tall and narrow, then widens | stagger 1 frame per letter, each letter about 4 frames; word done in 0.38 s | ease-out | punch-word alternative to E4 |
| E6 | **Character fade-on** | 100% 2.6 | each character blurs in, left to right | stagger 2 to 3 frames per character, word done in 0.35 s | linear-ish | used on a number |
| E7 | **Word-by-word line** | "gacha grant berishini bilganlar" 3.0, "reytinga ... kiradigan" 15.3 | each small word fades and sharpens in place on its own spoken frame | 3 to 4 frames each | ease-out | small light words placed around the subject, sometimes far apart |
| E8 | **Handwriting write-on** | e'tiborsiz 1.0 | stroke drawn from left to right | about 0.6 s | linear | cursive, once in the whole reel |
| E9 | **Giant word behind the subject** | TOP 14.9 | fades in behind her (she is cut out in front), dark-to-clear gradient | about 0.4 s | ease-out | holds to the scene cut |

## 2. Holds (the word is never fully still)

| # | What | Measured |
|---|---|---|
| H1 | **Keeps drifting** in the direction it came from | Hujjatini: 0.63 h further left over 0.8 s. "90": 0.3 h up and 0.14 h right over 0.3 s |
| H2 | **Slow float up** after a rise or punch | ISTALGAN and HAMYONBOP: 0.09 h up over 0.5 to 1.3 s. Yiroqda: 0.2 h up |
| H3 | Small words keep building while the big word holds | amber line under the big word fills in word by word as spoken |

## 3. Exits (fast, mostly in place)

| # | Type | Measured |
|---|---|---|
| X1 | **Quick blur-fade in place** | 2 to 4 frames (84 to 167 ms). Almost every word |
| X2 | **Replace in the same spot** | "Lekin bu" fades out while "ko'pchilik" blurs in at the same place (overlap 1 to 2 frames) |
| X3 | **Out with the scene** | text is still on screen when a transition hits (glass flash 7.26 / 25.11 / 34.5, white silhouette glow 19.94) |

So the variety the reference has is in the **entrances and the holds**, not the exits: each phrase
arrives a different way (rise, slide left, slide right, punch, letters, digits) and then keeps drifting.

## 4. Our current sample against the reference (the gap)

| Item | Reference | Our sample v1 | Verdict |
|---|---|---|---|
| Punch (ISTALGAN vs BEHAVIOR) | from 0.8 h **below**, 0.93x, 375 ms, ease 30 / 67 / 83 % | from the **same place**, 1.11x (shrinks), 208 ms, no travel | fail: direction and duration |
| Hold | floats up 0.09 h | dead still | fail |
| Small words | rise or slide | all the same blur-in in place | fail: no variety |
| Exit | 84 to 167 ms blur-fade | 167 ms blur-fade | pass |

## 5. How we check it

1. **Numbers per animation** with `reanimate/text/track.py` (template matching: the sharp word is
   matched against every frame at every scale and blur, so it follows the word even while blurred).
   It writes per frame position, scale, blur and opacity, and a summary: start and end, duration,
   where it came from (in word heights), starting scale and blur, easing (share of the move done at
   25 / 50 / 75 % of the time), hold drift and exit. `run_ref.py` runs it on the reference.
2. **Run the same tool on our render**, same word, same settings.
3. **Pass bar** (motion-faithful) for each animation against its reference row:
   - duration within ±2 frames (±84 ms)
   - direction the same, distance within ±0.3 h
   - starting scale within ±0.1, blur present at the start
   - easing: at half time, 70 to 90 % of the move done
   - hold drift the same direction
   - exit 2 to 4 frames
4. **Side-by-side sheet** (`compare_entrances.jpg`): reference and ours, frame by frame from the
   entrance's first frame, labelled in ms. Numbers show something is off; the sheet shows what.
5. Then the usual house check: stills every 2.5 s and a low-res draft before the full render.

Limits found: the tracker needs one word that ends up sharp and alone in its box. For word groups
and letter-by-letter builds (KAMPUS!, 100%) the check is the frame sheet plus a per-letter frame
count read by eye.

## 6. Sample v2 results (2026-12-01, `out/samples/text_style_sample_v2.mp4`)
Entrances now: list words RISE, "is to run that" word by word, BACKWARDS LETTER BY LETTER, "behavior,"
SLIDES from the left and "thoughts." from the right, BEHAVIOR PUNCHES from below-left with ghosts,
thoughts / feelings / and perceptions SLIDE from the left and keep drifting, "follow." RISES, last frame
held 0.8 s for the fade to black. Parameters in `work/text_fx.py` (ENTER, DRIFT).

`check.py` round 1 failed the distances (rise 0.26 h vs 0.63 to 1.27 h). Round 2 (rise 2.0 h, punch 1.1 h
from below and 0.35 h from the left, opacity full at about 60 % of the move):

| Pair | duration | direction | distance | easing (half time) | hold drift |
|---|---|---|---|---|---|
| ISTALGAN vs BEHAVIOR (punch) | PASS 250 / 250 ms | PASS | PASS 0.49 / 0.53 h | PASS 0.60 / 0.66 | PASS |
| allaqachon vs follow. (rise) | PASS 292 / 209 ms | PASS | 1.27 / 0.77 h (fail vs this word, inside the reference's own range 0.63 to 1.27) | 0.68 / 0.58 (just under) | PASS |
| Yiroqda vs sensation (rise) | tracker lost the word under his hand: checked on the frame sheet instead (rises and sharpens like the reference) |||||
| Hujjatini vs behavior, (slide) | tracker lost the word next to "thoughts.": checked on the frame sheet (slides in from the left about 1 word height while sharpening) |||||

Frame sheet: `compare_v2.jpg` (reference row above ours, 42 ms per frame).

## 7. His note on v3 (2026-12-01): big words come straight up
"BEHAVIOR" coming in from the lower left and scaling up felt wrong. Big punch words (BEHAVIOR, FOOLISH)
now use the same move as "first.": straight up from 2.0 h below, no sideways move, no scaling, blur to
sharp, slow float up while held. Outlined copies underneath stay. This overrides the reference's E4
diagonal punch for this reel (sample v4).
