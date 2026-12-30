# Toolkit menu (read at the start of EVERY video, before the summary and again before the beat sheet)

Everything this repo can do, by what a moment in the video needs. Raw footage does not mean "talking head only":
for every beat, look down this list and ask "would one of these make this moment better?". Then offer the user the
best 3 to 5 ideas in the first summary, each tied to a time or line, and give every beat in the beat sheet a "tool"
column. He has had to name tools himself before ("you were not even aware that you had lemo opuscar"); this page
exists so that never happens again.

When a new skill, tool, kit or proven recipe is added to the repo, add a line here the same day (CLAUDE.md rule).

## The edit itself (pick one main playbook)
| Footage / ask | Skill |
|---|---|
| Him talking to camera, reply or reaction reels, podcasts, tutorials | `vibe-talking-head` (cuts, captions, punch-ins, B-roll) |
| Podcast / interview clip in the cordia look: full talking head, punch words as huge serif caps on the chest or behind him, examples as cards on light paper (phone cards, photo + name, retro windows, charts, #1 ___ checklists), fast B-roll bursts | `edit-like-cordia` (22 scene types, kit with `title` / `behind` overlay layouts in `kit/compose.py`; light paper + red #B4302F by his choice) |
| Education reel in the Kallaway look: top title, one graphic per line, him in a bottom strip with his head popping out, full-screen beats between | `edit-like-kallawaymarketing` (22 scene types, panel kit + `kit/compose.py`; cut with `vibe-talking-head` first) |
| A new creator's editing style as a reusable skill (any ~20 reels: CSV, links or folder) | `style-to-skill` (parent skill: `tools/style_study/` fetch, scenes, measure, base kit; writes `edit-like-<creator>`; tested on kallawaymarketing, `studies/kallawaymarketing/COMPARE.md`) |
| Vlog, day in my life, travel, camcorder REC look | `vibe-mini-vlog` (overlay pack, vertical) |
| AI clips (Veo, Sora, Kling, Flow) or a faceless video | `vibe-ai-footage` |
| Promo, launch, course, ad with variants | `vibe-launch-ads`, `launch-video` |
| Many versions from one template, every format | `vibe-bulk-videos` |
| Fresh looks of one posted talking reel (trial reels): new pictures, places, colour, speed | `projects/reel-33/versions/work/` (`vx.py` engine, `v1.py` to `v5.py` tables, `render.py`, `verify.py`, `check_crop.py`) |
| Music-led, audiogram, lyric, beat-synced | `vibe-audio-videos` |
| Copy a reference edit shot for shot | `lessons/reference-remakes.md` (reel-03 method) + `reanimate` for single animations |
| Clip reel from someone else's podcast or YouTube video (link) | `yt-dlp` download + reel-18 cut recipe (`projects/reel-18/work/cuts.py`, `make_audio.py`, `make_video.py`): envelope cut points, frame-snapped, 9:16 crop per camera |
| Not sure which kind | `vibe-editing-system` (entry point) |

## A beat needs something on screen besides him
| The moment | Tool | Notes |
|---|---|---|
| Explaining a why / how / history point | `vox-explainer` | torn paper, halftone, strips on twos; tested kit `example/` |
| Words on screen timed to speech in a talking-head or podcast clip (he liked it, reel-21) | `projects/reel-21/work/text_fx.py` + `text_scene.py` | blur-in words with varied entrances (rise, slide, letter by letter, big Anton words rising straight up with outline copies), sub-pixel drift, Helvetica Neue + Anton, white + amber; copy into the new project |
| Podcast clip in a mixed-type look: small Anton caps + big yellow Bodoni italic accent + glowing Anton punch word, a black card with Bodoni caps wiping in, a grid-paper card (reel-24) | `projects/reel-24/work/text_scene.py` (+ its `text_fx.py`) | `Card("black"/"grid")`, `Wipe`; two fonts (Anton + Bodoni 72), white + yellow #FFD41E; copy into the new project |
| Before/after showcase without After Effects (his grey-paper layout, before small left, after big right, his line at the bottom) | `projects/reel-24/showcase/showcase.py` | about 1 minute for 28 s; copy the paper PNGs from `projects/reel-21/showcase/media/` |
| A transition accent: light leak flash or grunge paint texture on a cut | `LightLeak`, `PaintBurst` in `projects/reel-24/work/text_scene.py` | use sparingly (his rule): leaks ~2 per video, texture once; swap cards under the white peak |
| A still photo (archive, his physique pic, Codex still, screenshot) | `photo-parallax` | 2.5D camera move, never a flat zoom; inside Vox cards via `parallax.js` |
| A story, metaphor or idea told as animation | `lemo-opuscar` | 99 film styles (watercolor, newsreel, chalkboard, pixel RPG...), Codex draws main characters |
| A dialogue skit, him plus a sidekick explaining | `voxel-reels` | blocky 3D characters, ElevenLabs voices, "Comment KEYWORD" end |
| Clay, crayon, paper-cut, doodle, mascot look | `vibe-stylised-animation` | no AI images |
| A number, stat, result, before / after | `animated-chart`, `milestone-reveal` | values stay exact |
| UI, app, data or kinetic type effect (button to player, chart morph, masked type...) | `motion-effects` | 16 effects |
| Cinematic opener or big title | `title-sequence-3d` | Three.js, neon signs in a rainy street etc. |
| Apple-style product moment, notch widgets | `apple-launch-film` | |
| Logo intro or outro | reel-05 recipe (`projects/reel-05/work/layers.py`, `scene.py`), `vibe-motion-graphics` | |
| Cover GIF, loop for a newsletter | `loop-cover`, `newsletter-promo` | |
| Comparing three AI outputs side by side | `model-showdown` | |
| Turn a reference reel's moves into a plan | `reference-to-motion`, `motion-brief-writer`, `motion-prompt-writer` | |
| Copy one animation he liked (title pop, transition, caption style) | `reanimate` | measured against the reference |
| Real footage or a real photo he didn't film (places, crowds, products, 4K B-roll) | `adobe-stock` skill (his Adobe Stock account via the Adobe connector) | search is free; licensing only on his yes to exact IDs; vertical first; log IDs in `assets/stock/STOCK.md` |
| Missing footage, any image at all (food, gym, props, backgrounds, clean plates) | Codex image generation | `codex exec ... "Generate an image: ..."`, reach for it first (photoreal ones bring Instagram's AI label: C2PA tags) |
| A real person as a manga / anime character (avatar, sticker, character for a story) | `photo-to-manga` | photos + a style picture -> Codex redraws from scratch, then a pose and face fix round; `kit/avatar.py`; photos and drawings stay out of git |
| A manga look around real photos | reel-12 kit `projects/reel-12/work/mg/` | real food and photos stay unfiltered |
| Retro game / 8-bit look | reel-11 pixel RPG layer + 8-bit music `projects/reel-11/scene.py`, `work/music.py` | |
| Premium podcast look: gold serif keyword captions, halftone / gold / dark cutaway cards | reel-18 `projects/reel-18/work/style.py` + `render2.py` | Codex paints the cutaways |
| Hand the edit over as an After Effects project (every layer editable) | `ae-export` skill + `tools/ae_export/` (`ae.py` helpers, `build_lib.jsx`, README); reference build `projects/reel-18/ae/make_manifest.py` | local Mac builds the .aep; cloud sends a bundle |
| Show the edit as a BEFORE / AFTER showcase (raw B&W next to the edit, orange paper) | reel-18 `projects/reel-18/work/showcase.py` (`SHOWCASE=1`) | |
| Gym B-roll to ask for or tag | `docs/library/cinematic-gym-shotlist.md` | 35 named shots |
| Before / after showcase INSIDE his After Effects project (light grey paper, raw "before" small left, final "after" right, rounded corners, handle) | `projects/reel-20/ae/add_showcase.jsx` (add-only DoScript, never rebuilds or saves; render via the app's render queue, 33 s) | style from his reference screenshot (reel-20) |
| Literal B-roll for a line ("someone using an iPhone", "status quo") | his stock clips (compose `broll` segment) or a Codex photo with a slow push; slight cordia grunge `grunge()` in `projects/reel-20/work/compose.py` | he replaced drawn diagrams with these (reel-20) |
| A page-made style edit on the Mac without Node | `projects/reel-20/work/render_panel.py` (headless Chrome per frame, timeout + retry) + compose copy reading PNG frames (`panel_dir`), low-res draft = every 3rd frame + scene-edge frames | |
| Titles from a page into After Effects exactly | `projects/reel-20/mg/panel/measure.html` (measures every text node: box, baseline, font, timing) + `projects/reel-20/ae/make_manifest.py` | load web fonts first, install them for AE |
- **Graphic panel that pushes his footage down (split push), captions placed off his skin per line:** `projects/reel-25/work/body_scene.py` (`frame()`), `projects/reel-25/work/caption_place.py` (MediaPipe skin mask -> `cap_y.json`). [reel-25]
- **Series band on the whole reel** (slim 200 px paper band, series name left, red day chip right, applied as a last pass): `projects/reel-25/work/band.py`, `apply_band.py`. Series intro card ("DAY / 62"): `series_title()` in `body_scene.py`. [reel-25]
- **Two real glasses filling, one overflows** (too much vs enough: calories, protein, volume): photo based, code animated, `projects/reel-33/work/glasses.py` [r33]
- **One cause, two outcomes: pipe with a valve that turns** ("train hard and it builds muscle, don't and it's stored as fat"): `projects/reel-33/work/fork.py` [r33]
- **His waist growing week 1 to 4 with a measuring tape** (his real selfie + Codex edits of it): `selfie()`, `tape()` in `projects/reel-33/work/broll.py` [r33]
- **Series band, chosen per shot** (push down, cover, or shrink the graphics): `finish()` in `projects/reel-33/work/band.py` [r33]
- **Captions with a spot per shot, red box key words, Roman Hinglish:** `projects/reel-33/work/captions.py` [r33]
- **Instagram DM on screen** (code-built bubbles, sender hidden by a red pen scribble, his reply pops in; no "AI info" label): `projects/reel-32/work/dm/` [r32]
- **Claim hook "this turns you into that"**: before / after person, the food between them, a self-drawing arrow, claim on the seam: `projects/reel-36/work/hook/` [r36]
- **Study card that glides up, then result rows land on his words** ("NO CHANGE"): `projects/reel-36/work/scenes.py`, `work/render.py` [r36]
- **Two-photo before / after meme cut on the beat** (still photo + "pov" caption, hard cut, Noto Sans extra bold in cream): `projects/reel-40/scene.py`, `render.sh` [r40]
- **Fast gym montage under the last lines** (7 shots cut on the song's hits, one line per shot) **and captions on the split divider with red key words**: `projects/reel-36/work/gym/make.py`, `work/captions.py` [r36]
- **Chat hook: Instagram chat fills the top third, messages land as he reads them, red "Top N" strip under it**: `projects/reel-37/work/hook/chat.html` + `work/render.py` [r37]
- **Reddit post with zoom and highlighter lines on his words**, above his talking head: `projects/reel-32/work/comp/comp.py` [r32]
- **Series band without pushing him down** (when the push would cut his chin): `projects/reel-32/work/band.py`; clean hair for a pop-out on a light ground: `projects/reel-32/work/hair_matte.py` [r32]
- **Opening with food (or any clip) behind him and a text hook above his head**, him cut out, smaller and centred: `projects/reel-35/work/hook.py`, `meal()` and `meal_matte()` in `work/comp.py` [r35]
- **Study on screen with highlighted words and one bar per dose**, plus a "60 g, only 30 g absorbed" block graphic: `projects/reel-35/mg/panel/index.html` [r35]
- **Raw reaction meme or GIF** (laid straight on the plain talking head, top right, hard cut, GIF at its own fps, watermark cropped; or a meme clip as a plain box over his face): `projects/reel-29/reactions.py`
- **Recipe / screenshot cards** (Codex photoreal dish photo, title, macro chips, ingredients and method, slide on each "this"): `projects/reel-29/recipes.py`
- **Meme still with a speech bubble and "You" / "Me" arrows** drawn in: `projects/reel-29/meme.py`
- **Social post on screen with the circle head pop at bottom centre**, camera zooms and marker highlights on his words: `projects/reel-29/scene.py`

## Effects on his real footage
| The moment | Tool |
|---|---|
| Cut-out, text behind him, background swap, glow or outline, disappear, slow-mo, split screen | `vibe-vfx` |
| Light-snap silhouette, rim light build, glowing outline, pixel-to-clear, burnt film | reel-03 `projects/reel-03/work/build/fx.py` |
| Mattes on hard backgrounds (floral sofa, hands, hair) | `projects/reel-02/work/refine_matte.py`, `projects/reel-03/work/matte/make_c07_alpha.py` |
| Snap pull-out, slow drifts, feeling-word overlays | reel-04 `projects/reel-04/work/build.py`, `overlays.py` |
| Meme template caption swap | reel-07 `projects/reel-07/work/` |
| Graphic on the wall BEHIND him and a gym machine (poster, panel), limbs and moving handle kept in front | reel-28 `projects/reel-28/work/build/comp.py` (MediaPipe + u2net union, `u2run.py`), `handle2.py`, `track.py` |
| Reaction facecam bubble, head and hand popping out (corner circle, clip shrunk to top right) | reel-23 `projects/reel-23/work/bubble.py` |
| Repost a viral reel as a trial reel: new layout, palette swap of the rendered graphics (black/red -> white/red), 1.1x | reel-23 `projects/reel-23/work/recolor.py`, `render.py` |
| Make a vertical version, upload-safe export | `reel-export` |

## Sound (every edit)
| Need | Tool |
|---|---|
| Real SFX on every cut and key moment | `tools/openverse_sfx.py` (first choice) |
| Place real sounds on exact frames, make missing ones, listen back | `real-sfx` skill (Clipwing), `earshot` (`~/.local/earshot/bin/earshot make` / `rank` / `critique`), `real-sound` process |
| Kallaway look variants and a live style picker | `edit-like-kallawaymarketing`: `kit/themes/light-tone.css` (light grey screentone, Permanent Marker accent, red key-word phrase captions; reel-13), `kit/stylepicker/build.py` (live picker page, saves picks to its db), `kit/make_seq.py` (his clips inside cards), fluid motion engine (`soft`, `data-keys`, `data-ease`, `data-seq`) |
| Soft, satisfying SFX at an audible level | `projects/reel-13/work/sound/mix_sfx.py` (peaks on event frames, +17 dB pass, 9 kHz low-pass, bus limiter) + `earshot make` / `earshot critique` |
| Music, extra SFX, voice, voice clean-up | ElevenLabs (`/v1/music`, `/v1/sound-generation`, TTS, `/v1/audio-isolation`) |
| Transcript with word timings | `tools/transcribe_elevenlabs.py` (never Whisper, unless he asks: mlx-whisper on the local Mac) |
| Captions exactly on each spoken word | reel-18 `projects/reel-18/work/align_words.py` + key-word check (`lessons/text-captions.md`) |
| Captions as one line per sentence, each word fading in as spoken (his reel-20 choice) | `reveal` mode + hand-set `caption.lines` in `projects/reel-20/work/compose.py`; word starts snapped to speech runs after pauses |
| A full mix: music ducked under the voice, Openverse SFX on their frames, ambience bed, -14 LUFS | `projects/reel-20/work/mix.py` + two-pass loudnorm (`lessons/audio.md`) |
| Original chiptune / code-made music | reel-11 `work/music.py` |
| Remove the lyrics from his song (instrumental under his voice) | ElevenLabs isolation on the used section + spectral mask: `projects/reel-22/work/music/remove_vocals.py`, check with a second isolation |
| One edit, several hooks = several reels: music drop on the body, each hook gets the build-up | `projects/reel-22/work/sound/mix_music.py` |
- **Fit his own song to the edit:** drops on the biggest cuts, break stretched by whole beats, cuts snapped to the beat grid, ducking keyed from the voice: `projects/reel-25/work/music_v8.py`, `projects/reel-25/work/retime_beats.py`. [reel-25]
- **Song's build-up too short for the cut:** repeat two matching bars so the drop still lands: `projects/reel-32/work/mix.py` (also the +4 dB voice boost that leaves music and effects untouched) [r32]
- **Map a whole song and match two drops to two cuts** (every silence before a drop, bass hits per 4 s): `projects/reel-35/work/song_map.py`, mix with the speech range dipped under his voice `work/mix.py`, check `work/mix_check.py` [r35]
- **Music stops before a big line, beat drops on the word:** list of drops `D` in `projects/reel-33/work/mix.py` (needs a song with a steady bar grid) [r33]
- **Horns or street noise under his voice:** ElevenLabs `/v1/audio-isolation` on the cut voice, then compare spectrograms and transcripts (`lessons/audio.md`) [r35]
- **Song with speech over it, best part found by measuring:** bass per second map `projects/reel-41/work/song.py`, then `work/mix.py` puts the drop on a chosen frame and opens on a whole sentence (hidden 0.6 s cut in a pause) [r41]
- **Meme as the last beat, no gap after his last word** (own sound moved onto the flash, music stops): `load_boom()` in `projects/reel-37/work/render.py`, `BOOM` in `work/mix.py` [r37]
- **Joke list with real papers (picture + marked paper on top, him below), music stops and drops, explosion ending:** `projects/reel-37/work/scenes.py`, `mix.py`, `render.py`; one-command full-size final with skin HDR and series band `work/final.py` [r37]
- **His own song, drop on the biggest cut** (start offset = drop time minus cut time, music from 0:00, ducked from the voice, voice-up by compressing the voice stem): `projects/reel-29/work/mix.py`

## Seeing and reviewing the edit
| Need | Tool |
|---|---|
| Older one-still version of Arrange (use Arrange below instead) | `projects/reel-41/work/editor/` (`make.py`, `template.html`; the page saves `layouts/current`, `work/scene.py` renders `work/layout.json`) |
| He wants to see every track, trim cuts himself, hear trims at once, pin notes at exact moments | `timeline-editor` skill, `tools/timeline/` (one private page per video, made at the rough cut, republished every version) |
| He wants to move, resize, type or time the texts and clips himself | **Arrange** tab on the timeline page (`timeline-editor` skill, section Arrange; `tools/timeline/arrange.js`, first use reel-41) |

- **Cleaner full-size final** (cut rebuilt near lossless from the raw take, 92 s in 5.5 minutes): `projects/reel-33/work/make_base.py`, `final.sh`, `render_final.py` [r33]
- **Several new looks of one finished reel, each at its own speed with normal voice pitch**, with crop, word and scene-change checks: `projects/reel-35/versions/` (README there) [r35]
- **Full-size final from parallel parts** (45 s in about 2 minutes on 4 cores): `projects/reel-35/work/final.sh` [r35]

## Session tools
`session-handoff` (move to a new chat), `vibe-wrap-up` (end of session lessons), `brand-intake` (his brand files for
the motion pack), `tools/seek_render.mjs` (render any `window.seek` page), `tools/lemo.sh` (Lemo commands).
- **Cover for any bulking day, one command:** `sh projects/reel-41/cover/make.sh 85 /path/cover_day85.jpg` [r41]
- **Strength progress race** (two sets side by side, same start, live rep counts from plate tracking): `projects/reel-41/work/reps.py`, `scene.py` [r41]
- **A picture he sends as the reel's background,** darkened only behind the text: `projects/reel-41/work/bg.py` [r41]
- **HDR on his body only, room untouched, face at half strength:** `body()`, `grade()` in `projects/reel-33/work/broll.py` [r33]
- **HDR on his skin only, for moving clips (no flicker) and photos:** `projects/reel-36/work/hdr_body.py` [r36]
- **HDR / clarity look for muscles (reel-31):** `projects/reel-31/work/hdr.py`, per-frame cv2: large-radius local contrast on lightness, mild CLAHE, fine sharpening, +12 % saturation; highlights and shadows protected. Makes veins and muscle lines pop; about 40 s for 17 s at 720p.
- **Posing clips to his song: plain cuts on the beat, tight crops, skin HDR** (16 s draft in 50 s): `projects/reel-38/work/build.py`; timeline page for an edit with no voice: `work/plan_timeline.py` [r38]
- **Low-res, dark or grainy clips made cleaner and sharper** (motion-aligned denoise, Real-ESRGAN AI upscale, warm grade with glow; 3.5 s a frame): `projects/reel-39/work/build.py`, `work/sr.py`, comparison sheet `work/before_after.py` [r39]

**Any clip or photo of him in a panel, card or split:** `projects/reel-36/versions/work/check_crop.py` checks that the crop keeps his whole body (run before each render).
