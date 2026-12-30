# Footage handling

Read when: Raw clips arrive: checks, joins, cut points, B-roll picks, HDR and upscale.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **HDR on his training clips when he asks (reel-14).** "Add HDR so my muscles look sharper" overrides the
  no-filter default for his training clips (not his photos unless asked). A plain CLAHE + sharpen boosted the phone's
  noise into gritty skin; the version that worked boosts a denoised layer: bilateral on lightness, CLAHE 2.0 (8x8),
  clarity 0.40 at sigma 18, detail 0.35 at sigma 2, add back half the noise, saturation x1.12. About 90 ms a frame.
  `hdr()` in `projects/reel-14/work/build3/scene3.py`. Always check a full-size crop of skin before sending. [r14] A second approved recipe, lighter and faster (about 40 s for 17 s at 720p): LAB clarity at sigma 22 weighted to the mid-tones, CLAHE 1.6 blended 35 %, unsharp sigma 1.4 x 0.8, saturation +12 %, `projects/reel-31/work/hdr.py`. [r31]
  On reel-17 (dim gym light, pull-ups from behind) he approved a stronger variant instead: L + 0.9 (L - blur 25)
  + 0.7 (L - blur 6) + 0.35 (L - blur 1.2), saturation x1.08, on his body only via the matte. Next to reel-14's
  recipe it gives deeper lat and spine separation; reel-14's is brighter and flatter. Offer both on a skin crop.
  `hdr()` in `projects/reel-17/work/render.py`. [r17]
- **B-roll picks: the action itself, never the lead-up (reel-13).** For "type one diabetic" he wanted only the moment
  the insulin pen is in and held, not him adjusting his t-shirt before it ("the most awkward part"). Scrub the clip
  at 2 to 4 fps on the action area, pick the stretch where the thing named actually happens, and time-stretch a few
  percent rather than pad with lead-up. "Appear from below" means start fully off screen on frame 0 and decelerate
  into place (ease-out only, no fade), not a short rise. [r13]
