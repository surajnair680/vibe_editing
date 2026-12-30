# sh versions/work/stills.sh v1 [times] : stills of every scene + contact sheet in the scratchpad
S=/tmp/claude-0/s/893417604034/scratchpad; rm -rf versions/out/$1_stills; python3 versions/work/build.py $1 stills ${2:-1,4.5,7.5,13.8,17.3,21.8,24.5,28.5,32.6,36.9} && ffmpeg -v error -y -pattern_type glob -i "versions/out/$1_stills/*.png" -vf "scale=500:-1,tile=5x2" -frames:v 1 $S/$1.png
