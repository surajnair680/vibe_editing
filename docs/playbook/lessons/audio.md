# Audio

Read when: Voice clean-up, music, drops, SFX, mix levels.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Music level for phone speakers (reel-14).** With his own track (Jake Chudnow "Turquoise") ducked 18 dB under the
  voice he "cannot hear it without earphones". About 10 dB under the voice while he talks (+4 dB in pauses) works for
  phone speakers. The reel-12 "18 dB under" figure was for a busy track; check on a phone-speaker basis. [r14]
- **He supplies commercial songs** (The Box guitar remix): fine to use, keep out of git, map it (intro, build, drop)
  and cue the song so its drop lands on the edit's big moment. [r10]
- **Music from the first frame (reel-11).** I planned no music under the clip he reacts to; he wanted it "from the
  start even when I'm reacting to the video, so that the vibe is established from the start". Default: the edit's
  music starts at 0:00, ducked under every voice. He asked for "Mario like music": made an original 8-bit platformer
  track in code (pulse lead, triangle bass, noise drums, 152.5 BPM chosen so a bar lands on the key reveal), never
  the real melodies or sounds. Code: `projects/reel-11/work/music.py`, `sfx.py`, `mix.py`.
  Mix numbers that worked (measured, since I can't listen): bed 7 dB under the voice level in gaps, -10 dB duck keyed
  from the voice (15 ms attack, 300 ms release, 120 ms hold), the lead a further -5 dB under speech and a sparser line
  while he talks; voice 17 to 20 dB above the music under speech; her quieter clip +5 dB to match his takes; music
  gated during the PAUSED screen like a real game; -14.3 LUFS, -1.5 dBFS peak. Measure voice vs music RMS per section
  under the speech key before sending. [r11]
- **Sound brief for reel-12:** "dont make it ai sloppy, and dont let the viewer get distracted from the content".
  Built: ElevenLabs music from 0:00, about 18 dB under the voice while he talks (measure stems, not the mix:
  a -17 dB music gain first left it 30 dB under, inaudible), ink swish only on section panels, list photos change
  silently, low pen ticks per item, stamps on the big words, two booms (impact frames). `projects/reel-12/work/mix.py`. [r12]
- **SFX level: soft but clearly audible (reel-13).** He wants effects "not obnoxious, satisfying, suiting the vibe",
  but pass 1 at 21 dB under his voice peak (effects peaking -23 dBFS, voice -1.5 dBFS) was "too low, I can barely hear
  it". Pass 2: +9 dB was "still too low"; pass 3 at +17 dB over pass 1 (`GAIN = 17.0` plus a tanh bus limiter so peaks never clip) was kept. Keep the 9 kHz low-pass so they stay soft. Start new edits near pass 3, not pass 1.
  Soft materials worked for his taste: cloth whooshes, paper card slides, marker strokes, soft ticks, one low boom on
  the two big words. Script: `projects/reel-13/work/sound/mix_sfx.py` (peak of each sound placed on its event frame).
- Cut audio from WAV decoded from the start, never by seeking an MP4/MP3 (up to 100 ms off). Verify sync by
  cross-correlation against audio decoded from the start. [r02]
- Cut points from the voice envelope (10 ms steps), not padded word times; start on the inhale; watch the frames for mic
  movements. `projects/reel-02/work/plan_cut.py`. [r02]
- Music: find tempo, grid phase and phrase length before looping; repeat whole phrases; check where the generated track
  really ends. `projects/reel-02/work/mix.py`. [r02]
- **Soundtrack for a finished edit that wasn't cut to music (reel-16, ZAZI editorial).** The cuts sit on no grid, so
  anchor the music on the one moment that matters (the cut to the end logo): a 30 s ElevenLabs request gave only 8 bars
  (18.4 s) of groove, so it was rebuilt as bars 2-3 + bars 0-3 + bars 4-7 + ending (splices 12 ms before downbeats,
  10 ms crossfade) and sped up 2.4 % with atempo so the ending chord hits the logo cut exactly. Subtle CC0 paper flips
  on the type cards, cloth on coat shots, soft chime on the logo; -14 LUFS. `projects/reel-16/work/mix.py`. [r16]
- "Voice louder, music the same": key ducking from the voice before the boost, fix master gain to the approved preview. [r02]
- SFX: place each so its peak lands on its frame (`work/sfx_cues.json`). Music ducked about 10.5 dB under voice;
  final about -14 LUFS, peak about -1.4 dB. [r01]
- Reused reference audio stays untouched: no isolation, no new music, no loudness change. [r03]
- **Openverse is the sound library (user rule, 2026-11-06).** He wants real sound design on every cut and asked for the
  free Openverse library (openverse.org, no key) so he never buys a sound pack. Tool: `tools/openverse_sfx.py`
  (search / pick / get / measure / credits). Facts found while building it: the API needs `format=json` (it serves
  HTML otherwise); multi-word searches match every word, so "cinematic hip hop" found nothing while "hip hop" found 17
  Jamendo tracks; `license_type=commercial` still includes by-sa, so the tool passes `license=cc0,pdm,by` itself;
  `category=sound_effect` returns nothing for Freesound sounds (their category is empty), so SFX are found with
  `length=shortest` plus a duration cap; Wikimedia's hits for "whoosh" are mostly people saying the word (Lingua Libre
  `LL-Q...`, category `pronunciation`), filtered out. From the cloud container: Jamendo downloads fine, Freesound
  answers 403 to everything (cloud IP block; the bulk of the SFX), Wikimedia comes and goes with 429. Do not spoof a
  browser to get round it (auto mode blocks it, rightly): give him the sound page links to download and upload, then
  run `measure`. Measured shapes: up to 50 ms attack = hit, 50 to 400 ms = swoosh, longer = swell. [openverse]
