#!/bin/sh
# sh work/final.sh   full-size final -> out/reel-36-final.mp4 (run work/make_base.py first)
cd "$(dirname "$0")/.." || exit 1
for i in 0 1 2 3; do python3 work/final.py $i & done; wait
printf "file 'p%s.mp4'\n" 0 1 2 3 > work/final/list.txt
ffmpeg -y -v error -f concat -safe 0 -i work/final/list.txt -i work/audio/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 12M -bufsize 24M -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart out/reel-36-final.mp4 && echo FINAL DONE
