# Docs index

Every doc in this folder, with when to read it. Start here. When you add a doc, put it in the right folder and add
one line below. Don't nest deeper than these three folders.

## system/ : the Ideabro guides (bought, never edit)
| File | Read it when |
|---|---|
| `system/vibe-editing-system-reference.md` | Part 1. Tools, eyes and ears, filming, effects. Look things up during any edit. |
| `system/vibe-editing-workflow.md` | Part 2. Step-by-step workflow and the editing brief. Read before every new video. |

## playbook/ : the user's own knowledge (grows every video)
| File | Read it when |
|---|---|
| `playbook/lessons-learned.md` | Every video, in full, at the start and again before stills. The short version: rules for every video, and which topic file to open. |
| `playbook/lessons/` | Every lesson word for word, one file per topic (captions, audio, bulking series...). Open only the ones the video needs. |
| `playbook/toolkit.md` | Every video, at the start (toolkit pass) and before the beat sheet: every skill, tool and recipe by what a moment needs. |
| `playbook/new-video-brief.md` | The moment he says "let's start a new video edit": the questions to ask in the first reply (with defaults) and how the edit goes after. |

## library/ : outside references the user shared (read when the video needs them)
| File | Read it when |
|---|---|
| `library/cinematic-gym-shotlist.md` | Gym or physique video: asking for B-roll, planning a shoot, tagging gym clips. |
| `library/motion-graphics-skills/HOUSE-RULES.md` | Any of the 15 motion graphics pack skills (vox-explainer, motion-effects...): how they run here. Upstream README, prompts and validator sit next to it. |

## Elsewhere
- `CLAUDE.md` (repo root): the rules. Always loaded.
- `.claude/skills/<type>/`: one playbook per video type, with its own `reference/` files (they ship with the skill pack).
- `.claude/skills/vibe-mini-vlog/`: the user's own skill for mini vlogs (camcorder overlay pack, reference reel breakdown).
- `.claude/skills/lemo-opuscar/`: animated explainers and short films in the Lemo-Opuscar library's 99 code-made styles
  (library cloned to `~/lemo-opuscar` each session, run through `tools/lemo.sh`), with this repo's house rules on top.
- `.claude/skills/voxel-reels/`: blocky 3D cartoon dialogue reels in code (Three.js kit, ElevenLabs voices with word
  timings, captions, cards, CTA), adapted from @heyalok.ai's guide; renders through the lemo-opuscar tools.
- `.claude/skills/reanimate/`: copy an animation from a reference reel, clip, gif or website and prove the copy matches
  (film, spec, rebuild in HTML, film again, compare frame by frame). From github.com/NiazMorshed2007/reanimate (MIT).
- `.claude/skills/vox-explainer/`, `motion-effects/`, `animated-chart/` and 12 more: the motion graphics pack from
  github.com/charlie947/motion-graphics-skills (MIT), with house rules on top. Rendered with `tools/seek_render.mjs`.
- `.claude/skills/photo-parallax/`: Vox-style 2.5D parallax that makes a still photo feel like video (depth layers,
  patched holes, slow camera), with `tools/parallax.py`. Learned from the reel "How Vox makes images look like videos".
- `.claude/skills/adobe-stock/`: find, license and download Adobe Stock photos and clips from his account into a project
  (house rules on top of the Adobe connector's stock skill; licensed IDs logged in `assets/stock/STOCK.md`).
- `.claude/skills/vibe-wrap-up/`: run at the end of every session (`/vibe-wrap-up`): reviews the session, explains what was
  learned and writes it into `playbook/lessons/` and `CLAUDE.md` for all future sessions.
- `projects/<reel>/`: each video's brief, RENDER.md and code. The lessons file points to reusable recipes there.