- Downloaded overlay packs carry their own SFX, often mastered loud (the vlog pack peaks at -0.8 to -5 dB). Mix
  them as separate tracks under the voice, never at their original level. [vlog]
- ElevenLabs music ignores section timings in the prompt (asked for a dip at 18 s, got none; all three 36 s requests
  ended about 33 s). Generate, then map the real track (librosa beat_track for tempo/grid, per-beat sub/mid/hi energy
  for drops and fills, downbeats from where fills land) and fit the cuts to it. reel-04 moody track: 92.3 BPM,
  downbeats every 2.60 s from 2.56. Script: `projects/reel-04/work/el_gen.py` (music/SFX with 429 back-off). [r04]
- **Risers and swells from ElevenLabs come out bright and piercing** (riser_exit: 79% of its energy above 3 kHz;
  reverse swell 86%). He called them "harsh and ear piercing". Low-pass risers around 2.2 to 3.2 kHz (keep about 15%
  dry for air) and sit them 2 to 3 dB lower before he hears them. Code: `projects/reel-04/work/mix.py` (SOFTEN). [r04]
- Room sound under a no-voice edit: about 0.3 of the clip level, keys 0.55, bottle and cap 0.8, halved on the ending.
  Audio-only revisions: copy the picture stream (`-c:v copy`) from the previous preview, mux the new mix, check sync
  by cross-correlation (0 ms). [r04]
- ElevenLabs sound-generation for an intro (reel-05): 5 prompts, 2.5 s engine pass-bys (bike loudest 0.6 to 1.0 s
  into the clip, car 0.9 to 1.6 s), 1.5 s impact (peak at 0 s), 1.5 s swell (peak 0.88 s), 1.2 s shimmer (peak 0.3 s).
  Measure each clip's envelope in 0.1 s bins, then place the loud part on the motion. Pan engines from the vehicle's
  screen x (equal-power, 0.85 max). One request at a time went through with no 429. `work/gen_sfx.sh`, `work/mix.py`.
  [r05]
- **Swapping music in a finished, mixed video (reel-06):** ElevenLabs audio isolation gives his voice back, but it
  also keeps *sung* vocals (the song's singer) and drops every sound effect. So: use the isolated voice only where he
  speaks, put the new music in where the song was, and keep the original mix in gaps that hold only an effect (whoosh,
  explosion), where the old bed sits about 25 dB under it. Map the song's structure first (held intro, break on the
  cut, drop, stop) and pick the generated option whose shape matches; the one that matched (126.6 vs 126 BPM, drop
  at 7.76 s) needed only a 0.17 s offset. Measure the original bed in silent gaps: here a sub-heavy hum about 25 dB
  under the voice; the new bed sits 26 dB under. The original was mastered very loud (-7 LUFS, peaks 0 dB): match the
  talk level with make-up gain on voice + bed and a look-ahead limiter, not by scaling the whole mix.
  Code: `projects/reel-06/work/mix.py`. [r06]
