# Job: write mg/panel/index.html (reel-32 graphics panel)
Work in this folder: /home/user/vibe_editing/projects/reel-32. Only write `mg/panel/index.html`.

READ FIRST: mg/panel/kallaway.js, mg/panel/kallaway.css, the current mg/panel/index.html (a tested example: copy its
structure, classes and data attributes), and in /home/user/vibe_editing/.claude/skills/edit-like-kallawaymarketing/ :
rules/design.md and rules/animation.md (the section "The user's taste" overrides everything above it).

Page: 1080x1920, dark theme (near-black + dot grid), duration 17.0 s, deterministic window.seek(t). Replace the
example scenes with the 4 scenes below. All times in seconds. Hard cut between scenes. Keep y > 1200 EMPTY
(captions and the speaker are added later). Titles at y 170 to 400, graphics inside y 440 to 1180, x 60 to 1020.
Titles: Inter ExtraBold 84 to 96 px, one accent word in Instrument Serif Italic. One red focus at a time (#E0102A).
Entrances: data-anim="soft" (0.5 s), no overshoot, no bounce, no strike-through. Text large: nothing under 34 px.
Every scene's title is visible from its first frame + 0.1 s.

## Scene 1, 0.00 to 2.72: food log
Title: "Track your calories" / "*once*" (once = serif italic with a red underline, in at 0.88)
Graphic: one dark card (x 110 to 970, y 460 to 1150), heading "Your day" , 4 rows, name left, number right, in at
0.30, 0.50, 0.70, 0.90 (soft): Breakfast 350 | Lunch 350 | Evening snack 200 | Dinner 350 . Thin line, then a TOTAL row:
label "Total" in at 1.44, number counts up 0 to 1,250 from 1.44 to 2.0, then a red box appears behind the number at 1.90
(0.3 s wipe from the left). Number text "1,250 kcal", 72 px+.
## Scene 2, 4.12 to 7.47: add calories
Title: "Add 200 to 300" / "*calories*" ("calories" serif italic; the title is on from the first frame)
Graphic: a big vertical bar in the centre, 300 px wide, base at y 1150. A grey block (height 400, label inside
"What you eat now") grows up from the base 4.15 to 4.9. At 5.52 a red block (height 150, flat, #A80007) glides down from
60 px above with a fade and rests on top of the grey block, with "+200 to 300" (Inter Black 64 px, white) to the right of
it, joined by a thin line, in at 5.6. Square corners on both blocks.
## Scene 3, 8.79 to 11.43: calorie dense foods
Title: "Calorie" "*dense*" "foods" on one or two lines, dense = serif italic.
Graphic: two photos side by side, SQUARE CORNERS, NO border radius, no border: 460 x 560 each, left x 60, right x 560,
top y 480, object-fit cover, files ../../assets/food/peanut_butter.jpg and ../../assets/food/oats.jpg . Both in at 8.85
(soft). Labels under each at y 1070, Inter Bold 48 px: "Peanut butter", "Oats". Both photos start at opacity 0.45;
the left goes to 1 at 10.03 (its label turns white from grey), the right goes to 1 at 10.73; the left stays at 1.
## Scene 4, 11.43 to 14.80: weekly average
Title: "Weekly average" / "goes *up*" (up = serif italic + red underline, in at 14.30)
Graphic: a line chart in SVG, x 90 to 990, y 480 to 1130, thin grey axes, labels "Week 1" to "Week 4" (36 px) under it.
28 small grey dots (daily weight) that wobble up and down around a rising trend (fixed seeded values), appearing left to
right from 11.85 to 13.1. Then a thick red line (8 px) through the 4 weekly averages, rising, drawn left to right from
13.38 to 14.4, with a white dot on each weekly average. Small legend: grey dot "Daily weight", red line "Weekly average"
(34 px). No kg numbers (we have no real data).

Between 2.72-4.12, 7.47-8.79 and 14.80-17.0 show nothing but the plain ground.

CHECK: from /home/user/vibe_editing run
`node tools/seek_render.mjs projects/reel-32/mg/panel/index.html --size 1080x1920 --at 0.5,2.4,5.0,6.5,9.3,11.2,13,14.6 --dir projects/reel-32/out/panel_stills`
(read the script's header if an option differs). Look at the stills with Read, fix overlaps, cut-off text or anything
below y 1200. The food photos may not exist yet: leave the paths, a missing photo is fine.
No em dashes in any text. Do the job once, run it once (one fix round allowed), then stop and report in 5 lines.
