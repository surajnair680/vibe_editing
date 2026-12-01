"""Track one text element through its entrance, hold and exit, by template matching.

Template = the settled (sharp, fully visible) word, cut from the frame at --settled minus the same
area at --clean (a frame where the word is not on screen yet). For every frame in --t0..--t1 it finds
the best position, scale and blur (the template is blurred and resized to match), then solves for
opacity. Works while the word is blurred or faint, unlike a brightness threshold.

Per frame: x, y (word centre, fraction of frame), scale (1 = settled size), blur (gaussian sigma in
word heights), alpha (0..1), score (match quality).

usage: python3 track.py VIDEO --name X --t0 a --t1 b --settled s --clean c --box x0,y0,x1,y1 [--search x0,y0,x1,y1]
  box    = the settled word, fractions of the frame
  search = where to look for it in other frames (default: box grown by 1 word height each side)
"""
import argparse, json, os, cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--name", required=True)
ap.add_argument("--t0", type=float, required=True); ap.add_argument("--t1", type=float, required=True)
ap.add_argument("--settled", type=float, required=True); ap.add_argument("--clean", type=float, required=True)
ap.add_argument("--box", required=True); ap.add_argument("--search")
ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "track"))
a = ap.parse_args()

cap = cv2.VideoCapture(a.video); fps = cap.get(5); W, H = int(cap.get(3)), int(cap.get(4))
K = 360.0 / W  # work at 360 px wide for speed; all outputs are fractions so this cancels out


def frame(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * fps)))
    ok, f = cap.read()
    f = cv2.resize(f, (int(W * K), int(H * K)), interpolation=cv2.INTER_AREA)
    return cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)


w, h = int(W * K), int(H * K)
bx = [float(v) for v in a.box.split(",")]
X0, Y0, X1, Y1 = int(bx[0] * w), int(bx[1] * h), int(bx[2] * w), int(bx[3] * h)
S, C = frame(a.settled), frame(a.clean)
T = S[Y0:Y1, X0:X1] - C[Y0:Y1, X0:X1]           # the word alone (positive where text is)
T[T < 6] = 0
th = Y1 - Y0
if a.search:
    sx = [float(v) for v in a.search.split(",")]
    SX0, SY0, SX1, SY1 = int(sx[0] * w), int(sx[1] * h), int(sx[2] * w), int(sx[3] * h)
else:
    g = int(1.6 * th)
    SX0, SY0, SX1, SY1 = max(0, X0 - g), max(0, Y0 - g), min(w, X1 + g), min(h, Y1 + g)

scales = np.round(np.exp(np.linspace(np.log(0.6), np.log(1.8), 26)), 3)
blurs = [0, 0.6, 1.2, 2, 3, 4.5, 6.5, 9, 12]          # pixels at 360 wide
rows = []
for fr in range(int(round(a.t0 * fps)), int(round(a.t1 * fps)) + 1):
    t = fr / fps
    F = frame(t)
    D = (F - C)[SY0:SY1, SX0:SX1]                  # what is new since the clean frame
    best = None
    for b in blurs:
        Tb = cv2.GaussianBlur(T, (0, 0), b) if b else T
        for s in scales:
            tw, tt = max(3, int(Tb.shape[1] * s)), max(3, int(Tb.shape[0] * s))
            if tw >= D.shape[1] or tt >= D.shape[0]:
                continue
            Ts = cv2.resize(Tb, (tw, tt), interpolation=cv2.INTER_AREA)
            if Ts.std() < 1e-3:
                continue
            r = cv2.matchTemplate(D, Ts, cv2.TM_CCOEFF_NORMED)
            _, mv, _, ml = cv2.minMaxLoc(r)
            if best is None or mv > best[0]:
                best = (mv, s, b, ml, Ts)
    mv, s, b, (mx, my), Ts = best
    patch = D[my:my + Ts.shape[0], mx:mx + Ts.shape[1]]
    alpha = float((patch * Ts).sum() / max((Ts * Ts).sum(), 1e-6))
    rows.append(dict(t=round(t, 3), frame=fr, score=round(float(mv), 3), scale=float(s),
                     blur=round(b / (th * s), 3), alpha=round(min(max(alpha, 0), 1.3), 3),
                     x=round((SX0 + mx + Ts.shape[1] / 2) / w, 4), y=round((SY0 + my + Ts.shape[0] / 2) / h, 4)))
    if mv < 0.45:
        rows[-1]["alpha"] = 0.0   # nothing that looks like the word: treat as not on screen

# summary: entrance = first alpha > 0.08 until alpha > 0.9 and position/scale settled
on = [r for r in rows if r["alpha"] > 0.08]
summ = {"name": a.name, "word_h": round(th / h, 4)}
if on:
    st = on[0]
    fin = next((r for r in rows if r["t"] >= st["t"] and r["alpha"] > 0.9 and abs(r["scale"] - 1) < 0.04
                and abs(r["x"] - rows[-1]["x"] if False else 0) == 0 and r["blur"] < 0.03), None)
    if fin:
        wh = th / h
        summ.update(enter_start=st["t"], enter_end=fin["t"], enter_ms=round((fin["t"] - st["t"]) * 1000),
                    from_dx_h=round((st["x"] - fin["x"]) * (w / h) / wh, 2), from_dy_h=round((st["y"] - fin["y"]) / wh, 2),
                    from_scale=st["scale"], from_blur_h=st["blur"], from_alpha=st["alpha"])
        seg = [r for r in rows if st["t"] <= r["t"] <= fin["t"]]
        d0 = np.hypot((st["x"] - fin["x"]) * w, (st["y"] - fin["y"]) * h)
        if d0 > 1.5 and len(seg) > 3:
            summ["move_done_at_25_50_75"] = [round(1 - np.hypot((seg[k]["x"] - fin["x"]) * w, (seg[k]["y"] - fin["y"]) * h) / d0, 2)
                                             for k in (len(seg) // 4, len(seg) // 2, 3 * len(seg) // 4)]
        after = [r for r in rows if r["t"] > fin["t"]]
        ex = next((r for r in after if r["alpha"] < 0.85), None)
        if ex:
            gone = next((r for r in after if r["t"] > ex["t"] and r["alpha"] < 0.08), None)
            hold = [r for r in after if r["t"] < ex["t"]]
            if hold:
                summ.update(hold_s=round(ex["t"] - fin["t"], 2),
                            hold_drift_dx_h=round((hold[-1]["x"] - fin["x"]) * (w / h) / wh, 2),
                            hold_drift_dy_h=round((hold[-1]["y"] - fin["y"]) / wh, 2),
                            hold_scale_end=hold[-1]["scale"])
            if gone:
                last = [r for r in after if ex["t"] <= r["t"] < gone["t"]][-1]
                summ.update(exit_start=ex["t"], exit_end=gone["t"], exit_ms=round((gone["t"] - ex["t"]) * 1000),
                            to_dx_h=round((last["x"] - ex["x"]) * (w / h) / wh, 2), to_dy_h=round((last["y"] - ex["y"]) / wh, 2),
                            to_scale=last["scale"], to_blur_h=last["blur"])
os.makedirs(a.out, exist_ok=True)
json.dump({"summary": summ, "frames": rows}, open(os.path.join(a.out, f"{a.name}.json"), "w"), indent=1)
print(json.dumps(summ))