- **Aligning an isolated voice: use the envelope, not the waveform.** Waveform cross-correlation on one 10 s window put
  the isolated voice 10.5 ms early, and the isolated file also drifts (about -0.12 ms per second). Band-passed RMS
  envelopes (300 to 3000 Hz) in 4 s windows, a linear fit of lag over time, then resampling brought every window
  within 0.25 ms. Code: `projects/reel-06/work/align_voice.py`. [r06]
- **Joining the user's split uploads:** the parts' seams carry odd timestamps (frame gaps of 26 and 35 ms). Copying
  them into a master works, but re-encoding that master dropped frames at the seams and the last 0.5 s (the payoff
  shot), and `-shortest` dropped the last 2 frames. Encode from the parts with `setpts=N/(60*TB)` and `-fps_mode
  passthrough`, no `-shortest`, then count packets against the source (3857 here) before sending. HEVC 2-pass
  3.5 Mbps for 64 s of 1080x1920 at 60 fps = 28.5 MiB, SSIM about 0.986 to the source. [r06]
- Original reel audio with a commercial song in it stays out of git (`full_src.mp3` ignored). [r06]
- **Split uploads hide audio before the picture starts (reel-11).** His phone-split parts 2, 3, 4 of one recording
  had their audio begin 0.24 to 0.26 s before the picture (negative audio pts; check with `ffprobe -select_streams a
  -show_entries packet=pts_time`). A normal decode to WAV silently drops that pre-roll, so a line that ran across the
  part boundary ("while sitting / on your ass") lost a quarter second of speech and sounded chopped; he caught it on
  the first rough cut. The previous part's picture also runs that much past its own audio. Fix: copy the raw stream
  (`-map 0:a -c copy x.aac`) and decode that (keeps the pre-roll; cross-correlate it with the normal WAV to measure the
  offset), then build the line as ONE piece: part A picture and audio to their real ends, part B's full audio + picture,
  picture frames fitted to the audio length, no fades at the seam. Check every seam a used line crosses: envelope
  stays up, no sample step, picture frame diff normal. Code: `projects/reel-11/work/make_cut.py`. [r11]
- ElevenLabs TTS on this account: `output_format=mp3_44100_192` is refused (403, Creator tier and up); use
  `mp3_44100_128`. One request for the whole script (voice "Jessica" `cgSgspJ2msm6clMCkdW9`, multilingual v2,
  stability 0.45, style 0.25) read naturally with good pauses, 75 words in 32.8 s, Scribe matched every word. [r08]
- **ElevenLabs on reel-12:** voice isolation on 86 s of his part came back 3.5 ms early with -0.11 ms/s drift
  (envelope fit fixed it: `projects/reel-12/work/align_voice.py`). Music: both 90 s requests ended about 84 s again;
  option A (pizzicato comedy, measured 161 = 80.7 BPM, steady) won over B (groove with frequent full stops, choppy
  under a voice). SFX generation quirks: "pop" came out at -45 dBFS, riser / swell / whoosh clipped above 0 dBFS,
  shimmer and tick are 94 to 98 % above 3 kHz: normalise and low-pass before placing. Measure generated sounds with
  `projects/reel-12/work/measure_sfx.py` (the Openverse `measure` needs an Openverse id). [r12]
- **Measure music against voice on separate stems, never on the mix (reel-12):** a -17 dB music gain looked fine
  until the stems showed it 30 dB under the voice (inaudible); -5 dB put it 17 to 19 dB under while he talks and about
  -25 dB in pauses. Write `_stem_music.wav` / `_stem_sfx.wav` from the mix script and compare RMS per section. [r12]
- **Choosing Openverse music without listening (reel-18).** Pick by the loudness curve per second, not the title:
  "Echoes" (zero-project, CC BY 3.0, 95 BPM) had a quiet start, a lift at 17 s, a dip and a rise at 37 s, which
  landed under "And the second one is: but I'll know" with the track started at 0:00. Ducked 10 dB under the voice
  while talking, 6 dB in pauses (`projects/reel-18/work/mix2.py`), SFX only on cutaway cuts (no repeated whoosh in a
  row) and a swell hit with its peak on the last line; -16.8 LUFS. [r18]
