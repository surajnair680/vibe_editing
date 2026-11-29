"""scenes: find every cut in each study reel, save a frame per scene, tie scenes to words, make contact sheets.

    python3 tools/style_study/scenes.py studies/<creator>            # all reels in raw/
    python3 tools/style_study/scenes.py studies/<creator> --only 05  # one reel (test the threshold first)

Per reel <r> it writes:
    scenes/<r>/scenes.json   [{"i":1,"s":0.0,"e":1.32,"d":1.32,"words":"how do you","frames":["s001_0_000.79.jpg",...]}]
    scenes/<r>/s###_k_TTT.TT.jpg   full-size frames (one per scene at 60 % in, plus one every 1.5 s inside long scenes)
    sheets/<r>_overview_N.jpg   READ THESE FIRST: one tile per scene, bursts of <0.3 s scenes folded into one tile
    sheets/<r>_NN.jpg        detail contact sheets, 6 x 4 thumbs, each labelled with scene number, time, length and words

Cuts: mean absolute difference between consecutive frames (decoded small by ffmpeg, any codec), cut where it is over
max(--floor, --k x the reel's median difference). Hard cuts are found cleanly; fast camera moves inside one canvas
can split a scene, and slow builds stay one scene (the in-scene frames show them).
"""
import argparse, json, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 108, 192


def probe(mp4):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp4)], capture_output=True, text=True).stderr
    import re
    dur = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r)
    fps = re.search(r"([\d.]+) fps", r)
    size = re.search(r"Video: .*?(\d{3,5})x(\d{3,5})", r)
    return (int(dur[1]) * 3600 + int(dur[2]) * 60 + float(dur[3]), float(fps[1]) if fps else 30.0,
            (int(size[1]), int(size[2])) if size else (1080, 1920))


def small_frames(mp4):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, H, W, 3).astype(np.int16)


def grab(mp4, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(mp4), "-frames:v", "1", "-q:v", "3",
                    str(out)], check=True)


