---
name: edit-like-cordia
description: Edit a talking-head reel in the cordia style - an editorial podcast-clip look where the full talking head alternates with light warm-grey paper scenes (clips in phone cards, red number circles, photo cards with name labels, retro "Video player" windows, drawn charts, numbered checklists, head stickers with white outlines), huge condensed serif caps words over the chest or behind the speaker on the punch lines, a small white 1 to 3 word caption, and fast literal B-roll bursts (median scene 0.25 s). Use when the user says "cordia style", "edit like cordia", "like the cordia reels", "paper cards and big serif words", "podcast clip edit like cordia", or wants an education / interview clip where the key words land as big editorial type and every example shows up as a card on paper.
---

# Edit like cordia

Learned from 19 cordia reels (926 scenes, 1031 s, measured frame by frame, Nov 2026; study in `studies/cordia/`,
made with the `style-to-skill` parent skill). **cordia is an editing account**: every reel is a different speaker, so
this is an editor's look that works on anyone's podcast or talking-head clip. The big idea: **the talking head carries
the reel; the punch words land as huge editorial type, and every example, list or idea becomes a card or a drawing on
paper.** A human (the user) directs what goes where; this skill supplies the look, the rules and the tools.

## Vibe editing house rules (read first)
- This skill works inside the vibe_editing workflow (CLAUDE.md): project folder `projects/<name>/`, Scribe
  transcription (`tools/transcribe_elevenlabs.py`), stills before any render, Openverse sound, lessons logged,
  timeline editor once the rough cut exists, After Effects handover (`ae-export`) when the video is final.
- Graphics are `window.seek` HTML pages (this kit) rendered with `node tools/seek_render.mjs` (or
  `tools/style_study/chrome_stills.py` on a Mac without Node). The talking head, mattes and captions are added by
  `kit/compose.py`. No Remotion.
- On-screen words: simple, short, no jargon, no em dashes.
- **His choices for this style (2026-11-29): light paper is the default theme; one fixed accent, cordia red #B4302F**
  (cordia itself changes the accent per client). Yellow glow only on dark paper.
- Never ship cordia's footage, logos or the clients' assets; `references/frames/` is for study only.

