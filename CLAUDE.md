# Vibe editing project

Video editing with the Vibe Editing System by Ideabro Studio. **Docs map: `docs/README.md`** lists every doc and when
to read it, in three folders: `docs/system/` (the bought Ideabro guides, never edit), `docs/playbook/` (the user's own
knowledge, grows every video) and `docs/library/` (outside references the user shared). New doc: put it in the right
folder and add one line to `docs/README.md`. The two guides are the source of truth:
- `docs/system/vibe-editing-system-reference.md` (Part 1): the technical reference. Tools, eyes and ears, filming, effects.
- `docs/system/vibe-editing-workflow.md` (Part 2): the step-by-step workflow for every edit, with copyable prompts and the
  reusable editing brief. Read it before starting any new video.
- `docs/library/cinematic-gym-shotlist.md`: a 9-step, 35-shot gym session shot list (LS / MS / CU) with cinematic tips. Use it
  to name shots in footage requests, plan a gym shoot, tag the user's gym clips and order gym B-roll.

The skills in `.claude/skills/` are the playbooks per video type (`vibe-editing-system` picks the type; `vibe-talking-head`
for talking-head footage; `edit-like-kallawaymarketing` for education reels in the kallawaymarketing look (top title, one graphic per line, him in a rounded bottom strip with his head popping out); `edit-like-cordia` for podcast / interview clips in the cordia look (full talking head, punch words as huge serif caps on the chest or behind him, examples as cards on light paper); `style-to-skill`, the parent skill that studies any ~20 reels of one creator and writes a new `edit-like-<creator>` skill; `vibe-mini-vlog` for mini vlogs / day in my life with the camcorder overlay pack, vertical by
default; `lemo-opuscar` for animated explainers and short films in one of 99 code-made film styles or the user's own;
`voxel-reels` for blocky 3D cartoon dialogue reels, him as a voxel character plus a sidekick; `reanimate` to copy an animation from a reference reel, clip or site and measure the copy against it; `session-handoff` to write a full handoff of the chat into the repo so a new session continues with nothing lost; `photo-to-manga` to turn photos of a person into a manga character who still resembles them; `photo-parallax` for Vox-style 2.5D camera moves that make a still photo feel like video; `adobe-stock` to find and license Adobe Stock photos and clips from his account; `timeline-editor` for the web timeline of every video, where he sees every track, trims cuts himself and pins notes; `ae-export` to hand any finished edit over as an After Effects project with every layer editable; the 15-skill motion graphics pack, led by `vox-explainer` for Vox-style torn-paper explainers and `motion-effects` for premium UI, data and type effects). Follow the workflow below for the order of work, and the matching skill for the techniques.

## First, in every thread or chat that works on a video (2026-12-30)
Run `bash tools/start.sh` from this folder before anything else, then read this file again if it reports new rules. It
fetches the latest rules and installs the editing tools. In a claude.ai project the threads open one folder above this
repo, so the hooks in `.claude/hooks/` never run there and nothing is installed until you do this. In a normal chat the
hooks have already run and the command only reports what is ready. The installs run in the background:
`bash tools/start.sh status` shows what is ready. Before each new step, and before every push, run `bash tools/start.sh rules`. Skip it in threads that
don't edit video.

