"""Options for 0:55 (his brief: the surplus has two ways to go, muscle if you train hard, fat if you don't).
python3 work/fork_options.py -> out/stills/fork_1.jpg .. fork_4.jpg (two moments each) + full-size out/stills/fork_*.png"""
import sys, subprocess, cv2, numpy as np; sys.path.insert(0, "work"); import kw
GROUND = np.float32([225, 226, 226])
def load(n):
    a = cv2.imread(f"assets/fork/{n}.jpg").astype(np.float32); h, w = a.shape[:2]
    # background as a smooth plane fitted on the border, so the photo multiplies onto the panel without a box
    yy, xx = np.mgrid[:h, :w].astype(np.float32); m = np.zeros((h, w), bool); m[:, :14] = m[:, -14:] = True; m[:14] = True
    X = np.c_[xx[m], yy[m], np.ones(m.sum())]; bg = np.empty_like(a); keep = a[m].min(1) > 205
    for c in range(3): k, *_ = np.linalg.lstsq(X[keep], a[m][keep][:, c], rcond=None); bg[..., c] = k[0] * xx + k[1] * yy + k[2]
    r = a / bg; d = np.abs(1 - r).max(2); k = np.clip((cv2.GaussianBlur(d, (0, 0), 2) - .02) / .03, 0, 1)[..., None]
    if n.startswith("pipe"): k[int(h * .9):] *= np.clip((r.max(2) - r.min(2) - .1) / .15, 0, 1)[int(h * .9):, :, None]      # no floating floor shadow
    if n.startswith("door"): k *= np.clip((h - 1 - yy) / (h * .07), 0, 1)[..., None]                                   # soft bottom edge
    return 1 + (r - 1) * k
def put(o, n, w, cx, y, alpha=1.0):                      # photo n, image width w px, centred on cx, top at y (bgr)
    r = load(n); s = w / r.shape[1]
    M = np.float32([[s, 0, cx - w / 2], [0, s, y]]); r = cv2.warpAffine(r, M, (1080, 1400), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=(1, 1, 1))
    r = 1 + (r - 1) * alpha; sat = np.clip((r.max(2) - r.min(2) - .12) / .3, 0, 1)[..., None]; p = o[:1400]
    dots = ((p.max(2) - p.min(2) < 12) & (p.min(2) > 150))[..., None]; p[:] = np.where(dots, p * (1 - sat) + GROUND * sat, p); p *= r
def photo(o, f, x, y, w, h, top, dim):
    a = cv2.imread(f"assets/img/{f}.jpg"); H = int(a.shape[1] * h / w); a = cv2.resize(a[top:top + H], (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    o[y:y + h, x:x + w] = a * (1 - dim) + GROUND * dim
def scene(k, o):
    i, b = k // 2, k % 2                                  # option, moment (0 = train hard, 1 = don't)
    if i == 0:                                            # the shake falls onto the head of its body
        put(o, "body_empty" if b else "body_muscle", 305, 377, 797); put(o, "body_fat" if b else "body_empty", 305, 687, 797); put(o, "pipe_right" if b else "pipe_left", 700, 540, 345)
    if i == 1:
        put(o, "body_muscle", 535, 275, 375); put(o, "body_fat" if b else "body_empty", 535, 805, 375)
    if i == 2: put(o, "door_fat" if b else "door_muscle", 1040, 530, 470)
    if i == 3:                                            # photos start where the shake ends, nothing over his face
        photo(o, "selfie_lean", 204, 814, 320, 400, 60, .72 if b else 0); photo(o, "first_bulk", 540, 814, 320, 400, 0, 0 if b else .72); put(o, "pipe_right" if b else "pipe_left", 700, 540, 345)
if __name__ == "__main__":
    from PIL import Image, ImageDraw, ImageFont
    subprocess.run(["node", "tools/seek_render.mjs", "projects/reel-33/mg/options/fork.html", "--size", "1080x1920", "--at", ",".join(f"{k + .5}" for k in range(8)), "--dir", "projects/reel-33/out/fork"], cwd="../..", check=True, stdout=subprocess.DEVNULL)
    n = 1790; rg = np.linspace(1676, 1880, 7).astype(int); A = kw.grab("work/matte/kw_cut_hair.mp4", {kw.idx(int(m)) for m in rg} | {kw.idx(n)}); V = kw.grab("work/matte/kw_cut.mp4", {kw.idx(n)})[kw.idx(n)]
    head = float(np.median([kw.head_top(A[kw.idx(int(m))][..., 0]) for m in rg])); f = ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", "Inter:bold"], capture_output=True, text=True).stdout, 42)
    for i in range(4):
        c = Image.new("RGB", (1360, 1290), "white"); d = ImageDraw.Draw(c); d.text((22, 20), f"Option {i + 1}", font=f, fill="black")
        for b in range(2):
            o = cv2.imread(f"out/fork/t{i * 2 + b + .5:05.1f}.png").astype(np.float32); scene(i * 2 + b, o)
            im = Image.fromarray(kw.compose(o.clip(0, 255).astype(np.uint8), V, A[kw.idx(n)][..., 0], head)[..., ::-1]); im.save(f"out/stills/fork_{i + 1}{'ab'[b]}.png"); c.paste(im.resize((655, 1164), Image.LANCZOS), (15 + b * 675, 95))
        c.save(f"out/stills/fork_{i + 1}.jpg", quality=92)
