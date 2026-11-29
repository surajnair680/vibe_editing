# reel-20 -> After Effects, with the shared tool (tools/ae_export). Run from projects/reel-20 with After Effects open:
#   python3 ae/make_manifest.py                      # bake ae/assets/, write ae/manifest.json + ae/build.jsx, build reel-20.aep
#   CHECK=1.2,3.5,5.8,8,12.6,14,19,22.6,24.2,26.9,28 python3 ae/make_manifest.py   # + test frames in ae/check/ (ae/compare.py)
#   NORUN=1 ...                                      # bundle only
# Source of truth (never retyped): work/build.py (cut pieces), work/face_track.json (crop), plan.json (segments,
# captions), work/words_cut.json (word times), ae/text_measure.json (every title measured from the rendered page by
# mg/panel/measure.html), mg/panel/index.html timings (through the measure), work/mix.py (cues and levels).
import os, sys, json, math, shutil, wave, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
os.chdir(PROJ); sys.path.insert(0, os.path.join(PROJ, "work")); sys.path.insert(0, os.path.join(PROJ, "../../tools/ae_export"))
import ae
import build as B          # PIECES (source in/out), FPS
import mix as MX           # CUES, BEDS, load, lowpass, rms_db
import compose as CP       # Captions (same grouping and layout as the video)
from PIL import ImageFont

A = os.path.join(HERE, "assets"); os.makedirs(A, exist_ok=True)
W, H = 1080, 1920
FPS = 30000 / 1001
P = json.load(open("plan.json")); DUR = P["duration"]
TALK = os.path.join(A, "talk_200s.mov"); OFF = 200.0          # H.264 copy of raw/sinek_vp9.mkv from 200 s (frame exact)
OFF_F = 5994   # asset frame = source frame - 5994; aim at the middle of each frame (+0.4): AE reads the clip at 29.97 and rounded
#               pieces a frame late when sampled exactly on the frame edge
if not os.path.exists(TALK):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "200", "-i", "raw/sinek_vp9.mkv", "-t", "145", "-c:v", "libx264",
                    "-crf", "10", "-g", "15", "-pix_fmt", "yuv420p", "-r", "30000/1001", "-c:a", "pcm_s16le", "-ar", "48000", TALK], check=True)
IS, ISI, INTER = "InstrumentSerif-Regular", "InstrumentSerif-Italic", {400: "Inter-Regular", 500: "Inter-Medium", 600: "Inter-SemiBold", 700: "Inter-Bold"}
rgb = lambda s: [int(v) / 255 for v in s[s.index("(") + 1:s.index(")")].split(",")[:3]]
def ease(t0, t1, v0, v1): return ae.keys(ae.ease_out(t0, t1, v0, v1), "bezier")
def smooth_keys(k): return ae.keys([[t, v, 0, 0] for t, v in k], "bezier")      # eased at both ends (smootherstep-like)

