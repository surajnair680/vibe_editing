# Design (fonts, colours, shapes)

## Fonts (closest free matches, not cordia's originals; all OFL, in `assets/fonts/`)
| role | cordia look | our font | where |
|---|---|---|---|
| Condensed serif caps (titles, labels) | high-contrast condensed serif, thin hairlines, sharp serifs | **Instrument Serif** Regular, uppercase, `scaleX(.95)` over A-roll, full width on paper; cap height = 0.7315 x font size | HEAVY, THAT'S IT, THE VISUAL HOOK, DOWN ON IT |
| Italic serif (accent words) | elegant italic serif | **Instrument Serif** Italic | "appealing", "impact", "3-4 shots", "#1" list numbers, caption accent words |
| Small sans (caption, lead-ins, name labels) | Helvetica/Arial-like bold | **Inter** (variable): Bold for captions, SemiBold for lead-ins, Medium for name labels | "my audience", "and it's so", "MUSA MUSTAFA" |
| Marker (diagram labels only) | rounded hand-printed caps | **Patrick Hand** | "COLD OPEN", "OTHER HUMAN", "BIG PART OF GAME" |
Tested: Oranienbaum (too wide, 1073 px for HEAVY vs 879), Gloock, Antic Didone, Limelight, Ibarra Real Nova (all too
wide or too heavy); Instrument Serif at scaleX .95 lands within 8 px (`kit/example/compare-v2.jpg`).
**His two-font rule** (reel-18): a reel uses the serif + Inter; the marker is a third font, so use it only in a reel that
has a diagram, and ask if unsure.

## Colours
| token | hex | use |
|---|---|---|
| paper | #DEDEDB | light paper ground (measured #DCDEDB, #DFDEDC, #DDDEDC), fine grain + faint blotches (`bg/paper-light.png`) |
| ink paper | #1C1B1B | dark paper ground (#181817 to #222022), soft crumple + grain (`bg/paper-dark.png`) |
| accent | **#B4302F** | the one fixed accent for his reels (user, 2026-11-29): number circles, a key word, an underline, a bar in a chart |
| glow | #F2F066 | yellow glow, **dark paper only** (core #F5F469, outer glow) |
| ink | #1B1A1A | type and lines on paper |
| label | #5B5C5A | grey caps labels on paper |
| title | #DFDCDE | big title over the A-roll (off-white, never pure white) |
| cream | #E1DCDA | word behind the speaker |
| caption | #F7F9FB | small caption, everywhere |
cordia changes the accent per client (red, gold #C9A24A, yellow, teal); **his reels use the one red** (user choice).
The paper, fonts and caption never change.

## Shapes
- Clip cards: phone proportion (440 x 743), thin dark frame (6 px), small radius (6 px), soft drop shadow
  (0 18 34 rgba 0,0,0,.35). Never rounded-pill cards, never glass.
- Photo cards: flat, no frame, no radius, a small caps name label above.
- Number circles: filled accent red, white serif numeral, a soft inner shade. Grey small circles (96 px) for sub-steps.
- Head stickers: cut-out head or upper body, thick white outline (5 px), soft shadow; often black and white.
- Torn paper labels: off-white #ECE9E2 strip with ragged edges and marker caps, slapped across things.
- Retro windows: beige #CFCAC0 window, black 4 px border, title bar "Video player" in bold serif, three square buttons,
  menu "File View Play Help", progress bar at the bottom; hard 6 px offset shadow.
- Lines: thin (6 px) dark round-capped lines on paper; glowing white lines on dark paper.
- Collage extras: spiky starbursts (grey or black), small black squares, hand-drawn arrows and scribble underlines.

## Texture and grade
- Film grain on everything (paper and A-roll); A-roll slightly desaturated and warm, sometimes black and white for
  mood B-roll; a soft vignette on emotional beats (15 "intimacy and honesty").
- Glow on titles over dark footage is soft (18 px), on dark paper strong (6 / 26 / 60 px layers).

## Never
- No decorative elements without meaning (lessons, reel-02). No logos of brands he doesn't name. No em dashes.
- No graphics over his face; physique shots keep his face in frame (house rule).
