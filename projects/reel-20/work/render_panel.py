"""Render mg/panel/index.html frames with headless Chrome into work/panel/<frame index>.png (29.97 fps timeline).

    python3 work/render_panel.py --at 0,2.5,5          only these times (stills)
    python3 work/render_panel.py --all 28.95            every frame up to that time (skips frames already there)
    python3 work/render_panel.py --range 12.9 15.3 --force   re-render a range after a page change
"""
import argparse, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FPS = 30000 / 1001
PAGE = ROOT / "mg/panel/index.html"
OUT = ROOT / "work/panel"


def shot(n, force):
    f = OUT / f"{n:05d}.png"
    if f.exists() and not force:
        return
    try:
      subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--virtual-time-budget=2500", f"--screenshot={f}", "--window-size=1080,1920",
                    f"file://{PAGE}?t={n / FPS:.4f}"], capture_output=True, timeout=60)
    except subprocess.TimeoutExpired:   # a hung headless Chrome (seen once on reel-20): retry once
      subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                      "--virtual-time-budget=2500", f"--screenshot={f}", "--window-size=1080,1920",
                      f"file://{PAGE}?t={n / FPS:.4f}"], capture_output=True, timeout=90)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--at"); ap.add_argument("--all", type=float); ap.add_argument("--range", nargs=2, type=float)
    ap.add_argument("--force", action="store_true"); ap.add_argument("-j", type=int, default=8)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if a.at:
        ns = sorted({int(round(float(x) * FPS)) for x in a.at.split(",")})
    elif a.range:
        ns = list(range(int(round(a.range[0] * FPS)), int(round(a.range[1] * FPS)) + 1))
    else:
        ns = list(range(int(round(a.all * FPS)) + 1))
    with ThreadPoolExecutor(a.j) as ex:
        list(ex.map(lambda n: shot(n, a.force), ns))
    print(len(ns), "panel frames ->", OUT)
