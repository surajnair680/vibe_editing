#!/bin/sh
# sh work/final.sh -> out/reel-33-final.mp4. Needs work/make_base.py (near-lossless cut) and work/mix.py (sound) first. Run from the project folder.
mkdir -p work/final/kw; R="$(cd ../.. && pwd)"; P="$(pwd)"
printf '%s\n' "0 575 686" "1 686 877" "2 1016 1183" "3 1391 1561" "4 1676 1881" "5 2468 2668" | xargs -P 4 -L 1 sh -c '
a=$(python3 -c "print($1/30)"); b=$(python3 -c "print($2/30)")
node '"$R"'/tools/seek_render.mjs '"$P"'/mg/panel/index.html --size 1080x1920 --fps 30 --dur 93 --start $a --end $b --crf 8 -o '"$P"'/work/final/kw/s$0.mp4 > '"$P"'/work/final/kw/log$0 2>&1'
echo GRAPHICS DONE; KWD=work/final/kw python3 work/render_final.py
