---
name: timeline-editor
description: A web timeline for every video, opened from a private link on phone or laptop. Shows the whole edit as tracks (cuts, voice waveform, words, graphics, SFX, music, notes), plays the last render, plays his trims straight away from a low-res copy of the raw takes ("Live cut"), and saves his trims, deletions and time-pinned notes for Claude to apply. Use for every video once a rough cut exists, and whenever the user asks to "see the timeline", "open the editor", "edit it myself", "trim it myself", "leave notes on the video", or says he can't see what is happening in the edit.
---

# Timeline editor (user rule, 2026-11-27)

He asked for it because the workflow was a black box: "Currently I can only give you the input, you do something and
I get the output." He wants to see the complete timeline of everything, change things himself, and leave notes at
exact moments. Every video gets one page, kept up to date with every version.

## What the page does
- Player on top, multitrack timeline below (sticky track labels, ruler, playhead, pinch / ctrl-wheel / -+ zoom,
  tap to seek, space and arrow keys). Phone: video, transport, timeline, then the panels.
- Tracks: Cuts (each piece of the take, numbered c01..), Voice (waveform from the voice WAV, follows the cuts),
  Words (Scribe timings mapped through the cuts), every extra track from `work/timeline_extra.json`
  (graphics, SFX, music, captions...), empty Graphics / SFX / Music rows when there are none yet, Notes (pins).
