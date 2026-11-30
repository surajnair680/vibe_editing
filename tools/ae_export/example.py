# Smallest end-to-end test of the shared After Effects export. Makes a 4 s test clip and tone, then a bundle with a
# clip, a punch-in, two caption words (one gold), a still with a rounded mask, music with a duck, and a fade.
#   python3 tools/ae_export/example.py <empty folder>        # writes the bundle there (media collected) and runs it
import os, sys, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ae

out = os.path.abspath(sys.argv[1]); src = out.rstrip("/") + "_media";os.makedirs(src, exist_ok=True)
ff = ["ffmpeg", "-loglevel", "error", "-y"]
subprocess.run(ff + ["-f", "lavfi", "-i", "testsrc2=s=1920x1080:r=30:d=4", "-f", "lavfi", "-i", "sine=f=330:d=4",
                     "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", f"{src}/clip.mp4"], check=True)
subprocess.run(ff + ["-f", "lavfi", "-i", "sine=f=220:d=4", f"{src}/music.wav"], check=True)
ae.rgba_png(f"{src}/badge.png", np.ones((400, 400)), (240, 160, 60))

m = ae.manifest("example.aep", open_comp="main")
c = ae.comp("main", "MAIN (example)", 1080, 1920, 30, 4.0)
c["layers"] += [
    ae.clip(f"{src}/clip.mp4", 0.0, 0.0, 2.0, anchor=[960, 540], position=[540, 960], scale=[177.8, 177.8], fade_in=0.012, name="Clip wide"),
    ae.clip(f"{src}/clip.mp4", 2.0, 2.0, 4.0, anchor=[960, 500], position=[540, 960], scale=[200, 200], fade_out=0.012, name="Clip punch-in"),
    ae.image(f"{src}/badge.png", name="Badge", transform=dict(position=[540, 500]), masks=[ae.rounded_mask(0, 0, 400, 400, 40)]),
    ae.word("Hello", "HelveticaNeue-Medium", 80, x=300, base=1450, tin=0.3, tend=3.5,
            effects=[ae.drop_shadow([0, 0, 0], 0.55, 15)]),
    ae.word("World", "BodoniSvtyTwoITCTT-BookIta", 150, x=560, base=1470, tin=0.8, tend=3.5,
            fill=[1, 0.93, 0.72], stroke=dict(color=[1, 0.93, 0.72], width=6),
            effects=ae.gradient_fill(-135, 65, [1, 0.93, 0.72], [0.89, 0.65, 0.29])),
    ae.audio(f"{src}/music.wav", db_keys=[[0, -20], [1.0, -20], [1.2, -30], [3.6, -30], [4.0, -96]], name="Music ducked"),
    ae.solid("Fade to black", keys=dict(opacity=ae.keys(ae.ease_out(3.5, 4.0, 0, 100), "bezier")))]
c["markers"] = [[0.3, "Hello"], [0.8, "World"]]
m["comps"].append(c)
m["check"] = dict(times=[1.0, 3.0], comps=["main"])
collect = os.environ.get("COLLECT", "1")          # COLLECT=small BIG_MB=0.1 tests the stand-in path
print(ae.write_bundle(m, out, collect="small" if collect == "small" else True, big_mb=float(os.environ.get("BIG_MB", 25))))
print(ae.run(out))
