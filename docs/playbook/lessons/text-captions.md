# Text and captions

Read when: Any captions, hook text, titles or covers.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Book-font captions he picked (Day 63, reel-28 session):** yellow #FFD23F, EB Garamond 600 at 66 px with a soft
  shadow, centred low in the frame (top about 1290 px). Showing three font samples first got a one-letter answer. [r28]
- **Caption fonts must read at a glance (reel-40):** he rejected Playfair Display (thin strokes) and Permanent Marker as "not as readable"; Noto Sans, Courier Prime bold and Anton passed. For a different look use another clean bold font. [r40]
- **Captions must appear exactly as each word is spoken (reel-18 v4).** Hand-set item times and Whisper times
  were both off (Whisper early by 0.2 to 0.8 s, and once 0.8 s late across a pause), and he saw "But I'll know"
  land late and "Face of the work" flash by. What worked: slide Whisper's word pattern over the voice envelope per
  word (`projects/reel-18/work/align_words.py`), then check every key word by transcribing 0.9 s of audio starting
  at its measured time (and 0.9 s before it) and fix the outliers by hand from the envelope. Each word starts its
  slide 0.06 s before it is heard. A caption group starts on its first spoken word and holds until the next group
  starts; move a cutaway's start rather than cut a key phrase short (aim for about 1 s or more on a key phrase). [r18]
- **Caption and card text taste (reel-18 v3 notes).** He wants every word to slide in from the RIGHT with an
  eased fade as it is spoken (word by word, not whole lines), and groups to leave the same way to the left; tight
  line spacing (about 0.9 x the font size for the serif, 1.1 for sans); captions low enough to stay clear of the face
  (block centre about 1420 of 1920). Only two fonts in a reel (Bodoni + Helvetica Neue here): a third heavy
  condensed face for big words read as "the font changes". Polaroid frame transitions were too fast to register the
  next text, so he had both removed. Endings: no zoom on a frozen frame and no pause, just fade to black right after
  the last word. A literal visual (scissors cutting paper for "cut a corner") lost to one from his world (a lifter
  racking a half rep). He sends overall notes plus timed notes and wants "confirm you understand" before the build.
  Code: `draw_block()` in `projects/reel-18/work/style.py`. [r18]
- Captions sit on a handheld mic at about 1440 px; ask about caption height at the stills step when he holds a mic. [r01][r02]
- Keep text off his face and beard: move the picture (crop) rather than the text when a centred word lands on the face. [r03]
- A caption over the brightest glow is hard to read: move the picture so the glow sits below the caption line, and give
  captions over footage a soft dark halo. [r03]
- **Caveat's digit 5 reads as an S** at caption size ("no 5am punishment" read "Sam punishment"). In handwritten fonts,
  spell small numbers out ("five days a week") or space them ("5 a.m.") and check the line at full size. [r08]
- **Typed dialog-box captions: set the line breaks by hand (reel-11).** A greedy chunker (break on gaps, punctuation,
  line overflow) left orphans ("months", "Monday" alone) and joined "her Let's say". A hand-set list of words per
  line (`LINES` in `projects/reel-11/scene.py`) with asserts (word count matches, 25 characters a line at 8 px from
  x 9 on a 216 px grid) fixed it. Show a chunk from its first word's start, never earlier, or the box flashes empty.
  Words type at 40 characters a second, the spoken word in gold. [r11]
- **Check every real photo with a caption over it (reel-11):** the top caption box covered his face on the dumbbell
  photo; moved the photo 200 px down (pixel wall above). The FOLLOW button touched his face on the mirror photo;
  moved it to an end card. Both caught at my stills check. [r11]
- **Hinglish captions from a Hindi Scribe transcript (reel-12):** Scribe writes Hindi words in Devanagari; keep a
  hand-made transliteration table (`TR` + per-word `FIX` in `projects/reel-12/work/mg/scene.py`) and caption in
  Latin script. Chunking: sentences (punctuation or a pause over 0.28 s) split into near-equal chunks of at most
  4 words, so no orphan "hai." chunk. Narration box with the spoken word inverted (paper on ink). During spoken lists
  the item box (counter + text + red tick on its last word) is the caption. [r12]
