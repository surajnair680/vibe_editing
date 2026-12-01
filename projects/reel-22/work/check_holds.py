"""Breathing-space check (his note on draft v1, 2026-12-01): in every panel scene, every visual change (an entrance,
a state change such as a pill lighting up, a layer starting to move) must hold at least MIN seconds before the next
change, and the last one must land at least MIN seconds before the scene ends. Changes within 0.35 s count as one.
Usage: python3 work/check_holds.py [mg/panel/index.html] [min=0.95]"""
import json, re, sys
path = sys.argv[1] if len(sys.argv) > 1 else "mg/panel/index.html"; MIN = float(sys.argv[2]) if len(sys.argv) > 2 else 0.95
s = open(path).read()
secs = re.findall(r'<section class="k-scene[^"]*" data-start="([\d.]+)" data-end="([\d.]+)">(.*?)</section>', s, re.S)
bad = 0
for a, b, body in sorted(secs, key=lambda x: float(x[0])):
    a, b = float(a), float(b)
    ts = [float(x) for x in re.findall(r'data-in="(-?[\d.]+)"', body)]
    for st in re.findall(r"data-states='(\[.*?\])'", body):
        ts += [t for t, _ in json.loads(st) if t > 0]
    for k in re.findall(r"data-keys='(\[.*?\])'", body):
        ts.append(json.loads(k)[0][0] if json.loads(k)[0][0] > a + 0.2 else a)
    ts = sorted(max(a, t) for t in ts if t < b)
    beats = []
    for t in ts:
        if not beats or t - beats[-1] > 0.35: beats.append(t)
    holds = [round(y - x, 2) for x, y in zip(beats, beats[1:] + [b])]
    fail = [h for h in holds if h < MIN]
    bad += len(fail)
    print(f"{'FAIL' if fail else 'ok  '} {a:6.2f}-{b:6.2f}  beats {len(beats)}  holds {holds}")
print("all holds >=", MIN, "s" if not bad else f"-> {bad} too short")
sys.exit(1 if bad else 0)