def font(size):
    for f in ("/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/Library/Fonts/Arial.ttf"):
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def sheets(scenes, sdir, out_prefix, cols=6, rows=4, tw=270, th=480):
    f1, f2 = font(20), font(17)
    items = [(sc, fr) for sc in scenes for fr in sc["frames"]]
    per = cols * rows
    outs = []
    for n in range(0, len(items), per):
        sheet = Image.new("RGB", (cols * tw, rows * (th + 64)), (24, 24, 24))
        d = ImageDraw.Draw(sheet)
        for k, (sc, fr) in enumerate(items[n:n + per]):
            x, y = (k % cols) * tw, (k // cols) * (th + 64)
            sheet.paste(Image.open(sdir / fr).resize((tw - 6, th)), (x + 3, y))
            t = float(fr.rsplit("_", 1)[1][:-4])
            d.text((x + 6, y + th + 3), f"s{sc['i']:03d} {t:.2f}s ({sc['d']:.2f}s)", fill=(255, 220, 90), font=f1)
            d.text((x + 6, y + th + 27), sc["words"][:30], fill=(230, 230, 230), font=f2)
        o = Path(f"{out_prefix}_{n // per + 1:02d}.jpg")
        sheet.save(o, quality=82)
        outs.append(o.name)
    return outs


def overview(scenes, sdir, out_prefix, cols=8, rows=5, tw=200, th=356, burst=0.3):
    """One tile per scene (its first frame); runs of scenes shorter than `burst` s fold into one tile."""
    tiles, run = [], []
    for sc in scenes + [None]:
        if sc is not None and sc["d"] < burst:
            run.append(sc); continue
        if run:
            tiles.append((run[0], f"x{len(run)} burst {sum(r['d'] for r in run):.1f}s",
                          " ".join(dict.fromkeys(" ".join(r["words"] for r in run).split()))))
            run = []
        if sc is not None:
            tiles.append((sc, f"{sc['d']:.1f}s", sc["words"]))
    f1, f2 = font(19), font(16)
    per, outs = cols * rows, []
    for n in range(0, len(tiles), per):
        chunk = tiles[n:n + per]
        sheet = Image.new("RGB", (cols * tw, ((len(chunk) + cols - 1) // cols) * (th + 44)), (24, 24, 24))
        d = ImageDraw.Draw(sheet)
        for k, (sc, tag, words) in enumerate(chunk):
            x, y = (k % cols) * tw, (k // cols) * (th + 44)
            sheet.paste(Image.open(sdir / sc["frames"][0]).resize((tw - 4, th)), (x + 2, y))
            d.text((x + 4, y + th + 2), f"s{sc['i']:03d} {sc['s']:.1f} {tag}", fill=(255, 220, 90), font=f1)
            d.text((x + 4, y + th + 23), words[:24], fill=(230, 230, 230), font=f2)
        o = Path(f"{out_prefix}_overview_{n // per + 1}.jpg")
        sheet.save(o, quality=80)
        outs.append(o.name)
    return outs


def words_in(words, s, e):
    return " ".join(w["w"] for w in words if w["s"] < e - 0.05 and w["e"] > s + 0.05)


def run(mp4, study, a):
    name = mp4.stem
    dur, fps, size = probe(mp4)
    fr = small_frames(mp4)
    diff = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2, 3))
    med = float(np.median(diff))
    th = max(a.floor, a.k * med)
    cuts, last = [0], 0
    for i, v in enumerate(diff, 1):
        if v > th and i - last >= a.min_frames:
            cuts.append(i); last = i
    n = len(fr)
    bounds = list(zip(cuts, cuts[1:] + [n]))
    wf = study / "words" / f"{name}.json"
    words = json.load(open(wf)) if wf.exists() else []
    sdir = study / "scenes" / name
    sdir.mkdir(parents=True, exist_ok=True)
    scenes = []
    for i, (b0, b1) in enumerate(bounds, 1):
        s, e = b0 / fps, b1 / fps
        d = e - s
        times = [s + 0.6 * d] if d < 3 else [s + 0.5] + list(np.arange(s + 2.0, e - 0.3, 1.5))
        frames = []
        for k, t in enumerate(times):
            f = f"s{i:03d}_{k}_{t:06.2f}.jpg"
            if not (sdir / f).exists():
                grab(mp4, min(t, dur - 0.05), sdir / f)
            frames.append(f)
        scenes.append({"i": i, "s": round(s, 3), "e": round(e, 3), "d": round(d, 3),
                       "words": words_in(words, s, e), "frames": frames})
    (study / "sheets").mkdir(exist_ok=True)
    sh = sheets(scenes, sdir, study / "sheets" / name)
    ov = overview(scenes, sdir, study / "sheets" / name)
    meta = {"reel": name, "duration": round(dur, 3), "fps": fps, "size": size, "median_diff": round(med, 2),
            "threshold": round(th, 2), "n_scenes": len(scenes), "sheets": sh, "overview": ov, "scenes": scenes}
    json.dump(meta, open(sdir / "scenes.json", "w"), indent=1)
    ds = [x["d"] for x in scenes]
    return f"{name}: {len(scenes)} scenes, {dur:.1f}s, median {np.median(ds):.2f}s/scene, thresh {th:.1f}, {len(sh)} sheets"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("study")
    ap.add_argument("--only", help="reel name prefix")
    ap.add_argument("--k", type=float, default=4.0, help="cut when diff > k x median diff")
    ap.add_argument("--floor", type=float, default=12.0, help="minimum diff for a cut (0-255 scale)")
    ap.add_argument("--min-frames", type=int, default=3, help="shortest scene in frames")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    study = Path(a.study)
    reels = sorted((study / "raw").glob("*.mp4"))
    if a.only:
        reels = [r for r in reels if r.stem.startswith(a.only)]
    with ThreadPoolExecutor(a.jobs) as ex:
        for line in ex.map(lambda m: run(m, study, a), reels):
            print(line, flush=True)


if __name__ == "__main__":
    main()
