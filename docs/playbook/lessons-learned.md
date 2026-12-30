# Lessons learned: the short version

Read this file in full before every video and again before the stills. It holds only what applies to every video.
Everything else, word for word, is in `lessons/`, sorted by topic. **Open the topic files your video needs (table
below); don't read them all.** To see everything one reel taught: `grep -rnE "r36|reel-36" docs/playbook/lessons/`.

## Which topic file to open
| The video or the step | File in `docs/playbook/lessons/` |
|---|---|
| Bulking series day reel (most of his talking reels) | `bulking-series.md` |
| Cinematic, meme, podcast clip, reaction, posing, car, vlog, Kallaway or cordia look, intro, montage, manga person | `reel-types.md` |
| Fresh looks of a reel already posted (trial reels) | `trial-versions.md` |
| Copying a reference edit or animation | `reference-remakes.md` |
| Raw clips arrive: checks, split uploads, cut points, B-roll picks, HDR, upscale | `footage.md` |
| Captions, hook text, titles, covers | `text-captions.md` |
| Voice, music, drops, sound effects, levels | `audio.md` |
| Choosing or building an effect or graphic | `effects.md` |
| Cutting him or an object out of the picture | `cutouts.md` |
| Stills, drafts, renders, revisions | `workflow-rendering.md` |
| Export, file size, post caption, cover, scheduling | `delivery-posting.md` |
| He wants the After Effects project | `after-effects.md` |
| Codex, Lemo, voxel, Kimi, local Mac, a new tool, a failed install | `tools-setup.md` |
| A new kind of video, or planning visuals per line | `taste.md` |
| Unsure how to ask, or a note is unclear | `working-with-him.md` |
| Before the final check, or before scripted code edits | `mistakes.md` |

For a normal talking reel that is: `bulking-series.md`, `footage.md`, `text-captions.md`, `audio.md`, then
`workflow-rendering.md` and `delivery-posting.md` when you get there.

## Him and his picture
- His physique is the product. Whole body in frame (head, both arms, hands), his face visible in every physique shot,
  about 2 s or more each, and nothing over it: no text, label or effect. [r03, r12, r14, r25, r36, r38]
- Skin HDR is the default on physique shots: skin full, face about 40 %, room untouched. [r36]
- Cut-outs of him must be anatomically right. Check head, hair, hands and edges at full size. [r03]
- Real things stay real in a stylised edit: his footage, faces, food, celebrity photos. Style only what we make. [r11, r12]
- No family members, strangers' photos as a joke, or another brand's captions in an edit unless he asks. [r36, r39]

## What goes on screen
- Every spoken line needs something to look at that shows that line. Text alone is not a visual. For a list, show him
  the item-to-visual table first. If an asset shows the opposite of the line, say so before building. [r12, r14, r37]
- Every asset stays about 2.4 s or longer after its entrance has finished, longer with text. Fewer, longer visuals. [r33, r35]
- Motion is fluid: glides and soft fades, no overshoot pops, no hard swaps, no red strike-throughs. Moving text is drawn
  at sub-pixel positions. [r13, r21]
- For an abstract idea, get the logic from him in words first, then draw options of exactly that logic with real photos
  and objects. [r33]
- Write only facts on screen. Don't write what the picture already says, and don't invent lines. [r41]
- Never reveal the bluff before the punchline. [r35]
- Do only what he asked for. Offer extras in one line. [r38]

## Opening
- The hook starts on his first word, or on motion that is itself the hook (then he speaks within about 0.45 s). [r25, r33]
- The opening has a text hook, and contrast labels are there from frame 1. [r25, r35]

## Captions
- From his first word, exactly as each word is spoken, one short line at a time. None while a big text hook or an on-screen chat
  says the same words. [r18, r36, r37]
- Middle of the screen, but never on his face, arms or physique: on the wall just above his hair in a full talking shot,
  on the divider in a split, just below the middle in gym shots. [r29, r36]
- White with a soft shadow, key words on a red box, no black bar. Two fonts per reel at most. [r18, r36]

## Sound
- Clean his voice before the first draft with music and check a spectrogram for horns. [r35]
- Music from 0:00, instrumental under his voice, from the song's best part. The drop lands on the biggest cut, and the music
  stops just before his big lines and drops on them. [r11, r29, r33, r35]
- Voice over music: about 17 dB in the build-up and 14 after the drop on a busy track, 12 and 10 on an instrumental or hard
  beat. Measure on separate stems. [r32, r35]
- Effects sparingly: a few key moments, soft but clearly audible, no booms on card changes. [r13, r24]
- Cut audio from WAV decoded from the start, and choose cut points from the voice envelope and the picture. [r02]

## How to work with him
- Answer the question he asked first. "Can you do X?" gets yes or no about exactly X, and is never a go for anything
  public. [r32]
- He dictates by voice: read notes phonetically, restate them, ask one short question if one makes no sense. [r18, r32]
- Say the defaults once, then carry on. Don't resend a list of questions. [r37]
- When he dislikes an element, show 4 to 6 options on a real frame. Once a look is agreed, go straight to low-res. [r13, r36]
- Stills first, checked by you. Then a low-res draft on the timeline page. Full render only on his go, with an honest time
  estimate. [r14, r23, r32]
- Read the timeline notes again before finishing, and fix every scene of the same kind, not only the one noted. [r36]
- A note on one shot renders that shot only. A sound note keeps the picture (`-c:v copy`). [r27, r32]
- Before posting: final, full post caption, cover, queue, and weekday + date + India time in one message, then one yes or no
  question. [r36, r37, r41]
- Never guess the bulking day number. [r31]

## How this library grows
- A new lesson goes at the end of the matching file in `lessons/`, tagged with the reel, rule first, then the evidence.
  If it changes an older entry, edit that entry.
- Only a rule that applies to **every** video also goes here, merged into the line it belongs to. Keep this file under
  120 lines: if it grows, tighten or move something down to `lessons/`.
- What each tag means: `lessons/README.md`. Other docs: `docs/README.md`.

## Old section numbers
Older files say "lessons section N". 1 = `taste.md` and `working-with-him.md`, 2 = `reference-remakes.md`, 3 = `footage.md`,
4 = `cutouts.md`, 5 = `effects.md`, 6 = `text-captions.md`, 7 = `audio.md`, 8 = `workflow-rendering.md` and
`tools-setup.md`, 9 = `delivery-posting.md` and `after-effects.md`, 10 = `mistakes.md`. Bulking and kind-of-video entries moved to
`bulking-series.md`, `reel-types.md` and `trial-versions.md`.
