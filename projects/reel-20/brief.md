# reel-20 brief: "Start with why" Apple clip, cordia style

Source: Simon Sinek, "Start with why", TEDxPugetSound 2009 (youtube u4ZoJKF_VuA), 480p, the Apple section.
Raw cut v1 approved for framing (crop, full screen 1080x1920): `out/reel-20-v1.mp4`, 28.43 s, pieces in `work/build.py`.
Word times on the cut timeline: `work/words_cut.json` (Whisper on `work/audio/cut.wav`, user asked for Whisper).
Style: `edit-like-cordia` (light paper default, one red #B4302F, yellow glow only on dark paper).

## Idea
His own flip chart, the golden circle (WHY / HOW / WHAT), is the reel's spine (type 19, metaphor carried through):
the boring ad lives on the outer ring (WHAT), Apple's real message starts in the red centre (WHY), and an arrow draws
inside out. The one turn ("Here's how Apple actually communicates") is the only dark paper beat.

## Planning table (cut timeline)
| # | time | spoken words | layout | type | on screen | reference |
|---|---|---|---|---|---|---|
| 1 | 0.00-2.30 | "If Apple were like everyone else," | title | 04 | Frame 1: small lead-in "if apple were like" + huge 2-line serif caps "EVERYONE / ELSE" on his chest | 04-title-over-aroll |
| 2 | 2.30-4.61 | "a marketing message from them might sound like this." | panel | 09 | He shrinks into a photo card on light paper; caps label "SIMON SINEK, TEDx 2009"; line under: "how leaders *inspire*" (italic serif) | 09-photo-card-name |
| 3 | 4.61-6.20 | "We make great computers." | panel | 18 | The boring ad: a cursor types "WE MAKE GREAT / COMPUTERS" in a plain outline box | 18-typed-question |
| 4 | 6.20-9.94 | "They're beautifully designed, simple to use, and user-friendly." | panel | 19 | The golden circle appears, camera on the outer ring (WHAT); grey marker writes "beautiful" 6.50, "simple" 7.50, "user-friendly" 8.62 around it; the centre WHY sits empty and grey | 19-metaphor-object, 12-numbered-checklist (write-on) |
| 5 | 9.94-11.00 | "Want to buy one?" | full | 07 | A-roll, caption "want to buy one?" | 07-full-aroll |
| 6 | 11.00-12.80 | "Meh." | title | 04 | Huge "MEH." lands on his chest at 12.00, no lead-in | 04-title-over-aroll |
| 7 | 12.80-15.20 | "Here's how Apple actually communicates." | panel (dark) | 16 | The turn: dark paper with only the text "HERE'S HOW APPLE / COMMUNICATES" in yellow glow caps, nothing else (user note) | 16-dark-glow-title |
| 8 | 15.20-17.40 | "Everything we do," | full | 07 | A-roll, caption "everything we do" | 07-full-aroll |
| 9 | 17.40-20.10 | "we believe in challenging the status quo." | panel | 19 | Back to the circle: camera glides into the centre, WHY fills red, marker writes "challenge the status quo" inside it (lands 18.82) | 19-metaphor-object |
| 10 | 20.35-23.25 | "We believe in thinking differently." | full, then title | 04 | A-roll with caption, then "THINK" (21.82) / "DIFFERENT" (22.10) as huge caps on his chest (user note: moved from behind his head, which hid the word) | 04-title-over-aroll |
| 11 | 22.87-25.00 | "We just happen to make great computers." | panel | 19 | The circle pulls back to all three rings; a red arrow draws from WHY out through HOW to WHAT; "great computers" lands last on the outer ring (23.98) | 19-metaphor-object |
| 12 | 25.00-26.02 | "Want to buy one?" | full | 07 | A-roll, caption "want to buy one?" (same words as row 5, now it works) | 07-full-aroll |
| 13 | 26.02-28.43 | "People don't buy what you do, they buy why you do it." | title | 05 | Spaced small caps build on his chest as spoken: "PEOPLE DON'T BUY / WHAT YOU DO / THEY BUY", then one big red serif "WHY" lands at 27.56; fade to black | 05-spaced-word-build |

Time share: A-roll (full, title, behind) 13.6 s = 48 %, paper 14.8 s = 52 % (cordia: about half and half).
Changes in the first 5 s: 3 scenes (title, photo card, typed ad).

## Things to settle before the build
- **Caption height y 980, not 1272.** In the crop his handheld mic runs from about y 1130 to 1700, right where the
  default caption sits. y 980 is the free strip between his chin and the mic.
- **Title contrast.** cordia screen-blends off-white titles on a dark shirt; his shirt is light salmon, so a screen
  blend would nearly vanish. Plan: normal blend with a soft dark shadow (or a dark grade on the chest area only).
  Check in the stills.
- **Word behind him (row 10):** the white flip chart is at the left edge of the crop; the cream word could get lost
  there. Check in the stills; fallback is ink-coloured caps.
- **Ending hold:** "WHY" lands 0.87 s before the end. His taste wants about 1 s, so hold the last frame about 0.5 s
  under the fade.
- **Assets:** no outside assets needed. Photo card and head sticker are frames from the talk (matte for the sticker).
  The golden circle is drawn in the kit.
- **Credit:** TEDx talks are CC BY-NC-ND; credit "Simon Sinek, TEDxPugetSound" in the post caption.

## Sound cue sheet (house default, `rules/sound.md`)
| time | event | sound |
|---|---|---|
| 0.00 | music in | calm modern bed from 0:00, about 18 dB under the voice |
| 0.00 | EVERYONE ELSE lands | soft low hit |
| 2.30 | shrink into photo card | paper slide |
| 4.61-6.20 | typing | soft keyboard ticks |
| 6.50 / 7.50 / 8.62 | marker words | marker strokes |
| 12.00 | MEH. | soft low thud |
| 12.80 | light to dark | air swell into low thud |
| 17.40 | glide into WHY | soft cloth whoosh |
| 22.87 | arrow draws | pencil line |
| 27.56 | WHY lands | soft boom (biggest word of the reel) |

## v3 notes (user, on the v2 low-res draft, 2026-11-29)
| draft time | note | change |
|---|---|---|
| 5 s | remove the box around the text, add a vignette | typed caps straight on paper, dark radial vignette |
| 8 s | visual of someone using an iPhone, no text, captions needed; get rid of the circle diagrams | Codex photo `assets/codex/iphone.png`, slow push, white captions; all three circle scenes removed |
| 19 s | a visual that represents the status quo | Codex photo `assets/codex/statusquo.png` (grey crowd one way, one red coat against it), slow push, captions |
| 24 s | MacBook, screen says "We just happen to make great computers" as it is said, default typography | Codex photo `assets/codex/macbook.png`, words in the serif caps on its screen, each on its spoken word |
| 26 s | split into "People don't buy what you do" / "they buy why you do it", emphasise the two phrases | 13a: lead + WHAT YOU DO (white caps); 13b: lead + WHY YOU / DO IT (red caps) |
| all | drop shadow on white captions; 21 s caption hard to read, make it white | captions white with a soft drop shadow on all footage and photos; dark ink only on the plain paper card scene |
Codex prompts: `work/codex_images.sh`. The golden circle idea is dropped: literal visuals instead.

## v4 notes (user, on the v3 draft)
| draft time | note | change |
|---|---|---|
| all (10 s example) | captions: the sentence on one line, words animate in one by one as spoken; font +2 | hand-set caption lines (plan `caption.lines`), each word fades in on its start (snapped to the voice after every pause), Inter Bold 40 -> 42 |
| 8 s | replace the iPhone image with his video | stock clip `raw/AdobeStock_1710799570.mov` from 2.0 s, b-roll layout, captions on |
| 18 s | slight grunge, cordia reference style | grain every frame, dust specks, faint scratch, lifted blacks, warm tint (`grunge()` in work/compose.py) |
| 24 s | his MacBook-opening clip; white text "We just / happen to make / great computers", same font | `raw/AdobeStock_2161391571.mov` from 1.6 s (lid opens across the scene), white serif caps 125 px keyed over it, each word on its spoken time |
Stock clips are not in git (raw/). Ask for them again in a new session.

## v4 render and sound (2026-11-29)
- Master: `python3 work/render_panel.py --at <needed times>` (graphics frames), `python3 work/compose.py plan.json -o out/master_v4.mp4 --crf 14`,
  `python3 work/mix.py` then two-pass loudnorm to -14 LUFS / -1 dBTP (`work/audio/mix_norm.wav`), mux.
- Files: `out/reel-20-v4.mp4` (crf 18, 40 MB), `out/reel-20-v4-send.mp4` (two-pass 7.5 Mbps, 28 MiB, SSIM 0.990).
- Music: "Future Inspiration" by Soundrider/Dope (Jamendo, CC BY 3.0) from 0:00, about 17 dB under the voice while he talks.
- SFX cue sheet: `CUES` in `work/mix.py` (Openverse, peaks on frames).
- Credits for the post caption: Music "Future Inspiration" by Soundrider/Dope (CC BY 3.0). Sounds: "Footsteps on hard floor
  indoors" by Jake Williams (CC BY 3.0), "Riser 26" by Eelke (CC BY 4.0). Talk: Simon Sinek, TEDxPugetSound.

## v5 (2026-11-30): Instagram "AI info" label fix
- Cause: the Codex status quo image (`assets/codex/statusquo.png`) carries OpenAI C2PA Content Credentials ("made with
  ChatGPT"), and After Effects carried them into its renders; Instagram reads them and labels the reel.
- Fix: 17.25-20.35 is now the real Adobe Stock clip 563426743 (Shibuya crossing crowd, vertical HD, from 3.15 s, slight
  grunge kept), logged in `assets/stock/STOCK.md`. No AI images remain in the reel.
- Render: only 17-21 s re-rendered (`NO_AUDIO=1 python3 work/compose.py plan.json --start 17 --end 21`), spliced into
  master_v4 (part frame i = master frame 509+i; the part's first frame is a seek edge, so master 0-509 + part 1-119 +
  master 629-end), mix unchanged. Only 17.25-20.32 changed. `out/reel-20-v5.mp4`, `out/reel-20-v5-send.mp4` (28 MiB),
  0 C2PA hits (the Codex PNG has 26, the old AE render 14).
- After Effects: `ae/swap_statusquo.jsx` swapped the layer in his open project (add-only style, not saved) and removed
  the unused Codex item; `make_manifest.py` builds it the same way.
