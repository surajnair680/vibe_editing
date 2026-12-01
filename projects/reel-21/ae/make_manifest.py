# reel-21 -> After Effects, with the shared tool (tools/ae_export). Run from projects/reel-21 with After Effects open:
#   python3 ae/make_manifest.py                       # bake ae/assets/, write ae/manifest.json + ae/build.jsx, build reel-21.aep
#   CHECK=3.9,10.6,16.9,22.6,27.6,30.6 python3 ae/make_manifest.py   # + test frames in ae/check/ (ae/compare.py)
#   NORUN=1 ...                                       # bundle only
# Source of truth (never retyped): work/make_cut.py (pieces, crop), work/text_scene.py (every word: text, font, size,
# colour, position, timing, entrance kind) through work/text_fx.py (the exact motion maths, sampled per frame),
# work/music_mix.py + work/audio/mix_D.json (music window and ducking), work/sfx_mix.py (cues, levels, pan).
import os, sys, json, math, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
os.chdir(PROJ); sys.path.insert(0, os.path.join(PROJ, "work")); sys.path.insert(0, os.path.join(PROJ, "../../tools/ae_export"))
import ae
import text_fx as TF

# --- record what each text element was made from (text_scene builds them at import) ----------------------------
_w_init, _l_init = TF.Word.__init__, TF.Letters.__init__
def _w(self, text, fname, size, color, x, y, t_in, t_out, kind="rise", side=-1, alpha=1.0, tracking=0.0, stroke=0,
       shadow=False, t_settle_extra=0.0):
    self.src = dict(text=text, fname=fname, size=size, color=color, tracking=tracking, stroke=stroke, shadow=shadow)
    _w_init(self, text, fname, size, color, x, y, t_in, t_out, kind, side, alpha, tracking, stroke, shadow)
def _l(self, text, fname, size, color, cx, y, t_in, t_out, tracking=0.0, stagger=1, n=4):
    self.src = dict(text=text, fname=fname, size=size, color=color, tracking=tracking, cx=cx)
    _l_init(self, text, fname, size, color, cx, y, t_in, t_out, tracking, stagger, n)
TF.Word.__init__, TF.Letters.__init__ = _w, _l
import text_scene as TS
import make_cut as MC

A = os.path.join(HERE, "assets")
W, H = 1080, 1920
FPS = 24000 / 1001
F = 1 / FPS
NF = 756                                     # frames in the delivered video (31.531 s)
DUR = NF / FPS
PS = {"medium": "HelveticaNeue-Medium", "light": "HelveticaNeue-Light", "light_it": "HelveticaNeue-LightItalic",
      "anton": "Anton-Regular"}
BLUR_K = 1.0                                 # AE Gaussian Blur "Blurriness" per pixel of the code's sigma (fit on frames)
col = lambda c: [v / 255 for v in c]

# --- footage: 3 pieces from the H.264 copy, fixed 9:16 crop --------------------------------------------------------
TALK = os.path.join(A, "huberman_4330.mov"); OFF_F = 103816          # asset frame 0 = source frame 103816
TALK_C = os.path.join(A, "huberman_4405.mov"); OFF_C = 105614        # piece C gets its own copy: After Effects reads
# the clips at a rounded 23.98 fps, so 1,860 frames into one long copy piece C came out a frame ahead (aerender check)
m = ae.manifest(os.path.join(HERE, "reel-21.aep"), open_comp="main")
M = ae.comp("main", "MAIN reel-21 (Huberman: behavior first)", W, H, FPS, DUR)
crop = dict(anchor=[MC.X0 + MC.CW / 2, 540], position=[W / 2, H / 2], scale=[100 * W / MC.CW] * 2)
edit = 0.0
labels = ["A", "B", "C"]
for i, (a, b, _) in enumerate(MC.PIECES):
    fa, fb = round(a * FPS), round(b * FPS)
    n = fb - fa
    talk, off = (TALK_C, OFF_C) if i == 2 else (TALK, OFF_F)
    # After Effects drops the fraction of a layer's start frame (rounds toward zero): aim 0.4 frame past the whole
    # frame in the direction away from zero, so it lands on it either way (reel-20's +0.4 only works below 0).
    S = round(edit * FPS) - (fa - off)
    start_f = S + 0.4 if S >= 0 else S - 0.4
    src_in = (round(edit * FPS) - start_f) / FPS
    e0, e1 = round(edit * FPS) / FPS, (round(edit * FPS) + n) / FPS
    M["layers"].append(ae.clip(talk, src_in, e0, e1, audio=False, name=f"Clip {labels[i]}: source {a:.2f}-{b:.2f} "
                               f"(reel {e0:.2f}-{e1:.2f}), 9:16 crop", **crop))
    edit = e1
