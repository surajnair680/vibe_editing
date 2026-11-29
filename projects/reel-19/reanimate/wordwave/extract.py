"""Measure the reference word-wave animation frame by frame.

For every frame where the screen recording actually changed, record:
  - each of the 5 sentence words: text centre + size, yellow pill box (if visible on its own)
  - each grey grid pill: box
  - the thread as an ordered polyline
Output: track.json (reference pixel coordinates, 726x396).

usage: python3 extract.py <frames_dir> <out.json>
"""
import sys, json, glob
from collections import deque
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = __file__.rsplit('/', 1)[0]
FONT = HERE + '/../../assets/fonts/GoogleSans-Regular.ttf'
WORDS = ['how', 'to', 'remove', 'fruit', 'flies']
GRID = [['for', 'wood', 'water', 'fire', 'where'],
        ['how', 'cancel', 'remove', 'mountain', 'paper'],
        ['drink', 'to', 'running', 'fruit', 'metal'],
        ['buy', 'change', 'building', 'in', 'animals'],
        ['bicycle', 'boat', 'address', 'foreign', 'flies'],
        ['gave', 'landscapes', 'money', 'coffee', 'from'],
        ['and', 'sky', 'come', 'amazing', 'clouds']]
SIZES = [s / 2 for s in range(36, 52)]  # 18 .. 25.5 px


def template(word, size):
    f = ImageFont.truetype(FONT, int(round(size * 4)))
    b = f.getbbox(word)
    im = Image.new('L', (b[2] + 16, b[3] + 16), 0)
    ImageDraw.Draw(im).text((8, 8), word, font=f, fill=255)
    im = im.resize((im.width // 4, im.height // 4), Image.LANCZOS)
    a = np.array(im)
    ys, xs = np.nonzero(a > 20)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.float32)


TPL = {(w, s): template(w, s) for w in WORDS for s in SIZES}


def find_word(ink, w, near=None, win=70):
    H, W = ink.shape
    x0, y0, x1, y1 = 0, 0, W, H
    if near is not None:
        x0, y0 = max(0, int(near[0] - win - 50)), max(0, int(near[1] - win))
        x1, y1 = min(W, int(near[0] + win + 50)), min(H, int(near[1] + win))
    sub = ink[y0:y1, x0:x1]
    best = (-1, None, None)
    for s in SIZES:
        t = TPL[(w, s)]
        if t.shape[0] >= sub.shape[0] or t.shape[1] >= sub.shape[1]:
            continue
        r = cv2.matchTemplate(sub, t, cv2.TM_CCOEFF_NORMED)
        _, mx, _, loc = cv2.minMaxLoc(r)
        if mx > best[0]:
            best = (mx, s, (x0 + loc[0] + t.shape[1] / 2, y0 + loc[1] + t.shape[0] / 2), t.shape)
    return best


def boxes(mask, min_area):
    n, lab, st, cen = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    return [tuple(int(v) for v in st[i][:4]) for i in range(1, n) if st[i][4] >= min_area]


def order_component(pts_set):
    """Geodesic farthest-pair walk through an 8-connected pixel set -> ordered list."""
    pts = list(pts_set)

    def bfs(src):
        prev = {src: None}
        q = deque([src])
        last = src
        while q:
            p = q.popleft()
            last = p
            x, y = p
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    n = (x + dx, y + dy)
                    if n in pts_set and n not in prev:
                        prev[n] = p
                        q.append(n)
        return last, prev

    a, _ = bfs(pts[0])
    b, prev = bfs(a)
    path = []
    p = b
    while p is not None:
        path.append(p)
        p = prev[p]
    return path  # from b to a


def thread_pieces(img, excl):
    f = img.astype(np.int16)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.int16)
    sat = f.max(2) - f.min(2)
    m = (gray < 200) & (sat < 30) & (~excl)
    m[:40] = False
    m[384:] = False
    m[:88, :260] = False  # recording's mouse cursor
    n, lab = cv2.connectedComponents(m.astype(np.uint8), connectivity=8)
    pieces = []
    for i in range(1, n):
        ys, xs = np.nonzero(lab == i)
        if len(xs) < 6:
            continue
        path = order_component(set(zip(xs.tolist(), ys.tolist())))
        if len(path) < 5:
            continue
        pieces.append(np.array(path, float))
    return pieces


