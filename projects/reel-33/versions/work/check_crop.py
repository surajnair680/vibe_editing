"""His cropping rule, adapted from reel-36: finds the person in the FULL raw picture and measures how much of him the version keeps. First, middle, last frame (5 looks per clip). python3 versions/work/check_crop.py v2"""
import sys, importlib, json, cv2, numpy as np; sys.path.insert(0, "versions/work"); import body as B
def grab(src, i):
    if not src.endswith(".mp4"): return cv2.cvtColor(cv2.imread(src), cv2.COLOR_BGR2RGB)
    c = cv2.VideoCapture(src); c.set(1, i); ok, f = c.read(); return cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
def one(x):
    name, src, fr, (x0, y0, x1, y1) = x; R = []
    for i in fr:
        f = grab(src, i); s, w = B.parts(f); h = f.shape[0]; box = np.zeros(s.shape, bool); box[y0:y1, x0:x1] = True
        e = "".join(k for k, z in zip("LRTB", (s[:, :3], s[:, -3:], s[:3], s[-3:])) if z.sum() > 25); R.append((100 * (s & box).sum() / max(1, s.sum()), 100 * (w & box).sum() / max(1, w.sum()), e))
    return f"{name:22s} skin+face+hair kept {min(r[0] for r in R):6.2f} %  whole person {min(r[1] for r in R):6.2f} %   the raw picture itself ends on his skin at: {''.join(sorted(set(''.join(r[2] for r in R)))) or 'nowhere'}"
if __name__ == "__main__":
    from multiprocessing import get_context
    M = importlib.import_module(sys.argv[1])
    with get_context("spawn").Pool(4) as p: print("\n".join(p.map(one, M.CROPS)))
    import kit; bad = 0; low = 9e9
    for n, _, top, _, bot, *_ in kit.HEAD[:, :6]:                     # his head in every talking shot
        for y0, y1 in M.him_rows(int(n)): low = min(low, top - y0); bad += (top < y0) or (bot > y1 + 6)
    print("talking video: frames checked", len(kit.HEAD), " head or beard outside the box:", bad, " smallest space above the hair (source px): %.0f" % low)
