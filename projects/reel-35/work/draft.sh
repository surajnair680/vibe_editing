#!/bin/sh
# sh work/draft.sh out/name.mp4 [scale]   all beats in parallel, joined with the voice. Needs mattes (comp.py mattes) and out/panel_*.mp4
O=$1; SC=${2:-.5}; export OMP_NUM_THREADS=1 OPENCV_FFMPEG_CAPTURE_OPTIONS="threads;1"
printf '%s\n' "0 148" "148 372" "372 635" "635 1010" "1010 1226" "1226 1354" | xargs -P 4 -I{} sh -c 'set -- {}; python3 work/comp.py video $1 $2 work/draft/$(printf %04d $1).mp4 --scale '$SC' 2>/dev/null'
printf "file '%s'\n" 0000.mp4 0148.mp4 0372.mp4 0635.mp4 1010.mp4 1226.mp4 > work/draft/list.txt
ffmpeg -y -v error -f concat -safe 0 -i work/draft/list.txt -i work/cut/voice.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $O
