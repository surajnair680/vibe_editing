# His taste: look, movement, what he loves and rejects

Read when: Every new kind of video, and before the beat sheet.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- Fitness coach on Instagram ("build your greatest physique"): training, muscle, fat loss, mindset. Audience judges
  real results, so **his physique is the product**. [r03]
- **Never let an effect eat the physique shot.** In reel-03 the back photo was shown for 0.16 s before the light-snap
  silhouette took over; he asked for more time on the back. Give the money shot at least 0.6 to 0.7 s of clear view
  before any effect, even when the reference does it faster. [r03]
- **Show the full physique** in payoff shots (both arms, the whole torso). Re-cropped the gym clip in reel-01 for this.
  Background people are acceptable if needed for the full physique. [r01]
- **Outlines of his body must be anatomically right.** He spotted a flat head (hair missing above his hand) and a hard
  vertical cut on the deadlift outline. Check every cut-out at full size, especially head, hands and edges. [r03]
- Long static holds bore him: a 4 s hold of one shot "becomes monotonous". Something must happen in its second half
  (in reel-03: a rim light builds, then the body fills with glowing grain on the key word). [r03]
- **Physique shots need time: at least about 2 s each (reel-14).** At 0.7 to 1.4 s his photos and training clips
  "just look like glimpses". Give every physique photo or clip 2 s or more (the ending 3 s), taking the time from the
  graphics around it, and keep graphics windows from running under a full-screen print. [r14]
- **Never caption an emotional image (reel-14).** Labels DISCOMFORT, GROW and NO OPTION on the statue photos were
  "fucking lame". Labels help abstract symbols (a scale = BALANCE); a strong image plus his voice needs nothing on it. [r14]
- **Emotion beats diagrams (reel-14).** He called the brain and bicep drawings "so boring" and sent two dark B&W
  statue photos instead: Sisyphus pushing the boulder (discomfort you push through) and the self-made man carving
  himself (building yourself). For feeling lines (struggle, growth, becoming stronger) use dramatic, symbolic real
  images like these as torn prints; keep diagrams for facts. Assets: `projects/reel-14/assets/photos/statue_*.jpg`. [r14]
- **Charts carry meaning by position (reel-14).** He caught Elon Musk placed on the LEFT end of the bell curve, which
  reads as below average. Outliers and "you" always sit on the right (high) end; check where each element sits on a
  chart, not just that it is visible. Also keep recognisable people big (Jobs about 520 px, not 300). [r14]
- **The child test (reel-14, 2026-11-24).** He asked: would a child understand every frame? Fixes that made abstract
  visuals readable: a word label on every symbol (NORMAL PEOPLE, BALANCE, MIND / BODY, COMFORT, JUDGING), name strips
  under celebrity photos, people instead of charts (a crowd labelled MOST PEOPLE inside a bell curve with you as a lone
  red YOU dot; grey figures stopping at a MOST PEOPLE STOP HERE line while one red figure carries on), a drawn arm that
  cracks then grows instead of abstract muscle fibres, and no text under about 40 px. Check this before sending stills. [r14]
- **Text is not a visual (reel-14, 2026-11-24).** He called the v2 look "awful... just a bunch of text, no visual
  element at all. For pizza you just wrote it on the screen". Every spoken line needs something to look at that shows
  it (a pizza for pizza), made in code or with Codex image generation; titles only support it. He wants Vox style
  (torn paper collage) for this kind of eye-opening talk reel. Plan the visual per line in the beat sheet. [r14]
