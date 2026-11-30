# Layout (1080 x 1920, measured)

All boxes are `x0, y0, x1, y1` in pixels of a 1080 x 1920 frame, measured from full-size frames in
`references/frames/00-hires-measured/` and settled over many frames where a count is given. The kit page and
`kit/style.json` already use these numbers (checked side by side: `kit/example/compare-v2.jpg`).

## The layouts and their share of time (19 reels, 1031 s, face detector x brightness)
| layout | what | time | compose layout |
|---|---|---|---|
| Full A-roll | talking head fills the frame, never cut out of its background | 33 % (dark rooms) | `full` |
| Title over A-roll | the talking head + a title page screen-blended on top | part of the 33 % | `title` |
| Word behind speaker | title page under the speaker's matte | rare, high impact | `behind` |
| Light paper scenes | cards, cut-outs, diagrams, type on #DEDEDB paper | 18 % + 16 % = 34 % | `panel` |
| Dark paper scenes | the same on #1C1B1B crumpled paper | 17 % + 14 % share with B-roll | `panel` |
| B-roll | literal clips, his archive, full frame | part of the dark share | `broll` |
Light (paper) scenes are 51 % of all time. **Light paper is the default theme** (user, 2026-11-29); dark paper is the
contrast theme, used for one section or a few beats, never the whole reel.

There is **no fixed grid** (unlike kallawaymarketing): no title zone, no speaker strip. The only element that stays put
is the small caption line. The layout maps (`studies/cordia/layout/*_edges.jpg`) show just two faint caption lines.

## The small caption (the one fixed element)
- One line, centred on x 540, 1 to 3 words, white #F7F9FB bold sans with a soft shadow, row about 50 px tall
  (Inter Bold 40 in `style.json`).
- y is **chosen per reel and held all reel**: y 1272 in 7 reels (most common, chest height), y 964 to 1002 in 5 reels
  (when the speaker sits lower in frame), measured over 494 scene frames. Default 1272.
- The same white caption stays on light paper (cordia does not switch it to dark). On paper move it into free space for
  that scene with the segment's `caption_y`: inside the bottom of a clip card (about 840), between list rows (about
  1232), under a title (about 1560). Never over a label, a number circle or a face.
- No caption while a title over A-roll is on screen (`title` layout has `caption_y: null`); the title is the caption.

## Title over A-roll (type 04)
- Lead-in: Inter semibold ~70 px, #F4F1F2, left at x 166, top of letters y 1286 (glyph row 1286 to 1339).
- Word: condensed serif caps, cap height 297 px (font 406 px, scaleX .95), x 102 to 981 (82 % of width), letters from
  y 1362 to the baseline at y 1658, colour #DFDCDE. Lower third, over the chest, never on the face.
- Shorter words keep the cap height and stay centred; longer phrases go to two lines at cap ~170 to 200 px.

## Word behind speaker (type 06)
- Cream #E1DCDA caps, cap height 356 px (font 487 px, scaleX .95), letters y 134 to 489, centred a little left
  (x 106 to 917). The speaker's matte paints him back on top (`behind` layout, `front: true`).

## Light paper scenes
- Clip card (type 08): x 324 to 764, y 136 to 879 (440 x 743), thin dark frame, drop shadow. Number circle 169 px,
  centre (539, 1056), #B4302F. Label: grey #5B5C5A caps, cap 113 px (font 154), lines at y 1178 and 1314, centred.
- Photo card (type 09): photo x 176 to 953, y 404 to 1231 (778 x 828). Name label caps 30 px #333331 centred at y 216.
  Line under it: sans + italic serif, x 123, letters y 1275 to 1354.
- Numbered list (type 12): numbers at x 160, rows 125 px tall; underline baselines y 372, 576, 1309, 1513 (4 rows),
  lines to x ~915; the gap between rows 2 and 3 (y 690 to 1100) holds head stickers.
- Margins: content stays inside x 110 to 970; nothing in the top 120 px or below y 1700 except a caption or a full
  card carousel (platform UI covers the bottom ~280 px and the top ~110 px).

## Dark paper scenes
- Glow title (type 16): two lines, cap 267 px (font 365, no narrowing), letters y 936 to 1202 and 1239 to 1526,
  x 148 to 931; a head sticker about 212 x 276 centred at (530, 449); caption under it at about y 1560.

## Safe zones
- Faces: titles and cards never cover the speaker's face in A-roll; titles sit on the chest (y 1270 to 1660) or
  behind the head (top third, `behind`).
- Platform UI: keep text out of the right 140 px between y 1100 and 1700 (buttons) and the bottom 280 px.
