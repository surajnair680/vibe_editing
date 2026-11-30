# reel-13: how to rebuild (Bulking series, episode 0)

Raw (not in git, ask the user to re-upload if missing): raw/ep0_part1.mp4, ep0_part2.mp4, ep0_part3.mp4
(1080x1920 HEVC, 30 fps, 36.0 / 36.0 / 13.1 s; three separate takes, no line crosses a seam).

1. `python3 work/join_audio.py` -> work/audio/full.wav + work/parts.json (offsets 0 / 36.0 / 72.0)
2. Voice isolation is paid and committed: assets/el/voice_isolated.mp3 (ElevenLabs /v1/audio-isolation on full.wav).
   `python3 work/align_voice.py` -> work/audio/full_iso.wav (offset 2.6 ms, aligned within 1 ms)
3. Transcripts (Scribe): work/words.json, work/p2/words.json, work/p3/words.json (part-local times)
4. `python3 work/plan_cut.py` -> work/words_full.json, work/cut_plan.json (mic-raise in-point floors inside)
5. `python3 work/make_cut.py v2` -> out/reel-13-rough-v2.mp4 + -preview.mp4 (53.67 s, approved cut)

## Timeline editor page
https://claude.ai/artifact/A7KL71kEmBsgwF6a57nTiF (private). Rebuild: `python3 tools/timeline/export_timeline.py
projects/reel-13 --version <ver>`, `python3 tools/timeline/make_proxy.py projects/reel-13` (only if raw changed),
`python3 tools/timeline/build_page.py projects/reel-13 [--preview <asset url>]`, publish work/timeline/index.html.
Media urls in work/timeline/media.json (rough-v2 preview, proxy). His trims: ArtifactData get edits/current ->
work/timeline_edits.json -> plan_cut.py applies them.

## Kallaway edit (light-tone look) on top of the rough cut
Raw also needed for the edit (not in git): raw/hook_you.mp4, toji_bw_dark.jpg, toji_anime_shirtless.jpg,
toji_fanart_hand.jpg, physique_mirror.jpg, broll_work.mp4, broll_coaching.mp4, broll_insulin.mp4, train_db_press.mp4,
train_pullups.mp4, train_cable_pushdown.mp4, eat_breakfast_toast.jpg, eat_bowl_scoop.mp4, eat_chicken_prep.mp4.
1. Words on the cut: work/kal/words_cut.json (from work/timeline/timeline.json words + work/cut_plan.json).
2. Matte: `python3 vibe/matte.py out/reel-13-rough-v2.mp4 --scale 0.5` -> work/matte/reel-13-rough-v2_alpha.mp4
3. Media for the page (not in git, rebuild): mg/panel/media/ (toji_bw_card.jpg = toji_bw_dark cropped at y 70 to 2:3;
   toji_fanart_clean.jpg = signature inpainted, see work/img recipe in the session notes; toji_shirtless.jpg,
   physique.jpg, tl_toast.jpg) and frame sequences: `python3 work/kal/make_seq.py <clip> <name> --w W --h H [...]`
   for hook_you (980x1470, --ch 0.56 --cx 0.465 --cy 0.44), physique_par (parallax render, tools/parallax.py dolly 0.09
   focus 0.55,0.35), tl_press/tl_pullups/tl_chicken/tl_cable (360x500), c_train/c_food/c_supp (620x940).
   B-roll pieces: work/broll/work.mp4 (broll_work 7.6 s +1.7), coach.mp4 (broll_coaching 4.0 s +1.75),
   insulin.mp4 (broll_insulin 25.5 to 29.0 stretched x1.0572, lanczos + unsharp).
4. Graphics: mg/panel/index.html (light grey screentone, Permanent Marker accents, manga ink drawings in mg/panel/img).
   Render in two halves (one run runs out of memory near the end):
   `node tools/seek_render.mjs projects/reel-13/mg/panel/index.html --size 1080x1920 --fps 30 --dur 55.95 --start 0 --end 28 -o out/panelF_a.mp4`
   and `--start 28 --end 55.95 -o out/panelF_b.mp4`, then concat to out/panel.mp4.
5. Compose: `python3 work/kal/compose.py work/kal/plan.json -o out/reel-13-master-video.mp4 --crf 14`
6. Sound: `~/.local/earshot/bin/python work/sound/mix_sfx.py` -> work/sound/mix.wav (44 SFX cues from
   assets/sfx/openverse + assets/sfx/earshot, his trap track assets/music/trap_freestyle.mp3 with the drop on 13.0 s).
7. Deliver: mux mix.wav, crf 18, keyframe every second -> out/reel-13-final.mp4.
Style picker: https://claude.ai/artifact/Wosn8HDx6VXnRVbvbeeLiL (his saved picks in picks/current).
