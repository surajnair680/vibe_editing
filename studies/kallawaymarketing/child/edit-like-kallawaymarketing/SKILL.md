---
name: edit-like-kallawaymarketing
description: Edit a talking-head reel in the kallawaymarketing style - a top title with one serif or red-box accent, one graphic in the middle, a one-word caption at y 1285, and the speaker in a rounded strip at the bottom with the cut-out head popping out of it, cut with full-screen talking-head beats (67 % graphics, 29 % full screen, a change every 0.5 to 1 s). Use when the user says "Kallaway style", "edit like kallawaymarketing", "split layout with my head popping out", or wants an education reel where every line gets a matching visual (frameworks, steps, scripts, tools, charts).
---

# Edit like kallawaymarketing
Made by the `style-to-skill` parent skill from 20 reels (17 house style, 707 scenes; study in
`studies/kallawaymarketing/`: notes.md, measure.md, layout maps). Every rule below comes from a measured number or a
frame. Big idea: every visual does a storytelling job; nothing is decoration.

## House rules
vibe_editing workflow (CLAUDE.md): `projects/<name>/`, Scribe words, stills before any render, Openverse sound,
lessons logged. Graphics are `window.seek` pages built with this kit; `kit/compose.py` adds the speaker, the pop-out
and the captions from `kit/style.json`. On-screen words: simple, short, no em dashes. Never use the creator's footage,
logos or brand in the user's reel.

## Files
| file | read it when |
|---|---|
| `references/scene-types.md` | always: 23 scene types, design, motion, when and why |
| `references/frames/` | real examples per type; `00-hires-measured/` full-size measured frames |
| `rules/layout.md` | zones, the speaker window, pop-out, themes, safe zones, time shares |
| `rules/design.md` | fonts, sizes, colours, title treatments, shapes |
| `rules/animation.md` | timings, easing, camera, never-do list |
| `rules/pacing.md` | measured pacing, the skeleton, which scene for which line |
| `rules/sound.md` | cue sheet |
| `kit/` | `stage.js` + `base.css` (base kit), `style.css` (this look), `style.json` (compositor), `compose.py`, `new_page.sh`, `example/` (4 tested scenes + side-by-side checks) |

## Workflow
1. **Inputs.** Transcribe with Scribe, cut the talking head (silences, retakes) so the cut and `words_cut.json` share
   one timeline. Report framing: 16:9 (best, like the reference) or 9:16.
2. **Planning table (wait for approval).** One row per line: `time | words | layout (split/full/broll) | scene type |
   what is on screen | reference frame`. Follow the skeleton and "which scene for which line" in `rules/pacing.md`.
3. **Assets.** Real screenshots, thumbnails, numbers with sources. Never fake a screenshot or a number.
4. **Panel page.** `sh <this skill>/kit/new_page.sh projects/<name>/mg/panel`, one `<section class="scene dark|light|cream">`
   per SPLIT stretch, every `data-in` on a word start. Keep y 1250 down clear (caption + speaker). Check frames with
   `?t=4.5&guides=1`, render with `node tools/seek_render.mjs` (or headless Chrome stills on a Mac without Node).
5. **Matte.** `vibe/matte.py` (u2net / birefnet) or Apple Vision person segmentation on a Mac. Check the cap and hair edge.
6. **plan.json** (format in `compose.py`): speaker, matte, panel, words, accent words, segments. 9:16 footage: the
   style's `scale_tall` 0.7 fills the strip sides with a blurred copy.
7. **Stills first:** `python3 <kit>/compose.py plan.json --every 2.5 --sheet out/sheet.jpg --dir out/stills`; check them
   yourself, send, wait for "go".
8. **Render**, then **sound** (`rules/sound.md`), then **export and log** (CLAUDE.md).

## Quick rules
- Title at the top, max ~7 words, ONE accent (serif word, red underline, red box line, or one huge word).
- One graphic, centred. One red focus at a time.
- Caption: one word, Inter Bold ~54 px, y 1285 in SPLIT, ~1240 in FULL; framework name and CTA keyword in serif.
- Speaker window x 70-1010, top y 1414, radius ~28; cut-out head 40-60 px above it.
- Dark dotted ground for frameworks; light grid ground for proof, tools, examples and the CTA.
- Name the framework in FULL with a serif caption by 5 s. Tracker back before every step.
- Hard cuts only; no bounce, spin, glitch, confetti.

## Filming tips
16:9 at a desk, chest-up, space above the head (like the reference); a tidy dark background with one or two practical
lights; keep the cap or hair edge clear of busy background for a clean matte.

## Fitness examples
Tracker: "The 3-Step Fat Loss *Method*" rows, or a red 3D dumbbell rack as the hero object. Script doc -> workout
card (red = main lift, yellow = accessory, green = finisher). Graph: strength up week by week, hunger gauge.
Device: a training log app or progress photos. Brain: cravings, motivation. Metaphor: a car on empty for low energy.
