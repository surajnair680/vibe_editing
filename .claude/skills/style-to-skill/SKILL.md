---
name: style-to-skill
description: The parent skill that makes editing-style skills. Give it about 20 reels from one creator (a SortBuddy or other CSV ranked by outlier score, a list of links, or a folder of videos) and it downloads them, cuts every reel into scenes, ties each scene to the words spoken over it, measures pacing, framing, layout and colour, sorts every scene into a scene-type table, and writes a new child skill `edit-like-<creator>` (rules, scene types with example frames, fonts, a panel kit and a compositor) that edits the user's own footage in that creator's style inside the vibe_editing workflow. Use when the user says "make a skill from these reels", "learn this creator's editing style", "build an edit-like-X skill", "study these 20 videos", "copy how X edits", hands over a CSV of a creator's top posts, or wants another skill like edit-like-kallawaymarketing.
---

# Style to skill (the parent skill)

Turns any set of about 20 reels from one creator into a child skill `edit-like-<creator>`. The first child,
`edit-like-kallawaymarketing`, was made by hand; this skill is that method made repeatable, and was tested by
rebuilding the kallawaymarketing study from scratch (`studies/kallawaymarketing/`, Nov 2026).

## House rules (read first)
- The child skill works inside the vibe_editing workflow (CLAUDE.md): `projects/<name>/`, Scribe transcription,
  stills before any render, Openverse sound, lessons logged. Graphics are `window.seek` HTML pages; the talking head,
  cut-out and captions are added by the kit's `compose.py`. No Remotion.
- Every rule in a child skill comes from a measured number or a frame you looked at, with the reel it came from.
  Never write a rule from memory of the creator or from a guide alone.
- **Show the user the layout findings before writing rules** (step 5). On kallawaymarketing the first pass said "the
  speaker is not cut out"; the user caught that the head pops out of the strip. Layering is easy to miss at
  thumbnail size: look at full-size frames.
- On-screen words and messages: simple words, no em dashes (user rule).
- Study media (reels, frames, sheets) is never committed; numbers, notes and the child skill are.
- Copying a creator's editing style is fine; the child skill must never ship the creator's own footage, logos or
  brand assets. Example frames in `references/` are for study only.

## Tools (`tools/style_study/`)
| tool | does |
|---|---|
| `fetch.py <study> --csv f.csv --top 20` / `--urls u.txt` / `--folder dir` | yt-dlp, 8 at a time, files named by rank |
| `transcribe_all.py <study>` | Scribe word timings for every reel, 2 at a time with back-off (`--engine whisper` only if the user OKs it for a study; never for edits) |
| `scenes.py <study> [--only 05]` | cuts, a full-size frame per scene (plus one every 1.5 s inside long scenes), words per scene, overview + detail sheets |
| `measure.py <study>` | duplicates, odd-ones-out, pacing, framing shares (full / inset / none from a face detector), light vs dark, palette, accents, layout maps |
| `base_kit/` | `stage.js` (timing engine), `base.css`, `compose.py` (style.json driven compositor), `new_page.sh`: copied into every child. Since reel-13 also: fluid motion (`soft`, `data-keys`, `data-ease`, `data-seq`, `data-pulse`, `dim`), phrase captions with a key-word colour, segment tags, B-roll pill captions, hair-only pop-out, `make_seq.py` (his clips in cards), `stylepicker/` (live look picker), `prompts/codex_manga.sh`, and `rules/user-taste.md` |
| `chrome_stills.py page.html --at 1,4 / --every 0.5 --dur 12 --video panel.mp4` | panel stills with headless Chrome (Mac without Node) |
| `swift mac_matte.swift <frames> <masks>` | person matte with Apple Vision (Mac without rembg), for kit tests |

Local Mac notes: yt-dlp and curl need the Mac's root certificates behind Zscaler (`fetch.py` uses
`~/.cache/vibe/mac-roots.pem` by itself; make it with `security find-certificate -a -p` from the System and
SystemRootCertificates keychains; `curl --cacert` it). No Node, Playwright or rembg there: use the two helpers above.
No ElevenLabs key on the Mac: ask whether to add one or use `--engine whisper` for the study.

