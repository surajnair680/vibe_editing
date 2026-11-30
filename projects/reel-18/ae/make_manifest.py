# reel-18 -> After Effects, with the shared tool (tools/ae_export). Run from projects/reel-18:
#   python3 ae/make_manifest.py            # bake stills, write ae/manifest.json + ae/build.jsx, build in After Effects
#   CHECK=0.5,21,41.5 python3 ae/make_manifest.py   # also save test frames to ae/check/ (compare with ae/compare.py)
#   NORUN=1 ...                            # write the bundle only (e.g. on a machine without After Effects)
# Reads the same data as the Python compositor: work/cuts.py, style.py, showcase.py and the mix2.py numbers.
import os, sys, shutil, math, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
os.chdir(PROJ); sys.path.insert(0, os.path.join(PROJ, "work")); sys.path.insert(0, os.path.join(PROJ, "../../tools/ae_export"))
import ae
import style as S, showcase as SC
from cuts import PIECES, CROP_W, CROP_X

A = os.path.join(HERE, "assets"); os.makedirs(A, exist_ok=True)
W, H, FPS, TOTAL, VEND = S.W, S.H, S.FPS, S.TOTAL, S.VOICE_END
SRC = os.path.realpath("raw/source.mp4")

# ---------------------------------------------------------------- baked stills (looks that only exist in code)
cards_png = []
for i, (t0, t1, kind, img, texts) in enumerate(S.CARDS):
    p = f"{A}/card{i + 1}_{img}.png"; cv2.imwrite(p, S.card_base(kind, img)); cards_png.append(p)
ae.rgba_png(f"{A}/vignette.png", 1 - S.VIGNETTE[..., 0])
ae.rgba_png(f"{A}/lower_shade.png", np.repeat(1 - S.LOWER[:, 0, :], W, axis=1))
cv2.imwrite(f"{A}/paper.png", SC.PAPER)
ae.rgba_png(f"{A}/shadow_after.png", SC.SH_A[..., 0]); ae.rgba_png(f"{A}/shadow_before.png", SC.SH_B[..., 0])
HALF = 0.10 / (math.hypot(0.6, 0.4) / 1800)                       # gold-card light sweep band (style.draw_card)
bw = int(2 * HALF) + 4
ae.rgba_png(f"{A}/sweep_band.png", np.repeat(np.clip(1 - np.abs(np.arange(bw) - bw / 2 + 0.5) / HALF, 0, 1)[None, :], 4200, 0), (255, 255, 255))
NX, NY, K = 0.6 / math.hypot(0.6, 0.4), 0.4 / math.hypot(0.6, 0.4), 1800 / math.hypot(0.6, 0.4)

# ---------------------------------------------------------------- audio levels (same maths as work/mix2.py)
SR = 48000; N = int(round(TOTAL * SR))
def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768
def rms_db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
voice = np.zeros((N, 2), np.float32); v = load("work/audio/cut.wav"); voice[:len(v)] = v[:N]
music = load("work/audio/openverse/echoes-b8a255.wav")[:N]; music = np.pad(music, ((0, N - len(music)), (0, 0)))
hop = SR // 100
env = np.array([rms_db(voice[i:i + hop]) for i in range(0, N, hop)])
act = (env > -40).astype(np.float32); sm = np.zeros_like(act); g = 0.0
for i, a in enumerate(act): g = g + (a - g) * (0.35 if a > g else 0.04); sm[i] = g
gain_db = (rms_db(voice[np.repeat(act, hop)[:N] > 0]) - 10.0 - rms_db(music[:int(63 * SR)])) + (1 - sm) * 4.0
SFXL = [(3.90, "whoosh-02.wav", -14, 0.05), (9.95, "whoosh-01.wav", -12, 0.07), (17.55, "whoosh-03.wav", -12, 0.06),
        (24.16, "whoosh-01.wav", -13, 0.07), (35.15, "whoosh-02.wav", -15, 0.05), (44.40, "whoosh-03.wav", -13, 0.06),
        (62.50, "hit-01.wav", -9, 0.75)]
sfx = np.zeros((N, 2), np.float32)
for t, f, db, pk in SFXL:
    x = load("assets/sfx/openverse/" + f) * 10 ** (db / 20); i = int(round((t - pk) * SR)); j = min(N, i + len(x))
    sfx[max(i, 0):j] += x[max(0, -i):j - i]