last_src = (round(MC.PIECES[-1][1] * FPS) - 1 - OFF_C + 0.4) / FPS
M["layers"].append(dict(ae.hold(TALK_C, last_src, edit, DUR,   # starts exactly where clip C ends (TS.END left 1 black frame)
                        name="Last frame held for the fade", **crop)))


# --- text: one layer per word (letters: one per letter), keys sampled from the code's own motion -------------------
def frames_between(a, b):
    return [k * F for k in range(int(math.floor(a * FPS)), int(math.ceil(b * FPS)) + 1)]


def word_layer(e):
    s = e.src
    tin, tout = e.t_in, e.t_out
    ent = e.k["n"] * F
    # sample every frame of the entrance and of the exit, the two ends of the hold (drift is linear there)
    ts = frames_between(tin, min(tin + ent, tout)) + [tout - e.n_out * F] + frames_between(tout - e.n_out * F, tout)
    ts = sorted(set(round(t, 5) for t in ts if tin - 1e-6 <= t <= tout + 1e-6))
    pos, opa, blr = [], [], []
    for t in ts:
        st = e.state(min(max(t, tin), tout))
        op, bl, sc, dx, dy = st if st else (0, 0, 1, 0, 0)
        pos.append([t, [e.x + dx, e.y + dy]]); opa.append([t, 100 * op]); blr.append([t, BLUR_K * bl])
    L = dict(type="text", text=s["text"], font=PS[s["fname"]], size=s["size"],
             fill=None if s["stroke"] else col(s["color"]), justify="left", tracking=round(s["tracking"] * 1000),
             name=("Outline copy: " if s["stroke"] else "") + s["text"] + f"  ({e.kind} {tin:.2f}-{tout:.2f})",
             **{"in": max(0.0, tin - F)}, out=min(DUR, tout + F),
             keys=dict(position=ae.keys(pos), opacity=ae.keys(opa)))
    if s["stroke"]:
        L["stroke"] = dict(color=col(s["color"]), width=s["stroke"], over=True)
    fx = [ae.effect("ADBE Gaussian Blur 2", "Blur in / out", {"Repeat Edge Pixels": 0}, {"Blurriness": ae.keys(blr)})]
    if s["shadow"]:
        fx.append(ae.drop_shadow([0, 0, 0], 0.75, s["size"] * 0.18 * 2.0, name="Soft dark glow"))
    L["effects"] = fx
    return L


def letter_layers(e):
    s = e.src
    out = []
    for i, (img, ax, ay, x, t0) in enumerate(e.parts):
        ch = s["text"][i]
        cw = TF.text_width(ch, s["fname"], s["size"])
        cx = x + cw / 2
        ts = sorted(set(round(t, 5) for t in frames_between(t0, t0 + e.n * F) + [e.t_out - 3 * F]
                        + frames_between(e.t_out - 3 * F, e.t_out)))
        sca, pos, opa, blr = [], [], [], []
        for t in ts:
            u = TF.ease((t - t0) / (e.n * F), 2.2)
            sx, sy = 0.35 + 0.65 * u, 1.35 - 0.35 * u
            op = min(1.0, max(0.0, (t - t0) / (2 * F) + 0.15))
            bl = (1 - u) * 0.12 * e.h
            vo = (t - (e.t_out - 3 * F)) / (3 * F)
            if vo > 0:
                op *= 1 - min(vo, 1); bl += min(vo, 1) * 0.2 * e.h
            drift = -0.12 * e.h * (t - e.t_in)
            sca.append([t, [100 * sx, 100 * sy]]); pos.append([t, [cx, e.y + drift]])
            opa.append([t, 100 * op]); blr.append([t, BLUR_K * bl])
        L = dict(type="text", text=ch, font=PS[s["fname"]], size=s["size"], fill=col(s["color"]), justify="center",
                 name=f"{s['text']} letter {i + 1} '{ch}'", **{"in": max(0.0, t0 - F)}, out=e.t_out + F,
                 keys=dict(position=ae.keys(pos), scale=ae.keys(sca), opacity=ae.keys(opa)),
                 effects=[ae.effect("ADBE Gaussian Blur 2", "Blur in / out", {"Repeat Edge Pixels": 0},
                                    {"Blurriness": ae.keys(blr)})])
        out.append(L)
    return out


for e in TS.els:
    if isinstance(e, TF.Letters):
        M["layers"] += letter_layers(e)
    else:
        M["layers"].append(word_layer(e))

M["layers"].append(ae.solid("Fade to black", keys=dict(opacity=ae.keys([[TS.END + TS.TAIL - TS.FADE, 0], [TS.END + TS.TAIL, 100]]))))  # same fade as text_scene.py