- **cordia titles over a light shirt need a normal blend, not screen (reel-20).** cordia screen-blends off-white caps
  onto dark shirts; on a light salmon shirt they turned into grey ghosts. Luma-key the black "key" page and lay it OVER
  the A-roll with a soft dark shadow (blur 22 of the alpha, 72 %), titles #F7F4F2; coloured words (red WHY) keep their
  colour. Code: `overlay: "over"` in `projects/reel-20/work/compose.py`. On light paper set the caption `dark` colour to
  ink (#1B1A1A); white captions vanish there. [r20]
- **Word behind the speaker needs a head smaller than the frame (reel-20).** In a tight 9:16 crop of a 480p talk his
  head filled the width and hid half of DIFFERENT. Check this in the stills; it works when the head covers under about
  a third of the word. [r20]
- **Captions he wants (reel-20 v3 note):** the whole sentence (or a natural half of it) on one line, each word fading
  in as it is spoken, Inter Bold 42 with a soft drop shadow. Set the line breaks by hand (`caption.lines` in the plan,
  `reveal` mode in `projects/reel-20/work/compose.py`); automatic splitting broke lines like "Everything we do, we".
  Word starts must sit on the voice: after every pause, snap the word to the first speech run. [r20]
- **cordia "grunge" on stills/B-roll (reel-20):** moving grain, a few dust specks, an occasional faint scratch, lifted
  blacks, slight warm tint and desaturation (`grunge()` in `projects/reel-20/work/compose.py`). He asked for "slight". [r20]
- **Kallaway captions (reel-13):** 2 to 3 word phrases (`caption_phrases` max 3 words / 20 chars, split evenly per
  sentence and at every cut), one red key word per phrase (the longest word not on the STOP list; add fillers like
  "like", "until", "going" to STOP when they get picked). Silent end cards set `"captions": false` so the last line
  does not linger. `projects/reel-13/work/kal/compose.py` + `plan.json`. [r13]
- **Captions in the centre of the screen [reel-29].** Low captions (y 1640, then 1548) got "too much in the bottom" twice; a per-scene layout that dodged elements was overruled with "keep all the captions in the center". Default: y 960, big (78 px Inter Bold), white with a soft shadow; over text (recipe cards, a post paragraph) dark text on a white pill. On his talking shots the centre may cover his face: he said so on reel-33 (end of this section), so don't ask any more. `projects/reel-29/captions.py`.
- **Screenshot content stays clear of captions [reel-29].** Over recipe cards he wanted captions on the card's bottom border (y 1118, 60 px, white pill, between the last recipe line and his hair), "so that the viewer can at least screenshot the recipe".
- **Hinglish captions, chunking that never makes one-word lines [reel-29].** Roman script from a hand TR table (Scribe gives Devanagari). Split each sentence (punctuation or a 0.28 s pause) into the fewest lines of at most 4 words that fit the width, then the most even widths (small DP in `split()`); the first greedy split gave "I" / "think" / "my" one word at a time. Each word slides in 26 px from the right with an eased 0.18 s fade, drawn at sub-pixel positions. Over text use dark text on a white pill (a halo alone was not enough). `projects/reel-29/captions.py`.
- **Hook text in short gym reels: upper centre, black boxes, inside the Instagram safe zone** [r31]. He first said "first quadrant", then mid-build "put it in the center on the upper part of the screen, such that my biceps and forearms are visible... according to the safe zone". Text on his body is fine as long as the biceps and forearms stay clear. What he approved: Inter ExtraBold 64 px, one black rounded box per line (pad 26 x 14, radius 14, 8 px gap, alpha 240), top of the block at y 270 of 1920 (before the series band push), white for the quoted setup line, yellow (255, 211, 77) for the punchline. It covered his face for the first 0.8 s of the walk-in and he chose to keep it rather than move or delay it. Code: `projects/reel-31/work/text.py`.
- **Fake DM / chat screenshots: build them in code, show only the bubbles, hide the sender with a red markup
  scribble.** He picked a code-built Instagram DM over Codex to avoid the "AI info" label, then asked to drop the
  status bar, header and profile block ("just the message bubble"), and called a blurred profile photo fake: a sharp
  photo under a loose, tilted red pen scribble (seeded zigzag passes) reads like a real edited screenshot. His reply
  pops in as the purple-blue outgoing bubble with "Seen". Code: `projects/reel-32/work/dm/` (dm.html, shot.js,
  round.py). [r32]
- **Give the hook graphic time to register; bring the next card on its keyword, not at the sentence start.** The DM
  hook (2 messages) was up 5.2 s and he said "the viewer is not getting enough time to register the DM part"; the
  Reddit card now enters on the word "r/fitnessIndia" (+1.1 s). Hand cards over one after the other (old fades out
  in 0.15 s, new glides in), never see-through overlapping. `projects/reel-32/work/comp/comp.py`. [r32]
- **No rounded corners on images or GIFs, ever: "keep them as it is".** Said on reel-29 for reactions and again on
  reel-32 for all images (screenshots, photos, memes), even inside the Kallaway look, whose rules round everything.
  Whole picture, no crop, no frame, plain cut in and out. [r32]
- **One accent colour for the whole reel, captions included.** Reel-32's opening captions had yellow key words (picked for contrast on a
  dark wall) while the rest used red: "why yellow in the start?", "use red throughout". On dark footage brighten the same red a step,
  (255, 45, 62) instead of #E0102A, with a soft shadow; no outline needed. `caption()` in `projects/reel-32/work/comp/comp.py`. [r32]