# ---------------------------------------------------------------- audio (same numbers as work/mix.py)
SR = MX.SR; N = int(DUR * SR)
voice = MX.load(os.path.join(PROJ, "work/audio/cut.wav")); v = np.zeros((N, 2), np.float32); v[:min(N, len(voice))] = voice[:N]
mono = v.mean(1); env = np.sqrt(np.convolve(mono ** 2, np.ones(SR // 100) / (SR // 100), "same")); talking = env > 10 ** (-2)
speech_db = MX.rms_db(mono[talking])
mm = MX.load(MX.MUSIC)[:N]; mm = np.pad(mm, ((0, N - len(mm)), (0, 0))); mus_db = MX.rms_db(mm.mean(1))
g_talk, g_gap = 10 ** ((speech_db - 18 - mus_db) / 20), 10 ** ((speech_db - 10 - mus_db) / 20)
tgt = np.where(talking, g_talk, g_gap).astype(np.float32); g = np.empty_like(tgt); cur = g_gap
at, rl = np.exp(-1 / (0.05 * SR)), np.exp(-1 / (0.35 * SR))
for i in range(N):
    k = at if tgt[i] < cur else rl; cur = k * cur + (1 - k) * tgt[i]; g[i] = cur
g *= np.clip((DUR - np.arange(N) / SR) / 0.6, 0, 1)
# the delivered mix was loudness-normalised (dynamic) to -14 LUFS; here one master gain takes the raw mix to -1 dBFS peak
w_ = wave.open(os.path.join(PROJ, "work/audio/mix.wav")); raw = np.frombuffer(w_.readframes(w_.getnframes()), np.int16)
MASTER = -1.0 - 20 * math.log10(np.abs(raw).max() / 32768)
tt = np.arange(0, N, SR // 100) / SR
music_db = [[t, 20 * math.log10(max(float(g[int(t * SR)]), 1e-5)) + MASTER] for t in tt]
def bake(name, x):
    p = os.path.join(A, name); w = wave.open(p, "w"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); return p
cues = []
for t, name, pk, db, lp in MX.CUES:
    s = MX.lowpass(MX.load(MX.SFX / f"{name}.wav"), lp)
    s *= 10 ** ((speech_db + db - MX.rms_db(s.mean(1)[np.abs(s.mean(1)) > 1e-3])) / 20)
    cues.append((t, pk, name, bake(f"sfx_{name}_{t:05.2f}.wav", s)))
beds = []
for t0, t1, name, db, lp in MX.BEDS:
    s = MX.lowpass(MX.load(MX.SFX / f"{name}.wav"), lp); L = int((t1 - t0) * SR); s = np.tile(s, (L // len(s) + 1, 1))[:L]
    ramp = np.minimum(1, np.minimum(np.arange(L), np.arange(L)[::-1]) / (0.4 * SR))[:, None]
    beds.append((t0, name, bake(f"bed_{name}.wav", s * ramp * 10 ** ((speech_db + db - MX.rms_db(s.mean(1))) / 20))))
shutil.copy(MX.MUSIC, os.path.join(A, "music_future_inspiration.wav"))

# ---------------------------------------------------------------- baked stills
for f in ("paper-light.png", "paper-dark.png"): shutil.copy(f"mg/panel/bg/{f}", os.path.join(A, f))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def vig(rx, ry, cx, cy, s0, amax):        # CSS radial-gradient(ellipse rx ry at cx cy, transparent s0, rgba(0,0,0,amax) 100%)
    r = np.sqrt(((xx - cx * W) / (rx * W)) ** 2 + ((yy - cy * H) / (ry * H)) ** 2)
    return np.clip((r - s0) / (1 - s0), 0, 1) * amax
ae.rgba_png(os.path.join(A, "vignette_typed.png"), vig(.75, .62, .5, .46, .45, .42))
ae.rgba_png(os.path.join(A, "vignette_soft.png"), vig(.80, .66, .5, .48, .55, .35))

# ---------------------------------------------------------------- text from the page measure
TM = json.load(open(os.path.join(HERE, "text_measure.json")))
SOFT = 0.6
def text_layer(it, t_off=0.0, out=None, name=None, shadow=True):
    """One measured text element, with the kit's soft entrance (fade, 26 px rise, blur to sharp, 97 -> 100 %)."""
    fam = it["family"].strip('"')
    font = (ISI if it["style"] == "italic" else IS) if fam == "Serif" else INTER[int(it["weight"])]
    txt = it["text"].upper() if it["upper"] else it["text"]
    caps = fam == "Serif" and it["upper"]
    sx = 95 if (caps and it["cls"].endswith("key")) else 100          # .caps over the A-roll run at scaleX(.95)
    centred = abs((it["left"] + it["right"]) / 2 - 540) < 3 and it["cls"].endswith(("key", "ink")) and fam == "Serif" \
              or (fam == "Serif" and it["anim"] == "type") or it["text"].startswith("Simon")
    x = (it["left"] + it["right"]) / 2 if centred else it["left"]
    base = it["base"]; tin = (it["tin"] if it["tin"] is not None else it["start"]) - t_off
    dur = it["dur"] or SOFT
    L = dict(type="text", text=txt, font=font, size=it["size"], fill=rgb(it["color"]), justify="center" if centred else "left",
             tracking=-20 if (fam == "Inter" and it["size"] == 75) else (-10 if fam == "Inter" else 0),
             name=name or f"{txt}", **{"in": max(0.0, it["start"] - t_off)}, out=out if out is not None else it["end"] - t_off)
    L["keys"] = dict(opacity=ae.keys([[tin, 0], [tin + dur / 1.4, 100]]),
                     position=ease(tin, tin + dur, [x, base + 26], [x, base]),
                     scale=ease(tin, tin + dur, [sx * .97, 97], [sx, 100]))
    fx = [ae.effect("ADBE Gaussian Blur 2", "Soft entrance blur", {}, {"Blurriness": ease(tin, tin + dur, 8, 0)})]
    if it["glow"]:
        fx += [ae.drop_shadow([242 / 255, 240 / 255, 102 / 255], .9, 6, name="Glow 6 px"),
               ae.drop_shadow([242 / 255, 240 / 255, 102 / 255], .55, 26, name="Glow 26 px"),
               ae.drop_shadow([242 / 255, 200 / 255, 60 / 255], .35, 60, name="Glow 60 px")]
    elif shadow:
        fx += [ae.drop_shadow([0, 0, 0], .72, 50, name="Soft shadow (reads over his light shirt)")]
    L["effects"] = fx
    return L

def scene_items(i): return [it for it in TM if it["scene"] == i]

# ---------------------------------------------------------------- manifest
m = ae.manifest("reel-20.aep", open_comp="main")
PIECES_F = [(round(a * FPS), round(b * FPS)) for a, b in B.PIECES]
track = {int(k): v for k, v in json.load(open("work/face_track.json"))["track"].items()}

# 1. the talking head, crop following his face (anchor keys), one layer per cut piece
T = ae.comp("talk", "Talk (9:16 crop of the TEDx talk)", W, H, FPS, DUR, folder="Precomps")
e = 0
for i, (a, b) in enumerate(PIECES_F):
    ei, eo = e / FPS, (e + b - a) / FPS
    ks = []
    for n in list(range(a, b, 6)) + [b - 1]:
        x0 = float(np.clip(track.get(n, 392) - 135, 0, 654 - 270))
        ks.append([(e + n - a) / FPS, [x0 + 135, 240]])
    lab = ["If Apple were like everyone else,", "a marketing message...", "We make great computers.", "They're beautifully designed... Meh.",
           "Here's how Apple actually communicates.", "Everything we do... thinking differently.", "We just happen to make great computers...",
           "People don't buy what you do... (5:37 take)"][i]
    L = ae.clip(TALK, (a - OFF_F + 0.4) / FPS, ei, eo, position=[W / 2, H / 2], scale=[400, 400], audio_db=MASTER, fade_in=0.008, fade_out=0.008,
                name=f"Talk piece {i + 1} {ei:.2f}-{eo:.2f}  \"{lab}\"",
                effects=[ae.effect("ADBE Unsharp Mask2", "Sharpen (as the video)", {"Amount": 35, "Radius": 1.4})])
    L.setdefault("keys", {})["anchor"] = ae.keys(ks)
    T["layers"].append(L); e += b - a
last = PIECES_F[-1]
T["layers"].append(ae.hold(TALK, (last[1] - 1 - OFF_F + 0.4) / FPS, e / FPS, DUR, name="Last frame hold (under the fade)",
                           transform=dict(anchor=[float(np.clip(track.get(last[1] - 1, 392) - 135, 0, 384)) + 135, 240],
                                          position=[W / 2, H / 2], scale=[400, 400])))
m["comps"].append(T)

# 2. paper scenes as precomps
def paper(dark=False): return ae.image(os.path.join(A, "paper-dark.png" if dark else "paper-light.png"), name="Dark paper" if dark else "Light paper")

S2 = ae.comp("s2", "Scene 2  photo card (2.40-4.70)", W, H, FPS, 2.30, folder="Scenes (precomps)")
card = ae.precomp("talk", "His talk in the photo card", start=-2.40, audio=False,
                  transform=dict(anchor=[540, 667.2]),
                  keys=dict(position=smooth_keys([[0, [540, 714.1]], [0.55, [540, 818]]]),
                            scale=smooth_keys([[0, [104.46, 104.46]], [0.55, [72.04, 72.04]]])),
                  masks=[dict(points=[[0, 92.5], [1080, 92.5], [1080, 1241.9], [0, 1241.9]], name="Card shape (778 x 828)")])
s2t = [text_layer(it, 2.40, shadow=False) for it in scene_items(1)]
for L, it in zip(s2t, scene_items(1)):        # system Inter sets a bit wider than the web font: end "how leaders" at the
    if it["text"] == "how leaders":           # space before "inspire" (right-justified) so the two words never touch
        L["justify"] = "right"; xr = it["right"] - ImageFont.truetype("mg/panel/fonts/Inter-Variable.ttf", 75).getlength(" ")
        for k in L["keys"]["position"]["k"]: k[1][0] = xr
S2["layers"] += [paper(), card] + s2t
m["comps"].append(S2)

S3 = ae.comp("s3", "Scene 3  typed ad (4.70-6.30)", W, H, FPS, 1.60, folder="Scenes (precomps)")
S3["layers"].append(paper())
fnt = ImageFont.truetype("mg/panel/fonts/InstrumentSerif-Regular.ttf", 168)
for it in scene_items(2):                                   # one layer per letter, each appears on its typing beat
    txt = it["text"].upper(); x0 = (it["left"] + it["right"]) / 2 - fnt.getlength(txt) / 2
    for k, ch in enumerate(txt):
        if ch == " ": continue
        t = it["tin"] - 4.70 + k * 0.03
        S3["layers"].append(dict(type="text", text=ch, font=IS, size=168, fill=rgb(it["color"]), justify="left",
                                 name=f"Typed {txt} letter {k + 1} {ch}", **{"in": max(0.0, t)}, out=1.60,
                                 transform=dict(position=[x0 + fnt.getlength(txt[:k]), it["base"]])))
S3["layers"].append(ae.image(os.path.join(A, "vignette_typed.png"), name="Vignette"))
m["comps"].append(S3)

S7 = ae.comp("s7", "Scene 7  glow title (12.95-15.20)", W, H, FPS, 2.25, folder="Scenes (precomps)")
S7["layers"] += [paper(dark=True)] + [text_layer(it, 12.95) for it in scene_items(4)]
m["comps"].append(S7)

S9 = ae.comp("s9", "Scene 9  status quo (17.25-20.35)", W, H, FPS, 3.10, folder="Scenes (precomps)")
sq = 1920 / 1672 * 100
S9["layers"] += [
    ae.image(os.path.abspath("assets/codex/statusquo.png"), name="Status quo (Codex image)",
             keys=dict(scale=smooth_keys([[0, [sq, sq]], [3.10, [sq * 1.12, sq * 1.12]]]),
                       position=smooth_keys([[0, [540, 960]], [3.10, [540, 1000]]]))),
    ae.image(os.path.join(A, "vignette_soft.png"), name="Vignette (soft)"),
    ae.adjustment("Grunge (grain + faded blacks)", [
        ae.effect("ADBE Noise", "Film grain", {"Amount of Noise": 7}),
        ae.effect("ADBE Pro Levels2", "Faded blacks", {"Output Black": 20 / 255, "Output White": 0.978})])]
m["comps"].append(S9)

# 3. main comp
M = ae.comp("main", "MAIN reel-20 (Start with why)", W, H, FPS, DUR)
M["layers"].append(ae.precomp("talk", "Talk (9:16 crop)"))
seg = P["segments"]
M["layers"] += [ae.precomp("s2", S2["name"], start=2.40), ae.precomp("s3", S3["name"], start=4.70),
                ae.precomp("s7", S7["name"], start=12.95), ae.precomp("s9", S9["name"], start=17.25)]
for g_ in seg:
    if g_.get("src"):
        M["layers"].append(ae.clip(os.path.abspath(g_["src"]), g_["src_start"], g_["start"], g_["end"], audio=False,
                                   name=("iPhone stock clip" if "1710799570" in g_["src"] else "MacBook opening stock clip")
                                   + f" {g_['start']:.2f}-{g_['end']:.2f}"))
for i in (0, 3, 6, 7, 8, 9):                                  # titles over the footage
    for it in scene_items(i):
        M["layers"].append(text_layer(it, 0.0, name=f"Title: {it['text'].upper() if it['upper'] else it['text']}"))

# captions: one text layer per word, same grouping, layout and fade as work/compose.py (reveal mode)
S_ = CP.merge(json.load(open(CP.KIT / "style.json")), P["style"]); cc = S_["caption"]
words = json.load(open(P["words"]))
caps = CP.Captions(words, [], cc, S_["fonts"], cuts=[x["start"] for x in seg])
f42 = ImageFont.truetype(str(CP.FONT_DIR / S_["fonts"]["caption"]), cc["size"]); f42.set_variation_by_name("Bold")
track_px = cc.get("tracking", 0) * f42.size; asc = f42.getmetrics()[0]; hold = cc.get("hold", 0.6)
for gi, grp in enumerate(caps.groups):
    text = " ".join(w_["w"] for w_ in grp); widths = [f42.getlength(ch) + track_px for ch in text]; box = f42.getbbox(text)
    iw = int(sum(widths) - track_px) + 24 + 24; ih = box[3] - box[1] + 54
    g0 = grp[0]["s"] - 0.02; nxt = caps.groups[gi + 1][0]["s"] if gi + 1 < len(caps.groups) else 1e9
    g1 = min(nxt, grp[-1]["e"] + hold, DUR)
    for sg in seg:
        cy = sg.get("caption_y", S_["layouts"][sg["layout"]].get("caption_y"))
        a_, b_ = max(g0, sg["start"]), min(g1, sg["end"])
        if cy is None or not sg.get("captions", True) or b_ <= a_: continue
        x0, y0 = int(W / 2 - iw / 2), int(cy - ih / 2); base = y0 + 24 - box[1] + asc; x = x0 + 24.0
        dark = bool(sg.get("caption_dark")); col = [27 / 255, 26 / 255, 26 / 255] if dark else [247 / 255, 249 / 255, 251 / 255]
        for w_ in grp:
            t = w_["s"] - 0.03
            L = dict(type="text", text=w_["w"], font="Inter-Bold", size=cc["size"], fill=col, justify="left",
                     tracking=round(cc.get("tracking", 0) * 1000), name=f"Caption: {w_['w']}  ({text})",
                     **{"in": a_}, out=b_, transform=dict(position=[x, base]),
                     keys=dict(opacity=ae.keys([[t, 0, 0, 0], [t + cc.get("reveal_fade", .16), 100, 0, 0]], "bezier")))
            if not dark: L["effects"] = [ae.drop_shadow([0, 0, 0], .85, 8, distance=3, name="Soft drop shadow")]
            M["layers"].append(L)
            x += sum(f42.getlength(ch) + track_px for ch in w_["w"] + " ")

M["layers"].append(ae.solid("Fade to black", keys=dict(opacity=ae.keys([[P["fade_out"][0], 0], [P["fade_out"][1], 100]]))))
# audio
M["layers"].append(ae.audio(os.path.join(A, "music_future_inspiration.wav"), name="Music: Future Inspiration (Soundrider/Dope, CC BY 3.0), ducked",
                            db_keys=ae.thin_db([x[0] for x in music_db], [x[1] for x in music_db])))
for t, pk, name, f in cues:
    M["layers"].append(ae.audio(f, start=t - pk, db=MASTER, name=f"SFX {name} @ {t:.2f}s"))
for t0, name, f in beds:
    M["layers"].append(ae.audio(f, start=t0, db=MASTER, name=f"Ambience {name} {t0:.2f}s"))
M["markers"] = [[grp[0]["s"], " ".join(w_["w"] for w_ in grp)] for grp in caps.groups]
m["comps"].append(M)

m["check"] = dict(times=[float(x) for x in os.environ.get("CHECK", "").split(",") if x], comps=["main"])
print(f"master gain {MASTER:+.1f} dB, layers in main: {len(M['layers'])}")
print(ae.write_bundle(m, HERE))
if not os.environ.get("NORUN"): print(ae.run(HERE))
