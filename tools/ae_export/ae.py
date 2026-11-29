"""Shared After Effects export: helpers to describe layers + write and run the build bundle.

A video's own script (projects/<name>/ae/make_manifest.py) builds a manifest dict with these helpers, then calls
write_bundle() and run(). The manifest format is documented in tools/ae_export/README.md.

    import sys; sys.path.insert(0, "../../tools/ae_export"); import ae
    m = ae.manifest("reel-19.aep", open_comp="main")
    main = ae.comp("main", "MAIN (reel-19)", 1080, 1920, 30, 42.0)
    main["layers"] += [ae.clip("raw/take1.mp4", src_in=12.4, edit_in=0, edit_out=3.2, anchor=[960, 540], scale=[177.8, 177.8]),
                       ae.word("Work", "BodoniSvtyTwoITCTT-BookIta", 150, x=420, base=1460, tin=0.6, tend=1.75)]
    m["comps"].append(main)
    ae.write_bundle(m, "projects/reel-19/ae"); print(ae.run("projects/reel-19/ae"))
"""
import json, os, glob, shutil, subprocess, time, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
INF = 33.3333

# ---------------------------------------------------------------- manifest pieces
def manifest(aep, open_comp=None, bpc=8):
    return dict(aep=aep, bpc=bpc, open=open_comp, comps=[], check=dict(times=[], comps=[]))

def comp(cid, name, w, h, fps, dur, folder="Comps", bg=(0, 0, 0)):
    return dict(id=cid, name=name, w=w, h=h, fps=fps, dur=float(dur), folder=folder, bg=list(bg), layers=[], markers=[])

def keys(k, interp="linear"):
    return dict(interp=interp, k=[[float(x[0])] + list(x[1:]) for x in k])

def ease_out(t0, t1, v0, v1):
    """Two bezier keys that give an exact cubic ease-out (1-(1-t)^3) from v0 to v1: the first key leaves at 3x the
    average speed, the second arrives at 0, both with 1/3 influence. Speeds are magnitudes for 2D/3D values."""
    dur = t1 - t0
    if isinstance(v0, (list, tuple)):
        sp = 3 * math.dist(v0, v1) / dur
    else:
        sp = 3 * (v1 - v0) / dur
    return [[t0, v0, 0, sp], [t1, v1, 0, 0]]

def clip(file, src_in, edit_in, edit_out, anchor=None, position=None, scale=None, audio_db=None, fade_in=0.0, fade_out=0.0,
         audio=True, name=None, **extra):
    """A piece of footage: source time src_in plays at edit time edit_in, until edit_out."""
    L = dict(type="footage", file=file, start=edit_in - src_in, **{"in": edit_in}, out=edit_out, name=name, **extra)
    T = {}
    if anchor is not None: T["anchor"] = anchor
    if position is not None: T["position"] = position
    if scale is not None: T["scale"] = scale
    if T: L["transform"] = T
    if not audio: L["audio"] = False
    elif fade_in or fade_out or audio_db is not None:
        db = audio_db or 0.0; k = []
        if fade_in: k += [[edit_in, [-48, -48]], [edit_in + fade_in, [db, db]]]
        else: k += [[edit_in, [db, db]]]
        if fade_out: k += [[edit_out - fade_out, [db, db]], [edit_out, [-48, -48]]]
        if len(k) == 1: L.setdefault("transform", {})["audio"] = [db, db]
        else: L.setdefault("keys", {})["audio"] = keys(k)
    return L

def hold(file, src_t, edit_in, edit_out, **kw):
    """Freeze one source frame from edit_in to edit_out (time remap)."""
    L = clip(file, 0, edit_in, edit_out, audio=False, **kw); L["start"] = edit_in; L["freeze"] = src_t
    return L

def image(file, name=None, **extra): return dict(type="image", file=file, name=name, **extra)

def audio(file, start=0.0, db=None, db_keys=None, name=None):
    L = dict(type="audio", file=file, start=start, name=name)
    if db_keys: L["keys"] = dict(audio=keys([[t, [d, d]] for t, d in db_keys]))
    elif db is not None: L["transform"] = dict(audio=[db, db])
    return L

def solid(name, color=(0, 0, 0), **extra): return dict(type="solid", name=name, color=list(color), **extra)
def adjustment(name, effects, **extra): return dict(type="adjustment", name=name, effects=effects, **extra)
def precomp(cid, name=None, start=0.0, **extra): return dict(type="comp", comp=cid, name=name, start=start, **extra)

def effect(match, name=None, props=None, keys_=None, enabled=True):
    e = dict(match=match, name=name, props=props or {})
    if keys_: e["keys"] = keys_
    if not enabled: e["enabled"] = False
    return e

