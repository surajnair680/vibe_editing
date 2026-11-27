#!/bin/bash
# Cutaway images for reel-18, painted by Codex (ChatGPT sign-in). Run from projects/reel-18/assets/codex.
cd "$(dirname "$0")/../assets/codex"
gen() { name="$1"; prompt="$2"
  [ -f "$name.png" ] && { echo "skip $name"; return; }
  codex exec --skip-git-repo-check --sandbox workspace-write \
    "Generate an image: $prompt Portrait orientation (9:16, 1024x1536 or larger). No text, no letters, no logos, no watermark. Save it in the current directory as $name.png" \
    < /dev/null > "$name.log" 2>&1
  ls -la "$name.png" 2>/dev/null || echo "FAILED $name"
}
gen halftone_corner "A dramatic black and white photograph: a man's hand holding scissors, cutting the corner off a sheet of white paper on a dark desk. Hard single side light, deep black background, high contrast, shot from above at an angle. The subject sits in the lower two thirds; the top third is dark empty space."
gen gold_atlas "A detailed classical oil painting in the style of an old master anatomical study: the Titan Atlas, muscular, straining under a huge stone globe on his shoulders. Warm sepia, bronze and gold tones, fine engraving-like detail. The figure is placed in the lower right half and bleeds off the right edge; the upper left half is an empty smooth light-gold gradient background."
gen dark_couch "A cinematic low-key photograph at night: a man slumped on a sofa in a dark living room, his face lit only by the cold glow of a phone, gym bag untouched on the floor. About 80 percent of the frame is near-black. The subject is in the lower half; the upper half is empty darkness."
gen gold_anvil "A detailed classical oil painting, old master style: a blacksmith's muscular arm bringing a hammer down on glowing metal on an anvil, sparks flying. Warm sepia, bronze and gold tones, fine engraving-like detail. The anvil and arm sit in the lower right half and bleed off the right edge; the upper left half is an empty smooth light-gold gradient background."
gen halftone_gym "A moody black and white photograph of an empty gym at night: one loaded barbell on the floor under a single overhead light, everything else falling into darkness. High contrast, cinematic. The barbell sits in the lower half; the upper third is dark empty space."
gen dark_applause "A cinematic low-key photograph: an audience in a dark theatre giving a standing ovation, hands clapping, lit by a single warm spotlight from above. About 75 percent of the frame is near-black. Hands and faces in the lower half, soft and slightly out of focus; the upper half is empty darkness."
echo ALLDONE
# v3 (user note 0:04: replace the scissors with a lifter cutting a rep)
gen halftone_rep "A dramatic black and white photograph in a dark gym: a muscular man racking a barbell back onto a squat rack early, the bar only halfway down, a half rep. Hard single overhead light, deep black background, high contrast, side view, the whole lifter and the rack clearly visible. The lifter sits in the lower two thirds; the top third is dark empty space."
echo ALLDONE
