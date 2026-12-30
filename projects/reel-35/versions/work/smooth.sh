#!/bin/sh
# smoothed 60 fps copies of the four whole squats and the lunch clip, for the slow parts. Run from projects/reel-35
mi="minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"; mkdir -p versions/work/tmp
for w in 46.60 50.90 56.45 61.45; do ffmpeg -v error -y -ss $w -t 1.75 -i raw/broll-1216.mp4 -an -vf "$mi" -c:v libx264 -crf 10 -preset veryfast versions/work/tmp/rep_$w.mp4 & done
ffmpeg -v error -y -i raw/chicken-option-1.mp4 -an -vf "scale=720:-2,$mi" -c:v libx264 -crf 10 -preset veryfast versions/work/tmp/lunch60.mp4 & wait
