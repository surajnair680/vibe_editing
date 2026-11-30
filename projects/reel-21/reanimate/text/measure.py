"""Measure one text animation frame by frame, in a reference reel or in our own render.

The text is found as near-white pixels (or amber with --amber) inside a region, so it works on any
video without a DOM. Per frame it reports:
  vis    how much of the word is visible (white pixel count / its count once settled), 0..1
  cx,cy  centre of the word, as a fraction of frame width / height
  h      height of the word (5th to 95th percentile of rows), fraction of frame height = scale
  sharp  edge sharpness relative to the settled word (1 = sharp, low = blurred)
Then it summarises the motion: start, settle and end frames, duration, travel (in word heights),
scale change, blur, and the easing shape (share of the travel done at 25 / 50 / 75 % of the time).

usage:
  python3 measure.py VIDEO --t0 11.15 --t1 12.2 --region 0,0.05,1,0.35 --name istalgan [--amber] [--out dir]
Region = x0,y0,x1,y1 as fractions of the frame, so the same region works at 720x1280 and 1080x1920.
"""
import argparse, json, os, cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--t0", type=float, required=True); ap.add_argument("--t1", type=float, required=True)
ap.add_argument("--region", required=True); ap.add_argument("--name", required=True)
ap.add_argument("--amber", action="store_true"); ap.add_argument("--thr", type=int, default=232)
ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "measure"))
a = ap.parse_args()

cap = cv2.VideoCapture(a.video); fps = cap.get(5)
W, H = int(cap.get(3)), int(cap.get(4))
x0, y0, x1, y1 = [float(v) for v in a.region.split(",")]
X0, Y0, X1, Y1 = int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)

rows = []
f0, f1 = int(round(a.t0 * fps)), int(round(a.t1 * fps))
cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
for fr in range(f0, f1 + 1):
    ok, f = cap.read()
    if not ok:
        break
    r = f[Y0:Y1, X0:X1].astype(np.int16)
    b, g, rr = r[..., 0], r[..., 1], r[..., 2]
    if a.amber:
        m = (rr > 170) & (rr - b > 70) & (g > 100)
    else:
        m = (b > a.thr) & (g > a.thr) & (rr > a.thr)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n = int(m.sum())
    gray = cv2.cvtColor(f[Y0:Y1, X0:X1], cv2.COLOR_BGR2GRAY).astype(np.float32)
    gm = np.hypot(cv2.Sobel(gray, cv2.CV_32F, 1, 0), cv2.Sobel(gray, cv2.CV_32F, 0, 1))
    row = {"t": round(fr / fps, 3), "frame": fr, "n": n}
    if n >= 12:
        ys, xs = np.nonzero(m)
        row.update(cx=(X0 + xs.mean()) / W, cy=(Y0 + ys.mean()) / H,
                   h=float(np.percentile(ys, 95) - np.percentile(ys, 5)) / H,
                   w=float(np.percentile(xs, 97) - np.percentile(xs, 3)) / W)
        dil = cv2.dilate(m, np.ones((7, 7), np.uint8)).astype(bool)
        row["edge"] = float(np.percentile(gm[dil], 90))
    rows.append(row)

# settled = the frame (after the peak of n) where the word is fully in and stops moving
ns = np.array([r["n"] for r in rows], float)
peak = ns.max() if len(ns) else 0
for r in rows:
    r["vis"] = round(r["n"] / peak, 3) if peak else 0
on = [i for i, r in enumerate(rows) if r["vis"] > 0.05 and "cx" in r]
summary = {"name": a.name, "video": os.path.basename(a.video), "fps": round(fps, 3)}
if on:
    i_start = on[0]
    full = [i for i in on if rows[i]["vis"] > 0.85]
    # settle: first frame after which the centre moves less than 0.4 % of the frame per frame
    i_settle = full[0] if full else on[-1]
    for i in range(i_start + 1, (full[-1] if full else on[-1]) + 1):
        if "cx" in rows[i] and "cx" in rows[i - 1]:
            d = np.hypot((rows[i]["cx"] - rows[i - 1]["cx"]) * W, (rows[i]["cy"] - rows[i - 1]["cy"]) * H) / H
            if rows[i]["vis"] > 0.85 and d < 0.004:
                i_settle = i
                break
    s, e = rows[i_start], rows[i_settle]
    edge_final = np.median([rows[i]["edge"] for i in full[:6]]) if full else e.get("edge", 1)
    for r in rows:
        if "edge" in r:
            r["sharp"] = round(r["edge"] / edge_final, 3)
    hh = e["h"] or 1e-6
    travel_x, travel_y = (e["cx"] - s["cx"]) * W / (hh * H), (e["cy"] - s["cy"]) * H / (hh * H)
    dist = np.array([np.hypot((rows[i]["cx"] - e["cx"]) * W, (rows[i]["cy"] - e["cy"]) * H)
                     for i in range(i_start, i_settle + 1) if "cx" in rows[i]])
    shape = {}
    if len(dist) > 3 and dist[0] > 1:
        for q in (0.25, 0.5, 0.75):
            k = int(round(q * (len(dist) - 1)))
            shape[f"done_at_{int(q*100)}"] = round(1 - dist[k] / dist[0], 2)
    last = [i for i in on if rows[i]["vis"] > 0.05][-1]
    exit_rows = [rows[i] for i in range(i_settle, last + 1)]
    gone = [i for i in range(i_settle, len(rows)) if rows[i]["vis"] < 0.05]
    i_fade = next((i for i in range(i_settle, len(rows)) if rows[i]["vis"] < 0.8), None)
    summary.update(
        start=s["t"], settle=e["t"], in_frames=i_settle - i_start, in_ms=round((e["t"] - s["t"]) * 1000),
        travel_x_heights=round(travel_x, 2), travel_y_heights=round(travel_y, 2),
        scale_start=round(s["h"] / hh, 2), sharp_start=s.get("sharp"), ease=shape,
        word_h=round(hh, 4), word_cx=round(e["cx"], 3), word_cy=round(e["cy"], 3))
    if i_fade is not None and gone:
        g = gone[0]
        ex = rows[i_fade:g]
        withc = [r for r in ex if "cx" in r]
        summary.update(exit_start=rows[i_fade]["t"], exit_end=rows[g]["t"], out_frames=g - i_fade,
                       out_dx_heights=round((withc[-1]["cx"] - withc[0]["cx"]) * W / (hh * H), 2) if withc else None,
                       out_dy_heights=round((withc[-1]["cy"] - withc[0]["cy"]) * H / (hh * H), 2) if withc else None,
                       out_scale=round(withc[-1]["h"] / hh, 2) if withc else None)
    held = [rows[i] for i in range(i_settle, i_fade or last) if "cx" in rows[i]]
    if len(held) > 4:
        summary["hold_drift_x_heights"] = round((held[-1]["cx"] - held[0]["cx"]) * W / (hh * H), 2)
        summary["hold_drift_y_heights"] = round((held[-1]["cy"] - held[0]["cy"]) * H / (hh * H), 2)
        summary["hold_scale"] = round(held[-1]["h"] / held[0]["h"], 3)

os.makedirs(a.out, exist_ok=True)
json.dump({"summary": summary, "frames": rows}, open(os.path.join(a.out, f"{a.name}.json"), "w"), indent=1)
print(json.dumps(summary))
