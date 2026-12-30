# reel-41: shoulder press race, 14 Dec vs 28 Dec (Day 84)
Goal: show he is getting stronger on his bulk. Machine shoulder press, 95 kg both days (his words): 3 full reps on 14 Dec (Day 70), 5 on 28 Dec (Day 84). Counts measured by tracking the plates.
Layout: both sets at the same time, uncropped, side by side (540x960 each), first push on the same frame, real speed, no cuts. Live rep count under each side, counted at lockout.
Text (v3, his notes): only "BULKING SERIES", the DAY 70 / DAY 84 tags with dates, live rep counts, "Machine shoulder press, 95 kg". No band, no hook line, no end line: he did not ask for them.
Look: HDR on skin only, same strength on both sides. No added sound effects. Song: he picks later, drop on rep 5.
Raw: raw/dec14.mp4 (VID20261214183915), raw/dec28.mp4 (VID20261228180910), both 720x1280 at 30 fps.
Status: stills sent for approval first.

## Layout editor (he drags the elements himself)
Page: https://claude.ai/artifact/HhTzS7corDedqZztpPrxV4 (slug 87389a49-010f-40bf-987e-45b2cf983fbf, private). Built by `work/editor/make.py` + `work/editor/template.html`; his clips on the page are not in git.
When he says "done": db_get `layouts/current`, save its `layout` list as `work/layout.json`, then `python3 work/scene.py`. The renderer draws exactly that file.

## Timeline page
https://claude.ai/artifact/SV5pj9PNb28S2BZRMyo1ht (slug ce6043a6-9833-4c0f-bc45-3578c30c5e73). New version: `python3 work/render.py draft`, `python3 work/plan_timeline.py`, tools/timeline export_timeline.py + build_page.py, upload the draft, publish. Final picture: `python3 work/render.py final`.
v1 (2026-12-30): his editor layout (work/layout_his.json) + header on two lines + 95 kg in red (work/apply_v4.py). Silent until he picks the song; drop on rep 5 at 15.0 s.
v2 (2026-12-30): day tag and date inside each clip, top left; still approved. Low-res on the page.
Arrange tab (2026-12-30): he drags, types and times everything on the timeline page. Read db `layout/current` before every republish -> `work/layout.json`. Files: `work/arrange.py`. The separate layout editor page is no longer needed.
v3 still (2026-12-30, waiting for his OK): his Toji picture (assets/bg/toji.jpg, his upload, not in git, ask again if missing) as the background: `python3 work/bg.py 2.25 -196 -142 work/bg.png`. White text with a soft shadow ("sh"), brighter red #ff2f45, header where he dragged it (layout db version 6).
On approval: draft render, `sh` as text-shadow and the new background in the Arrange tab, republish as v3.
v3 approved as a still and rendered low res (2026-12-30), on the timeline page as v3. Next: his song (drop on rep 5 at 15.0 s), then render.py final.
v4 still (2026-12-30, waiting for his OK): "95 kg × N reps" on each side, "Machine shoulder press" between them, DAY 84 where the exercise line was (work/apply_v5.py). On approval: render draft, arrange.py, republish as v4.
v4 still, round 2 (waiting for his OK): one row was "very crowded", so 95 kg on top and the rep count below it, no ×, dates with the year.
v4 still, round 3 (waiting for his OK): 95 kg as a tag in the bottom left corner of each clip, rep count below the clips and moved up.
v4 approved as a still and rendered low res (2026-12-30), on the timeline page as v4. Next: his song (drop on rep 5 at 15.0 s), then render.py final.
v5 (2026-12-30): his song "Garou's speech x Help Urself (hxi remix)" (assets/music/garou.m4a, his upload, not in git, ask again if missing; decode to work/audio/garou.wav 48 kHz). `python3 work/mix.py`: opens on "It's not fair", bass out under "I reject them both", drop on rep 5 at 15.0 s, -14 LUFS. On the page as v5, waiting for his OK, then `python3 work/render.py final`.
v6 (2026-12-30): he said the best part came too late. Drop moved from rep 5 (15.0 s) to rep 4 of 28 Dec (10.23 s, the rep that beats the old 3); opens on "All I want is to make them understand". v5 mix: work/mix_v5.py.
FINAL approved and delivered 2026-12-30 (v6 at full quality, out/reel-41-final.mp4). See RENDER.md.
Cover: `cover/cover_day84.jpg` (series template, see lessons). First post attempt was stopped by him before anything went out; post only on his next yes.
POSTED 2026-12-30 12:49 India time: https://www.instagram.com/reel/DhkGScHsfBj/ (HyperProfile id 2ed292f8), normal reel, series cover.