- **No captions while the big text hook already says the line** (reel-36: "remove the captions because the text hook itself says everything clearly"). Captions start with the first line after the hook. [r36]
- **Split screens: the caption sits exactly on the divider between the top and bottom halves,** white words with a soft shadow and the key words on a red box, **no black bar** (he had it removed); on light paper put it just under the divider, on the dark side; move tags like BEFORE / AFTER
  to the top corners so the divider stays free. **Never all-white captions on a bulking reel** (he had to ask again), and in a full-screen gym montage keep them near the
  middle, not low: shift the clip's crop up so arms stay clear. Code: `projects/reel-36/work/captions.py`, `work/gym/make.py` (montage cut on the song's hits). [r36]
- **Red key words on video: white text on a red box, not red letters.** Plain red (even brightened) vanished on a mauve wall, red tee, hair and
  dark gym shots; on light graphics red letters are fine. Captions as a per-shot spot table (seam of a split, chest, clear wall, bench pad),
  one written word per spoken word asserted in code, and one still per caption line to check: `projects/reel-33/work/captions.py`, `cap_sheet.py`. [r33]
- **Opening camera move as a hook: he speaks within about 0.45 s.** He asked for faster three times (1.25x, 1.5x, then 3x). Speed up the whole
  silent lead-in to just before the voice onset, not only the visible move: the idle part after it settles is what feels slow. [r33]
- **An abstract idea needs a side by side comparison, not one drawing.** One flat glass filling up was unclear, and six plate / body /
  checklist options were "the most stupid thing". His own fix: two glasses, a small surplus that stops at the line, a huge one that leaks.
  Built from Codex photos of the same glass (empty, full, overflowing: edits of one image stay aligned), liquid level and spill revealed in
  code, one threshold line across both: `projects/reel-33/work/glasses.py`. When options miss, stop and let him think. [r33]
- **A hook message (DM, comment) stays on through the reaction shot after it,** not just its own line: gone at 4.6 s was "too early", he
  wanted it over CJ too (0:00 to 0:07). Move it off the face in the new shot, and let it leave on the cut, no fade. [r33]
