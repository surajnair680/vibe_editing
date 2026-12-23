#!/bin/sh
# sh work/final.sh   full-size master: panels from lossless frames, all beats at 1080x1920 crf 14, joined with work/audio/mix.wav
cd "$(dirname "$0")/.." || exit 1
p(){ node ../../tools/seek_render.mjs mg/panel/index.html --size 1080x1920 --fps 30 --dur 45.2 --start $1 --end $2 --crf 8 -o out/panel_$3.mp4; }
p 4.9333333 9.2666667 04.93 & p 12.4 21.1666667 12.40 & p 33.6666667 37.3 33.67 & wait
export OMP_NUM_THREADS=1 OPENCV_FFMPEG_CAPTURE_OPTIONS="threads;1"
printf '%s\n' "0 148" "148 372" "372 635" "635 1010" "1010 1226" "1226 1354" | xargs -P 4 -I{} sh -c 'set -- {}; python3 work/comp.py video $1 $2 work/final/$(printf %04d $1).mp4 2>/dev/null'
printf "file '%s'\n" 0000.mp4 0148.mp4 0372.mp4 0635.mp4 1010.mp4 1226.mp4 > work/final/list.txt
ffmpeg -y -v error -f concat -safe 0 -i work/final/list.txt -c copy work/final/master.mp4 && echo MASTER DONE
