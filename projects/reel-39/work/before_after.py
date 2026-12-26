"""Left: his clip as filmed (plain resize). Right: v2 (noise cleanup, AI upscale, grade). python3 work/before_after.py -> out/before-after.jpg"""
import sys; sys.path.insert(0, 'work'); import cv2, numpy as np; from build import plan, S, FPS
n, c = plan('b'); rows = []
for f, y in ((225, 300), (375, 250), (525, 850), (750, 500)):
    i = max(k for k in range(len(n)) if c[k] <= f); clip, t0, sp, A, B = S[n[i]]; v = cv2.VideoCapture(f'raw/{clip}.mp4'); v.set(0, (t0 + (f - c[i]) / FPS * sp) * 1000); q = v.read()[1]
    h, w = q.shape[:2]; k = 1080 / w * A[2]; cx = min(max(A[0], .5 / A[2]), 1 - .5 / A[2]); cy = min(max(A[1], .5 / A[2]), 1 - .5 / A[2])
    o = cv2.warpAffine(q, np.float32([[k, 0, 540 - k * cx * w], [0, k, 960 - k * cy * h]]), (1080, 1920), flags=cv2.INTER_LINEAR); e = cv2.imread(f'work/cache/b-final/{f:04d}.png')
    rows.append(np.hstack([o[y:y + 760], np.full((760, 16, 3), 255, np.uint8), e[y:y + 760]]))
cv2.imwrite('out/before-after.jpg', np.vstack([np.vstack([r, np.full((16, r.shape[1], 3), 255, np.uint8)]) for r in rows]), [cv2.IMWRITE_JPEG_QUALITY, 93])