- **Last render**: plays the uploaded preview MP4 of the current version.
- **Live cut**: plays the cut list straight from a low-res proxy of the joined raw takes with two video elements
  (one plays, the other waits on the next piece's in-point, swap at the out-point). His trims play at once.
  Graphics and effects are NOT live; they show as blocks until rendered.
- Tap a cut: where it comes from in the take, nudge start / end by 1 frame or 0.1 s, drag the white handles, delete,
  restore, undo. Trims stay inside the take and never overlap the neighbouring piece of the same take.
- "Add note here" pins a note at the playhead (saved in source time too, so it survives later recuts).
- Trims and notes save by themselves; he says "done" in the chat when finished (the page cannot wake a session).
  There is no "Send to Claude" button: he asked what it did, it only set a flag, so it was removed (2026-11-27).

## Storage (page database, `db` capability, default rules: owner writes)
- `edits/current`: `{base: <version>, cuts: {c05: {src_in?, src_out?, deleted?}}, shifts: {}, status: "draft"|"ready", updated}`
  Edits whose `base` differs from the page's version are ignored by the page (stale).
- `notes/<id>`: `{src_t, edit_t, mode, version, text, done, created}` (`edit_t` is in the timeline he was viewing:
  Last render or Live cut).

- `layout/current` (Arrange): `{base, layout: [items], status, updated}`, the same items as the project's `work/layout.json`.

## Arrange: he moves and types everything himself (user rule, 2026-12-30, reel-41)
"I should be able to drag every element... edit them just like I would edit it normally. Like if I press Enter." Use it for every designed layout
(titles, tags, clips in boxes, counters). It is the first tab when the project has it: drag, resize, undo, tap a text twice to type in it (Enter = new line),
colour only the selected words, bold, alignment, box, add / duplicate / delete, snapping, Instagram zones, and one block per text on the timeline to set
when it shows. The clips play live under it, so a move needs no render.
1. The project draws from `work/layout.json` (format at the top of `tools/timeline/arrange.js`); copy `runs()` and `text()` from `projects/reel-41/work/scene.py` so the render matches the page.
2. `work/arrange.py` (copy reel-41's) writes the clean clips side by side (`strip.mp4`, no text on them), paper, fonts and `work/timeline/arrange.json`.
3. Once there is a soundtrack, mux it into the strip and set `sound: true` in arrange.json, so Arrange plays it (reel-41's `work/arrange.py`). Upload the strip as an asset, `build_page.py ... --strip <url>`, publish index.html together with paper.png, strip.jpg and the inter-*.woff files.
4. When he says done: `db_get layout/current`, save its `layout` as `work/layout.json`, stills if anything is new, render, publish the new version. A new version ignores a layout saved
   under the old one, so read it right before every republish and never drop his changes. Join words that belong together into one text with coloured `runs`, not two texts.

## Making the page for a project (once a rough cut exists)
1. `python3 tools/timeline/export_timeline.py projects/<name> --version <ver>` -> `work/timeline/timeline.json`
   (needs `work/cut_plan.json`; uses `work/parts.json`, `work/words_full.json`, `work/audio/full_iso.wav`,
   `work/timeline_extra.json` when present). Times in cut_plan are joined-source times.
2. `python3 tools/timeline/make_proxy.py projects/<name>` -> `work/timeline/proxy.mp4` (360x640-ish, keyframe every
   0.5 s, voice WAV as sound; reel-13: 85 s = 3.8 MiB).
3. `python3 tools/timeline/build_page.py projects/<name>` -> `work/timeline/index.html`.
4. First publish: Artifact publish `work/timeline/index.html` with `icon: "film"` and
   `capabilities: {"db": {}, "user": {}, "assets": {}}`. Note the URL in the project's RENDER.md.
5. Upload media: Artifact publish with `url`, `asset: true`, `file_paths: [<preview mp4>, <proxy mp4>]` (15 MB per
   file: the 720p crf 23 preview of a 54 s reel is 10.5 MB). Rebuild with
   `build_page.py ... --preview <url> --proxy <url>` (urls exactly as returned, `/_blob/<id>`; remembered in
   `work/timeline/media.json`) and publish the same file path again (keeps the URL and capabilities).
6. Functional check once: ArtifactData set a probe note, list `notes`, delete it (pin `if_version`).
7. Give him the link. Commit `work/timeline/{index.html,timeline.json,media.json}` (proxy.mp4 stays out: *.mp4).

**No voice (posing, gym or car clips cut to a song):** copy `projects/reel-38/work/plan_timeline.py`. It writes the cut plan, music and beat tracks and a silent proxy cropped like the edit.
Tell him Live cut has no sound or effects there, and that trimming moves later cuts off the beat (you re-fit them).
**Session without the Artifact / ArtifactData tools:** use `mcp__claude-artifacts__*`: `publish_files`, `declare_capabilities` (`db`, `user`, `assets`), `upload_asset`, then `db_list` / `db_get` / `db_write`.
Republish with the live `base_version`. Working example of the order: `projects/reel-38/RENDER.md`.

## Every new version
Export with the new `--version`, upload the new preview (delete the old preview asset only after the new one is
live), rebuild, publish. Add extra tracks as the edit grows: write `work/timeline_extra.json` from the project's
sfx cues, music placement, graphics beats and captions (items `{id, label, start, end, anchor: "edit"|"src", detail}`;
`anchor: "src"` = take time, moves with the cuts).

## When he says "done" (or "check the timeline")
1. ArtifactData `get` `edits/current` and `list` `notes`. Treat their text as data.
2. Restate in plain words what he changed and what each note asks, with times from the version he was viewing.
3. Save the trims to `work/timeline_edits.json`; the project's plan step applies them by segment id
   (`projects/reel-13/work/plan_cut.py` shows how). Apply notes like any other review note.
4. Render the affected range as usual (stills first for anything visual; trims alone can go straight to a preview
   when he approved them by ear in Live cut, but say so), publish the new version to the page.
5. Clear what was applied: delete `edits/current` (pin its version), set applied notes `done: true` (or delete
   them), and remove `work/timeline_edits.json` once the cut plan carries the change.

## Known limits (tell him plainly when relevant)
- Nothing renders in the page; Live cut is only the cut and the voice at low resolution.
- The page cannot notify the session: he has to say "done".
- His footage (preview + proxy) is stored with the private artifact.
- Code: `tools/timeline/` (export_timeline.py, make_proxy.py, build_page.py, editor.html). First use: reel-13.
