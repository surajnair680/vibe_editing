# Design

## Fonts (closest free matches, OFL; the originals are not identified for sure)
| role | font | size at 1080 wide | notes |
|---|---|---|---|
| title | Inter ExtraBold 800 | 62-96 px (96 for 2-line dark titles, 62-66 light / long) | tracking -0.045em, line height ~0.98 |
| title accent | Instrument Serif Italic | 1.1x title | one word or phrase ("*Method*", "*Changed*", "*Breakdown*") |
| caption | Inter Bold 700 | ~54 px | tracking -0.03em; white + soft shadow on dark, #111 on light |
| caption accent | Instrument Serif Italic | ~64 px | framework name, CTA keyword |
| labels, pills, rows | Inter SemiBold / Bold | 22-52 px | rows 52 px |

## Colour
Red #A80007 (median of 141 frames; red boxes, tabs, underlines, focus), glow rgba(230,20,30,.45); green #22C55E = good / on; script-doc
colours: yellow #F2D04B, magenta #B23FD9, cyan, green. Dark ground #050506, cards #121212 with a 2 px white border and a
soft white glow. Light ground #E1E1E0, white cards with soft shadows. Measured accents (measure.py): #7A151C, #B53B40
(red family, 70 % of saturated pixels), purple #4C3E9D (CTA thumbnails), yellow, green.

## Title treatments (ONE per title)
- serif italic accent word; red underline under one word; line 2 in the red box (white text, square corners);
  one HUGE caps word ("QUESTION", "MESSAGE", "PLAN"); serif text inside a red box for a named term.
- CTA: 'Comment *"word"*' (serif in quotes) + a smaller second line, often in the red box.

## Shapes
Rounded cards 16 px, thumbnails 10 px, view pills 99 px (black or green), tracker rows 6 px with a 5 px red tab, glass
icon tiles, 3D glossy red neon objects (ladder, loop) with a soft red bloom, dashed rings and leader lines, red
hand-drawn ellipses and curved arrows.