def drop_shadow(color, opacity, softness, distance=0, direction=180, name="Shadow"):
    """opacity 0..1, colour 0..1 RGB. AE's Drop Shadow opacity runs 0..255 internally."""
    return effect("ADBE Drop Shadow", name, {"Shadow Color": list(color), "Opacity": opacity * 255,
                                             "Direction": direction, "Distance": distance, "Softness": softness})

def gradient_fill(top_y, bottom_y, top_color, bottom_color, name="Gradient fill"):
    """Vertical gradient inside the letters of a text layer (layer space: y 0 = baseline). Ramp + Set Matte to itself."""
    return [effect("ADBE Ramp", name, {"Start of Ramp": [0, top_y], "Start Color": list(top_color),
                                       "End of Ramp": [0, bottom_y], "End Color": list(bottom_color)}),
            effect("ADBE Set Matte3", "Keep letter shapes", {"Take Matte From Layer": "$self", "Use For Matte": 4})]

def word(text, font, size, x, base, tin, tend=None, fill=(1, 1, 1), stroke=None, effects=None, slide_in=(0.38, 70),
         slide_out=(0.25, 50), name=None, comp_end=None, justify="left", tracking=0):
    """One caption word as a text layer: position (x, base) is the left end of the baseline. Slides in from the right
    with an eased fade at tin; when tend is given it slides out to the left and fades in the last slide_out[0] s."""
    di, dx = slide_in
    L = dict(type="text", text=text, font=font, size=size, fill=list(fill), justify=justify, tracking=tracking,
             name=name or text, **{"in": max(0.0, tin)})
    if stroke: L["stroke"] = stroke
    if effects: L["effects"] = effects
    pk = ease_out(tin, tin + di, [x + dx, base], [x, base]); ok = ease_out(tin, tin + di, 0, 100)
    if tend is not None:
        L["out"] = tend
        do, ox = slide_out; c = max(tend - do, tin + di + 0.001)
        if tend > c + 0.001:
            pk += ease_out(c, tend, [x, base], [x - ox, base]); ok += ease_out(c, tend, 100, 0)
    elif comp_end is not None:
        L["out"] = comp_end
    L["keys"] = dict(position=keys(pk, "bezier"), opacity=keys(ok, "bezier"))
    return L

def rounded_mask(x, y, w, h, r, feather=1, name="Rounded corners"):
    return dict(rounded=[x, y, w, h, r], feather=feather, name=name)

def thin_db(ts, vs, tol=0.25, floor=-96.0):
    """Fewest (time, dB) keyframes whose straight lines stay within tol dB of the curve (for ducking and fades)."""
    ts, vs = np.asarray(ts, float), np.maximum(np.asarray(vs, float), floor)
    keep = [0]; i = 0
    while i < len(ts) - 1:
        j = i + 2
        while j < len(ts):
            seg = vs[i] + (vs[i + 1:j + 1] - vs[i]) * (ts[i + 1:j + 1] - ts[i]) / (ts[j] - ts[i])
            if np.abs(seg - vs[i + 1:j + 1]).max() > tol: break
            j += 1
        i = j - 1; keep.append(i)
    return [[round(float(ts[k]), 3), round(float(vs[k]), 2)] for k in keep]

def rgba_png(path, alpha, color=(0, 0, 0)):
    """Save a flat colour with an alpha map (0..1 float array) as PNG: vignettes, shades, shadows, light bands."""
    import cv2
    a = np.clip(alpha, 0, 1); img = np.zeros(a.shape + (4,), np.uint8)
    img[..., :3] = np.array(color[::-1], np.uint8); img[..., 3] = (a * 255 + 0.5).astype(np.uint8)
    cv2.imwrite(path, img)

# ---------------------------------------------------------------- bundle
def _files(m):
    for c in m["comps"]:
        for L in c["layers"]:
            if "file" in L: yield L