- **His look: darker and grainier = "important" (brand intake, 2026-11-24).** He couldn't answer brand questions in
  the abstract; fill them from what you know and ask him to correct. Master look in `docs/playbook/brand/MOTION.md`:
  black and deep red (#4A0005 to #1C0202), heavy grain (about 2x the house default), bone titles, ash captions. [brand]
- He wants his face visible and recognisable. Pixelating half the face (reference style) works against him; the
  version he chose: start pixelated, resolve to the clear face. [r03]
- **He wants motion from the very first frame.** "When the video starts I want some sort of motion, zooming, so it
  looks dynamic." Approved first try: a snap pull-out 1.30 -> 1.08 in 1 s (ease-out, zoom blur) then a slow drift,
  a lateral slide past a foreground frame, and a push-in that accelerates into the drop; then a slow push or drift on
  every shot. Plan an opening move in every cinematic edit. Code: `projects/reel-04/work/build.py` (MOVES). [r04]
- **Stylised edits keep real assets real (reel-11).** For a Pixel RPG treatment he said: the celebrity photo, his gym
  B-roll and his physique photos must be "properly visible" and "used as it is". Only what we make (world, menus,
  counters, sprites) takes the style; real photos and footage get at most a styled border or window, never a filter.
  Same for his face: real video, never pixelated.
- **Codex manga characters have an "AI slop" look to him (reel-12):** "codex generates generic looking manga
  characters that clearly have that ai slop look". Codex is still allowed; guard against the look: ask for a specific
  hand (G-pen ink, uneven tapered line weight, flat black spots, no glossy shading, no soft gradients, no big shiny
  anime eyes or symmetrical pretty faces), re-print every drawing through the code screentone step (threshold the
  lines, dot-screen the flats) so it reads as printed ink, prefer objects and props over faces, keep any drawn people
  small or partial (hands, silhouettes, backs), and reject and redo anything that looks generic before he sees it.
  The main people are his real footage and photos. [r12]
- **Physique pics always show his face (reel-12):** "whenever my physique asset is used my face should be visible too
  otherwise what the point". The sample cropped his mirror pic at the chin for "losing fat, not muscle"; he rejected it
  at once. Frame every physique photo or clip from the hair down (face + body together); make the panel taller rather
  than cropping the head; a photo without his face (back pose) needs his OK before use. [r12]
- **Food stays in normal colour even in a manga/comic style (reel-12):** "make the food items normally... the viewer
  wont be able to tell what food it is" in black-and-white ink. Codex photo-style food (thali, protein spread, roti
  stack: `projects/reel-12/assets/codex/`) inside ink panels; only panels, stamps and lettering are manga. Same rule
  as his photos: anything the viewer must recognise stays real. [r12]
- **Every spoken list item needs a visual that shows that item (reel-12):** in v1 the benefit lists just cycled his
  photos and clips; he said "the assets do not correlate with what is being listed... you have not used anything to
  portray the listed benefits". Map item by item: his physique / gym asset where it shows the benefit (back pic on
  "less back pain", mirror pic on "better looks", dumbbell pic on "strength"), a simple code-drawn illustration for
  abstract ones (sugar line, bone, moon). Show the mapping table before building. [r12]
- **Words that could be misread get a tag (reel-13).** After the excuse "not possible naturally" with a syringe, the
  insulin B-roll could read as steroids, so it carries a red tag "Type 1 diabetic since age 12" from 0.1 s in. Think
  about what a viewer could wrongly assume on sensitive topics (injections, pills, money) and label it. [r13]
- **The ending reuses the hook's assets (reel-13).** He wanted the CTA card "Follow me on this journey" with the same
  photos of him and Toji, not text only, so the reel closes where it opened. [r13]
- **Exercise GIFs from fitness sites are often two poses with a fade, not motion:** check frame durations before
  promising smooth motion; rebuild at 30 fps from the two key poses with an eased fade. Copy each frame while
  iterating (`[f.convert("RGB") for f in ImageSequence.Iterator(g)]`): keeping the iterator's frames gives the same
  image every time, and his first version of the card never moved ("its just a static image").
- **Taste notes from reel-29:** recipe cards without credit lines ("not required"); reaction assets raw and unstyled; captions big and central; music clearly audible on a hard beat; voice still clearly on top.
- **Fat or "bad example" bodies are not his own body** [r33]: "instead of using my fat physique, use the starting asset of the fat person in the orange
  T-shirt". Bring back a character the viewer has already met. (The week 1 to 4 bellies were his own idea, so ask.)
