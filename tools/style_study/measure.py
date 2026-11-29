"""measure: turn a style study's scenes into numbers -> <study>/measure.json, measure.md and layout/ maps.

    python3 tools/style_study/measure.py studies/<creator>

Needs scenes.py output (and words/ if transcribed). Measures, per reel and over the whole set:
  - duplicates (re-uploads: transcripts that match), flagged and left out of the totals
  - pacing: scene length (median, mean, share under 0.5 / 1 s, over 4 s), cuts in the first 5 s, words per second
  - speaker framing per scene, from a face detector on the scene frame:
        full   = face height over 18 % of the frame (talking head fills the screen)
        inset  = a smaller face (speaker in a strip, box, corner or split)
        none   = no face (pure graphic, B-roll, screen)
    time share of each, and where the inset face sits (median box)
  - light vs dark scenes (mean brightness), the colour palette (k-means) and the accent colours (saturated clusters)
  - odd-one-out reels: far from the set's median on these numbers (maybe another editor's cut: check before using)
  - layout maps per framing class: the mean frame and the edge-frequency map (bright = a fixed element sits there:
    titles, caption line, strip edges). Open layout/*.jpg to see the template.
"""
import argparse, difflib, json, math
from pathlib import Path

import cv2
import numpy as np

MODEL = Path.home() / ".cache/vibe/face_yunet.onnx"
MODEL_URL = "https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx"
MW, MH = 270, 480


def detector():
    if not MODEL.exists():
        import subprocess, os
        MODEL.parent.mkdir(parents=True, exist_ok=True)
        pem = Path.home() / ".cache/vibe/mac-roots.pem"
        cmd = ["curl", "-sSfL", "-o", str(MODEL), MODEL_URL] + (["--cacert", str(pem)] if pem.exists() else [])
        subprocess.run(cmd, check=True)
    return cv2.FaceDetectorYN.create(str(MODEL), "", (540, 960), 0.7)


def faces(det, img):
    h, w = img.shape[:2]
    small = cv2.resize(img, (540, int(540 * h / w)))
    det.setInputSize((small.shape[1], small.shape[0]))
    f = det.detect(small)[1]
    if f is None:
        return []
    sx, sy = small.shape[1], small.shape[0]
    return sorted(([float(a[0] / sx), float(a[1] / sy), float(a[2] / sx), float(a[3] / sy)] for a in f),
                  key=lambda b: -b[3])


def kmeans(px, k=8, it=12, seed=0):
    rng = np.random.default_rng(seed)
    c = px[rng.choice(len(px), k, replace=False)].astype(np.float32)
    for _ in range(it):
        lab = np.argmin(((px[:, None, :] - c[None]) ** 2).sum(-1), 1)
        for j in range(k):
            if (lab == j).any():
                c[j] = px[lab == j].mean(0)
    share = np.bincount(lab, minlength=k) / len(lab)
    return c, share