## Workflow
Study folder: `studies/<creator>/` (the `.gitignore` there keeps raw/, scenes/, sheets/ out of git).

1. **Get the reels.** Ask for the CSV, links or folder if not given. Default 20, top by outlier score.
   `python3 tools/style_study/fetch.py studies/<creator> --csv <file> --top 20`. Test one link first if the site
   is new. Report count, total size, failures. If the user wants two accounts of one creator, study them as two
   studies and compare after.
2. **Transcribe and cut.** `transcribe_all.py` (background), then `scenes.py --only 01` on one reel: open its
   overview sheet and check the cuts are real (hard cuts found, a 0.12 s burst is real if the words change every
   frame). Tune `--k` / `--floor` only if cuts are clearly missed or doubled. Then run all reels.
3. **Measure.** `measure.py`. Read `measure.md`, open `layout/inset_edges.jpg`, `inset_mean.jpg`, `full_edges.jpg`
   (bright lines = fixed elements: title zone, caption line, speaker window). Then look at every reel listed under
   "Odd ones out" and "Duplicates" by eye and decide: re-upload (drop), another editor's cut (drop from the rules,
   note it as "not house style"), or a real variant (keep).
4. **Read every reel.** For each kept reel, in rank order:
   - open `sheets/<reel>_overview_*.jpg` (one tile per scene, bursts folded) and read `scenes/<reel>/scenes.json`
     words; open a detail sheet only for long scenes that build inside, or when a type is unclear;
   - append to `studies/<creator>/notes.md`: one line per scene or run of similar scenes:
     `time | words | layout | what is on screen | how it moves | why it is there (the storytelling job)`;
   - save notes after every reel (sessions can be cut off). Do not keep the images in context longer than needed.
5. **Layout check with the user.** Pull 4 to 8 full-size frames (one per layout and theme) with
   `ffmpeg -ss <t> -i raw/<reel>.mp4 -frames:v 1 studies/<creator>/hires/<name>.png` and measure positions, sizes and
   colours from pixels (title box, caption line, speaker window, corner radius, background colours, accent colour).
   Send the user one sheet of those frames with a short list: the layouts, where the speaker sits and whether they
   are cut out, the title / caption treatment, the share of time per layout. Wait for corrections. Log each
   correction in notes.md.
   **Settle every layout number over many frames, not one:** loop over `scenes/*/scenes.json` by `framing` and theme
   (luma) and take the median (the test found the FULL caption at y 1248 over 155 scenes where one frame said 1285
   and the hand study said 1140-1190; the strip corner radius was 25 px over 112 frames, not the 50 px guessed by
   eye). Write the count next to each number.
6. **Scene-type table.** Group the notes into scene types: `# | Type of scene | Design | Animation | When it's used
   (and why)` with the reels each type appears in, and a frequency line (very common / common / occasional).
   Start from the creator's own patterns; reuse names from earlier children (`edit-like-*/references/scene-types.md`)
   when a type is the same, so skills share a vocabulary. Copy 1 to 3 frames per type into
   `references/frames/<nn>-<type>/` (`ffmpeg -ss <t> ... -vf scale=540:-2`), then make one check sheet of all of
   them labelled by type and replace the wrong picks (2 of 58 were the wrong moment in the test).
