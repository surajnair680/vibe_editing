"""python3 work/still.py <outdir> t1 t2 ...   full-size stills straight from the renderer"""
import sys, cv2; sys.path.insert(0, "work"); import render as R
C, clip, chat = R.load(); c = cv2.VideoCapture(R.BASE); want = {round(float(t) * 30): t for t in sys.argv[2:]}
for i in range(max(want) + 1):
    ok, g = c.read(); f = g if ok else f
    if i in want: cv2.imwrite(f"{sys.argv[1]}/s_{float(want[i]):05.2f}.png", R.compose(f[..., ::-1], i, C, chat, clip)[..., ::-1])
