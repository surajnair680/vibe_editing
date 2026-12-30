"""Covers 1080x1920: his frame from the first 3 s. V3 and V5 are the video's own frame; V1, V2, V4 have the headline moved nearer the middle (the grid hides 240 px at top and bottom). python3 versions/work/covers.py"""
import sys, subprocess, json; sys.path[:0] = ["work", "versions/work"]
import ver as X, cv2, numpy as np
from PIL import Image
T = {"v1": 2.6, "v2": 2.2, "v3": 2.8, "v4": 1.9, "v5": 2.4}
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),T=%s;for(const v in T){const p=await b.newPage({viewport:{width:1080,height:1720}});await p.goto('file://%s/chat.html?cover=1&v='+v);await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>seek(0));await p.waitForTimeout(300);await p.evaluate(t=>seek(t),T[v]);await p.screenshot({path:'/tmp/cov_'+v+'.png',omitBackground:true})}await b.close()})()""" % (json.dumps(T), __import__("os").path.abspath("versions/work"))
subprocess.run(["node", "-e", js], check=True)
for v, t in T.items():
    i = round(t * 30); f = next(X.frames(i, i + 1))[1]; s, bot = X.V[v]["hook"]; p = X.him(f, s, bot)
    if bot < X.H: p[bot:] = 0
    k = cv2.imread(f"/tmp/cov_{v}.png", -1)[..., [2, 1, 0, 3]]; a = k[..., 3:].astype(np.float32) / 255; o = np.zeros((1920, 1080, 3), np.uint8); o[:X.H] = (p * (1 - a) + k[..., :3] * a + .5).astype(np.uint8)
    Image.fromarray(X.B.apply(o)).save(f"versions/covers/{v.upper()}.jpg", quality=95, subsampling=0)