7. **Write the child skill** at `.claude/skills/edit-like-<creator>/` with this layout (the same as
   `edit-like-kallawaymarketing`, the reference child):
   ```
   SKILL.md                      name, description (look in one sentence + trigger phrases), house rules, files table,
                                 workflow (inputs, planning table, assets, panel page, matte, plan.json, stills, render,
                                 sound, export), quick rules, filming tips, examples in the user's niche (fitness)
   references/scene-types.md     the table from step 6
   references/frames/            example frames per type + 00-hires-measured/
   rules/layout.md               layouts with measured pixel boxes, the speaker window, safe zones, time shares
   rules/design.md               fonts (closest free match, OFL/Apache), sizes, colours (hex), shapes, title treatments
   rules/animation.md            timings, easing, camera moves, what never to do
   rules/pacing.md               measured numbers from measure.md, the reel skeleton, which scene for which line
   rules/sound.md                the cue sheet (event -> sound -> level), Openverse first
   assets/fonts/, assets/backgrounds/
   kit/stage.js, base.css        copied from tools/style_study/base_kit/ (do not edit; fix the base instead)
   kit/style.css                 the creator's look on top of base.css (title, cards, pills, trackers, themes)
   kit/style.json                compose.py config: layouts with the measured boxes, caption font/size/colours/y
   kit/compose.py, new_page.sh   copied from the base kit (also make_seq.py, stylepicker/, prompts/)
   rules/user-taste.md           copied from base_kit/rules/: the user's taste from reel-13 (fluid motion, time to
                                 look, big photos, phrase captions, sound levels); every child carries it
   kit/example/index.html        3 to 5 scenes of the most common types, built with the kit
   ```
   Fonts: identify by eye from the hi-res frames and pick the closest free font (Google Fonts via GitHub raw); say
   it is a match, not the original. Backgrounds: make them in code from the measured colours and textures.
8. **Test the child against the creator.** For 4 or 5 measured frames (one per layout and theme): rebuild the same
   moment in `kit/example/index.html`, render the panel (`chrome_stills.py --every 0.5 --video`) and run
   `compose.py --stills` with a talking-head stand-in and a matte (`mac_matte.swift` on a Mac). Put kit and real
   side by side (save as `kit/example/compare-v1.jpg`, `-v2.jpg`), measure the gaps in pixels and fix until they line
   up. A stand-in cut from the creator's reel carries their burned-in caption: don't read it as a kit bug.
   Report what still differs.
9. **Hand over.** Add the child to `docs/playbook/toolkit.md` and the skills list in `CLAUDE.md`, commit the child
   skill and the study's text files (shared-file commit, pushed to the default branch per CLAUDE.md), and tell the
   user how to call it ("edit this like <creator>"). The child's first real edit is its real test: say so.

## Learned on the second child (cordia, Nov 2026)
- **Check who the account is.** cordia is an editing account (a different speaker every reel): study the editor's
  toolbox, and in step 5 ask the user which per-client choices to fix for his reels (theme, accent colour).
- **A fixed element can move per reel.** The caption height changed per reel (1272 in 7 reels, ~980 in 5): report
  per-reel medians, not only one overall median.
- **Fonts by numbers:** render each candidate at the measured cap height and compare widths with the real frame
  before choosing (one that looked right was 22 % too wide).
- **Overlays:** titles on the A-roll and words behind the speaker use compose `overlay: "screen"` (panel scenes drawn on
  pure black) and `front: true` (matte paints the speaker back on top).
- **Sound** isn't covered by the tools yet: either measure a few reels' audio in step 3 or mark `rules/sound.md` as
  house default and say so.

## Done means
- Every kept reel has notes; duplicates and other editors' cuts are named.
- `measure.md` numbers appear in `rules/pacing.md` and `rules/layout.md`.
- The user has seen and corrected the layout findings.
- Side-by-side frames of the kit vs the creator line up for each layout.

## Proven numbers (kallawaymarketing test, Nov 2026, 20 reels, 28 min of video)
About 45 minutes end to end on a 10-core Mac: download 1 min; Whisper transcripts 2 min (Scribe about the same);
scenes 1.5 min; measure 15 s; reading 17 reels from overview sheets about 20 min; layout check, child files and two
kit rounds the rest. `measure.py` alone recovered the hand study's headline numbers: full-screen 29 % vs 28 % by hand,
median scene 1.42 s vs 1.45 s, both re-uploads (06 = 01, 19 = 10), and the other editor's podcast trailer (13) as an
odd one out. The face detector calls the speaker-in-strip layout "inset"; the layout maps show the strip, caption line
and title zone without any hand measuring. Full comparison: `studies/kallawaymarketing/COMPARE.md`; the test child:
`studies/kallawaymarketing/child/edit-like-kallawaymarketing/`.