- **Start the voice louder: he asked for +4 dB on two reels (reel-29, reel-32).** On bouncy_trap, voice 13 dB (build-up) and 10 dB
  (after the drop) over the music was not "clearly audible" enough; v10 went to 17 and 14 dB. Boost only the voice stem (3:1
  compression, then level-matched), keep the master gain, music and effects as they were. `projects/reel-32/work/mix.py`. [r32]
- **Build-up too short for the drop to hit the cut: repeat 2 bars early in it** (bouncy_trap: 99 BPM, 4.848 s, waveform match 0.99,
  60 ms crossfade), so music still starts at 0:00 and the drop lands on the scene change. Same script. [r32]
- **His own music track: line the drop up with a scene cut (reel-13).** He sent a trap track and said "the beat
  drops at 15 seconds". Skip the intro so the drop lands on the first big change (`MUSIC_SKIP` 1.7 s, drop at edit
  13.0 s, the cut into the three excuses). The build-up plays 8 dB louder than the bed so it carries the hook; after the
  drop the bed sits 12 dB under the voice and ducks a further 6 dB while he speaks (50 ms attack, 350 ms release),
  fading out from 53.9 s under the silent end card. `projects/reel-13/work/sound/mix_sfx.py`. [r13]
- **ffmpeg `alimiter` turns the level up on its own** [r22]: its `level` option (auto level) is on by default and pushes the output to full scale, so `volume=-3.73dB,alimiter=limit=0.83` came out at -8.9 LUFS / +0.2 dBFS instead of the approved -10.3 LUFS / -1.4 dBFS. Always write `alimiter=limit=0.83:level=disabled` and measure the final file's LUFS and peak against the approved preview before sending. `projects/reel-22/work/final/make_reels.py`.
- **Multi-hook reels: cut finals from one full-quality master by frame number** [r22] (`select=between(n,a,b)+between(n,507,1964)`), audio from each reel's own mix WAV; check every frame against the master and the voice at 0 ms. When checking split parts, take part 2's offset from part 1's video duration (the segmenter moves the cut to the next keyframe), never from part 1's decoded audio length.
- **A deep boom on a card change is "too jarring" (reel-24, 2026-12-03).** The black text card first came in on
  BOOM IMPACT 2 (dark, 1.5 s tail) 10 dB under the voice; he asked for "something a little softer". A soft airy
  whoosh (Openverse whoosh-01, cc0) 17 dB under the voice replaced it. Keep booms off card swaps. [r24]
- **Effects are spice, not on every cut or word (reel-24, 2026-12-03).** After a pass with a light leak on all 11
  cuts, a sound effect on 15 words and a paint texture on two punch words, he asked: light leaks "twice in the
  entire video", the texture "just once somewhere in between", and sound effects not on each word. Final: 2 full
  light leaks (into the black card, close-up to wide), 1 paint burst (hiding a jump cut before the card), 6 soft
  sounds (the 2 leaks, the texture, the grid card, the 2 glow punch words). Start every edit this sparse; add only
  if he asks. Light leak + paint burst code: `LightLeak`, `PaintBurst` in `projects/reel-24/work/text_scene.py`
  (paint burst: no ring or circle shapes, he disliked the ring; dots and rough patches at 40 to 80 % strength). [r24]
- **No fade to black on reel-24 (2026-12-03).** Earlier reels ended on a fade to black; here he said "Don't add
  fade to black at the end. Rest is good." The reel now ends on the frame after her last word decays, the music fading
  out over the last 1.2 s. Ask about the ending at the stills step instead of assuming the fade. Revision done without
  a re-render: the first 679 frames copied from v1 (framemd5 identical), audio remixed. Keep a music level fixed
  when the length changes (measure its RMS over the approved length, not the new one), or the whole mix shifts. [r24]
