"""Compare our text animations with the reference, from track.py output (reanimate/text/track/*.json).

Same rules on both sides: the entrance starts on the first frame where the word is confidently found
(match score >= 0.55 and at least 25 % visible) and ends when it is sharp, full size and >= 90 % visible.
Pass bar (spec.md section 5): duration within 2 frames, same direction, distance within 0.3 word
heights, half the time -> 60 to 95 % of the move done, hold drift in the same direction.

usage: python3 check.py ref_name:our_name [...]
"""
import json, sys, os, numpy as np

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "track")
F = 1001 / 24000


def summ(name):
    d = json.load(open(os.path.join(D, name + ".json")))
    rows, wh = d["frames"], d["summary"]["word_h"]
    ar = 9 / 16  # frame width / height (both videos are 9:16)
    st = next((i for i, r in enumerate(rows) if r["score"] >= 0.55 and r["alpha"] >= 0.25), None)
    if st is None:
        return None
    en = next((i for i in range(st, len(rows)) if rows[i]["alpha"] > 0.9 and rows[i]["blur"] < 0.035
               and abs(rows[i]["scale"] - 1) < 0.05), None)
    if en is None:
        return None
    s, e = rows[st], rows[en]
    dx, dy = (s["x"] - e["x"]) * ar / wh, (s["y"] - e["y"]) / wh
    d0 = np.hypot(dx, dy)
    mid = rows[st + (en - st) // 2]
    done50 = 1 - np.hypot((mid["x"] - e["x"]) * ar / wh, (mid["y"] - e["y"]) / wh) / d0 if d0 > 0.05 else None
    hold = [r for r in rows[en:] if r["alpha"] > 0.85]
    hold = hold[: int(0.6 / F)]  # first 0.6 s of the hold
    hdx = (hold[-1]["x"] - e["x"]) * ar / wh if len(hold) > 3 else 0
    hdy = (hold[-1]["y"] - e["y"]) / wh if len(hold) > 3 else 0
    return dict(frames=en - st, ms=round((en - st) * F * 1000), from_dx=round(dx, 2), from_dy=round(dy, 2),
                dist=round(d0, 2), scale0=s["scale"], blur0=s["blur"], done50=None if done50 is None else round(done50, 2),
                drift_dx=round(hdx, 2), drift_dy=round(hdy, 2))


def grade(R, O):
    out = []
    out.append(("duration", abs(R["frames"] - O["frames"]) <= 2, f'{R["ms"]} vs {O["ms"]} ms'))
    same_dir = (np.sign(round(R["from_dx"], 1)) == np.sign(round(O["from_dx"], 1)) or abs(R["from_dx"]) < 0.3 and abs(O["from_dx"]) < 0.3) and \
               (np.sign(round(R["from_dy"], 1)) == np.sign(round(O["from_dy"], 1)) or abs(R["from_dy"]) < 0.3 and abs(O["from_dy"]) < 0.3)
    out.append(("direction", bool(same_dir), f'from ({R["from_dx"]}, {R["from_dy"]}) h vs ({O["from_dx"]}, {O["from_dy"]}) h'))
    out.append(("distance", abs(R["dist"] - O["dist"]) <= 0.3, f'{R["dist"]} vs {O["dist"]} h'))
    if O["done50"] is not None:
        out.append(("easing", 0.6 <= O["done50"] <= 0.95, f'half time: ref {R["done50"]}, ours {O["done50"]} done'))
    hd = (np.sign(round(R["drift_dy"], 1)) == np.sign(round(O["drift_dy"], 1))) and (np.sign(round(R["drift_dx"], 1)) == np.sign(round(O["drift_dx"], 1)))
    out.append(("hold drift", bool(hd), f'({R["drift_dx"]}, {R["drift_dy"]}) vs ({O["drift_dx"]}, {O["drift_dy"]}) h in 0.6 s'))
    return out


if __name__ == "__main__":
    for pair in sys.argv[1:]:
        r, o = pair.split(":")
        R, O = summ(r), summ(o)
        print(f"\n{r}  vs  {o}")
        if not R or not O:
            print("  could not measure", "ref" if not R else "ours"); continue
        for k, ok, txt in grade(R, O):
            print(f"  {'PASS' if ok else 'FAIL'}  {k:11s} {txt}")
