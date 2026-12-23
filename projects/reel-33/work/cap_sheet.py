"""One still per caption line (all words in) + full-size ones: python3 work/cap_sheet.py -> out/stills/cap_*.jpg"""
import sys, subprocess, cv2, numpy as np; sys.path.insert(0, "work")
def one(j):
    cv2.setNumThreads(1); import overlays as o; out = []
    for i, t in j:
        n = round(t * 30); f = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, n / 30 - .005):.4f}", "-i", "out/reel-33-rough-cut.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(1920, 1080, 3)
        g = o.compose(f.copy(), n / 30); g = cv2.resize(g, (270, 480), interpolation=cv2.INTER_AREA)[..., ::-1].copy(); cv2.putText(g, f"{n / 30:.1f}", (4, 474), 0, .5, (0, 255, 255), 2); out.append((i, g))
    return out
if __name__ == "__main__":
    from multiprocessing import Pool; import captions as c
    J = [(i, min(x["e"], 92.2) - .07) for i, x in enumerate(c.CAPS)]
    with Pool(4) as p: F = [g for _, g in sorted((r for q in p.map(one, [J[k:k + 6] for k in range(0, len(J), 6)], chunksize=1) for r in q), key=lambda r: r[0])]
    F += [np.zeros_like(F[0])] * (-len(F) % 10)
    for s in range(0, len(F), 30): cv2.imwrite(f"out/stills/cap_{s // 30 + 1}.jpg", np.vstack([np.hstack(F[k:k + 10]) for k in range(s, min(s + 30, len(F)), 10)]))
