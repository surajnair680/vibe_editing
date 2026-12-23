import sys,glob,subprocess,cv2,numpy as np; sys.path.insert(0,'work'); import glasses as g
U=[.1,.5,.9,1.25,1.75,2.0,2.3,2.7,3.2,4.5]
subprocess.run(["node","tools/seek_render.mjs","projects/reel-33/mg/panel/index.html","--size","1080x1920","--at",",".join(f"{46.3667+u:.3f}" for u in U),"--dir","projects/reel-33/out/gl"],cwd="../..",check=True,stdout=subprocess.DEVNULL)
P=sorted(glob.glob('out/gl/*.png')); O=[cv2.resize(g.draw(cv2.imread(p)[...,::-1],u)[100:1260],(430,462)) for p,u in zip(P,U)]
cv2.imwrite('/tmp/claude-0/s/403308182169/scratchpad/g.png',np.vstack([np.hstack(O[:5]),np.hstack(O[5:])])[...,::-1])
cv2.imwrite('/tmp/claude-0/s/403308182169/scratchpad/g1.png',np.hstack([g.draw(cv2.imread(P[i])[...,::-1],U[i])[330:1260] for i in (3,6)])[...,::-1])