- **Progress photos: no years, dates or timeline line under them, "keep it open ended".** Three photos side by side, earliest to latest.
  The earliest one is `projects/reel-33/assets/img/progress_1.jpg` (also reel-29 `before.jpg`): reuse it, don't ask again. [r33]
- **Head pop-out on a light ground shows every matte flaw** (wall hooks, olive rim) that black hides. Zoom in on the hair in
  about 12 frames; fix with `projects/reel-32/work/hair_matte.py` (dark + neutral colour, thin shapes removed, 25 s). [r32]
- **A meme must land on the line it jokes about, and its characters get labels:** he asked for "Feelings" and "Numbers" with
  arrows on the stare meme so the contrast reads. Ask what the joke is, start the meme at the first word of that line.
  **The labels and arrows are static, on screen from the image's first frame:** landing them on their spoken words was tried and he
  had it removed (v5). Last scene of `projects/reel-32/mg/panel/index.html`. [r32]
- **Assets never cover his face:** put them beside the other graphic (photo next to the DM) or in the panel above him.
  Food and objects are cut out on the ground, no square cards; Codex on flat blue + `projects/reel-32/work/cut_food.py`. [r32]
- **The opening needs a text hook besides the caption** (reel-35): a caption alone was not clear enough. Offer the
  position as options on real frames. His layout for "food behind, him on top": caption at the top, food clear in the
  upper half, hook in two centred lines right above his head, him smaller (62 %) and centred at the bottom.
  `projects/reel-35/work/hook.py`, `meal()` in `work/comp.py`.
  Four positions shown as stills got one clear dictated answer. Reel-35 opened with the caption only and the hook cost its own round. [r35]
- **Captions start on his first word, even when a DM on screen shows the same words, and sit in the middle of the screen; over his face is fine**
  (reel-33, 2026-12-23: "It's fine if it appears on my face, I don't mind"). Keep them between the eyes and the mouth. His physique still stays clear.
  **Newer note, this one wins (reel-36, 2026-12-23): "captions appear on my face some places fix it".** Default: never on his face. On a full talking shot frame
  him about 100 px lower and put the caption on the wall just above his hair; in a split put it in the strip above his head, just under the seam. Code: `cap()` calls in `projects/reel-36/work/render.py`. [r36]
- **For a small caption change he wants the low-res on the timeline directly, no stills** (reel-33). Re-render only the piece that changed
  (`python3 projects/reel-33/work/render_preview.py v12 0` = piece 0 only, the other 11 are reused), then compare with the version before. [r33]
- **No captions while he reads out a DM that is on screen (reel-37, 2026-12-23): "I'm literally reading what is on the screen".** This replaces the reel-33 rule for a chat hook
  where every spoken line is a message. Captions start with the first line that is not in the chat; cut from the chat to the full shot on that line. He picked "chat on top + red Top N strip"
  from five hook styles shown on real frames; N is the real count of items he says. Code: `projects/reel-37/work/hook/chat.html` (messages land as he reads them), `work/render.py`. [r37]
- **Don't write what the picture already says** (reel-41, 2026-12-30): on a two-set comparison with live rep counts he cut "+2 reps. The bulk is working." because the
  numbers are "self-explanatory". I then kept my own hook line ("Same weight. 14 days apart.") and he was annoyed: "I did not ask for
  same weight fourteen days apart". When he cuts one line I invented, cut every line I invented. Only facts on screen: series, day, date, lift, weight, reps.
- **Side by side comparison clips: labels live in the corners inside each clip** (day and date top left, weight bottom left, small boxes), and only the live count stays outside. He called
  weight, count and exercise in one row "very crowded". Dates carry the year (reel-41, `projects/reel-41/work/apply_v5.py`).
- **His picture as the background:** darken it only behind the text, switch the text to white with a soft shadow, and place it so the eyes show above the header (reel-41, `work/bg.py`).
- **His taste on punch words (reel-21):** big caps words come straight up from below like the small
  words, never diagonally from a corner and never scaling in, even when the reference does that.
  Outlined ghost copies under them are fine.