gain = np.repeat(10 ** (gain_db / 20), hop)[:N] * np.clip((TOTAL - np.arange(N) / SR) / 2.5, 0, 1)
mix = (voice + music * gain[:, None] + sfx) * np.clip((TOTAL - np.arange(N) / SR) / S.TAIL, 0, 1)[:, None]
MASTER = 20 * math.log10(min(1.0, 0.89 / np.abs(mix).max()))
tt = np.arange(len(gain_db)) / 100
mus_db = gain_db + 20 * np.log10(np.maximum(np.clip((TOTAL - tt) / 2.5, 0, 1) * np.clip((TOTAL - tt) / S.TAIL, 0, 1), 1e-5)) + MASTER
shutil.copy("work/audio/openverse/echoes-b8a255.wav", f"{A}/music_echoes.wav")

# ---------------------------------------------------------------- text styles
PS = {S.F_GOLD: "BodoniSvtyTwoITCTT-BookIta", S.F_SERIF_BOLD: "BodoniSvtyTwoITCTT-Bold",
      S.F_SANS: "HelveticaNeue-Medium", S.F_SANS_B: "HelveticaNeue-Bold"}
GOLD = [c / 255 for c in S.GOLD_TOP]; GOLD2 = [c / 255 for c in S.GOLD_BOT]; BROWN = [c / 255 for c in S.BROWN]
def style_kw(st, top, bot):
    if st in ("key", "gold"):     # gold: stroke 3 px out (6 centred, fill over), gradient, warm glow, dark shadow
        return dict(fill=GOLD, stroke=dict(color=GOLD, width=6, over=False),
                    effects=ae.gradient_fill(top, bot, GOLD, GOLD2, "Gold gradient") +
                    [ae.drop_shadow([240 / 255, 175 / 255, 85 / 255], 0.40, 40, name="Warm glow"),
                     ae.drop_shadow([20 / 255, 10 / 255, 4 / 255], 0.75, 22.5, distance=5, name="Dark shadow")])
    if st in ("serif", "card_small"): return dict(fill=BROWN)
    return dict(fill=[1, 1, 1], effects=[ae.drop_shadow([0, 0, 0], 0.55, 15, name="Soft shadow")])

def block_words(items, t_end, cx, cy, align="center", left=80, gap=8, out=True, lo=None, t_off=0.0, comp_end=None):
    """Same geometry and timing as style.draw_block: one ae.word per spoken word."""
    lays = [S.layout(st, tx) for (_, st, tx) in items]
    y = cy - (sum(h for _, h in lays) + gap * (len(lays) - 1)) / 2
    wts = [[max(lo, x) if lo is not None else x for x in ts] for ts in S.word_times(items, t_end)]
    res = []
    for (ta, st, tx), (words, h), times in zip(items, lays, wts):
        size = S.SIZE[st]; fnt = S.font(S.STYLE_FONT[st], size); asc = fnt.getmetrics()[0]
        lh_s = int(size * (1.02 if st in ("key", "gold", "serif") else 1.18)); pad = 40
        for (wd, wx, lw, ly), tw in zip(words, times):
            x = (left + wx) if align == "left" else (cx - lw / 2 + wx)
            cyw = y + ly + size * S.LINE.get(st, 1.12) / 2
            wl = fnt.getlength(wd); sw, sh = int(wl) + 2 * pad, lh_s + 2 * pad + int(size * 0.3)
            x0, y0 = int(round(x - sw / 2)), int(round(cyw - sh / 2))
            tx0 = pad if st in ("serif", "card_small") else (sw - wl) / 2
            res.append(ae.word(wd, PS[S.STYLE_FONT[st]], size, x=x0 + tx0, base=y0 + pad + asc, tin=tw - t_off,
                               tend=(t_end - t_off) if out else None, comp_end=comp_end, name=f"{wd}  ({st})",
                               slide_in=(S.IN_DUR, S.IN_DX), slide_out=(S.OUT_DUR, S.OUT_DX),
                               **style_kw(st, -(pad + asc), sh - pad - asc)))
        y += h + gap
    return res

# ---------------------------------------------------------------- manifest
m = ae.manifest("reel-18.aep", open_comp="showcase")
EDL = []; t = 0.0
for n, s, e in PIECES: EDL.append((n, s, e, t)); t += e - s

