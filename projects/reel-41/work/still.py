import sys,cv2,numpy as np; sys.path.insert(0,"work"); import scene as S
F=[S.frame(n) for n in (0,60,S.END,533)]; cv2.imwrite("out/still_v4.png",F[2]); cv2.imwrite("out/v4_sheet.jpg",np.hstack([f[1400:1640] if 0 else cv2.resize(f[1400:1660],(810,195),interpolation=cv2.INTER_AREA) for f in F[:2]]+[]))
cv2.imwrite("out/v4_rows.jpg",np.vstack([f[1340:1640] for f in F]))