def hexc(c):
    return "#%02X%02X%02X" % tuple(int(v) for v in c[::-1])  # BGR -> hex


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("study")
    ap.add_argument("--dup", type=float, default=0.8, help="transcript similarity that counts as a re-upload")
    a = ap.parse_args()
    study = Path(a.study)
    det = detector()
    reels = []
    for sj in sorted((study / "scenes").glob("*/scenes.json")):
        m = json.load(open(sj))
        wf = study / "words" / f"{m['reel']}.json"
        m["words_list"] = json.load(open(wf)) if wf.exists() else []
        reels.append(m)

    # duplicates
    texts = [" ".join(w["w"].lower() for w in r["words_list"]) for r in reels]
    for i, r in enumerate(reels):
        r["duplicate_of"] = None
        for j in range(i):
            if texts[i] and texts[j] and reels[j]["duplicate_of"] is None and \
                    difflib.SequenceMatcher(None, texts[i][:1500], texts[j][:1500]).ratio() > a.dup:
                r["duplicate_of"] = reels[j]["reel"]; break

    layout = {c: {"sum": np.zeros((MH, MW, 3)), "edge": np.zeros((MH, MW)), "n": 0} for c in ("full", "inset", "none")}
    pal_px, pal_light = [], []
    for r in reels:
        sdir = study / "scenes" / r["reel"]
        for sc in r["scenes"]:
            img = cv2.imread(str(sdir / sc["frames"][0]))
            fs = faces(det, img)
            big = fs[0] if fs else None
            cls = "none" if not big else ("full" if big[3] > 0.18 else "inset")
            sc["framing"], sc["face"] = cls, [round(v, 3) for v in big] if big else None
            sc["luma"] = round(float(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).mean()), 1)
            if r["duplicate_of"]:
                continue
            sm = cv2.resize(img, (MW, MH), interpolation=cv2.INTER_AREA)
            L = layout[cls]; L["sum"] += sm; L["n"] += 1
            L["edge"] += cv2.Canny(cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY), 60, 160) > 0
            pal_px.append(cv2.resize(img, (36, 64), interpolation=cv2.INTER_AREA).reshape(-1, 3))

    def stats(rs):
        sc = [s for r in rs for s in r["scenes"]]
        d = np.array([s["d"] for s in sc]); tot = d.sum()
        share = {c: round(float(sum(s["d"] for s in sc if s["framing"] == c) / tot), 3) for c in ("full", "inset", "none")}
        light = round(float(sum(s["d"] for s in sc if s["luma"] > 110) / tot), 3)
        words = sum(len(r["words_list"]) for r in rs)
        speech = sum((r["words_list"][-1]["e"] - r["words_list"][0]["s"]) for r in rs if r["words_list"])
        first5 = np.mean([sum(1 for s in r["scenes"] if 0 < s["s"] < 5) for r in rs])
        hit, rnd_hit, rng = [], [], np.random.default_rng(1)
        for r in rs:  # per reel: a cut lands near one of THIS reel's word starts?
            ws = np.array([w["s"] for w in r["words_list"]])
            if not len(ws):
                continue
            hit += [np.abs(ws - s["s"]).min() < 0.1 for s in r["scenes"][1:]]
            rnd_hit += [np.abs(ws - t).min() < 0.1 for t in rng.uniform(ws[0], ws[-1], 200)]
        on_word = float(np.mean(hit)) if hit else 0
        chance = float(np.mean(rnd_hit)) if rnd_hit else 0
        insets = [s["face"] for s in sc if s["framing"] == "inset"]
        return {"reels": len(rs), "scenes": len(sc), "seconds": round(float(tot), 1),
                "scene_median_s": round(float(np.median(d)), 2), "scene_mean_s": round(float(d.mean()), 2),
                "share_under_0.5s": round(float((d < 0.5).mean()), 2), "share_under_1s": round(float((d < 1).mean()), 2),
                "share_over_4s": round(float((d > 4).mean()), 2), "cuts_first_5s": round(float(first5), 1),
                "words_per_s": round(words / speech, 2) if speech else None,
                "cuts_near_word_start": round(float(on_word), 2), "near_word_by_chance": round(chance, 2),
                "framing_share": share, "light_share": light,
                "inset_face_median_box": [round(float(v), 3) for v in np.median(insets, 0)] if insets else None}

    keep = [r for r in reels if not r["duplicate_of"]]
    per = {r["reel"]: stats([r]) | {"duplicate_of": r["duplicate_of"]} for r in reels}
    total = stats(keep)

    # odd ones out: distance from the median on the style numbers
    keys = lambda s: [s["framing_share"]["full"], s["framing_share"]["inset"], s["framing_share"]["none"],
                      s["light_share"], math.log(s["scene_median_s"] + 0.05)]
    V = np.array([keys(per[r["reel"]]) for r in keep]); med = np.median(V, 0); sd = V.std(0) + 1e-6
    dist = np.sqrt((((V - med) / sd) ** 2).mean(1))
    for r, dv in zip(keep, dist):
        per[r["reel"]]["style_distance"] = round(float(dv), 2)
    cut = max(1.6, 2 * float(np.median(dist)))
    odd = [r["reel"] for r, dv in zip(keep, dist) if dv > cut]

    # palette
    px = np.concatenate(pal_px).astype(np.float32)
    c, share = kmeans(px[:: max(1, len(px) // 60000)], k=10)
    hsv = cv2.cvtColor(c.reshape(1, -1, 3).astype(np.uint8), cv2.COLOR_BGR2HSV)[0]
    pal = sorted(({"hex": hexc(c[j]), "share": round(float(share[j]), 3), "sat": int(hsv[j][1]), "val": int(hsv[j][2])}
                  for j in range(len(c))), key=lambda p: -p["share"])
    sat_px = px[(cv2.cvtColor(px.reshape(1, -1, 3).astype(np.uint8), cv2.COLOR_BGR2HSV)[0][:, 1] > 150)
                & (px.max(1) > 90)]
    accents = []
    if len(sat_px) > 50:
        ca, sa = kmeans(sat_px[:: max(1, len(sat_px) // 20000)], k=5)
        accents = sorted(({"hex": hexc(ca[j]), "share_of_saturated": round(float(sa[j]), 3)} for j in range(len(ca))),
                         key=lambda p: -p["share_of_saturated"])

    ld = study / "layout"; ld.mkdir(exist_ok=True)
    for cls, L in layout.items():
        if L["n"]:
            cv2.imwrite(str(ld / f"{cls}_mean.jpg"), (L["sum"] / L["n"]).astype(np.uint8))
            e = L["edge"] / L["n"]
            cv2.imwrite(str(ld / f"{cls}_edges.jpg"), np.clip(e / max(e.max(), 1e-6) * 255, 0, 255).astype(np.uint8))

    out = {"total": total, "duplicates": {r["reel"]: r["duplicate_of"] for r in reels if r["duplicate_of"]},
           "odd_ones_out": odd, "palette": pal, "accents": accents, "per_reel": per,
           "layout_maps": sorted(p.name for p in ld.glob("*.jpg"))}
    json.dump(out, open(study / "measure.json", "w"), indent=1)
    for r in reels:  # keep per-scene framing for the scene-typing step
        sj = study / "scenes" / r["reel"] / "scenes.json"
        m = json.load(open(sj)); m["scenes"] = r["scenes"]; json.dump(m, open(sj, "w"), indent=1)

    t = total
    lines = [f"# Measured: {study.name}", "",
             f"{t['reels']} reels (after {len(out['duplicates'])} duplicates left out), {t['scenes']} scenes, {t['seconds']} s.", "",
             "| number | value |", "|---|---|",
             f"| scene length | median {t['scene_median_s']} s, mean {t['scene_mean_s']} s |",
             f"| short / long scenes | {int(t['share_under_0.5s']*100)}% under 0.5 s, {int(t['share_under_1s']*100)}% under 1 s, {int(t['share_over_4s']*100)}% over 4 s |",
             f"| cuts in first 5 s | {t['cuts_first_5s']} |",
             f"| speech | {t['words_per_s']} words/s |",
             f"| cuts within 0.1 s of a word start | {int(t['cuts_near_word_start']*100)}% (random times: {int(t['near_word_by_chance']*100)}%) |",
             f"| framing (time share) | full {int(t['framing_share']['full']*100)}%, inset {int(t['framing_share']['inset']*100)}%, none {int(t['framing_share']['none']*100)}% |",
             f"| inset face box (x, y, w, h of frame) | {t['inset_face_median_box']} |",
             f"| light scenes | {int(t['light_share']*100)}% of time |", "",
             "Palette: " + ", ".join(f"{p['hex']} {int(p['share']*100)}%" for p in pal[:8]),
             "Accents: " + ", ".join(f"{p['hex']} ({int(p['share_of_saturated']*100)}%)" for p in accents), "",
             "Duplicates: " + (", ".join(f"{k} = {v}" for k, v in out["duplicates"].items()) or "none"),
             "Odd ones out (check by eye before using): " + (", ".join(odd) or "none"), "",
             "| reel | scenes | median s | full | inset | none | light | distance |", "|---|---|---|---|---|---|---|---|"]
    for k, s in per.items():
        fs = s["framing_share"]
        lines.append(f"| {k}{' (dup)' if s['duplicate_of'] else ''} | {s['scenes']} | {s['scene_median_s']} | "
                     f"{int(fs['full']*100)}% | {int(fs['inset']*100)}% | {int(fs['none']*100)}% | "
                     f"{int(s['light_share']*100)}% | {s.get('style_distance', '')} |")
    (study / "measure.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