# card precomps
for i, (t0, t1, kind, img, texts) in enumerate(S.CARDS):
    dur = t1 - t0; c = ae.comp(f"card{i + 1}", f"Card {i + 1} {kind} {img}", W, H, FPS, dur, folder="Cards (precomps)")
    c["layers"] += [ae.image(os.path.abspath(f"assets/codex/{img}.png"), name="Original Codex image (off, for reference)", enabled=False),
                    ae.image(cards_png[i], name=f"Background ({kind})", keys=dict(scale=ae.keys([[0, [100, 100]], [dur, [105, 105]]])))]
    if kind == "goldcard":
        c["layers"].append(ae.image(f"{A}/sweep_band.png", name="Light sweep", blend="add",
                                    transform=dict(opacity=22, rotation=math.degrees(math.atan2(0.4, 0.6))),
                                    keys=dict(position=ae.keys([[0, [NX * -0.3 * K, NY * -0.3 * K]], [dur, [NX * 1.3 * K, NY * 1.3 * K]]]))))
        c["layers"] += block_words(texts, t1, 0, 360, align="left", left=80, gap=14, lo=t0, t_off=t0)
    else:
        c["layers"] += block_words(texts, t1, W / 2, (960 if img == "halftone_gym" else 470) if kind == "halftone" else 700,
                                   gap=10, lo=t0, t_off=t0)
    m["comps"].append(c)

# AFTER
A_ = ae.comp("after", "AFTER (reel-18)", W, H, FPS, TOTAL)
bounds = sorted({a for a, b, z in S.ZOOM} | {b for a, b, z in S.ZOOM})
for n, s, e, ei in EDL:
    ee = ei + (e - s); cuts = [ei] + [b for b in bounds if ei < b < ee] + [ee]
    for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
        z = S.zoom_at((a + b) / 2); cw, ch = CROP_W / z, 1080 / z
        A_["layers"].append(ae.clip(SRC, s + (a - ei), a, b, anchor=[CROP_X[n] + CROP_W / 2, 540 - (1080 - ch) * 0.18],
                                    position=[W / 2, H / 2], scale=[W / cw * 100, H / ch * 100], audio_db=MASTER,
                                    fade_in=0.012 if k == 0 else 0, fade_out=0.012 if k == len(cuts) - 2 else 0,
                                    name=f"Clip {n} {a:.2f}-{b:.2f}" + (f" punch-in {z:.2f}" if z != 1 else "")))
last = A_["layers"][-1]
A_["layers"].append(ae.hold(SRC, PIECES[-1][2] - 1 / FPS, VEND, TOTAL, name="Clip last frame hold (fades to black)",
                            transform=dict(last["transform"])))
A_["layers"].append(ae.adjustment("Grade (warm look)", [
    ae.effect("ADBE Brightness & Contrast 2", "Contrast (S curve)", {"Contrast": 22}),
    ae.effect("ADBE Pro Levels2", "Warm channels", {"Input Black": 0.012, "Red Output Black": 0.02, "Red Input White": 0.98 / 1.03,
                                                    "Green Output Black": 0.008, "Blue Input Black": 0.01 / 0.87, "Blue Output White": 0.86})]))
A_["layers"] += [ae.image(f"{A}/vignette.png", name="Vignette"), ae.image(f"{A}/lower_shade.png", name="Lower third shade (behind captions)")]
for c0, c1, items in S._windows():
    A_["layers"] += block_words(items, c1, W / 2, S.CAP_Y, gap=4, out=c1 < TOTAL - 0.01, lo=c0, comp_end=TOTAL)
for i, (t0, t1, kind, img, texts) in enumerate(S.CARDS):
    A_["layers"].append(ae.precomp(f"card{i + 1}", m["comps"][i]["name"], start=t0))
A_["layers"].append(ae.audio(f"{A}/music_echoes.wav", name="Music: Echoes (zero-project, CC BY 3.0), ducked", db_keys=ae.thin_db(tt, mus_db)))
for t, f, db, pk in SFXL:
    shutil.copy("assets/sfx/openverse/" + f, f"{A}/{f}"); st = t - pk; dk = None
    if st + 2 > VEND:      # the last hit fades with the picture
        dk = [[0, db + MASTER]] + [[VEND + S.TAIL * k / 6, max(db + MASTER + 20 * math.log10(max(1 - k / 6, 1e-5)), -96)] for k in range(7)]
    A_["layers"].append(ae.audio(f"{A}/{f}", start=st, db=None if dk else db + MASTER, db_keys=dk, name=f"SFX {f[:-4]} @ {t:.2f}s"))
