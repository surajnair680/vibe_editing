#!/bin/sh
# sh versions/work/final.sh V2 80_V2_1.10x : full-size render in 4 parts + sound -> versions/out/<name>.mp4   (first: v.py V2 panels, sound.py V2 <speed>)
cd "$(dirname "$0")/../.." || exit 1; n=$1; T=versions/work/tmp
N=$(python3 -c "import sys;sys.path[:0]=['versions/work','work'];import v;print(v.total(v.VS['$n']))" 2>/dev/null | tail -1)
export OMP_NUM_THREADS=1 OPENCV_FFMPEG_CAPTURE_OPTIONS="threads;1"; : > $T/$n.list
for k in 0 1 2 3 4 5 6 7; do echo "file '${n}_v$k.mp4'" >> $T/$n.list; echo "$((N*k/8)) $((N*(k+1)/8)) $k"; done | xargs -P 4 -I{} sh -c 'set -- {}; python3 versions/work/v.py '$n' video $1 $2 '$T/$n'_v$3.mp4 2>/dev/null || echo PART $3 FAILED'
ffmpeg -y -v error -f concat -i $T/$n.list -i $T/${n}_mix.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset medium -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -map_metadata -1 -movflags +faststart versions/out/$2.mp4 && ls -la versions/out/$2.mp4 && echo DONE