## The workflow (every video)
**Start of every new video (his rule, 2026-12-01):** when he says "let's start a new video edit" (or sends a new
video's footage, link or reference), the first reply asks the brief in `docs/playbook/new-video-brief.md` in ONE
message, every question with a default in brackets (source and moment, length and frame, style reference and how
close, text entrances, music by listening first, SFX level, After Effects yes/no, showcase yes/no, must keep / must
cut), then says in two or three lines how the edit goes from there. Cheaper by default: search captions instead of
reading whole transcripts, download only the needed minutes, no measuring tools unless he asks for an exact match,
license and mix only the music he picked by ear.
1. **Workspace:** one project folder per video under `projects/<name>/` (`new_project.py`). Check tools and do a short test render.
2. **Reference:** the two guides above are already loaded. Also read `docs/playbook/lessons-learned.md` in full (the short
   version: rules for every video) plus the topic files in `docs/playbook/lessons/` that its table names for this video, and **`docs/playbook/toolkit.md`** (the menu of every
   skill, tool and proven recipe in this repo, by what a moment needs). Note any gap before editing.
3. **Inputs:** confirm every file opens. Report duration, frame size and audio. Transcribe with word timings, inspect frames,
   get the language and correct spellings of names and brands, what must stay and what to leave out. Summarise before cutting.
   **Toolkit pass (user rule, 2026-11-24):** raw footage never means "one skill only". Go through `toolkit.md` against the
   transcript and frames, and put the best 3 to 5 ideas in this summary, each tied to a time or line ("0:12 'back in
   1950' -> Vox card with a parallax archive photo", "0:30 the story -> 6 s Lemo newsreel insert"), plus what each needs.
4. **Finished video:** purpose, audience, platform and aspect ratio, length, hook / main points / CTA, voice and caption language.
   Flag any clash between target length and required content.
5. **Cuts and pacing:** natural, tight, high-energy or story-led. Give a cut list with source timestamps and estimated
   length. Never cut inside a word. Show the rough cut before complex graphics.
6. **Music:** mood, energy, placement, speech stays clear (duck under voice, clean fades). Ask before substituting a track,
   generating music or using anything paid or unreviewed.
7. **Motion graphics design:** from refs, describe colours, type, layout, shapes and movement first. Show one styled frame
   and a short motion sample before styling everything. Keep graphics off the face and out of platform UI zones.
8. **SFX and VFX:** subtle, moderate or bold. Each effect has a word or time, place, duration and purpose. Feasibility test
   complex effects first. No repeated whooshes, nothing over the face or captions.
9. **Theme:** two or three feeling words, what to avoid, and which reference controls colour, motion and pacing.
10. **Build:** combine decisions into a saved brief (`brief.md`). Show a beat sheet first (edit time, source clip and time,
    spoken line, graphic, **tool** (the skill or recipe from `toolkit.md` that makes it), caption treatment, audio cue) plus missing assets and effects needing a test. Wait for approval.
    Build in passes: cut, then style, then graphics and audio. Save v1 and give a preview. Report anything incomplete.
11. **Review:** notes use timestamps from the current preview, not the source. Save the current version before every
    revision, apply only the notes, keep approved parts unchanged, save as v2, v3... and re-check alignment.
12. **Export:** render the approved edit, then open the actual MP4 and check start, end, captions, framing, voice, music,
    effect timing and no black frames. Deliver it with SendUserFile. Commit and push the editable project (source,
    brief, transcript, asset list, revision notes, render instructions). Report any blocked step honestly.
    Then hand it over as an After Effects project (`ae-export` skill, rule below).

Revisions: never re-render the whole video for a local note. Render only the affected time range
(`Stage.render(..., start=a, end=b)` widened to whole seconds), splice it into the previous master, then
re-encode and compare frames against the previous version so only the intended ranges changed. Before
rendering, check whether the change also alters frames earlier or later than the note (e.g. an element that
appears before the noted moment) and keep those frames identical. Long renders: background them with absolute paths.
Speed: motion_kit grain/vignette use cached noise banks and masks (cv2, ~5 ms); grades are a single 3x4 colour
matrix via cv2.transform (see hook_scene.grade_matrix); render masters with `crf=14, preset="veryfast"` since the
delivery file is re-encoded. A full 1080x1920 minute renders in about 5 to 8 minutes on 4 cores.

Stills first (user rule): before ANY full render, v1 or a revision, send the user still frames and wait for their
approval. Only render the video after they say go. The stills: one frame every 2.5 seconds of the finished video
(0, 2.5, 5, 7.5 ... so a 60 s reel = 24 stills), shown as a contact sheet with each frame labelled with its time,
plus full-size frames of anything new or changed. Stills cannot show motion, so offer a short low-res draft clip
for beats where timing or movement matters.
Apply their notes on the stills first and resend if anything changed.

Habits: one change per note, always a time, approve the plan before the build, rough cut before effects, preview short
sections before a full render, save a template when an effect works.

## Working in several sessions at once (user rule, 2026-10-14)
The user edits several videos at the same time, one chat (cloud session) per video. Each session has its own container,
its own clone of this repo, its own uploads and its own CPU. Handle everything below yourself; never make the user
deal with git, branches or naming.

1. **One session = one video = one folder.** **In a claude.ai project, the project chat (the coordinator) gives out the
   reel number** when it starts the thread, so two threads started together never take the same one. Use the number you
   were given; if you were given none, ask the coordinator for it (never the user) and carry on with work that doesn't
   need it. How the next number is found: `python3 tools/next_reel.py` (highest number on any branch, plus one).
   In a chat outside a project, pick it yourself: at the start of a new video, fetch first (`git fetch origin`), then pick the
   next free name `reel-NN` that exists in no branch (`git ls-tree -d --name-only origin/<branch> projects/` for every
   remote branch) unless the user names it. Create `projects/<name>/`, commit and push it at once to claim the name.
   Tell the user in one line: the video name and the branch. If the user refers to an existing video, work in that
   video's folder and branch; ask only if it is unclear which video they mean.
2. **Stay in your own folder.** Never edit, move or delete another video's files. To reuse something from another video
   (a scene, a look), copy it into your own folder; never import across project folders.
3. **Branches.** Work and push on the branch the session was given. If the user names a branch for a video, use it.
   Before every push: `git fetch origin` and merge the remote branch you push to (`git pull --no-rebase`), then push.
   If a push is rejected, fetch, merge and retry (up to 4 times with 2, 4, 8, 16 s waits). Never force-push and never
   rewrite history.
4. **Shared files** (`CLAUDE.md`, `tools/`, `.claude/`, `docs/`, the skills' toolkits): change them only when the user
   asks for a rule or tool change, in a commit separate from video work. Then deliver it to every future session:
   merge the default branch into yours, and push the same commit to the default branch too
   (`git push origin HEAD:<default branch>`, after `git fetch` and a merge if it moved). The user has given standing
   permission for this push to the default branch, for shared-file changes and finished videos only. Find the default
   branch with `git remote show origin` (HEAD branch).
5. **Picking up other sessions' changes (automatic, never the user's job).** The hook `.claude/hooks/sync-rules.sh`
   runs before every user message (in project threads run it yourself with `bash tools/start.sh rules`): it fetches the default branch and merges it into yours (it only brings shared files
   and other videos' folders, which never conflict with your folder). When it reports changed shared files, re-read
   CLAUDE.md and any changed skill, hook or tool before doing anything else, tell the user in one line that the latest
   rules are loaded, and push the merge with your next push. If it reports a failed merge, merge by hand and re-read.
   Also fetch and merge yourself before starting any new step. Never ask the user to remember, relay or trigger
   anything between sessions (no "tell your other chat to..."): after changing shared files, notify the user's other
   open sessions on this repo yourself (claude-code-remote `list_sessions` with `mine: true`, then `send_message`).
6. **When a video is approved as final,** merge your branch into the default branch and push it (standing permission),
   so the default branch holds every finished video's editable project.
7. **ElevenLabs is shared by all sessions** (one account: at most 2 requests at a time and one pool of credits). Make
   requests one at a time per session. On `429` / `concurrent_limit_exceeded`, wait and retry (5, 10, 20, 40 s) instead of
   failing; tell the user only if it still fails. Don't regenerate paid audio that already exists in the project.
8. **Uploads and raw footage are per session** and not in git. If the user mentions footage they sent to another chat,
   ask them to upload it in this chat (in parts under 30 MB if needed). If a session restarts and raw files are gone,
   say so and ask for them again; everything else rebuilds from the repo (see the project's RENDER.md).
9. **Renders** never compete across sessions (separate machines), so no waiting on other chats is needed.

## Folder names
The workflow guide names folders `input, assets, refs, project, previews, exports`. The skill's tools use a different
layout, so use the skill's and map them like this: input = `raw/`, assets = `assets/`, refs = `refs/` (create it),
project = `scene.py`, `timeline.py`, `brief.md` and `work/`, previews = `out/` drafts and stills, exports = `out/` finals
named `<project>-final.mp4`.

## Rules
- **Transcription:** never use Whisper or the skill's `vibe/transcribe.py`. Use ElevenLabs Scribe instead:
  `python3 tools/transcribe_elevenlabs.py raw/take1.mp4 -o work/words.json`
  It writes the same `words.json`, `segments.json` and `transcript.txt` the skill expects. The API key is injected
  by the environment's network secret, so never ask the user for it.
- **Music, SFX and voice:** ElevenLabs works through the same injected key: `POST /v1/music` (`prompt`,
  `music_length_ms`), `POST /v1/sound-generation` (`text`, `duration_seconds`), `POST /v1/text-to-speech/<voice_id>`.
  Voice clean-up: `POST /v1/audio-isolation` (multipart field `audio`) returns a 320 kbps mono mp3, in sync with the
  source; prefer it over `audio_kit.py voice --denoise`. Prefer these over audio_kit beds and Kokoro TTS. They cost the user's credits, so generate options deliberately. The plan allows at most 2 requests at a time.
- **Sound design from Openverse (user rule, 2026-11-06):** every edit gets real sound design: a real recorded sound on
  every cut and key moment (whoosh, swish, hit, riser, click, ambience), plus music when it fits. First choice is the free
  Openverse library (millions of real sounds, no API key):
  `python3 tools/openverse_sfx.py pick "whoosh" --kind sfx --max-sec 2 --n 4 --project projects/<name> --name whoosh`.
  It only takes licences that allow commercial use (cc0, pdm, by; by-sa only with `--allow-sa`, never NC or ND), trims
  the sound, saves it to `assets/sfx/openverse/`, writes `CREDITS.md` (put the "credit needed" lines in the caption)
  and measures it, since Claude can't listen: shape (hit / swoosh / swell), attack, peak time, tail, tone, hits, and BPM
  for music. Choose by those numbers and place each sound so its peak lands on its frame. Use one-word searches (every word
  must match). From this cloud container, Freesound (where most short SFX live) answers 403 and Wikimedia often answers 429.
  Never fake a browser to get past that: list the sounds you want with their page links, ask the user to download and
  upload them, then run `measure <file> --id <openverse-id>`. Use ElevenLabs sound generation only for what Openverse
  can't supply. Anonymous limit: 20 searches a minute, 200 a day (searches are cached). Commit `assets/sfx/openverse/`
  (check the project `.gitignore` does not drop `*.mp3`).
- **Sound tools (user rule, 2026-11-29): Openverse, Real SFX, earshot.** `real-sfx` (Clipwing skill: finds the moments,
  places real sounds on the exact frame, keeps voice and music; 78 CC0 UI sounds bundled), `earshot` (makes sounds in
  code from public-domain recordings, free, and listens back: `rank`, `critique`, `realness`) and `real-sound` (a
  sound-supervisor process: cue list, licence check, frame-exact mixer, measured QA). Read the house rules on top of
  each skill. earshot lives in `~/.local/earshot` (start-up hook, `~/.cache/vibe/earshot.ok`). The environment allows
  Hugging Face model files and download(-r2).pytorch.org for it.
- **OpenAI Codex CLI:** the start-up hook installs it (`codex`, log `/tmp/codex-install.log`). It signs in with the
  user's **ChatGPT Go account, never an API key** (no API billing; there is no OPENAI_API_KEY and none is needed).
  auth.openai.com, chatgpt.com and api.openai.com are allowed in the network settings (curl on their home pages shows
  Cloudflare 403 challenges; that is normal, not a block). Sign-in is lost with each container. **User rule
  (2026-12-30, replaces the 2026-11-01 one): ask for the Codex sign-in only when the video needs Codex**, never at the
  start of a session by habit. Ask as soon as the plan includes something Codex will make (an image, a clean plate, a drawn
  character), so he can sign in while other work goes on. Then: wait for the install (`until command -v codex; do sleep 2; done`), check `codex login status`; if
  not logged in, run `codex login --device-auth` in the background (output to a log file), give the user the link
  (https://auth.openai.com/codex/device) and the one-time code, then carry on with their request and confirm once the
  status says "Logged in using ChatGPT" (watch it with a background until-loop; "Not logged in" also contains
  "logged in", so match "Logged in using"). Codes expire after 15 minutes: if it lapses, start a new one. Don't save auth.json as a secret (the token rotates and parallel sessions break it).
  Images: `codex exec --skip-git-repo-check --sandbox workspace-write "Generate an image: ... Save it here as x.png"`
  uses Codex's built-in image generation (files land in `~/.codex/generated_images/`). Example: `codex-images/`.
  In a background or scripted run always add `< /dev/null`: without it `codex exec` sits on "Reading additional
  input from stdin..." forever (cost 15 minutes on reel-13).
- **Lemo-Opuscar film styles (user rule, 2026-11-13):** for an animated explainer or a short film in a named style
  (watercolor, chalkboard, newsreel, whiteboard, blueprint, pixel RPG... 99 styles, gallery
  https://lemomo-ai.github.io/lemo-opuscar/), or a style built from the user's colours and logo, load the
  `lemo-opuscar` skill. The start-up hook clones the library to `~/lemo-opuscar` and installs its core packages
  (log `/tmp/lemo-setup.log`, done when `~/.cache/vibe/lemo.ok` exists). Run every library command through
  `sh tools/lemo.sh <cmd>` (ffmpeg 9 instead of the system 6.1, the preinstalled browser, runs from the library root,
  pass absolute project paths). Vertical 1080x1920 by default (`--size 1080x1920`). The skill's house rules override
  the library: stills before any render, ElevenLabs voice and Scribe check (never its Kokoro or Whisper), Openverse
  SFX, projects in `projects/<name>/`, own styles kept in `styles-own/`. The user does not monetise, so copying from
  the library's CC BY-NC docs is fine.
- **Voxel reels (user rule, 2026-11-14):** for a blocky 3D cartoon dialogue reel (him as a box-built character plus a
  sidekick, word-popping captions, step chip, animated cards, "Comment KEYWORD" ending), load the `voxel-reels` skill.
  Its kit (`.claude/skills/voxel-reels/kit/`) is Three.js in code, rendered with the lemo-opuscar tools through
  `tools/lemo.sh`; `voice.py` makes each line with ElevenLabs `/with-timestamps` (word timings included, no Scribe
  needed for captions) and never pays twice for an unchanged line. About 5 minutes to render a 45 s reel here.
- **Reanimate (user rule, 2026-11-15):** to copy an animation the user likes (a title, card, caption pop, transition
  or logo move from a reference reel, clip, gif or website) load the `reanimate` skill. It films the reference, writes
  a motion spec (timings, easing, stagger), rebuilds it as a small HTML page, films the clone the same way and compares
  frame by frame until it passes (motion within 80 ms by default, under 2 % pixel mismatch for "match it exactly").
  Read its "Vibe editing house rules" first: the start-up hook installs it (`~/.cache/vibe/reanimate.ok`, log
  `/tmp/reanimate-setup.log`), it uses the preinstalled Chromium (never `playwright install`), video references are
  tracked by colour with `vibe/track_color.py`, compare with `--offset 0`, and work goes in `projects/<name>/reanimate/`.
- **Session handoff (user rule, 2026-11-24):** when the user asks for a handoff, a summary to move to a new chat, or
  says the chat is getting long, load the `session-handoff` skill. Its house rules: save the summary to
  `projects/<name>/HANDOFF.md` (setup sessions: `docs/playbook/handoffs/`), commit and push it, paste it in the reply
  too, list secret names only (never values), and list the raw files the next session must ask for again.
- **Photo parallax (user rule, 2026-11-24):** to make a still photo move like video (the Vox trick: foreground,
  midground and background layers, hidden areas patched, a slow dolly or pan through them), load the `photo-parallax`
  skill and use `tools/parallax.py` (`layers` -> check `split.png` -> `stills` -> `render`). Use it whenever an edit
  needs motion from a photo (archive pics, Codex stills, his physique photos) instead of a flat zoom. The start-up hook
  downloads the depth model from GitHub (`~/.cache/vibe/parallax.ok`, log `/tmp/parallax-setup.log`); Hugging Face is
  blocked here, so never fetch models from it. Use `--subject` when there is one clear subject, and let Codex paint the
  hidden areas (`--plate codex --remove "..."`); the code patch is only for drafts or when Codex is not signed in.
  In Vox explainers every photo gets it inside its card (`kit/parallax.js`, tested page `vox-explainer/example/parallax.html`).
- **Motion graphics skills pack (user rule, 2026-11-24):** 15 skills from github.com/charlie947/motion-graphics-skills
  (MIT): `vox-explainer`, `motion-effects`, `animated-chart`, `milestone-reveal`, `launch-video`, `apple-launch-film`,
  `title-sequence-3d`, `newsletter-promo`, `loop-cover`, `reel-export`, `model-showdown`, `brand-intake`,
  `motion-brief-writer`, `motion-prompt-writer`, `reference-to-motion`. Load the matching one for a Vox-style explainer,
  a UI / data / kinetic type effect, an animated chart or number, a launch or promo, a 3D title or a cover GIF. Read
  `docs/library/motion-graphics-skills/HOUSE-RULES.md` first: it overrides the upstream text (projects folder,
  1080x1920, brand in `docs/playbook/brand/`, stills first, Openverse sound, no installs). Their pages define
  `window.seek(t)`: render stills and video with `node tools/seek_render.mjs` (preinstalled Chromium, ~7 fps at
  1080x1920). Tested Vox kit: `.claude/skills/vox-explainer/example/`.
- **Timeline editor (user rule, 2026-11-27):** every video gets a private web timeline he opens on phone or laptop
  (load the `timeline-editor` skill): all tracks (cuts, voice, words, graphics, SFX, music, notes), "Last render"
  plays the current preview, "Live cut" plays his trims at once from a low-res proxy of the raw takes, and his trims
  and time-pinned notes save to the page database. Make it once the rough cut exists, republish it with every
  version, and when he says "done" read `edits/current` and `notes` with ArtifactData, restate, apply, then clear
  them. Code: `tools/timeline/`. First use: reel-13 (https://claude.ai/artifact/A7KL71kEmBsgwF6a57nTiF).
- **After Effects handover (user rule, 2026-11-29):** he wants every finished video as an After Effects project he
  can keep editing by hand, with control of every layer. Load the `ae-export` skill and use `tools/ae_export/`
  (README there): `projects/<name>/ae/make_manifest.py` describes the layers from the edit's own data (one layer per
  clip piece and punch-in, one text layer per caption word with its keyframes, cards as precomps, grade as an
  adjustment layer, music ducking as keyframes, each SFX), `ae.run` builds and saves the `.aep` in his After Effects
  (local Mac, AE 2027), and it is checked against the video (frames within about 2 levels, audio identical) before he
  gets it. Cloud sessions send the bundle (`collect="small"`) for him to run. Reference: reel-18.
  **Frame rates must match (his rule, 2026-12-01):** the comp uses the delivered video's own frame rate, and the
  builder sets After Effects' preview to Auto so it plays at that rate (a preview fixed at 30 played a 23.976 reel
  25 % fast, "chipmunky"). Say the comp's frame rate when handing over.
- **Adobe Stock (user rule, 2026-11-30):** his Adobe Stock account is connected through the Adobe connector. When a beat
  needs real footage or a real photo he didn't film (places, crowds, products, 4K B-roll), load the `adobe-stock` skill.
  Searching is free; license only after his own yes to the exact asset IDs (it costs credits and can't be undone).
  Downloads go to `projects/<name>/assets/stock/`, logged in `STOCK.md` (committed); the media is gitignored and is
  re-downloaded by ID for free, never licensed twice. If the connector isn't signed in, tell him and stop.
- **Rendering with HyperFrames:** `HYPERFRAMES_BROWSER_PATH` is set by the session start hook
  (the newest `/opt/pw-browsers/chromium_headless_shell-*` headless shell; `-1243` on 2026-11-13). CLI: `npx hyperframes@0.8.150`.
- **Web/shader renders (`templates/web/render.mjs`):** never run `npx playwright install`. Chromium is preinstalled
  at `/opt/pw-browsers` and Playwright finds it on its own.
- **Setup:** `.claude/hooks/session-start.sh` installs the Python packages and system libraries each new session
  (including libGLESv2, which MediaPipe needs). It also starts a background install of the cut-out tools (rembg,
  onnxruntime, mediapipe, the u2net_human_seg model and MediaPipe's person model at
  `~/.cache/vibe/selfie_multiclass.tflite`); log in `/tmp/vibe-extras.log`, done when `~/.cache/vibe/extras.ok` exists.
  Kokoro-onnx (AI voice) is still installed only when a brief needs it.
- **Media and git:** this is a cloud session that gets wiped. Never modify original footage. Raw footage and rendered
  video are not committed (see `.gitignore`); GitHub blocks files over 100 MiB. Paid audio (isolated voice, music,
  SFX as .mp3) is committed so it is never paid for twice. Final videos reach the user through SendUserFile.
  **Its limit is 300 MB now (he said so on 2026-12-23; a 31 MiB final went through in one piece), so send the full-quality file and
  split only above that;** read every "30 MiB" below as this new limit. Uploads from the user may still be capped at 30 MB. Everything needed to rebuild the
  edit is committed and pushed. Delivery of a final bigger than 30 MiB:
  1. Encode with a keyframe every second (`-g 30 -keyint_min 30 -sc_threshold 0`). Per-frame paper grain or noise
     makes files huge (reel-02: 45 s at crf 18 = 435 MB, about 17 parts). If the file needs more than about 3 parts,
     show the user the options with real numbers (crf, size, number of parts, a full-size crop comparison) and let
     them choose; never lower the quality without asking. Instagram re-compresses every Reel, so also remind them to
     turn on Settings > Data usage and media quality > Upload at highest quality.
  2. Split the video only: `-map 0:v -c copy -f segment -segment_times <t1,t2..> -reset_timestamps 1` at keyframes.
     A plain `-c copy -f segment` split of video plus audio leaves each part's audio one AAC frame (21 ms) off.
  3. Mux each part's audio fresh from the master mix WAV for exactly that part's range (`-ss`/`-t` on the WAV, which
     is sample accurate), AAC 256k.
  4. Check: each part under 30 MiB; the parts' video joined with the concat demuxer matches the full file frame for
     frame (framemd5 of the video stream); each part's audio cross-correlates with the mix at 0 ms. Then send.
- The user wants plain, human language and never uses em dashes. Keep that style in messages and on-screen text.

## Learning loop (user rule, 2026-10-29): get better with every video
The user wants every lesson, skill and piece of knowledge from every session carried into all future sessions, with
nothing missed. Memory does not survive between sessions; only this repo does. So:
1. **Start of every video:** read `docs/playbook/lessons-learned.md` in full (short) and the topic files its table names for
   this video, not the whole library, and apply it from the first message (footage list,
   beat sheet, stills checks, delivery).
2. **During the video, as it happens:** whenever the user gives a note, corrects something, states a preference, or a
   technique, tool, model or number proves itself (or fails), add it to the matching topic file in `docs/playbook/lessons/`
   (and to the short `lessons-learned.md` only if it applies to every video), tagged with the video name. Don't wait for the end; a session can be cut off.
3. **The most important ones** (things that cost a revision, or that apply to every video) also go as a short bullet in
   the lessons list below, since CLAUDE.md is always loaded.
4. **Before calling a video done** (final approved, or the user moves on): review the whole session for anything not yet
   written down (user taste, effects that worked with their code location, mattes, timings, sizes, mistakes), add it,
   and tell the user in one line what was added. The user can also call **`/vibe-wrap-up`** (`.claude/skills/vibe-wrap-up/`)
   at the end of a session: it does this full review, explains every lesson in detail and pushes it to the default branch.
5. These are shared-file changes: commit them separately from video work and push them to the default branch at once
   (rule 4 of "Working in several sessions at once"), so the next session starts with them. No need to ask first.
6. Reusable code (effects, matte recipes) stays in its project folder; the lessons file points to it by path and the
   next project copies it in.
7. **Every new skill, tool, kit or proven recipe gets a line in `docs/playbook/toolkit.md` the same day,** under the
   moment it serves, and gets wired into the skills that would use it (e.g. parallax inside `vox-explainer`). A tool
   that is not on the menu will be forgotten by the next session.

## Lessons from past edits (keep adding to this list; full detail in docs/playbook/lessons/)
Learned on reel-02 (2026-10-14). Each one cost a revision or a re-render once; follow them from the start.
- **Cut audio from WAV, never by seeking into the phone MP4 or an MP3.** `-ss` on a phone MP4's AAC track (and on
  MP3s) lands up to 100 ms off, so rough cuts drift out of lip sync. Decode each clip's audio to WAV from the start
  (`work/audio/<clip>.wav`, and the isolated voice .mp3 to .wav too) and cut that. Seeking the picture is fine (it
  lands within a frame). Verify sync by cross-correlating each cut piece against audio decoded from the start of the
  source, never against another seeked read (two equally wrong reads agree with each other).
- **Cut points come from the sound and the picture, not from padded word times.** Scribe's word end times are early
  on soft endings ("are", "program": the r, m, n, s ring on 0.2 to 0.4 s) and ignore breaths. Fixed pads (0.1 s in,
  0.16 s out) clipped words and chopped inhales, which the user heard as abrupt cuts. For every in and out point:
  measure the voice envelope in 10 ms steps, end only after the word has decayed to the noise floor, start a line on
  its inhale (or in silence just before the onset when the inhale is long), and look at the frames around the cut for
  movement the user does not want seen (raising or lowering the mic, looking down at the phone to start or stop
  recording). Keep gaps between lines tight but never cut into sound. Reference: `projects/reel-02/work/plan_cut.py`.
- **One ffmpeg input per cut piece.** Feeding one long input into many `trim` filters buffers the whole clip and gets
  the process killed (SIGKILL, out of memory). Give each segment its own `-ss/-t` input. Reference:
  `projects/reel-02/work/make_cut.py`.
- **Music: find the beat grid and the phrase length before looping or extending.** Detect the tempo and grid phase
  (kick onsets in the low band) and the phrase length (bars whose rhythm envelopes match, usually 4 bars). Repeat whole
  phrases at phrase boundaries; a 2-bar repeat can jump mid-phrase even when the splice is on the beat. Check where the
  generated track really ends (ElevenLabs tracks can end before their requested length) against the edit length.
  Snap wipes and slams to the grid and put the drop on a big transition. Reference: `projects/reel-02/work/mix.py`.
- **"Voice louder, music the same":** key the music's ducking from the voice before the boost and fix the master gain
  to the approved preview's, instead of normalising the new mix (normalising would turn the music down).
- **Captions vs a handheld mic.** At reel-01's caption height (about 1440 px) the captions sit on a handheld mic.
  Ask about caption height when the user holds a mic, at the stills step, not after.
- **Cut-outs over the floral sofa:** rembg alone keeps the sofa. Refine with MediaPipe:
  copy `projects/reel-02/work/refine_matte.py` into the project and run it with
  `--grow 6 --thresh 0.3 --kill-florals --solid-below 0.68 --model "$HOME/.cache/vibe/selfie_multiclass.tflite"`.
- **Check user-supplied clips for burned-in captions** (a previous edit's text) before planning them in; ask for the
  clean original.
- **Explain any decorative element in the stills.** The user asked what "Rx" and the barcode were and had both removed:
  avoid ornaments that carry no meaning for this audience.

Learned on the mini vlog style study (2026-10-30):
- **Mini vlog series is coming, mostly vertical.** For any vlog or day in my life video load `vibe-mini-vlog`: it has
  the reference reel breakdown, the overlay pack (horizontal + vertical versions), Screen / key compositing and the
  episode template. Image overlay 2 carries the pack creator's credit and a typo: crop or rebuild it, ask first.
- **"Learn this for future sessions" = save it in the repo as a skill** (assets, tool, breakdown, reference stills),
  pushed to the default branch; memory alone is lost.
- **Drive links someone else shared by link can't be read here** (connector lists no files, drive.google.com is
  blocked): ask at once for a zip uploaded in the chat.

Learned on reel-03 (2026-10-29), a shot-for-shot remake of a reference edit with the user's footage:
- **His physique is the product.** Never let an effect eat the physique shot: give it at least 0.6 to 0.7 s of clear view
  before a silhouette, glow or flash takes over, even when the reference cuts faster. A 4 s static hold needs something
  to happen in its second half.
- **Silhouettes and outlines of his body must be anatomically right** (head, hair above a raised hand, hands). Combine
  mattes (u2net body + isnet hands + MediaPipe hair/person for the head); check at full size. Recipe:
  `projects/reel-03/work/matte/make_c07_alpha.py`. Never remove background people with a straight cutting line: fade
  the effect out on that side instead.
- **Remaking a reference:** use its frame rate, measure every cut frame by frame, time captions from the reference's
  picture (caption-band strip sheet), copy its audio bit-exact. Method and effects: `docs/playbook/lessons/reference-remakes.md`
  and `effects.md`, code in `projects/reel-03/work/build/`.
- **Footage requests:** describe the kind of footage each moment needs (feel + examples), not exact shots; track a short
  "still needed" list as clips arrive. Google Flow's sparkle watermark (bottom right) hides with a punch-in of 1.15+.
- **Check every still yourself before sending:** logos and bystanders in crops, text on the face or beard, captions over
  the brightest glow.
- **Quality talk:** grain drives file size (22 s: crf 14 = 65 MB, crf 20 = 33 MB, crf 22 = 25 MB, visually the same on a
  phone; Instagram re-encodes to 3 to 5 Mbps). Offer the one-file version plus near-lossless parts under 30 MiB each.

Learned on the Codex CLI setup (2026-11-01):
- **Any tool the user sets up gets a CLAUDE.md rule the same day.** Without one, the next session told him Codex
  needed an API key. When another session gets something wrong, fix the shared rule and message that session yourself.
- **Wait loops: match the success text exactly** (`"Logged in using"`; a plain "logged in" also matches "Not logged in").

Learned on reel-04 (2026-11-01), a cinematic edit of an everyday work session:
- **Open in the middle of the action, with motion from the first frame** (he cut the walk-in, then asked for a
  dynamic zoom at the start). Snap pull-out + slow drifts: `projects/reel-04/work/build.py`.
- **Fit the cut to the real generated track** (ElevenLabs ignores section timings): beat grid, downbeats, drop.
- **Soften generated risers and swells** (low-pass about 2.2 to 3.2 kHz, 2 to 3 dB down); he found them ear piercing.
- **Overlays: few, small, at structural moments, words naming the feeling;** never over the fast montage.
  `projects/reel-04/work/overlays.py`.
- **Fix the project `.gitignore` at the start:** the scaffold ignores `work/` and `*.mp3`, which kept scripts and paid
  audio out of git. Never pipe a running build into `head` (it kills the render).

Learned on reel-05 (2026-11-04), an animated logo intro:
- **Logo images animate well in code:** split into layers (connected components + colour to alpha), end on the exact
  logo. Recipe: `projects/reel-05/work/layers.py`, `scene.py`.
- **Offer versions side by side and add sound to every version you send;** he picked the earlier v1 over the newer one.
- **Short intros: stills every 0.1 s plus a half-size draft,** since the 2.5 s grid gives a single frame.

Learned on the Openverse setup (2026-11-06):
- **"Do you get what I want?" gets a direct yes and his goal restated, first.** Blockers and plans come after.
- **Sound design on every edit, real sounds first:** `tools/openverse_sfx.py` (rule above). Freesound and Wikimedia
  block this cloud IP: send him the sound links to download, never fake a browser.

Learned on the Lemo-Opuscar setup (2026-11-13):
- **Container ffmpeg is 6.1; tools wanting 7+ use imageio-ffmpeg's ffmpeg 9** (`~/.local/lemo-bin`, set by
  `tools/lemo.sh`). Browser folder names in `/opt/pw-browsers` change with the image: glob for the newest, never hard-code.

Learned on reel-08 (2026-11-13), a Lemo Urban Sketch test intro:
- **Main characters in Lemo films are drawn by Codex, not the style engine's code figure** (he found the tube figure
  "weird"). Character sheet first, then poses with `--ref`; cut-out and draw-on recipe: `projects/reel-08/work/cutout.py`,
  `her()` in `projects/reel-08/film/film.js`.
- **No footage = offer the ways in at once** (AI stills + voice, placeholders, Lemo animation, plan only), and give
  every brief question a default in brackets: he answered the whole brief with "Urban Sketch, defaults".

Learned on the voxel reels setup (2026-11-14):
- **A shared tool he asks for gets a real tested kit, not copied prompts:** build it, run it end to end from a fresh
  copy, look at the stills, fix what's wrong, then write the skill with the numbers that worked.
- **9:16 3D framing:** frame close-ups by width (head about 45 % of the frame), keep the push-in gentle, and put the
  CTA line and every card on a wide shot so overlays never cover a face. Values in the voxel-reels skill.

Learned on the reanimate setup (2026-11-15):
- **Outside skills get imported, not rewritten:** skill folder + LICENSE, a "Vibe editing house rules" section on top,
  minimal marked patches, start-up hook install, a tested reel example, a fresh-copy rerun. Recipe: `.claude/skills/reanimate/`.
- **Tools that bring their own Playwright** must launch with `executablePath: "/opt/pw-browsers/chromium"`; never download a browser.

Learned on reel-11 (2026-11-18), a talking-head reply reel built from split uploads:
- **A line that crosses a split-part boundary needs the hidden audio.** His later parts start their audio about 0.25 s
  before the picture (negative pts) and a normal decode drops it, chopping the words at the seam. Decode the copied
  raw AAC stream instead and build the line as one continuous piece with no fades. `projects/reel-11/work/make_cut.py`.
- **Music starts at 0:00, even under a clip he reacts to** ("so that the vibe is established from the start"),
  ducked under every voice. "Mario like" = an original 8-bit track in code, never the real melodies.
  `projects/reel-11/work/music.py`, `mix.py`.
- **Stylised graphics never touch real assets:** celebrity photos, his B-roll, physique photos and his face stay
  unfiltered; the style only frames them. His face stays visible all reel (head breaking out of a circle):
  `face()` in `projects/reel-11/scene.py`. Pixel RPG graphics layer: the same file.

Learned on reel-12 (2026-11-19), a sarcastic "ghar ka khaana" reply reel in a manga style:
- **Every physique pic or clip shows his face too** (crop from the hair down, make the panel taller instead of
  cutting the head). "Otherwise what the point." A faceless photo (back pose) needs his OK first.
- **Every spoken list item gets a visual that shows that item** (his asset where it shows the benefit, a simple
  drawing for abstract ones); cycling unrelated photos cost a revision. Show the item-to-visual table first.
- **Anything the viewer must recognise stays real in a stylised edit:** food in full colour (Codex photo style)
  inside manga panels; Codex manga people look like "AI slop" to him, so no drawn faces.
- **Music level: measure stems, not the mix.** About 18 dB under the voice while he talks. Manga kit to reuse:
  `projects/reel-12/work/mg/` (manga.py, scene.py, benefits.py).

Learned on the motion graphics pack import (2026-11-24):
- **A skills.sh link = a GitHub repo:** skills.sh doesn't resolve here, so clone the repo it names and read the real
  SKILL.md. Import packs the reanimate way (house-rules block per skill, our renderer, one tested example).
- **`window.seek(t)` pages render with `tools/seek_render.mjs`** (stills, contact sheet, drafts, ranges, audio).

Learned on the Vox photo parallax lesson (2026-11-24):
- **Stills move with parallax, not a flat zoom** (a flat zoom "feels like an iMovie slideshow"). `photo-parallax`
  skill, `tools/parallax.py`; pick photos with clear near / middle / far planes and keep the move slow.
- **Codex image generation is part of the toolkit; reach for it first** whenever an image has to be painted, filled
  or made (clean plates, missing B-roll, stills). He had to remind: "You have codex image generation don't forget".
- **Wire a new technique into every skill that uses it, the same day.** Parallax is the core of Vox motion graphics:
  every photo in a `vox-explainer` edit moves with `parallax.js` (`example/parallax.html`). He had to remind this too.

Learned on the toolkit menu (2026-11-24):
- **Sessions forgot tools they had** ("once you were not even aware that you had lemo opuscar in you. I had to tell
  you specifically"). Every video starts with the toolkit pass: read `docs/playbook/toolkit.md`, offer the best 3 to 5
  ideas tied to times in the first summary, and fill the beat sheet's tool column. New tools go on the menu the same day.

Learned on reel-15 (2026-11-25), a 16:9 promo for a client brand (ZAZI) from its website photos:
- **Client work takes the client's look, not his:** read the site's computed fonts, colours and lines with Playwright,
  keep product photos ungraded, slow dissolves, no prices. Ask whose brand it is before styling.
- **Tall photos in 16:9: Codex outpaints the sides, then the original is pasted back** (`projects/reel-15/work/make_wide.py`).
  Parallax only where the cut-out is perfect at full size; patterned clothes and carpets gave halos, so those got a
  plain slow push (`render_flat` in `projects/reel-15/scene.py`). Studio product shots key cleanly off their backdrop.

Learned on reel-18 (2026-11-27), a podcast clip reel in a Pinterest reference's style, first local Mac session:
- **Captions appear exactly as each word is spoken.** Whisper times are 0.2 to 0.8 s off; align words to the voice
  envelope and check every key word by re-transcribing from its start (`projects/reel-18/work/align_words.py`).
  Groups start on their first word and hold until the next; key phrases get about 1 s or more.
- **Snap every cut to the frame grid** and verify against frames decoded from the start (unsnapped cuts left the
  video 0.15 s short of the voice; the `fps` filter added a 33 ms lag).
- **His text taste:** each word slides in from the right with an eased fade, tight line spacing, captions clear of
  the face, only two fonts per reel, no fast frame transitions, no hold or zoom at the end. Fade to black: he
  wanted it on reel-18/21 but asked for none on reel-24 ("Don't add fade to black at the end"); ask at the stills.
- **He dictates notes by voice:** read them phonetically ("Houdini" = Bodoni), restate and confirm before building.
- **Local Mac sessions:** no ElevenLabs proxy (calls 401 until a key is stored), Zscaler needs the Mac's root
  certificates via `SSL_CERT_FILE`, Codex needs `codex-code-mode-host` and `< /dev/null` in scripts. Detail in
  `docs/playbook/lessons/tools-setup.md`.

Learned on reel-13 (2026-11-28/29), a bulking-series episode 0 in the Kallaway look:
- **Movement must feel fluid, never "typical AI":** no overshoot pops or hard scene swaps; elements glide, every visual
  stays about 1 s after it lands, photos big (two 490 x 735 cards side by side), his clips cropped so he fills the card,
  no red strike-throughs. Now in `edit-like-kallawaymarketing` (rules + kit), with the light-tone look and a live
  style picker he chose it from (accent font Permanent Marker, not cursive).
- **Sound effects: soft materials but clearly audible** (+17 dB over a first pass he "could barely hear"); illustrations
  must match the look (manga ink on light screentone, not glossy 3D tiles; typographic numbers, not cartoon ones).
- **When he dislikes an element, put 4 to 6 options in the style picker instead of suggesting one** ("don't suggest,
  just put them within the artifact"). His own music: skip the intro so the drop lands on a big scene cut; SFX
  ended at +17 dB over the first pass. Long panels with frame sequences: render in two halves (renderer runs out of memory).

Learned on the timeline editor (2026-11-27):
- **He wants to see inside the edit, not just the output:** every video gets the timeline page (`timeline-editor`)
  once the rough cut exists, updated with every version; his trims and notes there are review notes like any other.

Learned on the After Effects export (2026-11-29):
- **A .aep is built by script, not written:** ExtendScript run in his After Effects through `osascript ... DoScriptFile`
  builds and saves it. Rebuild code-only grades with Brightness & Contrast + Levels and fit them on frames; bake
  code-only looks (halftone, paper, vignette) as still layers. Check frames, a short aerender and the audio before
  handing it over. Tool and gotchas: `tools/ae_export/README.md`.

Learned on the cordia style study (2026-11-29), the second style-to-skill child:
- **A creator account can be an editor:** cordia posts other people's clips, so study the editor's toolbox across
  speakers, and ask him which per-client choices to fix (he chose light paper and one red accent #B4302F).
- **Titles over the A-roll and words behind him** are compose layouts now (`overlay: "screen"`, `front: true` in
  `tools/style_study/base_kit/compose.py`). Pick fonts by width at the measured cap height, not by eye.

Learned on reel-20 (2026-11-29), a 30 s Simon Sinek TEDx clip in the cordia look (first full cordia edit, local Mac):
- **Offer a low-res draft after every round of notes** (he asked each time): panel every 3rd frame + exact frames at
  every scene edge, 540x960, a few minutes. Every entrance must finish 0.3 s before its scene ends.
- **Literal visuals over drawn diagrams:** he replaced the golden-circle diagrams with an iPhone clip, a crowd vs one
  red coat (Codex) and a MacBook clip with the line on it. Use his stock clips as the whole picture of a beat.
- **Captions: one line per sentence, words fade in as spoken, white Inter Bold 42 with a soft drop shadow** (hand-set
  lines, word starts snapped to speech after pauses). Over a light shirt, titles go OVER with a shadow, never screen.
- **Cut and time from the voice envelope, not Whisper words** (up to 0.5 s off on a long talk); check each line for a
  camera cut to a wide shot and take the same line from a better shot.
- **After Effects:** frame-exact needs whole-frame maths + 0.4 frame aim; once he edits the .aep by hand, only add
  with add-only scripts (`projects/reel-20/ae/add_showcase.jsx`), never rebuild or save for him.
- **Codex images bring Instagram's "AI info" label** (OpenAI C2PA tags, which After Effects carries into renders).
  Say so before using a photoreal Codex image; to remove the label, swap it for real footage (Adobe Stock), never strip tags.

Learned on reel-21 (2026-12-01), a Huberman podcast clip with blur-in text from a Pinterest reference:
- **Moving text must be drawn at sub-pixel positions** (warpAffine on premultiplied RGBA, float x/y/scale),
  never rounded to whole pixels: slow drifts stepped and he felt the sample was "choppy". `place()` in
  `projects/reel-21/work/text_fx.py`. Let blur fade to zero, never switch it off at a threshold.
- **"Vary the movement, not just fade":** measure each entrance type of the reference (rise, slide, punch,
  letters) with `projects/reel-21/reanimate/text/track.py` + `check.py` and give each phrase its own.

Learned on reel-23 (2026-12-02), a trial-reel remake of his viral Hyrox grandma reel:
- **Head-pop facecam: his arm must run off-screen,** or a hand entering from his camera's edge looks stuck on ("somebody
  else's palm"). Composite in one pass; gate rembg with MediaPipe. `projects/reel-23/work/bubble.py`.
- **No project for an old reel? Recolour the render:** un-composite from black, re-composite on white, protect photos
  and his cut-out. `projects/reel-23/work/recolor.py`.
- **Give a time estimate when a render starts and start parallel matte workers up front;** he asked "how long?" and
  "is it done?" three times. Check a full-res frame of every graphic type before a recolour preview.

Learned on reel-24 (2026-12-03), a Roxie Nafousi podcast clip in a Brazilian reference's look (local Mac):
- **Effects sparingly:** light leaks about twice per video, a texture burst once, sound effects on a few key moments
  (not every cut or word). He cut a first pass that had them everywhere. `LightLeak` / `PaintBurst` in
  `projects/reel-24/work/text_scene.py`. Never a boom on a card change ("too jarring"), never ring shapes in textures.
- **ElevenLabs on the Mac:** key in `~/.config/elevenlabs/key` via `tools/eleven_key.py`; save it with a hidden-input
  script in a Terminal panel tab (a `!` command can't take input). Count frames with `-c copy -f framemd5`.

Learned on reel-25 (2026-12-04), bulking day 62 hooks:
- **Text never covers his physique, not just his face:** when a split goes full screen, move captions and labels off
  the arms (below the hands or above the head). He caught captions over his biceps in the stills.

Learned on reel-25 wrap-up (2026-12-10), bulking day 62:
- **The hook starts on his first word** (cut to 1 frame before the voice onset; "breathing space is risky"), and hook
  contrast labels are on screen from frame 1 so the contrast reads before he says it.
- **Read an ambiguous note against what's on screen:** "Day 62 pop" was the intro card, not the band chip. Ask or show one still.
- **His song: drops on the biggest cuts, cuts on the beat, music clearly audible** (voice about 13 dB over it).
  `projects/reel-25/work/music_v8.py`, `retime_beats.py`. Exercise clips show one full rep.

Learned on reel-27 (2026-12-09), a rep range reaction reel:
- **Reaction hooks: the other clip starts the moment his camera lands** (0.6 s, not 1.0): "Attention is money."
  Render each beat to its own file so a note re-renders one beat only (`projects/reel-27/work/beats.py`).

Learned on reel-28 (2026-12-16), Day 73 belt squat with a Berserk poster behind him:
- **A graphic "behind" him needs a union of mattes:** MediaPipe alone dropped his forearm on every rep; max it with
  rembg u2net_human_seg per frame, and trace moving machine parts (the handle) as tracked splines. Check stills
  across every rep, since his timeline note times are rough. `projects/reel-28/work/build/comp.py`.
- **The After Effects project is an offer, not a default** ("I don't want AE project" for a gym clip): ask once.
  Small one-off jobs (captions, an IG render) skip the reel-name claim until the repo is needed.

Learned on reel-29 (2026-12-17), Day 74 soya reply to a Reddit post:
- **Captions in the centre of the screen,** big (66 to 80 px); move them only off his face (reel-36 corrected reel-33), his physique and content
  meant to be screenshotted (recipes: on the card's bottom border). Low captions cost three rounds.
- **Reaction memes and GIFs go on raw:** no cut-out, circle or rounded corners, plain cut in and out, watermark
  cropped (`projects/reel-29/reactions.py`). One still per option before building a meme idea.
- **Music on a hard beat: clearly audible** (7 dB under, then he wanted the voice +4 dB, so about 11 dB); land the
  song's drop on the biggest cut by offsetting its start (`projects/reel-29/work/mix.py`).
- **Bulking series day reels get the top band (reel-25 style, pushed down):** ask about it at the brief.
- **Build render caches before parallel workers start** (a half-written card PNG cost 54 frames).

Learned on reel-31 (2026-12-19), a forearm flex + wrist curl reel:
- **Rep footage is one continuous take of 2 or 3 clean reps, cut bottom to bottom,** never several short rep pieces
  ("just abrupt cuts"). Skip setup and the drop at the end; show a walk-in to camera before a flex, keep flexes short.
- **Bulking series band: straight edge, no rounded corners** (`projects/reel-31/work/band.py`), and ask the day number
  at the start; never guess it from dates (guessed 75, it was 76). Short gym reels: static text, no animation.
- **Gym reel hook text: upper centre, one black box per line, inside the Instagram safe zone,** biceps and forearms
  clear (`projects/reel-31/work/text.py`). **HyperProfile posts never show in Instagram's own scheduled list;** say so
  when confirming a schedule and check the post went live after its time.

Learned on reel-33 and reel-35 (2026-12-22), said twice:
- **Assets and motion graphics must stay long enough to be seen:** at least about 2.4 s, longer with text, counted after the
  entrance has finished. Start each one with the line it belongs to, let it run on into the next line, and use fewer,
  longer visuals. Put the hold in seconds in the beat sheet.

Learned on reel-35 (2026-12-22), a myth-busting reel:
- **Never reveal the bluff before the punchline:** until his reveal line, on-screen text states the false claim as true
  (no "myth", no question marks, no crosses). Read the whole script for setup and payoff before writing any title.
- **The opening gets a text hook, not only a caption:** offer the position on real frames. Food behind him: caption on top, hook centred
  right above his head, him smaller and centred. `projects/reel-35/work/hook.py`.
- **Clean his voice (ElevenLabs isolation) before the first draft with music;** he heard vehicle horns that the noise floor did not show.
  Check on a spectrogram. **Music is an instrumental, from the song's most interesting part, drops on the big cuts**
  (`projects/reel-35/work/song_map.py`, `mix.py`).

Learned on reel-32 (2026-12-23), Day 78 fast metabolism myth:
- **"Can you do X?" gets a plain yes or no about exactly X, first, and is never a go for anything public.** He asked to share
  the reel to his story; I scheduled a different thing and explained around it ("Are you dumb?"). HyperProfile can't share a
  reel to a story, only the Instagram app can.
- **Bulking day reels: series band, captions on every part and one red accent are in the first stills.** Ask only the day
  number and the track. They came one by one here and cost five versions.
- **Voice clearly on top of the music from the first mix:** about 17 dB over a build-up, 14 dB after the drop on a busy track; on an
  instrumental or hard beat 12 and 10 dB (reel-35 asked for louder beats).
  `projects/reel-32/work/mix.py`. Labels on a meme are static, there from its first frame.

Learned on reel-33 (2026-12-23), Day 79 gaining fat on a bulk:
- **Captions run from his first word** (except while he reads out a DM that is on screen: no captions there, reel-37) **and sit in the middle,**
  never over his physique or his face (he said the face was fine on reel-33, then had it fixed on reel-36: put them on the wall just above his hair). For a small caption change: render low res and update the timeline directly, no stills.
- **Music stops 0.6 to 1.7 s before his big lines and the beat drops as he says them** (list `D` in `projects/reel-33/work/mix.py`). Offer it on every talking reel.
- **Abstract idea on screen: get the logic from him in words first,** then show options of exactly that logic with real photos and objects
  (two glasses, pipe with a valve: `work/glasses.py`, `work/fork.py`). Six drawings of my own ideas were "the most stupid thing".
- **A silent camera move at the start is his hook:** never trim it, speed it up so he speaks within about 0.45 s.
- **AI label:** check the finished file for tags before warning him; never edit a file to hide AI.

Learned on reel-36 (2026-12-23), Day 81 soy chunks myth:
- **Captions right in the first low-res** (four of seven versions went on them): none under a big text hook, never on his face, arms or physique, on the divider in a
  split, on the wall above his hair in a full talking shot, just below the middle in gym shots, one short line at a time, key words on a red box, no black bar.
  `projects/reel-36/work/captions.py`.
- **HDR on his muscles only is the default for physique shots:** skin full, face 40 %, room untouched. `projects/reel-36/work/hdr_body.py`.
- **"See notes" = the timeline page's notes.** Fix every scene of that kind, read them again before finishing, mark them done.
- **Scheduling: say the weekday, date and India time back, show the post caption and the cover, then schedule on his yes.** Never use a stranger's photo as the joke.

Learned on reel-36 versions (2026-12-27), fresh-visual re-cuts of a posted reel:
- **No photo or clip may cut him off (head, arms, hands), in any version.** He caught cropped training clips in a wide panel and said it must not happen again. Upright phone clips never go into a
  wide or square box: stand two side by side (540 px each) or give them the full height. Run `projects/reel-36/versions/work/check_crop.py` before every render (it finds his body in the full raw frame
  and measures what the crop keeps) and look at the first, middle and last frame of every clip. Same for people's hands and bowls in made pictures.

Learned on reel-33 versions (2026-12-27), five fresh looks of one reel:
- **One engine, one small table per version** (places, colour, shapes, pictures, speed): `projects/reel-33/versions/work/vx.py`. Never mirror a talking shot to fill its sides (his head showed twice): stretch the wall.
  Find the biggest scale where his whole head and beard fit over the entire scene (`fit_s` in `kit.py`), and match the loudness again after a speed change.

Learned on reel-37 (2026-12-24), Day 82 "Top 9 alternatives to lifting weights":
- **An asset that shows the opposite of the line: say so in one sentence before building.** A confident model on "low confidence" cost a whole version.
- **Say the defaults once, then carry on; never resend a question list.** He answers one thing at a time.
- **Assume a talking reel is a bulking day reel:** series band (chip "DAY ?") and skin HDR in the first low res, so the final moves nothing. Under the band a split's divider sits at y 960, not 1060.
- **No captions while he reads a chat that is on screen.** Meme endings: first flash on the frame after his last word, its own sound moved onto that frame, about 1.5 s.
- **"Same soundtrack as Day 80" = same song, start point, drops and stops before the big lines:** copy `projects/reel-37/work/mix.py`. Full final in one command: `work/final.py`.

Learned on reel-38 (2026-12-25), a posing edit to his song:
- **Do only what he asked for.** Cuts, song and HDR means exactly that: no black and white, flashes, slow motion, split screens or added sounds, even if he says "amazing edit". Offer extras in one line.
- **Posing clips: crop close, but his whole physique (both arms, elbows, hands) stays in frame, always.** That beats hiding the tripod or machine: he is fine with those showing sometimes.
  Measure his body's width over every frame of the shot first. `projects/reel-38/work/extents.py`, `check_edges.py`, `build.py`.
- **Start each pose on the movement that brings the muscle into view,** not on the held pose. Put the timeline page up with the first low-res, music-only clips too (`work/plan_timeline.py`), and ask for the
  1080p / 4K originals at once when his uploads are 720p.

Learned on reel-39 (2026-12-26), a Christmas home montage from phone clips:
- **"Higher quality" = denoise, AI upscale, grade:** `projects/reel-39/work/build.py` + `sr.py`. Show a before / after sheet and a 3 s motion sample first; the full render is about 45 minutes for 28 s.
- **No family members in an edit unless he asks for them.**

Learned on the photo to manga character (2026-12-29):
- **Stylised person = redraw from scratch, never convert:** "her exact face, drawn" came out as "an animated version of her". Carry the likeness
  with 5 or 6 signature features, let the style rule everything else, and check that a person could hold the pose. Skill: `photo-to-manga`.
- **Check the face next to the photos before sending, never on its own** (he had to say "I'm not sure if this looks like her"). Take a style reference's
  costume and ink, never its scowl; likeness first with the person's own calm expression, then the bold look. `photo-to-manga` makes the side-by-side itself.
- **This repo is public:** never commit photos, drawings or descriptions of private people.

Learned on reel-41 (2026-12-30), Day 84 shoulder press race:
- **On-screen text is only what he asked for plus plain facts** (series, day, date, lift, weight, reps). When he cuts one line I invented, cut every line I invented in the same go.
- **Before posting, one message with the final, the full caption, the cover and what else is in the HyperProfile queue near that time;** then one yes / no question. "Just post it now" with an unseen cover: show the cover first.
- **Bulking day covers use the series template:** `sh projects/reel-41/cover/make.sh <day> <out.jpg>`, never a video frame.
- **Short reel: the song's drop by about 0:10,** on a moment that means something (the rep that beats the old record). `projects/reel-41/work/mix.py`.
- **Layout notes: point him to the Arrange tab** on the timeline page (drag, resize, type). Strength progress = two sets side by side with live rep counts: `projects/reel-41/work/scene.py`, `reps.py`.

Learned on reel-07 (2026-11-11), a meme template caption swap:
- **Post captions: explain, don't preach.** Approved after two rejected tries ("sounds AI", then "not rant"): two short
  plain paragraphs, what the clip shows, then the fitness point. No emoji, hashtags, CTA or rhetorical lists.
- **Meme templates:** keep the clip and sound bit-exact, swap only the caption, drop the other brand's logo (nothing
  in its place), proper brand spelling, hide channel marks with a small zoom. Code: `projects/reel-07/work/`.

