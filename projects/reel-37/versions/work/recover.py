"""Codex sometimes makes the picture but cannot save it: take it from ~/.codex/generated_images/<session id in the log>, in the order they were made."""
import glob, os, re, shutil
for l in sorted(glob.glob("/tmp/cxv/v?_*/log.txt")):
    v, n = os.path.basename(os.path.dirname(l)).split("_"); names = ["conf1", "conf2"] if n == "conf" else [n]; T = open(l).read()
    if all(os.path.exists(f"versions/assets/{v}/{x}.png") for x in names) or "tokens used" not in T: continue
    m = re.search(r"session id: (\S+)", T); f = sorted(glob.glob(os.path.expanduser(f"~/.codex/generated_images/{m[1]}/*.png")), key=os.path.getmtime) if m else []
    print(v, n, len(f), "found"); [shutil.copy(a, f"versions/assets/{v}/{x}.png") for a, x in zip(f, names)] if len(f) == len(names) else None
