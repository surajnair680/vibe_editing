---
name: photo-to-manga
description: Turn real photos of a person into an original black and white manga / anime character who still resembles them, drawn with Codex image generation. Covers choosing and cropping the best photos, an optional realistic character sheet (face angles, front / side / back body), the from-scratch manga redraw in the style of a reference image, and the pose and face fix round. Use when the user sends photos of a person and asks for an "anime character", "manga version", "anime avatar", "character sheet", "turn her / him / me into anime", or wants a photo-based character in the style of a manga picture they share.
---

# Photo to manga character

Learned 2026-12-29 over five rounds on one character. The user's verdict on the approved round: "Yes, I like the result."
Tool: `kit/avatar.py`. Prompts: `kit/prompts/`. It needs Codex signed in (CLAUDE.md, Codex rule).

## The lesson that matters most
**Likeness and manga feel pull against each other. Redraw from scratch; never convert.**
- Asking for "her exact face, drawn" gave a filtered photo: "It just looks like an animated version of her."
- What worked: "invent a manga character, as this artist would design them, who happens to resemble the person", with the
  likeness carried by 5 or 6 signature features and everything else following manga rules.
- Never feed an earlier too-realistic drawing back in as a reference; it pulls the next one back to the cartoon look.

## The face check (never skip it)
On the third character the user had to say "I'm not sure if this looks like her". Three causes, each with its fix:
1. **The style reference was scowling and the scowl was copied.** A frown changes the brows, eyes and mouth, so the likeness goes. Take the
   costume, pose and ink from the reference, never its expression. An expression they ask for goes in with `--expression`.
2. **The description was vague.** "Soft nose, wide mouth" came out small and narrow. `proportions` and `resting` in `character.json`
   are now required: compare each feature with another one ("mouth as wide as the distance between the pupils").
3. **It was judged on its own and called a good likeness.** Every manga or fix run now saves `check/<name>.jpg`, photos and drawn face side by side.
   Open it and go through: brows, eye size and tilt, nose width, mouth width and corners, face length, cheeks, chin, parting.

**Two or more wrong: do not send it.** Correct `character.json` and redraw with `--stage manga`, from scratch. Repairing a wrong face with
`--stage fix` gave a likeness, but as a cartoon of the photo with tired lines. `fix` is for a face that is already right.
Order that worked: get the likeness with their own calm expression first, then run `fix` with `--expression` for the bold look.
Say plainly what is still off, and ask whether it looks like the person: they know the face, we only have photos.

## Privacy and limits (check first)
- **The repo is public.** Photos, sheets, drawings and the filled-in `character.json` of a real person are never committed.
  `avatar.py init` writes a `.gitignore` that ignores the whole project folder. Tell the user to download what they like,
  since the session gets wiped. No names or descriptions of the person in lessons, commits or this skill.
- Photos go to OpenAI through Codex. The user asking for Codex covers that for the photos they sent.
- Keep the character covered and not sexualised, whatever the style reference shows. Realistic sheets keep the person's own
  clothes. If the person may be under 18, keep their own clothes in the manga version too.
- Never promise "identical": the model redraws the face each time. Say what is off before the user has to.

## Workflow
**1. Inputs.** Ask in one message, with defaults: photos (best: straight on, side, full body, daylight, no filter; 5 or more
beats 1), the style reference, what NOT to take from it (build, eyepatch, scars), mood. One tilted photo gave a slimmer,
generic face; the side profile and back are guesses unless a photo shows them, so say so.
```bash
K=.claude/skills/photo-to-manga/kit
python3 $K/avatar.py init projects/<name>          # folders, .gitignore, character.json and crops.json to fill in
```
**2. Pick and crop references.** Look at every photo. Take face proportions from photos shot further away: close selfies have
wide-angle distortion. Skip blurred ones and closed eyes. Fill `crops.json` (boxes are in pixels of the real file), then:
```bash
python3 $K/avatar.py crop projects/<name>          # refs/<name>.jpg plus refs/board.jpg to check
```
**3. Fill `character.json`** from the photos: signature features (hair, brows, eyes, lips, smile, jewellery), face shape, skin
tone, build, outfit, mood, plus `proportions` and `resting` (see the face check). Describe what is really there, not a prettier version.
**4. Realistic sheets: only if asked.** The manga does not need them; the approved drawing came straight from the photos.
Faces go on their own sheet, large: tiny faces on a full-body sheet lose the likeness.
```bash
python3 $K/avatar.py gen projects/<name> --stage sheet-face --out face-v1 --ref a.jpg --ref b.jpg
python3 $K/avatar.py gen projects/<name> --stage sheet-body --out body-v1 --ref a.jpg --ref body.jpg
```
**5. Manga, from scratch.** Style reference first, then only 1 to 3 photos. Two or three takes at once, different poses.
```bash
python3 $K/avatar.py gen projects/<name> --stage manga --out manga-v1 --style style.jpg --ref a.jpg --ref b.jpg \
  --take "cold half-lidded stare, body turned slightly, arms relaxed" --take "faint smirk, one hand on the belt"
```
The expression follows the photos: smiling photos gave a smile even when the take asked for a calm stare. For a serious look
use a neutral photo as `--ref`. Tested 2026-12-29: manga line, pose and skin tone were right on the first pass.

**6. Check at full size** (list below), send all takes with a pick and an honest line on each, ask which one goes on.
**7. Fix round.** Redraw the chosen take with it as image 1; name the few fixes and say what must stay.
```bash
python3 $K/avatar.py gen projects/<name> --stage fix --out manga-v2 --base manga-v1-1.png --ref a.jpg --ref b.jpg \
  --fix "chin smaller and rounder" --fix "iris nearly black" --take "arms relaxed" --take "one hand on the belt"
```
Add `--dry` to any `gen` to read the prompt first. Takes run in parallel, about 1 to 3 minutes in all. Versions are never overwritten.

## Check every drawing before sending
- **Manga or cartoon?** Put it next to the style reference. Cartoon signs: smooth even outlines, flat grey fills everywhere,
  modelled nose and glossy lips, every curl drawn. Manga: thick-to-thin ink, lots of white, few lines on the face,
  hair as big black shapes with white shine.
- **Could a person hold this pose?** Head turned no more than about 30 degrees from the chest, neck visible, little sideways
  tilt, shoulders low. An over-the-shoulder look came out with an "abnormally turned" head and I had recommended it.
- **Likeness: open `check/<name>.jpg` first** (the face check above).
- **Likeness drift, always in the same direction:** sharper jaw, pointed chin, thinner nose, paler skin, lighter eyes, older or
  tired look. The prompts push against each one; compare with the photos and list what is still off.
- Hands, straps, buckles and both earrings make sense; no text or signature.

## How the user works on this
- **Style reference with an exaggerated body** (they flag it every time: too muscular, too busty): crop the reference above the body before passing
  it as `--style`, describe the costume and pose in words, and set `build` to the person's natural figure in loose clothes. Worked first time.
- When the reference has its own haircut, offer one take with the person's own hair and one with the reference's cut.
- **"The bold look" = the cold stare:** half-lidded eyes, no smile, chin up, low camera, oversized collar and baggy sleeves, rough ink. For a
  matching second character pass the finished drawing as `--style` and say it shows a DIFFERENT person (no face or hair from it).
- When they point at "the one from before" and several fit, show or name the candidate before drawing.
- When they say "first tell me what you understand", answer in words only and wait for the yes. Generate nothing.
- They judge likeness and feel, not detail. Give a pick, what is off, and one question at the end.
