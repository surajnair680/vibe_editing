---
name: adobe-stock
description: Find, preview, license and download Adobe Stock photos, video clips, vectors and illustrations from the user's own Adobe Stock account, straight into a video project (B-roll for a line, a photo for a Vox card or parallax shot, a background, a texture). Use when the user says "Adobe Stock", "my stock account", "find stock footage / stock photos", "license this", "get B-roll from stock", or when a beat needs real footage or a real photo he hasn't filmed and Codex shouldn't paint (real places, real crowds, real products, 4K B-roll).
---

# Adobe Stock (his account, inside the vibe editing workflow)

Set up 2026-11-30. His Adobe account is connected through the Adobe for Creativity connector (MCP server whose
tools end in `__asset_search`, `__asset_license_and_download_stock`, `__video_metadata`). Signed in as a full
account (`get_account_type` returns `auth`). This skill is the house layer on top of the plugin skill
`adobe-for-creativity:adobe-stock-search-and-license`: **load that skill too and follow its steps**; the rules
here win where they differ.

## Before anything
1. Call the connector's `adobe_mandatory_init` once per conversation (load tools with ToolSearch first).
2. Call `get_account_type`. `auth` = good. `guest` or `noauth`, or the server says it needs authentication: tell him
   the Adobe connector needs signing in (via `/mcp` or the app's connectors), and stop. Never ask for passwords or codes.
3. Pass the `sessionId` from the first result on every later call.

## Searching (free, never licenses anything)
- `asset_search` with `entityScope: "StockAsset"`, `limit` 8, `filters.contentType` = `Photo` / `Video` / `Vector` /
  `Illustration`. Never send `filters.orientation` (returns zero). Put orientation in the words instead.
- **Vertical first.** His reels are 1080x1920. Add "vertical" to the query for photos and clips, and in the list
  flag anything landscape (it will need a crop that loses about 70 % of the width, or a card / phone frame layout).
  Check `width` and `height` in the results, never guess.
- **Video:** add "4K footage" for B-roll; clips under 1080 px on the short side are out for full-screen use.
- One search per subject, search the subject words, not his sentence. Every grid renders for him to judge; you
  cannot see thumbnails, so describe only from title and metadata.
- Mark every `isGenTech: true` result as **AI-generated**. He dislikes "AI slop" looks (reel-12); for people and
  faces default to real photos ("real photo" in the query) and say so.
- Tie each search to a beat: "0:12 'everyone used an iPhone' -> search 'person using iphone vertical 4K footage'".

## Licensing (costs credits or money, cannot be undone)
- Never license until his own message says yes to the exact asset IDs. "#3" or "the second one" is not yet a yes:
  read back the ID and exact title, say it uses Stock credits or may be charged and can't be undone, ask
  "License this?" and end the turn.
- A quote (`confirmationRequired: true`): show it word for word and wait for a new yes.
- One asset per call, one call at a time. Sizes: photos the smallest of 400/800/1600/2400/3100/5000 that covers
  the need (full-screen vertical: 2400; a card: 1600); video `2160` for B-roll, `1080` if 4K isn't needed.
- 403 / plan rejection: stop, say it's a plan limit and nothing was charged, keep the Stock links, no retries.

## Into the project
1. Download at once (links expire in about 1 hour) into `projects/<name>/assets/stock/`:
   `curl -L -o "projects/<name>/assets/stock/<assetId>-<short-name>.<ext>" "<download url>"`
   then check the file opens (`ffprobe`) and report its real size, fps and length (`video_metadata` for clips too).
2. Log it in `projects/<name>/assets/stock/STOCK.md` (create it): asset ID, exact title, type, size licensed,
   date, which beat uses it. This file is committed; the media files are not (`.gitignore` drops
   `projects/*/assets/stock/*` except STOCK.md, since licensed Stock may not be redistributed in a repo).
3. A wiped session rebuilds by calling `asset_license_and_download_stock` again for each logged ID: re-downloading
   an asset already licensed refreshes the link **without a new license**. Never license a logged ID twice.
4. Use it like his own footage: stills from stock photos move with `photo-parallax`, never a flat zoom; clips go in
   as literal B-roll (reel-20 style) or inside cards. The stills-first rule applies to every beat that uses them.
5. Stock photos stay real: no stylised filter over them (reel-11, reel-12 rule), the look only frames them.

## Where it fits in the toolkit
- Real places, real crowds, real objects, 4K B-roll he didn't film: **Adobe Stock**.
- Anything that must be painted, filled or invented (clean plates, a scene that doesn't exist): **Codex image generation**.
  Photoreal Codex images carry C2PA tags and get the reel an Instagram "AI info" label; when he wants no label, use
  Stock instead (reel-20 v5).
- Free alternative for sounds: Openverse (`tools/openverse_sfx.py`). Stock audio is possible (`contentType: "Audio"`)
  but ask first, since it costs credits and Openverse/ElevenLabs are the house choice.
