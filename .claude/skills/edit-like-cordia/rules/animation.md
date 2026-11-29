# Animation (timings, easing, camera)

Measured from the overview and detail sheets of 19 reels (`studies/cordia/notes.md`). Where cordia and his taste
(`rules/user-taste.md`) clash, the clash is named; show him both and let him choose.

## Entrances
- Titles over A-roll: the lead-in arrives first (soft, ~0.3 s), the big word lands **on its spoken syllable**. A word
  swap on the beat (HEAVY -> STRONG -> DRAMA) is a hard swap in cordia, 0.4 to 0.8 s apart.
  *Clash:* he called hard swaps "typical AI" on reel-13. Default: a fast soft swap (`data-anim="blur"`, 0.25 s);
  offer the hard swap as the original.
- Small spaced words appear one by one as spoken; the big word lands last (type 05).
- Cards and photos: blur-in or slide in from the side; the talking head often **shrinks into** a card (scale down
  ~0.4 s) instead of cutting.
- Typed text: ~30 ms per letter (stage.js `type`), a thin cursor at the end while typing.
- Marker words write on (type), lines and charts draw on (`draw`, 0.55 s), bars fill (0.6 to 1.0 s).
- Stickers and torn labels slap on: in cordia a quick pop with a slight rotation. Use `soft` with a 2 to 4 degree base
  rotation (`data-base="rotate(-3deg)"`), no overshoot.

## Camera
- Carousel: the canvas slides sideways one card width per item with motion blur on the move (`data-cam` +
  `data-camblur="1"`); at the end it pulls back to show all cards small side by side.
- Charts: the camera follows the drawn line (12: comprehension curve) and pushes into the key bar or number (15).
- Slow push (3 % over a scene) on calm paper scenes; push into a retro window until it fills the screen to get back to
  the speaker (12, 06).
- Shape wipe between themes: a black circle grows over light paper to switch to dark (09).
- A-roll: punch-ins (1.0 -> 1.15) and cuts between two camera angles; short jump-cut bursts on energetic closes (11).

## Rhythm
- Graphic changes land on words: 69 % of cuts fall within 0.1 s of a word start (random times: 66 %), so cordia cuts on
  phrases more than on exact syllables; land titles on the syllable, cut B-roll on words.
- B-roll bursts: 0.1 to 0.7 s per clip, 10 to 30 clips in a run (04, 13, 19, 20).
- Big moments hold: a chart or a list stays 2 to 9 s while it builds.

## Never
- No overshoot (easeOutBack) pops, no bouncing (his taste). No red strike-throughs over a list.
- Don't end a scene before its last element is readable (about 1 s after it lands).
- Don't move titles that sit over the A-roll once landed (they hold still while he talks).