def write_bundle(m, bundle, collect=False, big_mb=25):
    """Write <bundle>/manifest.json and <bundle>/build.jsx.
    collect=False: files stay where they are (absolute paths; fine on the Mac that has them).
    collect=True: every outside file is copied into <bundle>/media/ and paths become relative, so the folder can be
      zipped and opened on another Mac.
    collect="small": like True, but files over big_mb (raw footage) are not copied; they become stand-in layers named
      after the file, listed in <bundle>/MEDIA_NEEDED.txt. In After Effects: File > Replace Footage > File, or put the
      files in <bundle>/media/ before running build.jsx."""
    bundle = os.path.abspath(bundle); os.makedirs(bundle, exist_ok=True)
    ids = [c["id"] for c in m["comps"]]
    for c in m["comps"]:
        for L in c["layers"]:
            if L["type"] == "comp" and (L["comp"] not in ids or ids.index(L["comp"]) > ids.index(c["id"])):
                raise ValueError(f"comp {c['id']} uses {L['comp']}, which must be listed before it")
            if L.get("name") is None: L.pop("name", None)
    missing, needed = [], {}
    for L in _files(m):
        p = L["file"] if os.path.isabs(L["file"]) else os.path.join(bundle, L["file"])
        p = os.path.realpath(p)
        if not os.path.exists(p): missing.append(p); continue
        inside = p.startswith(bundle + os.sep)
        if collect and not inside:
            dst = os.path.join(bundle, "media", os.path.basename(p))
            if collect == "small" and os.path.getsize(p) > big_mb * 2 ** 20:
                needed[os.path.basename(p)] = p
            else:
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(p): shutil.copy2(p, dst)
            L["file"] = os.path.relpath(dst, bundle)
        else:
            L["file"] = os.path.relpath(p, bundle) if inside else p
    if missing: raise FileNotFoundError("missing files: " + ", ".join(sorted(set(missing))))
    if needed:
        open(os.path.join(bundle, "MEDIA_NEEDED.txt"), "w").write(
            "Put these files in the media folder next to build.jsx before running it (or relink the stand-in layers in\n"
            "After Effects with File > Replace Footage > File):\n" + "\n".join(f"  media/{k}   (was {v})" for k, v in needed.items()) + "\n")
    json.dump(m, open(os.path.join(bundle, "manifest.json"), "w"), indent=1)
    lib = open(os.path.join(HERE, "build_lib.jsx")).read()
    open(os.path.join(bundle, "build.jsx"), "w").write("var D = " + json.dumps(m) + ";\n" + lib)
    n = sum(len(c["layers"]) for c in m["comps"])
    return f"{bundle}/build.jsx: {len(m['comps'])} comps, {n} layers" + (f", {len(needed)} big files to supply (MEDIA_NEEDED.txt)" if needed else "")

def ae_app():
    apps = sorted(glob.glob("/Applications/Adobe After Effects */Adobe After Effects *.app"),
                  key=lambda p: int("".join(ch for ch in os.path.basename(p) if ch.isdigit()) or 0))
    apps = [a for a in apps if "Render Engine" not in a]
    if not apps: raise RuntimeError("After Effects is not installed on this machine: send the bundle to the user instead")
    return os.path.basename(apps[-1])[:-4]

def run(bundle, timeout=900):
    """Run <bundle>/build.jsx in the newest installed After Effects; return its log. Check frames are written
    asynchronously, so this waits until every requested one exists."""
    bundle = os.path.abspath(bundle); logf = os.path.join(bundle, "build_log.txt")
    if os.path.exists(logf): os.remove(logf)
    m = json.load(open(os.path.join(bundle, "manifest.json")))
    if os.path.isdir(os.path.join(bundle, "check")): shutil.rmtree(os.path.join(bundle, "check"))
    subprocess.run(["osascript", "-e", f'tell application "{ae_app()}" to DoScriptFile "{bundle}/build.jsx"'],
                   capture_output=True, text=True, timeout=timeout)
    t0 = time.time()
    while not os.path.exists(logf) and time.time() - t0 < timeout: time.sleep(1)
    want = len(m["check"]["times"]) * len(m["check"]["comps"])
    if not os.path.exists(logf) or "check frames" not in open(logf).read(): want = 0   # the build stopped early
    while want and len(glob.glob(os.path.join(bundle, "check", "*.png"))) < want and time.time() - t0 < timeout: time.sleep(1)
    time.sleep(1 if want else 0)
    return open(logf).read() if os.path.exists(logf) else "no log: After Effects did not run the script"

def aerender(aep, comp_name, out, start_frame=None, end_frame=None):
    """Render one comp with After Effects' own renderer (Lossless QuickTime, large: use short ranges for checks)."""
    cmd = [f"/Applications/{ae_app()}/aerender", "-project", os.path.abspath(aep), "-comp", comp_name, "-OMtemplate", "Lossless",
           "-output", os.path.abspath(out), "-sound", "ON", "-reuse", "-v", "ERRORS"]
    if start_frame is not None: cmd += ["-s", str(start_frame), "-e", str(end_frame)]
    return subprocess.run(cmd, capture_output=True, text=True).stdout[-2000:]

if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3 and sys.argv[1] == "run":          # python3 tools/ae_export/ae.py run <bundle>
        print(run(sys.argv[2]))
    else:
        print("usage: python3 tools/ae_export/ae.py run <bundle folder>")
