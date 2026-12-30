# Delivery and posting

Read when: Exporting, file sizes, post captions, covers, scheduling.
Part of the lessons library: rules for every video are in `../lessons-learned.md`. Add new entries at the end, with a [reel] tag.
When two entries disagree, the one with the later reel tag or date wins.

- **Grainy Vox reels are huge at real quality (reel-14).** 1:42 at 1080x1920 with heavy grain: master crf 14 = 1.2 GB,
  crf 22 = about 8 MB a second (about 600 MB, 21 parts), 8 Mbps = about 120 MB (5 parts), 2-pass 2150k = 28 MB in one
  file (grain softened, face fine). Audio-only revisions remux the last review video with the new mix in a minute. [r14]
- **He asks for an Instagram post caption after the video** ("make a caption that explains the joke"). He turned down
  two versions before approving: the first read as AI (stacked short lines, "It can't X, it can't Y", a moral line,
  "tag the friend" CTA), the second as a rant (story details, lowercase slang, emoji). Approved: two short plain
  paragraphs, proper capitals, no emoji, no hashtags, no CTA. Line 1 names what the clip shows ("He has the saw, the
  wood and someone to copy, but he's not cutting anything."), line 2 maps it to the fitness problem in one or two
  sentences (no form checks, no progress tracking, no adjusting when you stall, so nothing changes). [r07]
- **Final delivery default [reel-27]:** he expects the crf he chose before without being asked again: crf 26, preset
  slow, keyframe every second (109.5 s 1080x1920 = 49.75 MiB, 2 parts). Master crf 16 from the beat files.
- **He answers the schedule question in the same line as the approval** [r33]: "caption is good, ... I schedule for tomorrow 12:00 PM" was the answer to "what date
  and time?", so I scheduled it and said "you don't need to post it yourself", which avoids a double post.
- **Post captions (Instagram text under the reel):** explain, don't preach. Say what the clip shows, then the point in
  plain sentences. No rhetorical triplets, no "tag a friend", no emoji or hashtags unless he asks. See section 1. [r07]
- **Reel covers: design for the profile grid tile, not the 9:16 frame (thumb-bulking-day60, 2026-12-03).** Measured
  from his phone: the grid tile shows only about x 150-945, y 360-1420 of a 1080x1920 cover (the cover editor shows
  more, about x 130-950, y 230-1690). v1 and v2 lost the title on the grid. Keep all cover text inside about
  x 190-890, y 400-1380, leave the top right clear for the play icon, and send a grid-tile crop preview with every
  cover. Look and code: `projects/thumb-bulking-day60/thumb.html` (reel-22 light-tone type, `render.cjs`).
- **Instagram "AI info" label = C2PA tags from Codex images.** Every Codex / ChatGPT image carries OpenAI Content
  Credentials (C2PA: "made with ChatGPT", trainedAlgorithmicMedia), and After Effects copies them into its renders
  (ffmpeg encodes drop them). Instagram reads them and labels the reel. The label is accurate, so never strip the tags;
  if he wants no label, replace the AI image with real footage (reel-20: the Codex crowd became Adobe Stock 563426743).
  Check a file: `grep -a -c -i -E 'c2pa|jumb|trainedAlgorithmic' file` (Codex PNG 26 hits, clean video 0). When a beat
  could use Codex for a photoreal scene, tell him up front that it brings the AI label; Adobe Stock or his own footage
  doesn't. [r20]
  **Check the finished file before warning him** (reel-33): the final and cover had 0 hits, because every frame is drawn in code and encoded by ffmpeg,
  yet I told him the label might come. He then asked "is it possible for you to change the metadata such that AI flag does not happen?" Say what the check shows,
  that Instagram may still judge the picture itself, that realistic AI shots of him (the fat bellies) carry the most risk, and offer real footage
  instead. Never edit a file to hide AI. [r33]
- File sizes with per-frame grain (1080x1920): reel-03, 22.2 s: crf 14 = 65 MB, crf 20 = 33 MB, crf 22 = 25 MB.
  reel-02 paper grain, 45 s: crf 18 = 435 MB, crf 25 = 57 MB. Grain is the size driver. [r02][r03]
- crf 20 vs 22 measured 98.6% vs 98.2% SSIM to the master: invisible on a phone. Instagram re-encodes to about 3 to 5 Mbps,
  so anything above about 9 Mbps doesn't change what followers see. Say this plainly; "Upload at highest quality" in
  Instagram settings matters more. [r03]
- Offer: one file under 30 MiB to post + the higher-quality version in parts. He may want the near-lossless parts (crf 14)
  to join himself: pick split points from cumulative packet sizes so each part is under 30 MiB; tell him to check the
  seams in his joining app. [r03]
- Split procedure (keyframe every second, video-only segment copy, fresh audio per part from WAV, framemd5 + 0 ms checks)
  is in CLAUDE.md. [r02][r03]
- When he asks how to get the video: resend the file card last in the chat and give phone save steps. [r03]
- reel-04 file sizes (32 s, 1080x1920, per-frame grain): crf 14 master 372 MB, crf 22 112 MB, crf 24 72 MB; two-pass
  6.6 Mbps = 27.4 MB, under the 30 MiB send limit, good enough for a phone preview. [r04]
- A 2.5 s 1920x1080 intro at crf 16, keyframe every second, AAC 256k = 1.1 MB: one send, no parts. [r05]
- **Splitting: read the real part lengths before muxing audio (reel-11).** `-f segment -segment_times 12.5,25` on a
  master with sparse keyframes cut at the next keyframes (15.67 and 33.33 s), not at the asked times, so audio cut
  for 12.5 s parts would have drifted. ffprobe each video part's duration first and cut the WAV for those ranges.
  Master render parts each start on a keyframe, so a split there needs no re-encode. 49.9 s master (52 MB) went as
  3 parts of 27.3 / 9.4 / 13.1 MiB, framemd5 identical to the master, audio at 0 ms. [r11]
- Pixel-art reel, 49.9 s 1080x1920 (reel-11): crf 14 master 52 MB; two-pass 4.5 Mbps, keyframe every second, AAC 192k
  = 28 MiB, SSIM 0.992 to the master, one send. [r11]
- **Snap every cut to the frame grid before rendering (reel-18).** Unsnapped in/out points left the video 0.15 s
  shorter than the voice (it would have clipped the last word). Round in/out to 1/30 s for picture and WAV alike, give
  each piece `-ss s-0.004 -t dur+0.2`, then `setpts=PTS-STARTPTS,trim=end_frame=N` (no `fps` filter: it duplicated
  each piece's first frame, 33 ms late). Verify frames against the source decoded from the START with
  `select=eq(n,N)`; a seeked `-ss t+0.001` probe reads one frame late and gives a false alarm. [r18]
- reel-20 sizes (1080x1920, 28.95 s, grain only on one 3 s shot): crf 18 = 40 MB; two-pass 7.5 Mbps + AAC 256k =
  28.0 MiB, SSIM 0.990 to the crf 18 file (the send version). Before/after showcase from After Effects: lossless 3.1 GB,
  crf 18 = 16 MB. A quiet TEDx voice (-32 dB speech) needed two-pass loudnorm to reach -14 LUFS. [r20]
- reel-13 sizes (1080x1920, 55.93 s, light screentone panel + room footage): crf 18 preset slow = 42.3 MB, sent as
  two parts split at 29.0 s (20.5 + 21.8 MB); -13.9 LUFS, peak -1.0 dBFS. **`seek_render.mjs` runs out of memory near the
  end of a long panel with many frame sequences** (canvas `data-seq` clips): render the panel in two halves
  (0 to 28 s and 28 s to the end) and join them with the concat demuxer. [r13]
- **Numbers [reel-23]:** 58.5 s 1080x1920 (main section upscaled from 720p) = 33.6 MiB at crf 20 preset slower,
  32.5 MiB at crf 20 veryfast, 35.7 MiB at crf 21 with a keyframe every second. Two parts (25.2 + 8.4 MiB) worked.
  `-force_key_frames 29` did not make the segment muxer split at 29 s (it split at the next keyframe, 37.3 s); read the
  real part length with ffprobe and cut the WAV from that. Compare parts with DECODED framemd5: `-c copy` framemd5
  hashes differ after segmenting even when every frame is identical.
- **[r25] Sizes for an 85 s 1080x1920 reel with grain:** crf 18 = 142 MB (5 parts), crf 22 = 84 MB (3 parts), crf 26 = 49 MB (2 parts). He asked "26 would still look good?"; I explained that Instagram re-encodes to about crf 26 anyway and showed a full-size crop at all three; he chose crf 26 in 2 parts. Split at 43 s, audio muxed per part from the mix WAV, checked with decoded framemd5 (a `-c copy` framemd5 differs after concat because of the bitstream format, so compare decoded frames).
- **[r25] A late note that falls inside one delivered part: re-render and resend only that part.** Render the changed body range, splice it, run the band pass for that part only, then compare decoded frames with the old part so only the noted range changed (reel-25: only 0:11.3 to 0:14.7 differed).
- **IG render of a phone clip (Day 63, 1154 frames, ~38 s):** crf 17 came out 62 MB, over the 30 MiB send limit.
  Two-pass about 5.8 Mbps from the source with the original audio copied landed at 27.8 MB, no visible loss.
  reel-28 (40 s, 1080x1920, music): two-pass 5500k, preset slow, bt709 + AAC 256k = 27.5 MiB. [r28]
- **Render times on reel-29 (48.9 s, 1467 frames, 4 workers):** full low-res draft about 9 to 10 min, a 7 s range 2 to 3 min, full 1080x1920 frames about 13 min (graphics frames are the slow ones, so progress looks fast then slows), CRF 14 master plus CRF 26 slow about 2 min. The series band as a last pass straight from the master to CRF 26: 1.3 min. Final 14.2 MiB, one file.
- **His delivery setting is already in this file: look it up, don't ask [reel-29].** He half-remembered "26 something" from another session; the reel-27 entry had it (CRF 26, preset slow, keyframe every second). Swap the audio in fresh from the mix WAV with `-c:v copy` instead of re-encoding it twice.
- **Size of a short HDR gym reel [r31]:** 17.9 s at 1080x1920 30 fps with the clarity filter: the first delivery encode was 38 MB (over 30 MiB); crf 20, preset slow, a keyframe every second = 25 to 28.7 MiB. Clarity sharpening adds detail, so expect about 1.5 MiB a second at crf 20.
- **HyperProfile can't share a reel to a story, no outside tool can [r32].** It can only post the same video as a separate story, with no
  tap-through. For the real thing he opens the reel, share arrow, "Add to story": send him the link once it is live. Check at noon + 6 min
  with a scheduled reminder.
- **Songs through HyperProfile (checked 2026-12-29) [r40]:** Meta now has an Audio API for reels (since 2026: search a song, attach it with `audio_configuration`), but HyperProfile has no song
  option yet and posts with Instagram Login, which that API refuses. It needs Facebook Login with a connected Facebook Page. It has no field for which part of the song plays, so it can't line up a drop;
  not every app song is offered, and trial reels are not mentioned. For drop edits: song in the file, or add it in the Instagram app. I first said flatly "Meta doesn't offer it" from an old note: check Meta's docs before saying no.
- **HyperProfile scheduling [r31]:** `hp.mjs post` with the final, his own thumbnail as the cover and the approved caption scheduled the reel (Sun 20 Dec 2026 12:00 IST). He asked whether it shows in the Instagram app's scheduled list: it does not. HyperProfile keeps the post on its own Worker and publishes through the Meta API at that time; it shows only on the HyperProfile dashboard. Say this when you confirm a schedule. reel-31 was HyperProfile's first real publish: check it went live (`hp.mjs posts`) and retry with `edit <id> --at now` if it failed.
- **Final render recipe [r36]:** base from the raw take in 28 s (`work/make_base.py`), 4 full-size parts plus the join in 79 s (`work/final.sh`), crf 18 with maxrate 12M, a keyframe every second = 24 MB for 28.6 s, one file.
  The same `render.py` makes both sizes (`FULL=1` swaps the base), so the final can't drift from the approved low-res. Then compare every frame with that low-res (worst match 0.964) and the sound with the mix (0 samples off).
- **Show the post caption before scheduling, not after [r36].** He said "schedule it" while the caption was still unseen; it was scheduled with my draft and he approved it a message later ("caption is good, keep it").
  Draft it while the final renders and put it in the same message as the date. He also checks that his thumbnail is used: confirm the cover when you confirm the schedule.
- **Render the final from full-size parts in parallel** (reel-35): 45 s took about 2 minutes on 4 cores, crf 26 slow = 15 MB.
  Script to copy: `projects/reel-35/work/final.sh`. [r35]
- **Post captions: his opinion stays as strong as he says it [r41].** My soft line ("check your training, your sleep and how much extra you are eating") was replaced by his: weight up but lifts stuck for weeks means "your bulk
  is most likely not working". Point out any line that is my own claim about him so he can correct it. `projects/reel-41/caption.txt`.
- **Still first, then low-res on the timeline page, on his yes [r41]:** he set this rhythm himself ("just give me the still and then if I approve, render the low res"). Picture and song are separate rounds: with the
  picture approved, a new song version only needs the audio swapped in (`-c:v copy`), no render. The full 17.8 s final took 40 s, crf 15 = 25 MB.
- **"See the session called ..." works:** find it with `list_sessions` (`mine: true`, page back with `after_id`; it was on page 2) and read its branch and files. Read only, never write to it. [r41]
- **The working cut is compressed; rebuild it for the final** (reel-33): cut the base again from the raw take at crf 8 and the graphics from lossless
  frames, compare every frame with the approved low-res, then render in 16 parts. 92 s took 5.5 minutes on 4 cores, crf 26 slow = 27.5 MB.
  Code: `projects/reel-33/work/make_base.py`, `final.sh`, `render_final.py`. Look at the HyperProfile queue (`hp.mjs posts`) before
  scheduling, so two day reels never share a slot. [r33]
- **Files up to 300 MB can be sent now (he said so on 2026-12-23).** The 31 MB final went through in one piece; no smaller copy, no parts. 33.6 s at crf 18 = 32.7 MB. HyperProfile took the same file. [r37]
- **One closing question works (reel-37):** final video, then weekday + date + India time, his cover, the full caption and the AI label note, ending in one yes / no question. "yes proceed" covered it all.
  Caption approved at the first try: the r32 layout, "This list is a joke, but the studies are real", one paper with its true numbers, then what to do this week. `projects/reel-37/caption.txt`. [r37]
