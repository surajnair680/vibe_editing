"""fetch: get the reels for a style study into <study>/raw/, ranked, in parallel.

    python3 tools/style_study/fetch.py studies/<creator> --csv sortbuddy.csv --top 20
    python3 tools/style_study/fetch.py studies/<creator> --urls urls.txt
    python3 tools/style_study/fetch.py studies/<creator> --folder ~/Downloads/reels

CSV: any export with a post URL column and a score column (SortBuddy: "Post", "Outlier Score"). The top N by score
are taken. Files are named <rank>_<id>.mp4 so a name sort is rank order. Writes <study>/manifest.json.
Downloads use yt-dlp, 8 at a time. On a Mac behind Zscaler it uses ~/.cache/vibe/mac-roots.pem (see lessons).
"""
import argparse, csv, json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PEM = Path.home() / ".cache/vibe/mac-roots.pem"


def post_id(url):
    m = re.search(r"/(?:p|reel|reels|shorts|video)/([A-Za-z0-9_-]+)", url)
    return m.group(1) if m else re.sub(r"\W+", "_", url)[-24:]


def from_csv(path, top, url_col=None, score_col=None):
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))
    cols = rows[0].keys()
    url_col = url_col or next(c for c in cols if c.lower() in ("post", "url", "link", "post url"))
    score_col = score_col or next((c for c in cols if "outlier" in c.lower() or c.lower() == "score"), None)
    def num(v):
        try: return float(str(v).replace(",", ""))
        except ValueError: return -1
    if score_col:
        rows.sort(key=lambda r: num(r[score_col]), reverse=True)
    return [{"url": r[url_col].strip(), "score": num(r[score_col]) if score_col else None} for r in rows[:top]]


def env():
    e = dict(os.environ)
    extra = []
    if "SSL_CERT_FILE" not in e and PEM.exists() and sys.platform == "darwin":
        e["SSL_CERT_FILE"] = e["CURL_CA_BUNDLE"] = str(PEM)
    if "SSL_CERT_FILE" in e:
        extra = ["--compat-options", "no-certifi"]
    return e, extra


def download(item, raw, e, extra):
    out = raw / f"{item['rank']:02d}_{item['id']}.mp4"
    if out.exists() and out.stat().st_size > 0:
        return item | {"file": out.name, "ok": True, "note": "already here"}
    cmd = ["yt-dlp", "-q", "--no-warnings", *extra, "-f", "bv*+ba/b", "--merge-output-format", "mp4",
           "-o", str(out.with_suffix("")) + ".%(ext)s", item["url"]]
    r = subprocess.run(cmd, capture_output=True, text=True, env=e)
    ok = out.exists()
    return item | {"file": out.name if ok else None, "ok": ok, "note": "" if ok else (r.stderr or r.stdout)[-300:]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("study")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--csv"); g.add_argument("--urls"); g.add_argument("--folder")
    ap.add_argument("--top", type=int, default=20)
    ap.add_argument("--jobs", type=int, default=8)
    a = ap.parse_args()
    study = Path(a.study); raw = study / "raw"; raw.mkdir(parents=True, exist_ok=True)

    if a.folder:
        files = sorted(p for p in Path(a.folder).expanduser().iterdir()
                       if p.suffix.lower() in (".mp4", ".mov", ".webm", ".mkv"))[: a.top]
        items = []
        for i, p in enumerate(files, 1):
            dst = raw / f"{i:02d}_{re.sub(r'[^A-Za-z0-9_-]+', '_', p.stem)[:40]}.mp4"
            if not dst.exists():
                if p.suffix.lower() == ".mp4": shutil.copy2(p, dst)
                else: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(p), "-c", "copy", str(dst)], check=True)
            items.append({"rank": i, "id": dst.stem[3:], "url": str(p), "score": None, "file": dst.name, "ok": True})
    else:
        src = from_csv(a.csv, a.top) if a.csv else \
            [{"url": l.strip(), "score": None} for l in open(a.urls) if l.strip() and not l.startswith("#")][: a.top]
        items = [s | {"rank": i, "id": post_id(s["url"])} for i, s in enumerate(src, 1)]
        e, extra = env()
        with ThreadPoolExecutor(a.jobs) as ex:
            items = list(ex.map(lambda it: download(it, raw, e, extra), items))

    json.dump({"items": items}, open(study / "manifest.json", "w"), indent=1)
    bad = [i for i in items if not i["ok"]]
    print(f"{len(items) - len(bad)} of {len(items)} reels in {raw}")
    for b in bad:
        print(f"  FAILED {b['rank']:02d} {b['url']}: {b['note'].strip()[:200]}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
