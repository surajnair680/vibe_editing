#!/bin/sh
# Needs raw/ref.mp4 (the reference reel, for its audio). Before = frames 0-201, after = 202-315, 30 fps.
set -e; cd "$(dirname "$0")"; python3 scene.py
ffmpeg -v error -y -framerate 30 -loop 1 -t 6.7333333 -i out/before_A.png -framerate 30 -loop 1 -t 3.8 -i out/after.png -i raw/ref.mp4 \
 -filter_complex "[0:v]trim=end_frame=202,setpts=PTS-STARTPTS[a];[1:v]trim=end_frame=114,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" \
 -map "[v]" -map 2:a -c:a copy -c:v libx264 -crf 12 -preset slow -r 30 -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart out/reel-40-final.mp4