fade = ae.solid("Fade to black", keys=dict(opacity=ae.keys(ae.ease_out(VEND, TOTAL, 0, 100), "bezier")))
A_["layers"].append(fade)
A_["markers"] = [[ca[0], ca[2][0][2] + (" / " + ca[2][-1][2] if len(ca[2]) > 1 else "")] for ca in S.CAPS]
m["comps"].append(A_)

# BEFORE (raw cut, black and white)
B_ = ae.comp("before", "BEFORE (raw cut)", CROP_W, 1080, FPS, TOTAL)
for n, s, e, ei in EDL:
    B_["layers"].append(ae.clip(SRC, s, ei, ei + (e - s), anchor=[CROP_X[n] + CROP_W / 2, 540], position=[CROP_W / 2, 540],
                                audio=False, name=f"Raw {n}"))
B_["layers"].append(ae.hold(SRC, PIECES[-1][2] - 1 / FPS, VEND, TOTAL, name="Raw last frame hold",
                            transform=dict(anchor=[CROP_X[PIECES[-1][0]] + CROP_W / 2, 540], position=[CROP_W / 2, 540])))
B_["layers"].append(ae.adjustment("Black and white", [ae.effect("ADBE Tint", "Black and white"),
                    ae.effect("ADBE Pro Levels2", "Contrast", {"Input Black": 3.81 / 255, "Input White": 246.67 / 255})]))
m["comps"].append(B_)

# SHOWCASE
SH = ae.comp("showcase", "SHOWCASE before-after (reel-18)", W, H, FPS, TOTAL)
bx, by, bw_, bh_ = SC.BEFORE; axx, ayy, aw, ah = SC.AFTER
bsx, bsy, asx, asy = bw_ / CROP_W * 100, bh_ / 1080 * 100, aw / W * 100, ah / H * 100
SH["layers"] += [
    ae.image(f"{A}/paper.png", name="Orange paper"), ae.image(f"{A}/shadow_before.png", name="BEFORE shadow"),
    ae.precomp("before", "BEFORE panel", transform=dict(anchor=[0, 0], position=[bx, by], scale=[bsx, bsy]),
               masks=[ae.rounded_mask(0, 0, CROP_W, 1080, SC.RADIUS * 100 / bsx)]),
    ae.image(f"{A}/shadow_after.png", name="AFTER shadow"),
    ae.precomp("after", "AFTER panel", transform=dict(anchor=[0, 0], position=[axx, ayy], scale=[asx, asy]),
               masks=[ae.rounded_mask(0, 0, W, H, SC.RADIUS * 100 / asx)])]
LABEL = [SC.LABEL_COL[2] / 255, SC.LABEL_COL[1] / 255, SC.LABEL_COL[0] / 255]
for text, fnt, size, x, yb, cap_h, start in [("AFTER", SC.F_LABEL, 84, axx - 2, ayy - 18, 62, 0.10),
                                             ("BEFORE", SC.F_LABEL_S, 62, bx - 2, by - 16, 46, 0.16)]:
    cx = x; asc = fnt.getmetrics()[0]; n = len(text)
    for i, ch in enumerate(text):              # showcase._draw_label: letters fade in, then erase right to left
        y0 = int(yb - cap_h - 0.17 * cap_h * 1.6); a0 = start + i * 0.07; o0 = TOTAL - 0.62 + (n - 1 - i) * 0.07 * 0.8; o1 = o0 + 0.18
        end = min(o1, TOTAL); kk = [[a0, 0], [a0 + 0.18, 100], [o0, 100], [end, 100 * max(0, 1 - (end - o0) / 0.18)]]
        SH["layers"].append(dict(type="text", text=ch, font="HelveticaNeue-Bold", size=size, fill=LABEL, justify="left",
                                 name=f"{text} label letter {i + 1} {ch}", transform=dict(position=[int(cx) + 2, y0 + asc]),
                                 keys=dict(opacity=ae.keys(kk))))
        cx += fnt.getlength(ch) - 3
SH["layers"].append(ae.solid("Fade to black", keys=dict(opacity=ae.keys(ae.ease_out(VEND, TOTAL, 0, 100), "bezier"))))
m["comps"].append(SH)

m["check"] = dict(times=[float(x) for x in os.environ.get("CHECK", "").split(",") if x], comps=["after", "showcase"])
print(ae.write_bundle(m, HERE))
if not os.environ.get("NORUN"): print(ae.run(HERE))
