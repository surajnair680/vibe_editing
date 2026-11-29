# Test of style-to-skill: auto-made child vs the hand-made edit-like-kallawaymarketing (2026-11-29)

The parent skill was run from scratch on the same 20 kallawaymarketing reels (links from the CSV the hand study used).
Output: `child/edit-like-kallawaymarketing/` (not installed; the hand-made skill in `.claude/skills/` is untouched).

Fair-test caveat: the person running the test (Claude, this session) had read the hand study's transcript first, so
it knew about the head pop-out and the 72/28 claim. The numbers below come from the tools, not from that memory;
the judgement calls (scene types, what is house style) may be biased toward the hand version.

## Same result
| | hand-made | parent skill |
|---|---|---|
| re-uploads found | 06 = 01, 19 = 10 (by eye) | same, automatically (transcript match) |
| other editor's cut | 13, podcast trailer (by eye) | flagged automatically (style distance 2.06), confirmed by eye |
| graphics vs full screen | 72 % / 28 % | 67 % split, 29 % full, 2 % no speaker (face detector) |
| scene length | median 1.45 s, mean 2.1 s | median 1.42 s, mean 2.11 s |
| cuts in first 5 s | about 4 | 4.6 |
| speech | 3.8 words/s | 4.0 words/s (Whisper, study only) |
| strip | x 68-1012, top 1403 | x 70-1010, top 1410-1414 (112 light frames) |
| split caption line | y 1285 | y 1285 |
| scene types | 22 | 23 (same set; the stacked FULL CTA caption split out as its own type) |
| head pop-out | missed at first, user corrected it | seen on the overview sheets and the full-size frames |

## Different (the parent's numbers are measured over many frames; worth fixing in the hand skill)
| | hand-made | parent skill | evidence |
|---|---|---|---|
| strip corner radius | about 50 px | about 25 px | edge trace on 112 light split frames |
| FULL caption centre | y 1140-1190 | y 1248 median (1193-1263 middle half) | 155 full-screen scenes; only reels 02 and 07 sit near 1160 |
| red box colour | #8D0003 | #A80007 | median of 141 frames (2 frames first said #BB0000) |
| light share | not measured | 18 % of time, up to two thirds in tools reels | measure.py |

## Kit check (step 8)
`child/.../kit/example/compare-v1.jpg` (first try) and `compare-v2.jpg` (after measured fixes): the base kit with the
creator's `style.css` + `style.json` lines up with real frames for the proof grid, tracker, script doc, CTA card, strip
and pop-out. First try had titles, tracker rows and the CTA card about 20 % small; fixed from pixel measurements in
one round. Left over: the stand-in speaker (a 9:16 full-screen shot) is too close for a strip; real 16:9 footage fixes it.

## Time
About 45 minutes end to end on a 10-core Mac: download 1 min, transcripts 2 min, scenes 1.5 min, measure 15 s,
reading 17 reels about 20 min (overview sheets), layout check, child files and two kit rounds the rest.

## Applied
The hand-made skill was updated with the strip, radius, FULL caption and red box numbers above (2026-11-29).

## What the test changed in the parent skill
- Overview sheets (one tile per scene, bursts folded) instead of reading 60 detail sheets: a fifth of the images.
- Settle disputed numbers over many frames, not one (FULL caption, corner radius) and say how many.
- Check sheet of the chosen reference frames: 2 of 58 picks showed the wrong moment.
- Stand-in speaker clips can carry the creator's burned-in captions: don't mistake that for a kit bug.
- Mac helpers: `chrome_stills.py` (no Node), `mac_matte.swift` (no rembg), certificate file for yt-dlp and curl.