- **[r25] Fit his chosen song to the edit by its drops.** Measure the bass envelope (scipy; librosa isn't installed): GRAILED is about 137 BPM, intro 0 to 7.07 s, drop at 7.07, bass-out break 49.5 to 52.16, drop 2 at 52.16. Put drop 1 on the biggest scene cut (the vest flex at 7.8 s), stretch the break by whole beats (repeat a 2-beat slice that ends on the drop's grid) so drop 2 lands on a section start (the "One small step a week" scene), and snap every body cut to the beat grid (no cut moved more than half a beat). Verify each drop and cut frame by frame. Code: `projects/reel-25/work/music_v8.py`, `projects/reel-25/work/retime_beats.py`.
- **Land the song's drop on the biggest cut by offsetting its start [reel-29].** Find the drop to 10 ms in the low band (here the 808 at 19.46 s, with a pickup hit at 19.34), start the song at drop minus cut time (0.61 s) so it lands on the cut out of the post (edit 18.85) and the music still plays from 0:00. His trap track at 13 dB under the voice was "very feeble"; 7 dB under was the fix (reel-25 was 13 dB on a different song: measure, and lean louder for hard beats). `projects/reel-29/work/mix.py`.
- **Voice up after a music boost [reel-29].** After raising the music to 7 dB under the voice he asked "increase my voice volume" on the final: +4 dB (11 dB over the music) with the music and master gain untouched. A plain +4 dB pushed peaks 3 dB over the ceiling; compress the voice stem alone (ratio 3) and match its average, then alimiter with `latency=1` (without it the limiter shifts audio 3 ms). Measure limiter work on aligned signals (unaligned it falsely showed 25 %). So the balance he ends on for a hard beat: music about 11 dB under the voice. `projects/reel-29/work/mix.py`.
- **Music under his voice is instrumental, and from the song's most interesting part, not its intro** (reel-35: he swapped the
  vocal version for the instrumental and asked for "the later part where the beat gets more interesting"). Map the whole song first
  (`projects/reel-35/work/song_map.py`: levels, bass hits, every silence before a drop), then look for two drops whose spacing
  matches two cuts. A song's own silence under a joke works as the pause before the drop. A few ms of mismatch can be hidden
  inside a quiet break (`work/mix.py`). So before mixing a song with vocals, ask for the instrumental in the same message: the vocal mix (v6)
  was a wasted round. [r35]
- **Clean the voice before the first draft with music, and look at the spectrogram for horns** (reel-35): the quiet floor measured
  fine (-55 dB) but vehicle horns sat under his words, and he heard them. ElevenLabs audio isolation removed them with every word
  intact (check: spectrogram before / after, and transcribe both). One request for the 45 s cut voice, 2 s to run. Subtracting the clean file from
  the raw one tells nothing, the model changes the waveform: compare spectrograms and envelopes (it came back about 2 ms late, trimmed in the mix). [r35]
- **Louder beats without covering him** (reel-35): voice 12 dB over the music before the drop and 10 dB after, on an instrumental,
  with the music's 0.9 to 4.5 kHz range dipped only while he talks. Test by transcribing the finished mix: every word must come back.
  `projects/reel-35/work/mix.py`, `work/mix_check.py`.
  **Which level to start at:** the 17 / 14 dB of reel-32 was right for that track, but here 16 / 14 dB came back as "I want the beats to be a
  bit louder". On an instrumental or a hard beat start at 12 / 10 dB (reel-29 also ended near 11); keep 17 / 14 for a busy or melodic track. [r35]
- **Music that stops before his big lines and drops as he says them** (his ask on reel-33, 2026-12-23; the first version went to final with no change): find the
  song's bar length, start a bar exactly on the big word, and stop the music on a 16th note 0.6 to 1.7 s earlier with a short room tail so it sounds
  meant. Because every block starts on a bar, no crossfades are needed. About 11 drops in 92 s. Transcribe the finished mix to check that
  every word still reads. Code: list `D` in `projects/reel-33/work/mix.py`.
- **"Same soundtrack as Day 80, beats and drop and pause at the right time" (reel-37):** same start point and two big drops of the Life Is Good instrumental, music stops 0.6 to 0.9 s before
  a big line and drops on its cut, 12 / 10 dB under the voice. `projects/reel-37/work/mix.py`. [r37]
- **A meme's sound can be far off its picture:** the explosion clip's boom came about 6 s after the flash. Find both and put them on the same frame ("no latency"), starting on the frame
  after his last word has rung out, music off, 1.5 s only ("the entire clip does not have to be used"). `load_boom()` in `projects/reel-37/work/render.py`. [r37]