def tangent(poly, end):
    p = poly if end == 1 else poly[::-1]
    a, b = p[-1], p[max(0, len(p) - 8)]
    v = a - b
    n = np.hypot(*v)
    return v / n if n > 0 else np.array([1.0, 0.0])


def grow(pieces, i, e, maxgap=150):
    used = {i}
    out = [pieces[i] if e == 0 else pieces[i][::-1]]
    cost = 0.0
    while True:
        cur = out[-1]
        tip, tv = cur[-1], tangent(cur, 1)
        best = None
        for j, p in enumerate(pieces):
            if j in used:
                continue
            for k in (0, 1):
                q = p if k == 0 else p[::-1]
                gap = q[0] - tip
                d = np.hypot(*gap)
                if d > maxgap:
                    continue
                qv = -tangent(q, 0)  # direction the piece heads off in
                c1 = 1.0 if d < 4 else float(np.dot(tv, gap / d))
                c2 = float(np.dot(tv, qv))
                if c1 < 0.35 or c2 < 0.0:
                    continue
                c = d * (2.2 - c1 - c2)
                if best is None or c < best[0]:
                    best = (c, j, q)
        if best is None:
            break
        used.add(best[1])
        out.append(best[2])
        cost += best[0]
    return np.vstack(out), cost


def chain(pieces, prev_start):
    if not pieces:
        return []
    best = None
    for i in range(len(pieces)):
        for e in (0, 1):
            c, cost = grow(pieces, i, e)
            key = (len(c), -cost)
            if best is None or key > best[0]:
                best = (key, c)
    best = best[1]
    a, b = best[0], best[-1]
    if prev_start is None:
        flip = b[0] < a[0]
    else:
        flip = np.hypot(*(b - prev_start)) < np.hypot(*(a - prev_start))
    return best[::-1] if flip else best