- **HDR on his body only, but the face gets a little too.** He wants the gym left untouched ("otherwise it just looks overly
  edited"), yet a body mask that skips the face made the face skin look different from his arm. MediaPipe multiclass: body skin
  and clothes at full strength, face, hair and beard at 0.5, soft edge. `body()` / `grade()` in `projects/reel-33/work/broll.py`. [r33]
- **Same ask again on reel-36, so treat it as his default for physique shots:** "Just on my muscles. And a little bit on my face". Skin 1.0, face and beard .4, clothes .3,
  room 0, mask averaged over 5 frames of the same shot (no flicker), skin confidence doubled so arms are not patchy: `projects/reel-36/work/hdr_body.py`. Before / after photos: same strength on both. [r36]
- **Whole body in every crop, checked by script [reel-36 versions].** "Some of the training clips are not properly cropped... this problem should not happen again." A 1080x980 panel cut heads, arms and legs of upright clips.
  Fix that worked: two whole upright clips side by side with a divider, the sideways clip at full width and full height, no push-in on them. `versions/work/check_crop.py` reports the share of skin, face and hair kept (aim 98 % or more) and where
  the phone itself cut him (then pick another moment of the clip: his dumbbell press is only whole at the top of the rep). It needs the bystanders filtered out, which it does by keeping the body with the largest area in the crop. [r36]
- **HDR look on muscle shots only [reel-27]:** CLAHE on L blended 65 %, unsharp mask (sigma 2.2, 1.7/-0.7) and +8 %
  saturation makes muscle lines and veins pop on phone footage; he wanted it on the physique clips, the curl and the
  shirt-on clip, nowhere else. Start it on the first shot of a run of muscle shots: starting one cut late made the
  filter "too obvious". `hdr()` in `projects/reel-27/work/broll.py`.
- **His phone films at an uneven frame rate even when ffprobe says 30/1**: 32.9 ms frames plus one 69 ms frame every
  3.6 s. Counting frames after `-ss` (`setpts=PTS-STARTPTS,trim=end_frame=N`) drifted the picture up to 2 frames
  ahead of the voice. Place frames by timestamp: `fps=30:start_time=0:round=near` before the trim. Also build the
  voice track sample-exact in numpy, not with `-ss` + `atrim` per piece (each piece came out ~3 ms long, 88 ms over
  26 pieces, and concat then duplicated video frames). Check pictures against the source decoded with
  `-fps_mode passthrough` and its real pts. Code: `projects/reel-33/work/make_cut.py`, `check_sync.py`. [r33]
- **Google Flow watermark**: small sparkle at about (0.93, 0.93) of the frame. A punch-in (zoom >= 1.15) hides it. [r03]
- Horizontal clips in a 9:16 edit: crop (fine from 4K, soft but OK from 1080p under grain), frame in the middle with
  soft edges on black, or use as background. Never stretch, never blurred copy behind. [r03]
- Stills (photos, Pinterest images) work as shots: slow push, breathing light, flicker, moving grain. [r03]
- Real gyms are busy: check every crop for logos ("the cloud" sign on the press machine), staff, people walking past,
  people behind the subject. [r01][r03]
- Check user clips for burned-in captions before planning them in; ask for the clean original. [r02]
- The user's phone clips often have no audio and are 1080x1920 at 30 fps; Flow clips are 1080x1920 at 24 fps, 4 s. [r03]
- **Gym footage vocabulary**: the user shared a cinematic gym shot list (Matt Nikishin), saved in
  `docs/library/cinematic-gym-shotlist.md`. Use its step and shot names when asking for gym B-roll or tagging clips; keep
  handheld shake, use foreground layers and low-angle flare as hero shots. [2026-10-30]
- **Google Drive links shared by someone else:** the Drive connector can open the folder's metadata but lists no files
  in a folder that is shared by link only, and this environment blocks drive.google.com, so it cannot be downloaded.
  Ask right away for a zip uploaded in the chat (Drive's "Download" gives one; under 30 MB) or a copy in his own
  Drive. A zip upload of the overlay pack (5.4 MB) worked first time. [vlog]
- Overlay / asset packs: probe every file (size, fps, audio), make a "max of all frames" composite per video to see
  everything it ever shows on one tile, and measure when it stops moving and whether it has sound. That one sheet
  answered every question about the pack. [vlog]
- **His filming knowledge (shared on reel-04):** a five-shot system for every scene: establishing wide, action shot
  with a foreground element, medium shot with the hands busy (repeat 1 to 2 actions from the wide for clean cuts),
  close-up detail, over-the-shoulder POV (focus on the background, shoulder soft). Also: record the same action from
  several angles, foreground layers for depth, golden hour light, focus lock on a stand-in object at about f/2.8, floor
  tape for frame edges when filming solo, shoot 4K for digital moves in a 1080 timeline. Map his clips to the five
  shots when planning; his phone clips are 1080 wide, so digital zooms stay under about 1.15 except on fast moves. [r04]
- His phone clips (reel-04): HEVC 1920x1080 with rotation -90, so they play as 1080x1920; ffmpeg auto-rotates on
  decode. Room audio is quiet (about -30 dB mean); a close typing shot peaked at 0 dB from key clicks. [r04]
- **Joining his split uploads of one clip (reel-11):** each part's audio starts at its own stream `start_time`
  (0, 0.010, 0.021, 0.009 s on her clip). Placing every decoded part's audio at `8*i + start_time` gave a seamless
  25.0 s track (no overlap, no gap); video joined with concat + `setpts=N/(60*TB)`, 1500 frames. Parts of HIS
  recordings instead hide audio before the picture (section 7). Code: `projects/reel-11/RENDER.md` step 2. [r11]
- **His reaction reels arrive as a ready-made composite + split takes (reel-12):** part 1 already held the other
  creator's reel with her burned-in banner and subtitles plus his reaction inset (the hook stays untouched), then his
  talking takes split into 4 phone parts (1080x1920, 60 fps, CFR, audio pre-roll only 5 to 9 ms this time, so the
  seams were clean). Join all parts first into one source (picture stream copy + audio placed at each part's
  start_time, padded to its picture length): `projects/reel-12/work/join.py`. Meme inserts can be odd sizes
  (1080x1316): framed full width on black, never stretched. [r12]
- **Client promos use the client's brand, not his (reel-15, ZAZI).** He said "take care of the vibe of the brand":
  pull the client site's own fonts (computed styles with Playwright: ZAZI = Tenor Sans uppercase 2px tracking +
  Outfit 300), colours and lines, keep product photos ungraded, no prices, slow dissolves. His dark grainy look
  (`docs/playbook/brand/`) is only for his own reels. [r15]
- **Tall photos in a 16:9 edit: Codex outpaint, then paste the original back (reel-15).** Pad the photo to 3:2 with
  grey bars, ask Codex to extend only the bars, then `projects/reel-15/work/make_wide.py`: ECC-align the original,
  blur Codex's sides to the original's softness, carry the low-frequency tone difference across the seam, feather
  110 px. People and products stay the real pixels. Trim the original's 4 px border first: Codex copies a thin white
  border line into its output as a visible stripe. Shopify sites block `/products.json` (403); scrape the home page. [r15]
- **Podcast clip reels from YouTube (reel-18).** He downloads a long podcast (yt-dlp, H.264 convert), asks for the
  best parts pitched first (table: source time, speaker, line, why), then "cut and merge, no captions or graphics".
  Pick one theme for his audience (discipline / doing the work maps to training), 5 parts, about 60 s, hook = the
  most quotable line. Multi-cam 16:9 -> 9:16: detect camera changes (`select='gt(scene,0.2)'` over the range), one
  static 608x1080 crop per piece placed on gridded frames. Code: `projects/reel-18/work/` (cuts.py, make_audio.py,
  make_video.py). [r18]
- **Whisper word times run 0.2 to 0.7 s early on podcast audio (reel-18, mlx large-v3-turbo).** Place cuts from the
  10 ms voice envelope (voiced regions above -40 dB, merged across gaps under 0.12 s), then re-transcribe the joined
  WAV to prove every word survived (it caught a stray "like" before "I've never"). [r18]
- **Old talks from YouTube (reel-20):** a 2009 TEDx upload exists only up to 654x480; take the highest-bitrate format
  (VP9 606 was 2.5x AV1's bitrate), say the resolution limit at once. A 9:16 crop of 480p is a 4x upscale: Lanczos plus
  a light unsharp (amount 0.35, sigma 1.4) looked fine on a phone. Follow the face with YuNet
  (`~/.cache/vibe/face_yunet.onnx`, `cv2.FaceDetectorYN`; the Mac's OpenCV 5 has no Haar cascades), smoothed over
  1.5 s (`projects/reel-20/work/build.py`). Check every line for a camera cut to the wide shot: the key line
  ("People don't buy what you do") sat on the wide shot, so the same line said later on a medium shot was used.
  Whisper word times on a long talk drifted up to 0.5 s: cut from speech runs on the WAV envelope, never from word
  times. [r20]
- **Re-syncing a reaction to the clip it reacts to [reel-23]:** correlate frame-difference motion series (48x48 gray
  crops of his face region in the old edit vs his raw take) over +-60 frames; 58 frames came out and a 4-frame visual
  check confirmed it. Find an old edit's cut points with a frame-diff jump detector (hook ended at frame 567).
  Code: `projects/reel-23/work/sync.py`.
- **Counting frames: count packets, not decoded frames (reel-24, 2026-12-03).** `ffmpeg -i x.mp4 -map 0:v -f framemd5`
  with the default vsync drops frames from the count (a 241-frame piece counted 221), which sent a session chasing a
  missing frame for many rounds. Count with `-c copy -f framemd5` (packets). For exact piece lengths, seek 1 s early
  and pick by index (`fps=25,trim=start_frame=25:end_frame=25+n,setpts=N/25/TB`), and split a piece that crosses a
  camera change into two inputs instead of `split` + `concat` in one graph. `projects/reel-24/work/make_cut.py`. [r24]
- **Syncing a reaction to the clip he watched [reel-27]:** his phone mic picks up the other video faintly. Correlate
  the 300-3000 Hz log envelope of each reaction clip against the clip's audio over lags in 10 ms steps (r 0.66-0.79);
  confirm with matching word times from a forced-Hindi Scribe pass on the bleed. His split clips turned out to be one
  continuous recording (react1 ends at 2.66 s of the clip, react2 starts there). Code: `timeline()` and notes in
  `projects/reel-27/RENDER.md`.
- **Never pick a frame of a phone take as `round(t * fps)`.** The take was 29.98 fps on average with uneven gaps, so by
  the middle the picture was up to 115 ms off and OpenCV seeks landed on other frames again. Compose from the approved
  cut re-encoded at constant 30 fps (`work/cut/him.mp4` from `projects/reel-35/work/make_cut.py`), key mattes by edit
  frame, and compare the talking shots with the approved cut at offsets of -4 to +4 frames (`work/qa.py`). [r35]
- **Someone else's photo in a joke: don't use it** (reel-36). He sent a stranger's before / after for the "soy makes you female" hook. Offer at once: his own two selfies, or a made-up
  person painted by Codex. He took the made-up one without fuss. [r36]
- **Finding the best moments in long gym clips fast** (reel-36: 4 clips, 348 s): one contact sheet per clip at 1 frame a second with the time burned in, then 5 frames a second around each picked rep.
  Start each piece at the bottom of the rep and end at the top or the squeeze. Look at bystanders in the crop. His clips are 720p, so a tight crop looks soft in full HD: tell him. [r36]
- **Read a photo's real size before typing crop numbers** (reel-36): the shown preview was 894 px wide, the file 1080, and the crop cut off his face. [r36]
- **An asset that shows the opposite of the line: say so before building (reel-37).** He sent a very confident model for the "low confidence" line. I built v2 with it without a word and it was thrown away.
  One sentence first: "He looks confident and the line says low confidence. Do you want the contrast, or someone who looks unsure?" [r37]
- **Screenshots of studies: match each one to a spoken line before using it (reel-37).** Of 10 abstracts one point was never said (weak grip) and one paper was about something else (depression, not
  confidence). Send him the table line / time / paper / what it really found, and never highlight words that claim more than the paper does. [r37]
- **"Make it higher quality / higher resolution" on dark or small phone clips: denoise, AI upscale, then grade [reel-39].** Per frame: average the neighbours along the motion (`clean()`), crop to 540x960, Real-ESRGAN
  general x4v3 with denoise .5 (`work/sr.py`, 5 MB weights from the project's GitHub releases, CPU torch), scale down to 1080x1920, then `grade()`. No added flicker (motion-compensated residual lower than without it) and sharpness
  up about 50 to 95 %. About 3.5 s a frame on 4 cores (28 s = 45 minutes): sell the look with a before / after sheet and a 3 s motion sample, and render the full file only after his pick. A clip already at 1080p skips the upscale.
  It cannot restore detail the phone never caught (dark branches look slightly painted very close up), so still ask for the originals. `projects/reel-39/work/build.py`, `before_after.py`. [r39]
- **The last line of every split part ends with him reaching to stop the camera (reel-13).** The out-point walk
  (voice under -45 dB for 80 ms) ran 0.23 s past "supplements" into the reach sound, and the mic left frame; he asked
  for it cut. At every part's last line, end where the word has decayed (about -35 dB on the isolated voice) and check
  the frames for the hand going to the phone. Same for line starts where the mic is lifted into frame: start once it
  is up (`IN_FLOOR` / `OUT_CEIL` in `projects/reel-13/work/plan_cut.py`, motion check `work/mic_motion.py`). [r13]
- **He raises the mic before every line and drops it after (reel-14).** The inhale walk-back put most in-points
  0.3 to 0.5 s before the first word, with the mic still rising into frame. Automatic rule that fixed all 32 lines
  at once: start no earlier than 0.10 s before the first word (the mic is up by then), and if the lower half of the
  frame starts moving before the out-point, end at the later of the -35 dB decay + 1 frame and the first moving
  frame. Merge pieces whose gap is under 0.1 s so the out rule never leaves a 2-frame jump cut mid-sentence.
  `projects/reel-14/work/plan_cut.py` (`LEAD`, `first_motion`). [r14]
- **Cut points: check the picture where the envelope walks back far (reel-11).** The walk-back from each onset found
  1 s of sound before two lines: a mic being raised (take 2) and a long breath with the mic already still. Frame strips
  around the in-point decided the override (`lo` in `projects/reel-11/work/plan_cut.py`). [r11]
