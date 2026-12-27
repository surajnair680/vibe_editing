"""Where his hair, face and hands are in the full talking picture (work/final/base.mp4), every 4th frame -> versions/work/head.json"""
import cv2, json, os, numpy as np, mediapipe as mp
from multiprocessing import Pool
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
N = 2768
def job(r):
    cv2.setNumThreads(1); a, b = r; sg = V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(output_confidence_masks=True, base_options=T.BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite"))))
    c = cv2.VideoCapture("work/final/base.mp4"); c.set(1, a); out = []
    for n in range(a, b):
        ok, f = c.read()
        if not ok: break
        if n % 4: continue
        s = cv2.cvtColor(cv2.resize(f, (540, 960)), cv2.COLOR_BGR2RGB); m = [x.numpy_view().squeeze() for x in sg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=s)).confidence_masks]
        hair, face = m[1] > .5, m[3] > .5; h = hair | face
        def big(z):
            k, l, st, _ = cv2.connectedComponentsWithStats(z.astype(np.uint8)); return st[1 + st[1:, 4].argmax()][:4] * 2 if k > 1 else [0] * 4
        x, y, w, hh = map(int, big(h)); fx, fy, fw, fh = map(int, big(face)); out.append([n, x, y, x + w, y + hh, fx, fy, fx + fw, fy + fh, int(hair[:2].sum())])
    return out
if __name__ == "__main__":
    e = [N * i // 4 for i in range(5)]
    with Pool(4) as p: r = sum(p.map(job, zip(e, e[1:])), [])
    json.dump(r, open("versions/work/head.json", "w")); r = np.array(r)
    S = [round(g["edit_in"] * 30) for g in json.load(open("work/cut_plan.json"))["segments"]] + [N]
    for a, b in zip(S, S[1:]):
        q = r[(r[:, 0] >= a) & (r[:, 0] < b)]
        if len(q): print(f"{a/30:6.2f}-{b/30:6.2f} head x {q[:,1].min()}-{q[:,3].max()} top {q[:,2].min()}..{q[:,2].max()} bottom {q[:,4].min()}..{q[:,4].max()} face y {q[:,6].min()}-{q[:,8].max()} hair at raw top edge {q[:,9].max()}")