- **Check a meme clip's own sound before searching for one (reel-37).** An Openverse search for "explosion" hung for minutes while the clip already had a good boom, just later in the file. Print the
  loudness of the whole clip first. The boom sits 3 dB over his voice, and the mix level is set without it so his voice stays as approved. `BOOM` in `projects/reel-37/work/mix.py`. [r37]
- **Picking 16 s of a song for a posing edit (reel-38).** "Killshot" is 98.97 BPM with a snap every 1.2125 s. The bass drops out about 1.6 s before the drop (song 57.92), so the section
  runs 53.63 to 69.41 s: 4.3 s of build-up, drop on the best pose (most muscular), every cut on a snap, last frame on a snap so the reel loops. Song only, -4 dB, gym sound off: -12.8 LUFS, peak -0.9 dBFS.
  Times: `C` in `projects/reel-38/work/build_v1.py` (build.py imports it). Check: cross-correlate the final with the song (0 ms). [r38]
- **Sound on the local Mac (reel-20):** Openverse downloads from Freesound work here (403 only from the cloud IP); run
  `tools/openverse_sfx.py` with `SSL_CERT_FILE=~/.cache/vibe/mac-roots.pem`. A TEDx source voice sat at about -32 dB
  speech RMS: mix at source level, then two-pass ffmpeg loudnorm to -14 LUFS / -1 dBTP. Mix code:
  `projects/reel-20/work/mix.py` (peaks on frames, ducking keyed from the voice, 9 kHz-ish low-pass + soft limiter). [r20]
- **Lyrics in his music clash with his voice: make an instrumental with ElevenLabs (reel-22).** "The music has some
  lyrics, can you remove that? See if elevenlabs can help." ElevenLabs audio isolation returns only the vocal stem, so
  send just the song section the edit uses (one request), then mask the vocal out of the song's spectrum (mask =
  1 - 2.2 |vocal| / |song|, floor 0.02, 3x3 smoothing; `projects/reel-22/work/music/remove_vocals.py`). Measure it with
  ElevenLabs as the ears: isolate 20 s of the result again (singing went from -17 to -36 dB). Overall energy only drops
  about 1 dB, so judge by the second isolation, not by loudness or earshot. Song derivatives stay out of git. [r22]
- **Music for one edit that becomes several reels (three hooks + one body, reel-22).** Put the song's drop on the body's
  first frame and give each hook the build-up that ends exactly at the drop, cut to its length; fade the music in from
  silence over each hook so the hook line is clearly heard. `projects/reel-22/work/sound/mix_music.py [all|A|B|C]`. [r22]
- **"Keep the sfx subtle" (reel-21):** over a talking clip with music, impacts about 10 dB under the voice
  and whooshes, pops and risers about 13 to 16 dB under (measured over each cue's stretch). A first pass
  with impacts 3 to 4 dB under the voice was too present. Code: `projects/reel-21/work/sfx_mix.py`.
- **Tempo of trap / phonk songs: check the bass-hit spacing, not just autocorrelation** (reel-31, 2026-12-19): kick-onset autocorrelation said 136 BPM; the real grid was 126 BPM (beat 0.477 s, bar 1.906 s), seen from 808 hits spaced 1.43 s (3 beats) + 2.38 s (5 beats) = two bars. Find the drop as the biggest 100 ms rise of the low band at 10 ms steps (19.72 s here), offset the song so the drop lands on the biggest cut, nudge other cuts by up to 0.15 s onto beats, and size the last section to whole bars ending on a rep bottom. Mute the raw gym sound (the gym's own music clashes). Code: `projects/reel-31/work/music_analyse.py`, `mix.py`, CUTS in `make_cut.py`.
- **Music level with his own track** (reel-25, 2026-12-05): with a song he picks, he wants the music clearly audible, not buried. Voice about 13 dB over the music while he talks (not 18), about 5 dB more in the pauses. Instrumental versions of a song keep the same arrangement but can sit about 0.1 s later in the file: find the offset by cross-correlating the bass envelopes and move every edit point by it. Code: `projects/reel-25/work/music_v8.py`.