## Files
| file | read it when |
|---|---|
| `references/scene-types.md` | always: the 22 scene types (design, animation, when and why, which reels) |
| `references/frames/<nn>-<type>/` | to see real examples of a type; `00-hires-measured/` has the full-size measured frames |
| `rules/layout.md` | the layouts and their time share, exact pixel boxes, the caption line, safe zones |
| `rules/design.md` | fonts (and the ones tested), colours, shapes, textures, what never to use |
| `rules/animation.md` | entrances, camera, rhythm; where cordia and his taste clash |
| `rules/pacing.md` | measured pacing, the reel skeleton, which scene for which line |
| `rules/sound.md` | the cue sheet (house default: cordia's sound is not measured yet) |
| `rules/user-taste.md` | his taste rules for every edit-like skill (fluid motion, time to look, big images, sound levels) |
| `kit/` | `style.css` (the look), `style.json` (compose layouts), `example/index.html` (6 tested scenes), `new_page.sh`, `compose.py`, `make_seq.py` (clips in cards), `make_backgrounds.py` (the two papers), `stylepicker/`, `prompts/` |
| `assets/` | Instrument Serif + Inter + Patrick Hand (OFL), `paper-light.png`, `paper-dark.png` |

## Workflow
1. **Inputs.** The raw take(s). Transcribe with Scribe. Cut the talking head first (silences, retakes) with the
   talking-head kit, so you have `work/cut.mp4` and `work/words_cut.json` on one timeline. Report framing and where
   the head sits: this sets the caption height for the whole reel (y 1272 by default, ~980 if he sits low).
2. **Planning doc.** One row per line: `time | spoken words | layout (full / title / behind / panel / broll) | scene
   type # | what is on screen | reference frame`. Use the skeleton and the line-to-scene table in `rules/pacing.md`:
   a title on frame 1, punch words as titles over the A-roll (04), the framework on light paper with a spine that comes
   back (08 or 12), examples as proof cards (10, 11), one turn on dark paper (16 to 19), a big-word ending (05 or 06).
   Put it in `brief.md` with the cue sheet. **Show it and wait for approval.**
3. **Assets.** Per row: his clips for cards, photos for photo cards, head cut-outs for stickers (matte a frame), real
   screenshots and numbers for proof (with sources), B-roll for bursts. Ask for what you don't have; never fake a
   number. Missing: build with `.ph` placeholders now and swap later.
4. **Panel page.** `sh .claude/skills/edit-like-cordia/kit/new_page.sh projects/<name>/mg/panel`, then one
   `<section class="scene paper|ink|key">` per graphic stretch. `key` sections (pure black) are the titles that sit
   over the A-roll (`title` / `behind` layouts). Time every `data-in` to the Scribe start of its word. Copy positions
   from `kit/example/index.html` (measured). Check frames: `index.html?t=4.5` in a browser, or `seek_render.mjs --at`.
5. **Matte** (only for `behind` and head stickers): `python3 vibe/matte.py work/cut.mp4` (or
   `swift tools/style_study/mac_matte.swift` on a Mac for tests). Check the hair edge at full size.
6. **plan.json for compose.py** (format in its docstring): speaker, matte, panel, words, accent words (shown in the
   italic serif), segments with `layout` per row. Per paper scene set `caption_y` to a free gap (inside a card ~840,
   between list rows ~1232, under a title ~1560); `panel_quiet` for scenes that need no caption.
7. **Stills first.** Render the panel, then `python3 .claude/skills/edit-like-cordia/kit/compose.py plan.json --every 2.5
   --sheet out/sheet.jpg --dir out/stills`. Check every still yourself (title on the face, caption on a label, cut-off
   words, safe zones, his face visible in every physique shot). Send the sheet plus full-size frames of anything new.
   Wait for "go".
8. **Render.** `python3 .claude/skills/edit-like-cordia/kit/compose.py plan.json -o out/<name>-v1.mp4`. Notes: re-render
   only the range with `--start/--end` and splice (CLAUDE.md revision rule).
9. **Sound.** Cue sheet from `rules/sound.md`, Openverse first, peaks on frames, music from 0:00 ducked under voice.
10. **Export and log** as CLAUDE.md says (timeline page, final checks, ae-export). Add what was learned to
   `docs/playbook/lessons-learned.md`, and measure cordia's sound if not done yet (`rules/sound.md`).

## compose.py layouts (`kit/style.json`)
| layout | what |
|---|---|
| `full` | talking head fills the frame + caption at y 1272 |
| `title` | talking head + the panel's `key` section screen-blended on top (light titles on the chest); no caption |
| `behind` | as `title`, then the speaker is painted back in front from the matte (word behind his head) |
| `panel` / `panel_quiet` | the panel page (light or dark paper), with or without the caption |
| `broll` | a clip full frame (`"src"`), caption at y 1272 |
`overlay: "screen"` and `front: true` were added to the base compose for this skill (they work in any child).

## Quick rules (the ones that make it look like cordia)
- Talking head full frame, never cut out of its room; one small white bold caption of 1 to 3 words on the chest, same
  height all reel.
- Punch words: small sans lead-in + one huge condensed serif caps word (cap ~300 px) on the chest, never on the face.
- Light warm-grey grainy paper for everything that is not A-roll; one red (#B4302F) per scene, the rest greys and ink.
- Examples are real: his clips in phone cards, photos with a name label, retro windows, real view counts.
- Lists come back: a carousel of numbered cards or a #1 ____ checklist that fills in as he talks.
- Stickers of him (white outline, often B&W), torn paper labels, starbursts: editorial collage, used for a reason.
- Fast literal B-roll bursts on lists of nouns; long A-roll holds when he talks calmly.
- End on a big word over or behind him, not on a CTA unless he asks.

## Filming tips to give the user
- Film like a podcast: seated at a desk with a mic, chest-up, warm practical lights, a darker room; a second wider
  angle if possible (cordia cuts between two angles and punch-ins).
- Leave room above the head (a word behind the speaker sits in the top third) and keep the chest free of busy logos
  (titles land there).
- Shoot a few seconds of B-roll for each thing he plans to name (his gym, his food, his notes, his phone).

## For a fitness reel (examples of the types in his niche)
- Title over A-roll (04): "and it's so / SIMPLE", "that's / CONSISTENCY". Word behind speaker (06): PROTEIN / SLEEP /
  STEPS / TRAINING swapping behind him.
- Clip card carousel (08): his three key lifts as three phone cards, "THE SQUAT / THE HINGE / THE PRESS" with red 1 2 3.
- Numbered checklist (12): "#1 CALORIES #2 PROTEIN #3 TRAINING #4 SLEEP" as the reel's spine.
- Drawn chart (13): body weight line over 12 weeks, a red bar for the week it stalled; a "hunger" bar filling up.
- Photo card + name (09): his physique photo (face in frame) with a "12 WEEKS IN" style label, only with his OK.
- Head network (14): his head in the middle of client heads (with their OK) for "the people I coach".
- Metaphor (19): a fuel gauge for energy, a staircase for progressive overload.
- B-roll burst (20): oats, eggs, chicken, rice cut on each word of his meal list.
