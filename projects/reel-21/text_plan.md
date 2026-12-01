# reel-21 text plan (style from the Pinterest reference, refs/ref1.mp4)

## What the reference does
- **Words appear one at a time, on the frame they are spoken.** Each one blurs in over about 7 frames
  (0.3 s): heavy blur to sharp, fading up, settling from slightly bigger with a small upward drift.
  It leaves the same way (blur and fade, about 0.2 s) just before the next phrase lands.
- **Hierarchy in every phrase:** one big white word, with the small words around it in either a light
  white line or a **light italic in amber/orange** (#E9A440).
- **Fonts:** a clean neo-grotesk sans (Helvetica Neue look: medium weight, tight spacing) for most
  words; **heavy condensed caps** (ISTALGAN, KAMPUS!, HAMYONBOP) for the 3 or 4 punch words, with
  outlined "ghost" copies stacked under them; an elegant serif italic ("Lekin uni", "100%") now and then.
- **Placement:** the empty space next to the head or across the chest, never on the face. The layout
  changes with every phrase: left-aligned stacks, centred punch words, one word behind her ("TOP").
- No boxes, no caption bar, no emoji.

## Our version
- Fonts: **Helvetica Neue** (Medium for big words, Light / Light Italic for small words) +
  **Anton** for the punch words. Two families, per his "two fonts per reel" rule; the serif italic
  is left out unless he wants it (question below).
- Colours: white + amber #E9A440 only. Soft dark glow behind a word only where it crosses something busy.
- Zone: his chest, left of the mic (x 96 to 980, y 880 to 1400). His face (y 80 to 820) stays clear;
  nothing in Instagram's bottom caption area (y > 1600).
- Every word is timed to his voice (onsets in the cut's own audio), not to caption times.

## Beat sheet (times = rough cut v1)
| Time | He says | On screen | Treatment |
|---|---|---|---|
| 0.0-0.8 | "It's incredible, because" | nothing | face first, hook on his voice |
| 0.8-4.8 | "if you think about sensation, perception, feeling, thought and behavior" | small light line "if you think about", then the 5 words stack one under another as he names them; **behavior** in amber italic | blur-in per word, all 5 blur out together |
| 4.9-9.1 | "actually the way to control our nervous system and feel the way we want to feel" | small "the way to" + big **control** / small amber italic "your nervous system" | big + small pair |
| 9.2-11.2 | "is to run that backwards" | **BACKWARDS** (Anton, ghost copies) | punch 1 |
| 11.3-12.6 | "Behavior. Thoughts." | the 5-word list returns **in reverse order**, behavior on top | callback, shows "backwards" |
| 12.6-16.9 | "So if you change your behavior, then generally your thoughts, your feelings and your perceptions change." | big **change your behavior**, then amber italic thoughts / feelings / perceptions, then **change.** | big + small pair |
| 17.3-19.5 | "And everyone tries to come at it from the other end." | small light line, "the other end" in medium | quiet beat |
| 19.8-23.4 | "It's absolutely foolish for any of us, me included" | **FOOLISH** (Anton) + small amber italic "me included" | punch 2. Option: behind his head like the reference's "TOP" (needs a cut-out test) |
| 23.5-26.1 | "to think that we can do that by changing our thoughts first" | small line + big **thoughts first** | sets up the payoff |
| 26.2-28.0 | "It's behavior first." | **BEHAVIOR** (Anton, ghost copies) + amber italic **first.** | punch 3, hero frame (sample) |
| 28.2-30.7 | "Thoughts, feelings and perceptions follow." | amber italic thoughts, / feelings / and perceptions, then big **follow.** | ends on a fade to black |

The ending: "follow" lands about 0.5 s before the camera cuts to Rich, so the fade to black needs about
0.4 s of the last frame held (a tiny freeze), or the fade starts on "follow".

## Samples made
- `out/samples/text_style_sample.mp4`: 0.9-5.2 s (the list) and 25.9-30.7 s (BEHAVIOR first. / follow).
- Stills: `out/samples/still_4.0.jpg`, `still_27.6.jpg`, `still_30.2.jpg`.
- Code: `work/text_fx.py` (blur-in word, punch word with ghosts), `work/sample_text.py`.
