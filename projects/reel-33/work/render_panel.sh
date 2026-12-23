#!/bin/sh
# the six light Kallaway scenes, three at a time -> work/frames/kw/s0..5.mp4   (run from the project folder)
mkdir -p work/frames/kw; R="$(cd ../.. && pwd)"; P="$(pwd)"
printf '%s\n' "0 575 686" "1 686 877" "2 1016 1183" "3 1391 1561" "4 1676 1881" "5 2468 2668" | xargs -P 3 -L 1 sh -c '
a=$(python3 -c "print($1/30)"); b=$(python3 -c "print($2/30)")
node '"$R"'/tools/seek_render.mjs '"$P"'/mg/panel/index.html --size 1080x1920 --fps 30 --dur 93 --start $a --end $b --jpeg -o '"$P"'/work/frames/kw/s$0.mp4 > '"$P"'/work/frames/kw/log$0 2>&1'
