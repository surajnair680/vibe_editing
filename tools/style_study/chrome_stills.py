"""chrome_stills: render frames of a window.seek page with headless Chrome (for a Mac without Node / Playwright).

    python3 tools/style_study/chrome_stills.py page/index.html --at 1,4.5,8 --dir out/panel_stills
    python3 tools/style_study/chrome_stills.py page/index.html --every 0.5 --dur 12 --dir out/pf --video out/panel.mp4

The page must read ?t= (stage.js does). --video joins the frames into a 30 fps MP4 for compose.py stills tests
(only exact at the rendered times; use tools/seek_render.mjs for a real panel render).
"""
import argparse, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CHROMES = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome", "/usr/bin/chromium"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page"); ap.add_argument("--at"); ap.add_argument("--every", type=float); ap.add_argument("--dur", type=float)
    ap.add_argument("--dir", default="out/stills"); ap.add_argument("--size", default="1080x1920"); ap.add_argument("--video")
    a = ap.parse_args()
    ch = next((c for c in CHROMES if Path(c).exists()), None) or sys.exit("no Chrome found")
    w, h = a.size.split("x"); page = Path(a.page).resolve(); out = Path(a.dir); out.mkdir(parents=True, exist_ok=True)
    ts = [float(x) for x in a.at.split(",")] if a.at else [i * a.every for i in range(int(round(a.dur / a.every)))]
    def shot(it):
        i, t = it
        subprocess.run([ch, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--virtual-time-budget=2000", f"--screenshot={out}/p_{i:04d}.png", f"--window-size={w},{h}",
                        f"file://{page}?t={t}"], capture_output=True)
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(shot, enumerate(ts)))
    print(f"{len(ts)} frames -> {out}")
    if a.video and a.every:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(1 / a.every), "-i", f"{out}/p_%04d.png",
                        "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-r", "30", a.video], check=True)
        print("video ->", a.video)


if __name__ == "__main__":
    main()
