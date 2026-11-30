#!/bin/bash
# reel-20 images painted by Codex (ChatGPT sign-in), user notes on v2 draft. Run: bash work/codex_images.sh
cd "$(dirname "$0")/../assets/codex"
gen() { name="$1"; prompt="$2"
  [ -f "$name.png" ] && { echo "skip $name"; return; }
  codex exec --skip-git-repo-check --sandbox workspace-write \
    "Generate an image: $prompt Portrait orientation (9:16, 1024x1536 or larger). No readable text, no letters, no watermark. Save it in the current directory as $name.png" \
    < /dev/null > "$name.log" 2>&1
  ls -la "$name.png" 2>/dev/null || echo "FAILED $name"
}
gen iphone "A warm cinematic photograph: a young person holding a modern iPhone in both hands and scrolling with a thumb, seen from slightly over the shoulder and to the side so the hands, the phone and part of the face lit by the screen are clear. The screen shows only soft blurred colours, nothing readable. Cosy room, warm tungsten light, shallow depth of field, gentle film grain. The phone and hands sit in the middle of the frame; the lower quarter is soft out-of-focus shadow."
gen statusquo "An editorial photograph from a high angle: a large crowd of near-identical office workers in grey suits and grey coats all walking in the same direction across a wide grey city plaza, and exactly one person in a bright red coat walking the opposite way against the crowd. Everything is muted grey except the red coat. Soft overcast light, gentle film grain. The red figure sits a little above the centre of the frame; the crowd fills the whole frame."
gen macbook "A clean, minimal product photograph: an open silver MacBook laptop seen exactly straight on from the front at eye level, perfectly centred and level, on a light warm-grey desk against a plain light warm-grey wall. The screen is completely plain pure white, evenly lit, with no reflections, no interface and no text. Soft daylight, gentle shadow under the laptop. The laptop is about 85 percent of the frame width and sits in the vertical middle of the frame."
echo ALLDONE
