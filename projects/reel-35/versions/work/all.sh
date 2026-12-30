#!/bin/sh
# graphics, sound, full render for several versions in a row: sh versions/work/all.sh V1:1.00 V3:0.95 V4:1.15 V5:0.90
for a in "$@"; do n=${a%:*}; s=${a#*:}; python3 versions/work/v.py $n panels 2>/dev/null; python3 versions/work/sound.py $n $s; sh versions/work/final.sh $n 80_${n}_${s}x; echo "$n FINISHED"; done
