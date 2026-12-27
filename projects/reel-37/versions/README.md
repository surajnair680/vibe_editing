# Day 82, 5 fresh-visual versions (trial reels), 2026-12-27
Same voice, cuts, sound (`work/audio/mix.wav`), captions style and picture moments as the posted reel. New: 50 Codex pictures, 5 openings, places, frames and markers.
He is always whole: the full phone frame stands in front of his own wall, continued to the left and up by Codex (`assets/wall.jpg`, empty wall only, he is never redrawn).

1. `python3 work/make_base.py` then `python3 versions/work/base.py`: cut, then skin HDR once for all versions
2. `python3 versions/work/gen.py [v1..] [name]`: pictures; `recover.py` when Codex made one but could not save it
3. `node versions/work/chat.cjs`: the 5 openings
4. `python3 versions/work/check.py`: body, face, caption and paper check on 65 scenes. Must say 0 to look at
5. `python3 versions/work/ver.py sheet` | `render v1 low` | `render v1`

| | opening | pictures | marker |
|---|---|---|---|
| v1 | white chat on top, yellow strip | full width on top | yellow |
| v2 | dark chat left, blue block right, him bigger | upright on the left | green |
| v3 | floating dark card, white pill | rounded card | red underline |
| v4 | black boxes on top, white chat left | polaroid on the left | blue box |
| v5 | him on top, green strip, chat below | yellow frame, caption on top | pink |

The phone itself cuts him: his left arm at the right edge and everything below the waist.
The pictures are committed as jpg (quality 95); the png originals stay local.

## Finals and schedule (2026-12-27). Already scheduled, never schedule again
Render: `python3 versions/work/ver.py render v1`; check: `final_check.py v1`, `check.py`, `resound.py`; covers: `covers.py`. All are trial reels (manual), 20:00 India time.

| Version | Speed | Date | HyperProfile id |
|---|---|---|---|
| V2 | 1.10x | 2026-12-29 | b735e758-b139-4422-b88c-2824c6a17300 |
| V4 | 1.15x | 2026-12-31 | 7bbae6be-1e0d-4b82-b326-4692f3977d93 |
| V3 | 0.95x | 2027-01-02 | 358684c0-cd93-491b-a98b-1d140df9ca7b |
| V5 | 0.90x | 2027-01-04 | d402a88d-4cf8-45e1-8e8f-9e048a9bce12 |
| V1 | 1.00x | 2027-01-06 | 4cefa1fa-a4d5-4c15-b2ad-7d73b4fbe7b5 |
