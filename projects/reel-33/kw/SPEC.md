# Job: write mg/panel/index.html (reel-33 graphics panel, light look)
Work in /home/user/vibe_editing/projects/reel-33. Only write `mg/panel/index.html`.
READ FIRST: mg/panel/kallaway.js, mg/panel/kallaway.css, the current mg/panel/index.html (tested example: copy its structure,
classes and data attributes), and in /home/user/vibe_editing/.claude/skills/edit-like-kallawaymarketing/ : kit/themes/light-tone.css,
rules/design.md, rules/animation.md (sections "The user's taste" and "reel-13" override everything above them).

Page: 1080x1920, LIGHT theme only: link the light-tone theme (copy light-tone.css and any image or font it needs into mg/panel/),
every scene `class="k-scene light tone"`. Never a black ground or dark cards. Duration 93.0 s, deterministic window.seek(t),
all state derived from t (no CSS transitions, no Math.random). Hard cut between scenes. Keep y > 1200 EMPTY. Titles at y 170 to 400,
graphics y 440 to 1180, x 60 to 1020. Titles Inter ExtraBold 84 to 96 px near-black, one accent word in Permanent Marker.
One red focus at a time (#E0102A). Entrances soft (0.5 s ease out), no overshoot, bounce, strike-through or emoji. Nothing under
38 px. Title visible by 0.1 s after the scene starts. Everything stays until the scene ends. Images: SQUARE corners, no frame.
No em dashes. Use only the words given here. Exact scene times:

1. 19.17 to 22.87. Title "200 to 300" / "*calories* extra" (calories = marker, red underline drawn at 20.33). Graphic: food.png
   (transparent cut-out of 2 bananas and a spoon of peanut butter; may not exist yet, then a grey box) centred, y 450 to 1010,
   object-fit contain, in at 19.25. Under it at y 1060, Inter Bold 48: "2 bananas + 1 spoon peanut butter", in at 20.33.
2. 22.87 to 29.23. Title "Gain weight" / "*slowly*" (slowly in at 25.37). Graphic: a clean front view of a white bathroom scale in
   SVG, about 640 wide, with a semicircle dial and a red needle, top of the graphic area; needle creeps slowly and smoothly
   by about 25 degrees from 23.2 to 27.5, tick marks without numbers. Below it a strip of 30 small calendar squares (3 rows of 10)
   that fill in soft grey one by one from 23.2 to 27.5. At 25.87 a red box between dial and calendar, or over the title's
   lower right if there is no room, wipes in with white text "0.5 to 1 kg a month" (Inter Black 60).
3. 33.87 to 39.43. Title "Building muscle" / "is *slow*" (slow = marker with red underline, in at 34.97). Graphic: three photos side by
   side p1.jpg, p2.jpg, p3.jpg, each 310 x 640, x 60, 385, 710, y 440, square corners, never cropped further, never tinted. In at
   33.95, 34.97, 35.87 (glide up 30 px, fade). Under them, y 1100 to 1160, a thin grey line with a red line drawing over it left to
   right from 34.0 to 36.4 and a dot under each photo. No dates (not known yet), leave an empty span.k-date under each dot.
4. 48.57 to 52.03. Title "Eat only what" / "your *muscles* need" . Graphic: a big glass in SVG (front view, about 380 wide, 620 high,
   base at y 1170, thin dark outline, soft highlights), red dashed line across it at 72 % height with a label "What muscles need" to the
   right (Inter Bold 42), in at 50.10. Warm amber liquid (#E9A23B) pours in from the top in a thin stream from 48.7 and rises,
   reaching the red line exactly at 51.2; the stream stops there. Small gentle wave on the surface.
5. 55.87 to 62.70. Title "No hard training?" / "The extra turns to *fat*" (second line in at 61.43, fat = marker in red). Same glass, same
   drawing, but smaller, on the left half (centre x 330), already full to the red line at the start. From 57.77 the stream pours
   again, the level rises to the rim by 59.0, then it spills over the right side in a smooth stream into a wide low tub at the lower
   right (centre x 770, 420 wide, 240 high, base y 1170). The tub fills from 59.5 to 62.2 with a paler yellow (#F2D27A). Label
   under or on the tub "Fat" (Inter Black 64), in at 62.13 with a red box. Glass label "Muscles" (Inter Bold 42) from the start.
6. 82.27 to 88.93. Title "Weight up," / "strength *stuck*" (stuck in at 83.60). Graphic: line chart in SVG on the plain ground, thin grey axes,
   x 90 to 990, y 460 to 1130, "Week 1" to "Week 4" below (38 px). Red line "Body weight" rises, drawn 82.6 to 84.6; dark grey line
   "Strength" flat, drawn 83.2 to 84.6; labels at the line ends inside the chart. At 87.2 the area between the lines fills with
   light red (left to right, 0.7 s) and at 88.07 the label "Mostly fat" (Inter Black 64) appears in it. No numbers.

CHECK, from /home/user/vibe_editing: `node tools/seek_render.mjs projects/reel-33/mg/panel/index.html --size 1080x1920 --at
19.6,22,24,28.5,35,39,49.5,51.8,56.5,59.8,62.5,83.6,88.8 --dir projects/reel-33/out/panel_stills`. Look at the stills with Read; fix
overlaps, cut-off text, anything below y 1200. Do the job once, run it once (one fix round allowed), then stop and report in 5 lines.
