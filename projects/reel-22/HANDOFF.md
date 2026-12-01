# reel-22 handoff: Bulking series, episode 1 ("Bulking has four steps")

Written 2026-12-01 near the end of the first chat. A new session only needs: "read projects/reel-22/HANDOFF.md and
carry on". Read CLAUDE.md, docs/playbook/lessons-learned.md and docs/playbook/toolkit.md first as always.

## Project overview
- User: Suraj, fitness coach on Instagram. Plain human language, no em dashes, short messages. He dictates notes and
  sends phone photos of his monitor with notes per frame.
- Video: **reel-22**, episode 1 of the bulking series (episode 0 = reel-13, branch `claude/adoring-bohr-rgq328`).
  Talking head explaining the four bulking steps (cut, maintenance, surplus, mini cut). Instagram Reel, 9:16
  1080x1920, 30 fps, 65.5 s.
- **Three hooks are kept in one edit; he will split them into 3 reels**: reel A = hook A + body, reel B = hook B + body,
  reel C = hook C + body. Hook A 0.00-6.03, hook B 6.03-12.17 (includes the full-screen "The first one isn't eating
  more; it's the opposite" 10.6-12.17), hook C 12.17-16.9, body 16.9-65.5 (edit times).
- Repo: surajnair680/vibe_editing. Session branch `claude/eloquent-hawking-m4uwdi`. Default branch
  `claude/compassionate-hawking-7vx8wu` (shared-file changes go there too, by cherry-pick in a temp worktree).
- Look: `edit-like-kallawaymarketing`, light-tone theme exactly as episode 0 (light grey #E2E2E1 + fading manga
  screentone, Inter ExtraBold titles, Permanent Marker accent, Kallaway red, phrase captions up to 4 words with the key
  word red, rounded strip with his head popping out).
- Planning page (artifact, private): https://claude.ai/artifact/39zehedcj9JLFgBADx1dU9 (`work/plan/build_plan_page.py`;
  its rows are slightly behind the page edits made later, the panel page is the truth).

## Raw files (not in git; ask him to upload again if the container is new)
| File | What | Used where |
|---|---|---|
| raw/ep1_part1.mp4, ep1_part2.mp4, ep1_part3.mp4 | his talking takes, 36 / 36 / 20.1 s, 1080x1920 30 fps | the whole cut |
| raw/broll/b01_VID_20261130_203018.mp4 | gym mirror flex with phone tripod, 4.0 s | hook A left card (from 0.9 s), hook B card (from 0.3 s), Day 60 card (from 1.9 s) |
| raw/broll/b02_eat_WA0008.mp4 | eating snacks, pink tee, WhatsApp 478x850, 23.7 s | hook A eating card (11.6 s), dip card crossed out (11.6 s), step 3 card (1.5 s) + full screen 44.1-45.1 (3.85 s) |
| raw/broll/b03_eat_WA0009.mp4 | burger bun lift, WhatsApp, 6.1 s | hook A eating card (1.95-3.35 s, then b02) |
| raw/broll/b04_pullups_16nov.mp4 | pull-ups from behind, 11 s | full screen 22.57-24.5 (4.35 s, body-only HDR) |
| raw/broll/b05_VID_20261012_210534.mp4 | white vest mirror flex, 4.5 s | full screen 36.38-38.53 (1.2 s) |
| raw/broll/b06_VID_20261026_180447.mp4 | machine shoulder press, 4.1 s | fuel card 45.1-47.57 (0.4 s) |
| raw/broll/b07_VID_20261003_203906.mp4 | machine chest fly, 9.1 s | full screen 47.57-49.63 (2.7 s, punch-in 1.18, HDR) |
| raw/photos/me_cut.jpg | his last-cut mirror selfie, 3000x4000 | step 1 card, insulin card |
| raw/photos/me_now.jpg | his physique now, brick wall, 1080x1622 | Episode 1 card, end card, parallax 61.8 |
| raw/photos/toji.jpg | Toji fan illustration, 736x1104 | Episode 1 card, end card, Codex style reference |
| raw/photos/me_pullup_back.jpg | pull-up photo (replaced by b04 video, unused) | - |
| raw/music/butterfly_effect_instrumental.mp3 | **the music he chose**, 190.8 s, no vocals | whole reel |
| raw/music/butterfly_effect_mike_dean.mp3 (+ section_*) | earlier song version, replaced; vocal-removal files | not used now |
Small copies of every B-roll (720 wide) and photo are committed in assets/broll/ and assets/photos/ for later episodes.

