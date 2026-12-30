# New video brief (his rule, 2026-12-01)

When he says "let's start a new video edit" (or sends footage, a link or a reference for a new video), the **first reply
asks these questions in one message**, each with a default in brackets, so he can answer everything at once ("defaults"
is a valid answer). Then say in two or three lines how the edit will go from there (the order of steps below), so he
knows what comes next. Ask for the Codex sign-in only once the plan needs Codex (CLAUDE.md rule).

Why: on reel-21 these choices were settled one at a time across the session (text style, entrance variety, music,
SFX level, punch-word direction, After Effects frame rate), which cost about six round trips, and the measuring and
music steps did work he didn't need. Retrospective: https://claude.ai/artifact/2BVxdTGn36g2D7YXan9xb3

## The questions (keep them short, defaults in brackets)
1. **Source and moment:** the footage, or for a long podcast or video: a topic, a line or a rough timestamp to look
   at. [I search the captions for strong standalone moments and send the top 3 with timestamps]
2. **Length, frame and who's on screen:** [30 s, 9:16, crop to the speaker only]
3. **Style reference:** a reel link, or "no reference" [send 2 or 3 options from the toolkit]. And how close:
   "move like it" or "match exactly". [move like it: I read the reference from a frame sheet, no measuring tools]
4. **Text on screen:** captions, punch words, or both; entrances varied or one consistent move.
   [varied entrances, big words rise straight up, never from a corner] And the **text hook** for the opening, plus where it goes.
   [I write 2 or 3 and show positions on a real frame]
5. **Music:** a track he already likes (Stock link or file), or "send me links to listen". [I send 3 links first;
   I license and mix only the one he picks; the beat pauses before his big lines and drops on them] If he sends a song with vocals, ask for the instrumental right away.
6. **Sound effects:** subtle, moderate or bold. [subtle: impacts about 10 dB under the voice, the rest 13 to 16 dB]
7. **After Effects project:** yes or no. [no for gym and bulking reels; if yes, at the video's own frame rate, preview set to Auto]
8. **Before/after showcase:** yes or no, and the bottom line. [no; if yes, the reel-20 layout with his line]
9. **Bulking series reel?** The day number (never guess it) and the track. [yes for a talking reel: build with a "DAY ?" band until he gives the number; series band with that day, captions on every part, one red
   accent for key words and graphics, all shown in the first stills; captions from the first word, in the middle]
10. **Anything that must stay or must go** (names, brands, a line he wants kept). [none]

## How it goes after the brief (tell him this in a few lines)
1. Scout cheaply: search the captions for the theme, read only the candidate windows, download only the needed
   minutes (`yt-dlp --download-sections "*72:00-74:00"`), never the whole video.
2. Word timing: ElevenLabs Scribe on the chosen minutes (a few cents) when a key is available; on the local Mac with
   no key, say so and use the caption + voice-onset alignment (`projects/reel-21/work/align_words.py`).
3. Rough cut, voice cleaned with ElevenLabs isolation (check a spectrogram for horns), then one styled still and a 5 s motion sample, then stills every 2.5 s and a low-res draft, then the
   full render after his go (house rules).
4. Music from his pick, subtle SFX at the saved levels, final checked frame by frame, After Effects project and
   showcase if he said yes.

## What not to do any more (costly on reel-21)
- Read a full 2 h transcript or download a whole 2 GB video to find one moment.
- Build measuring tools for a reference unless he asks for an exact match.
- License and mix several music tracks before he has listened to them (Claude can't hear music).
- Mux with `-shortest` (dropped the final's last 3 frames); pad the audio to the video length instead.
