# The user's taste: rules every edit-like-<creator> child skill carries (learned on reel-13, 2026-11-28/29)
Copy this file into the child's `rules/` and keep it next to the creator's measured rules. Where the creator's style
and these clash, show the user both and let him choose (he chose these over the reference on reel-13).

## Motion: fluid, never "typical AI"
- No overshoot pops (easeOutBack) and no hard swaps between graphic scenes. Default entrance `data-anim="soft"`;
  camera and state changes on smootherstep (stage.js does this).
- Elements travel instead of cutting: `data-keys` on a `.layer` (a card slides aside as the next one arrives, two cards
  slide apart for a comparison, a list is one canvas the camera glides along). "Appear from below" = start fully off
  screen on frame 0 and decelerate into place (`data-ease="out"`, no fade).
- No red strike-throughs over a list ("typical AI slop"): end the list on its last item, cut to his face.

## Time to look
- Every visual stays at least about 1 s after it lands: start it on the first word of its line, show all list items at
  once and light each in turn, drop sub-second full-screen beats, never end a scene before its last element is readable
  (check each `data-in` against its scene's end).
- Captions: 2 to 3 word phrases split evenly per sentence (compose `caption.phrases`), key word in the accent colour
  (`caption.key_color`); one word at a time read too fast for him.

## Images
- Big: two cards side by side across the width (about 490 x 735 each at 1080 wide); small single cards were "too
  small, the viewer won't even notice". His own clips cropped tight so he fills the card (`make_seq.py --ch`), with his
  face always in frame; physique stills get a slow parallax push aimed at the face.
- Real photos stay real; illustrations must match the look (manga ink on a light screentone ground, `prompts/
  codex_manga.sh`; glossy 3D tiles there looked "lazy"); numbers stay typographic (a cartoon number looked
  "immature"); no red cracks or blood-like shapes.
- Before his files arrive, build with `.ph` placeholders labelled with what goes there.

## Look
- Offer the creator's original look and his variants through the style picker (`stylepicker/build.py`, published as an
  artifact with `{"db": {}}`, picks read back from `picks/current`). He prefers upright or brush accent fonts
  (Permanent Marker) over cursive ones for training content ("cursive looks too polished").

## Vertical phone footage (handheld mic, room behind him)
- Full-screen captions above the head when face and beard fill the middle; pop-out limited to hair
  (`popout_limit`, `popout_dark`); B-roll captions on a pill (`pill`); labels never over his face, hands or the object.

## Sound
- Soft materials (cloth whooshes, paper slides, marker strokes, soft ticks, one low boom on the 1 to 2 biggest words,
  an air rise into a soft hit on the end card) but clearly audible: +17 dB over a first pass 21 dB under his voice
  peak that he "could barely hear"; 9 kHz low-pass, soft limiter on the effects bus, each sound's peak on its frame.
  Sources: Openverse CC0, then earshot, then ElevenLabs. QA: `earshot critique film.mp4`.
