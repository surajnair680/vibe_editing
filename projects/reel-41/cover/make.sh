#!/bin/sh
# Bulking series cover:  sh projects/reel-41/cover/make.sh 85 /abs/path/cover_day85.jpg     (only the day number changes)
set -e; N=$1; O=$2; cd "$(dirname "$0")"; mkdir -p fonts out
cp ../../reel-13/mg/panel/fonts/PermanentMarker-Regular.ttf ../../reel-13/mg/panel/fonts/Inter-Variable.ttf fonts/
sed "s/Day 84/Day $N/" thumb.html > "out/day$N.html"; sed -i 's#url(fonts/#url(../fonts/#g; s#src="assets/#src="../assets/#' "out/day$N.html"
NODE_PATH=$(npm root -g) node render.cjs "out/day$N.png" "out/day$N.html"; python3 -c "import cv2,sys; cv2.imwrite(sys.argv[2],cv2.imread(sys.argv[1]),[1,95])" "out/day$N.png" "$O"; echo "$O"