def smooth(poly, k=5):
    if len(poly) < k * 2:
        return poly
    ker = np.ones(k) / k
    xs = np.convolve(np.pad(poly[:, 0], k // 2, mode='edge'), ker, 'valid')
    ys = np.convolve(np.pad(poly[:, 1], k // 2, mode='edge'), ker, 'valid')
    return np.stack([xs, ys], 1)


def main(fdir, out):
    files = sorted(glob.glob(fdir + '/*.png'))
    frames = []
    last = None
    for idx, fn in enumerate(files):
        img = cv2.imread(fn)
        if last is not None and np.abs(img.astype(np.int16) - last.astype(np.int16)).mean() < 0.05:
            continue
        last = img
        frames.append((idx, img))
    print(len(frames), 'unique frames')

    # grid slot positions from a clean grid frame (t = 6.5 s)
    gimg = cv2.imread(files[391])
    f = gimg.astype(np.int16)
    gmask = (np.abs(f - 201).max(2) < 14)
    gb = boxes(cv2.morphologyEx(gmask.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), 300)
    slots = {}
    rows_y = sorted(set(round((y + h / 2) / 10) for x, y, w, h in gb))
    for x, y, w, h in gb:
        cy = y + h / 2
        r = int(round((cy - 63.5) / 47))
        row = sorted([b for b in gb if abs((b[1] + b[3] / 2) - cy) < 10], key=lambda b: b[0])
        c = row.index((x, y, w, h))
        if 0 <= r < 7 and c < 5:
            slots[GRID[r][c]] = (x + w / 2, cy, w, h)
    # yellow slots in the grid (from a t = 6.3 frame where they are all yellow)
    print('grey slots', len(slots))

    prev = {w: None for w in WORDS}
    prev_start = None
    track = []
    for idx, img in frames:
        t = idx / 60
        f = img.astype(np.int16)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        ymask = (hsv[..., 0] > 12) & (hsv[..., 0] < 35) & (hsv[..., 1] > 120) & (hsv[..., 2] > 150)
        ymask[:30] = False
        yb = boxes(cv2.morphologyEx(ymask.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), 60)
        gm = (np.abs(f - 201).max(2) < 14)
        gm[:30] = False
        gbx = boxes(cv2.morphologyEx(gm.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), 25)
        ink = np.clip(150 - gray, 0, 150) / 150 * 255
        ink[:30] = 0
        rec = {'i': idx, 't': round(t, 4), 'words': {}, 'grey': {}}
        excl = np.zeros(gray.shape, np.uint8)
        for mk in (ymask, gm):
            mk = cv2.morphologyEx(mk.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
            cs, _ = cv2.findContours(mk, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cs = [c for c in cs if cv2.contourArea(c) > 25]
            cv2.drawContours(excl, cs, -1, 1, -1)
        excl = cv2.dilate(excl, np.ones((5, 5), np.uint8)).astype(bool)
        for w in WORDS:
            sc, size, c, shp = find_word(ink, w, prev[w])
            if sc < 0.6 and prev[w] is not None:
                sc, size, c, shp = find_word(ink, w, None)
            entry = {'score': round(float(sc), 3)}
            if c is not None and sc > 0.55:
                prev[w] = c
                entry['tc'] = [round(c[0], 2), round(c[1], 2)]
                entry['ts'] = size
                th, tw = shp
                excl[int(c[1] - th / 2 - 3):int(c[1] + th / 2 + 3), int(c[0] - tw / 2 - 3):int(c[0] + tw / 2 + 3)] = True
                inside = [b for b in yb if b[0] <= c[0] <= b[0] + b[2] and b[1] <= c[1] <= b[1] + b[3]]
                if inside:
                    b = inside[0]
                    others = sum(1 for ww in WORDS if ww != w and prev.get(ww) is not None and
                                 b[0] <= prev[ww][0] <= b[0] + b[2] and b[1] <= prev[ww][1] <= b[1] + b[3])
                    entry['pill'] = [b[0] + b[2] / 2, b[1] + b[3] / 2, b[2], b[3]]
                    entry['merged'] = others > 0
                else:
                    entry['pill'] = None
            rec['words'][w] = entry
        for name, (sx, sy, sw, sh) in slots.items():
            if name in WORDS and name != 'flies':
                continue
            hit = [b for b in gbx if abs(b[0] + b[2] / 2 - sx) < 12 and abs(b[1] + b[3] / 2 - sy) < 12]
            if hit and len(gbx) >= 5:
                b = max(hit, key=lambda b: b[2] * b[3])
                rec['grey'][name] = [b[0] + b[2] / 2, b[1] + b[3] / 2, b[2], b[3]]
        pieces = thread_pieces(img, excl)
        if len(rec['grey']) >= 5 and len(track[-1]['grey']) < 5:
            prev_start = None  # hard cut into the grid: start again from the left
        poly = chain(pieces, prev_start)
        if len(poly):
            poly = smooth(poly)
            prev_start = poly[0]
            step = max(1, len(poly) // 400)
            rec['thread'] = [[round(float(x), 2), round(float(y), 2)] for x, y in poly[::step]]
        else:
            rec['thread'] = []
        track.append(rec)
        print(f"{t:5.2f} n_pieces={len(pieces)} thread={len(rec['thread'])} grey={len(rec['grey'])}",
              ' '.join(f"{w}:{rec['words'][w].get('score')}" for w in WORDS))
    json.dump({'slots': slots, 'frames': track}, open(out, 'w'))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
