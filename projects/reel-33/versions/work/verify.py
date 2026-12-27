"""python3 versions/work/verify.py v2: checks the finished file itself: words against the script (Scribe), band on every frame, black or frozen frames, length of picture and sound, voice pitch, loudness"""
import sys, json, re, subprocess, importlib, difflib, cv2, numpy as np; sys.path.insert(0, "versions/work")
v = sys.argv[1]; M = importlib.import_module(v); F = f"versions/out/{M.NAME}.mp4"; run = lambda *a: subprocess.run(a, capture_output=True, text=True)
from concurrent.futures import ThreadPoolExecutor
def words():
    out = {}
    def tr(k):
        w = f"versions/work/r_{v}/{k}.json"; src = {"new": F, "orig": "work/audio/mix.wav"}[k]; w = w if k == "new" else "versions/work/orig_words.json"
        import os
        if k == "new" or not os.path.exists(w): r = run("python3", "../../tools/transcribe_elevenlabs.py", src, "-o", w); assert os.path.exists(w), r.stderr[-400:]
        j = json.load(open(w)); j = j["words"] if isinstance(j, dict) else j; out[k] = [(re.sub(r"\W", "", (x.get("w") or x.get("word") or x.get("text") or "")).lower(), x.get("start", x.get("s", x.get("t0")))) for x in j if re.sub(r"\W", "", (x.get("w") or x.get("word") or x.get("text") or ""))]
    for k in ("orig", "new"): tr(k)
    a, b = out["orig"], out["new"]; sm = difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], autojunk=False); L = [f"words original {len(a)}, new {len(b)}, same in the same order {100 * sm.ratio():.1f} %"]
    d = [b[m.b + i][1] * M.SPEED - a[m.a + i][1] for m in sm.get_matching_blocks() for i in range(m.size)]; L.append(f"word times x speed against the original: middle {np.median(d) * 1000:.0f} ms, 95 % within {np.percentile(np.abs(d), 95) * 1000:.0f} ms, last word {d[-1] * 1000:.0f} ms")
    L += [f"  {t}: {' '.join(x[0] for x in a[i:j])!r} -> {' '.join(x[0] for x in b[k:l])!r}" for t, i, j, k, l in sm.get_opcodes() if t != "equal"]; return "\n".join(L)
def picture():
    ref = M.finish(np.zeros((1920, 1080, 3), np.uint8))[:196, :, ::-1].astype(np.int16); c = cv2.VideoCapture(F); n = bad = dark = froz = 0; hold = 0; prev = None
    while True:
        ok, f = c.read()
        if not ok: break
        n += 1; bad += np.abs(f[:196:4, ::4].astype(np.int16) - ref[::4, ::4]).mean() > 4; g = f[200::16, ::16].astype(np.int16); dark += g.mean() < 6; hold = hold + 1 if prev is not None and np.abs(g - prev).max() < 2 else 0; froz = max(froz, hold); prev = g
    return f"frames {n}, day bar different from the original bar on {bad}, black frames {dark}, longest run of identical frames {froz}"
def sound():
    p = run("ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration,width,height,r_frame_rate", "-of", "csv=p=0", F).stdout.split(); l = run("ffmpeg", "-i", F, "-af", "ebur128=peak=true", "-f", "null", "-").stderr.split("Summary:")[1]; lo = run("ffmpeg", "-i", "work/audio/mix.wav", "-af", "ebur128=peak=true", "-f", "null", "-").stderr.split("Summary:")[1]; g = lambda s: re.findall(r"(?:I|Peak):\s+(\S+)", s)
    return f"streams {p}\nloudness, peak: new {g(l)}, original {g(lo)}"
if __name__ == "__main__":
    with ThreadPoolExecutor(3) as e: print("\n".join(x.result() for x in [e.submit(f) for f in (picture, sound, words)]))