# --- audio: voice (the cut's own WAV), music with ducking keys, each SFX baked with its level and pan ------------
SR = 48000
import music_mix as MM
voice = MM.read("work/audio/cut.wav")[:, 0]
voice = np.concatenate([voice, np.zeros(max(0, int(MM.REEL * SR) - len(voice)))])[:int(MM.REEL * SR)]
D = json.load(open("work/audio/mix_D.json"))
track = D["track"]; start = D["window_start_s_float"]
mus = MM.read(track); seg = mus[int(start * SR):int(start * SR) + int(MM.REEL * SR)]
vwin = SR // 100
ve = MM.env(voice, vwin); vdb = 20 * np.log10(ve + 1e-9); speaking = vdb > (np.percentile(vdb, 95) - 25)
v_rms = np.sqrt(np.mean(ve[speaking] ** 2)); m_rms = np.sqrt(np.mean(MM.env(seg, vwin) ** 2)); base = v_rms / (m_rms + 1e-12)
target = np.where(speaking, 10 ** (-18 / 20), 10 ** (-11 / 20)); g = np.empty_like(target); g[0] = target[0]
a_dn, a_up = np.exp(-0.01 / 0.08), np.exp(-0.01 / 0.40)
for i in range(1, len(target)):
    a = a_dn if target[i] < g[i - 1] else a_up
    g[i] = a * g[i - 1] + (1 - a) * target[i]
tt = np.arange(len(g)) * 0.01
fade = np.clip(tt / 0.3, 0, 1) * np.clip((MM.REEL - tt) / 0.45, 0, 1)
db = 20 * np.log10(np.maximum(g * base * fade, 1e-5))
# the approved mix read the mono voice as stereo through ffmpeg, which puts each side at 0.7071 (-3.01 dB);
# After Effects plays a mono layer at full level on both sides, so the layer sits at -3.01 dB to match
M["layers"].append(ae.audio(os.path.abspath("work/audio/cut.wav"), 0.0, db=-3.01, name="Voice: Dr. Andrew Huberman (cut)"))
M["layers"].append(ae.audio(os.path.abspath(track), -start, db_keys=ae.thin_db(tt, db),
                            name=f"Music: A Moment Forever (Adobe Stock 2186270898) from {start:.1f}s, ducked under the voice"))

src = open("work/sfx_mix.py").read()
CUES = eval(src[src.index("CUES = [") + 7: src.index("]\n\n\ndef read") + 1], {"F": F})


def rms_active(x):                       # identical to work/sfx_mix.py
    mm = np.abs(x).mean(1); n_ = len(mm) // vwin
    ee = np.sqrt((mm[:n_ * vwin].reshape(n_, vwin) ** 2).mean(1)); edb = 20 * np.log10(ee + 1e-9)
    return np.sqrt(np.mean(ee[edb > edb.max() - 20] ** 2))


v_ref = rms_active(MM.read("work/audio/cut.wav"))
for name, t_peak, lvl, pan, note in CUES:
    s = MM.read(f"assets/sfx/openverse/{name}.wav")
    e = np.abs(s).mean(1); pk = int(np.argmax(np.convolve(e, np.ones(240) / 240, "same")))
    s = s * (v_ref * 10 ** (lvl / 20) / (rms_active(s) + 1e-12))
    s[:, 0] *= np.sqrt(0.5 * (1 - pan)) * np.sqrt(2); s[:, 1] *= np.sqrt(0.5 * (1 + pan)) * np.sqrt(2)
    p = os.path.join(A, f"sfx_{name}_{t_peak:05.2f}.wav")
    with wave.open(p, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes())
    M["layers"].append(ae.audio(p, t_peak - pk / SR, db=0.0, name=f"SFX {name} @ {t_peak:.2f}s: {note}"))

words = json.load(open("work/cut_words.json"))
lines = [(0.42, "It's incredible, because if you think about..."), (4.96, "the way to control our nervous system"),
         (9.42, "is to run that backwards"), (11.41, "Behavior, thoughts."), (12.55, "So if you change your behavior..."),
         (17.32, "And everyone tries to come at it from the other end."), (19.91, "It's absolutely foolish..."),
         (23.75, "...by changing our thoughts first."), (26.35, "It's behavior first."), (28.41, "Thoughts, feelings and perceptions follow.")]
M["markers"] = [[t, s] for t, s in lines]
m["comps"].append(M)
m["check"] = dict(times=[float(x) for x in os.environ.get("CHECK", "").split(",") if x], comps=["main"])
print(f"layers in main: {len(M['layers'])}")
print(ae.write_bundle(m, HERE))
if not os.environ.get("NORUN"):
    print(ae.run(HERE))