## Secrets (names only)
- ElevenLabs: injected by the environment's network secret (never ask him). Used: Scribe, voice isolation (paid,
  committed `assets/el/voice_isolated.mp3`, never regenerate), one isolation of the old song section (not needed now).
- Codex CLI: device sign-in with his ChatGPT account at the start of each session.

## Current state
- **Approved for the full render**: his last message was "Now make the full render. That will be 3 reels. If size
  issue send in parts" (then he asked for this handoff). Latest preview: `out/reel-22-draft-v11.mp4` (low res, panel v6
  + sound with the instrumental). No notes outstanding on v11.
- Picture: panel `mg/panel/index.html` (rendered `out/panel_v6.mp4`), compose plan `work/kal/plan.json`
  (panel ../../out/panel_v6.mp4, matte ../matte/cut_alpha.mp4), project copy of compose `work/kal/compose.py`
  (pop-out keeps only the piece joined to the head, popout_limit 96). Full-quality compose output
  `out/reel-22-draft-v6-full.mp4` already exists at 1080x1920 crf 18 (made for draft v6 and unchanged since: the
  panel did not change after v6, only audio did).
- Sound: `work/sound/mix_sfx.py` (44 SFX cues, earshot + episode 0 Openverse), `work/sound/mix_music.py [all|A|B|C]`
  (instrumental, drop at 11.25 s in the track on the body's first frame 16.9; hooks get the intro ending at the drop;
  smoothstep fade-in from silence over each hook; voice +4 dB; bed 12 dB under the pre-boost voice + 6 dB duck).
  Master: `volume=-3.73dB,alimiter=limit=0.83` (fixed gain, not re-normalised), about -10.3 LUFS, peak -1.4 dBFS.
- All scenes pass `python3 work/check_holds.py` (every visual change holds >= 0.95 s).

## What to do next (in order)
1. **Stills check is satisfied** (he approved through drafts); go straight to the final renders he asked for.
2. Full-quality picture for the combined edit: reuse `out/reel-22-draft-v6-full.mp4` (or re-run compose if the panel
   changed). Check its frame count 1965.
3. **Three reels**: cut the picture into A = 0-6.03 + 16.9-65.5, B = 6.03-12.17 + 16.9-65.5, C = 12.17-16.9 + 16.9-65.5
   (frame exact: 0-181, 181-365, 365-507, body 507-1965). Audio per reel: `python3 work/sound/mix_music.py A|B|C`
   (already builds that reel's own music, voice and SFX on its own timeline), then the same master chain. Note the
   hook B piece includes the full-screen beat 10.6-12.17. Check each reel's first frame, the cut into the body
   (music drop on it), the end card and the voice sync (cross-correlate at 0 ms).
4. Encode each reel: keyframe every second, crf 18, AAC 256k; if over 30 MiB, split per CLAUDE.md (video-only segment
   copy at keyframes, fresh audio per part from the master WAV, framemd5 + 0 ms checks). Send with SendUserFile.
   Remind him: Instagram "Upload at highest quality"; the song should also be picked from Instagram's library to avoid
   a mute.
5. After Effects project (house rule, `ae-export`, comp at 30 fps, preview Auto) if he wants it; showcase only if asked.
6. Timeline editor page (house rule) was never made for this video; offer it.
7. Merge the branch into the default branch when he calls it final; run the wrap-up (`/vibe-wrap-up`).

## Important constraints and gotchas (learned this video, all in lessons-learned.md)
- Breathing space: one idea per scene, content on screen at the cut, whole title lines, >= 1 s holds (check script).
- Phone split seams held 5-10 ms of digital silence (fixed in `work/join.py`).
- Manga people: Codex with his Toji image as `-i` reference (`work/plan/codex_bodies.sh`); generic AI manga = "trash".
- Body-only HDR for his training clips: `work/hdr_broll.py` (reel-17 recipe, optional punch-in).
- Parallax: `tools/parallax.py` with --subject and Codex plate; keep dolly about 0.06 or the head gets cropped.
- Stills before the full matte exists: `work/sparse_inputs.py` (stand-in panel and matte exact at the still times).
- Music for multi-hook reels and instrumental-from-ElevenLabs: lessons + toolkit lines added.
- Song files are commercial: never commit them or their derivatives.
- He changes the voice level as "louder voice, music the same": fix the master gain, never re-normalise.
