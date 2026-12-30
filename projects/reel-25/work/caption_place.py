"""Pick a height for every body caption group so it never covers his arms, forearms, hands or face.
For each group, sample frames across its time on screen, find skin (MediaPipe body-skin + face + hair classes) in
screen coordinates (the split push included), and choose the y nearest the preferred height whose caption box
touches no skin. Writes work/cap_y.json {group index: y}. Run again after a cut or caption change."""
import sys, json, numpy as np, cv2
sys.path.insert(0, '/home/user/vibe_editing/projects/reel-25/work')
import body_scene as b
from matte import classes
from PIL import Image, ImageDraw
PREF = 1100; LO, HI = 60, 1390; STEP = 10; BOX = 48   # content coords under the 200 px band: screen = y + 200            # caption centre range, half box height
f = b.font(62); d = ImageDraw.Draw(Image.new('L', (8, 8)))
out = {}; prev = PREF
for i, gr in enumerate(b.GROUPS):
    t0 = gr[0][0]; t1 = min(b.GROUPS[i + 1][0][0] - 0.05 if i + 1 < len(b.GROUPS) else gr[-1][1] + 0.6, gr[-1][1] + 1.2)
    t0 = max(t0, b.T0 + 0.02); t1 = min(t1, b.END - 0.05)
    txt = ' '.join(w for _, _, w in gr)
    skin = np.zeros((b.H, b.W), np.float32); top = 0; div = None
    for t in np.linspace(t0, t1, 5):
        src = b.src_at(t); c = classes(src)
        m = ((c[1] + c[2] + c[3]) > 0.4).astype(np.uint8)
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
        u = b.split_u(t)
        if u > 0:
            k = b.which(t); py = int(round(b.PHK[k] * u))
            pan = (b.panel_avg(t) if k == 'avg' else b.panel_prog(t))[b.PHK[k] - py:b.PHK[k]].astype(np.int16)
            ink = (np.abs(pan - np.array(b.GROUND)).sum(2) > 60).astype(np.uint8)          # graphic content is an obstacle too
            ink = cv2.dilate(ink, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
            m = np.vstack([ink, m[:b.H - py]]); top = max(top, py)
            if u > 0.99: div = py + 38
        skin += m
    best = None
    rows = skin.cumsum(0)
    for size in (62, 52):
        tw = d.textlength(txt, font=b.font(size)); x0 = max(0, int((b.W - tw) / 2 - 30)); x1 = min(b.W, int((b.W + tw) / 2 + 30))
        col = rows[:, x0:x1].sum(1); bx = int(BOX * size / 62)
        for y in sorted(set(range(LO, HI + 1, STEP)) | ({div} if div else set())):
            if y != div and not (y + bx < top - 8 or y - bx > top + 80): continue
            if top == 0 and y < 80: continue                                         # clear of the top UI on full-screen shots
            ov = col[y + bx] - col[y - bx]
            cost = ov * 50 + (600 if y == div else 900 if y < top else abs(y - PREF) * 3) + max(0, y - 1300) * 10 + (0 if size == 62 else 400) + abs(y - prev)
            if best is None or cost < best[0]: best = (cost, y, ov, size)
    out[i] = [best[1], best[3]]; prev = best[1]
    print(i, txt[:30], best[1], best[3], int(best[2]))
json.dump(out, open('/home/user/vibe_editing/projects/reel-25/work/cap_y.json', 'w'))
