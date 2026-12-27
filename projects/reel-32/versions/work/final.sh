# all five finals, two at a time, each verified. Logs in the scratchpad
S=/tmp/claude-0/s/893417604034/scratchpad; r(){ python3 versions/work/build.py $1 final versions/out/$2 >/dev/null && python3 versions/work/verify.py versions/out/$2 $3 $1 | sed "s/^/$1 /"; }
r v1 78_V1_1.00x.mp4 1 & r v2 78_V2_1.10x.mp4 1.1 & wait; r v3 78_V3_0.95x.mp4 0.95 & r v4 78_V4_1.15x.mp4 1.15 & wait; r v5 78_V5_0.90x.mp4 0.9; echo ALLDONE
