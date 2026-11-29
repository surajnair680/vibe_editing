# reel-18 -> After Effects. Run from projects/reel-18:  python3 ae/export_ae.py
# Reads the same data the Python compositor uses (cuts.py, style.py, showcase.py, mix2.py numbers) and writes
#   ae/assets/   baked stills (card backgrounds, vignette, lower shade, paper, shadows, light sweep) + audio copies
#   ae/build_reel18.jsx   an After Effects script that builds every layer and saves ae/reel-18.aep
# Then: osascript -e 'tell application "Adobe After Effects 2027" to DoScriptFile "<abs>/ae/build_reel18.jsx"'
import json, os, sys, shutil, math, subprocess
import numpy as np, cv2
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
os.chdir(PROJ); sys.path.insert(0, os.path.join(PROJ, "work"))
import style as S, showcase as SC
from cuts import PIECES, CROP_W, CROP_X

A = os.path.join(HERE, "assets"); os.makedirs(A, exist_ok=True)
CHECK = [float(x) for x in os.environ.get("CHECK", "").split(",") if x]
W, H, FPS, TOTAL, VEND = S.W, S.H, S.FPS, S.TOTAL, S.VOICE_END

def rgba_png(path, bgr=None, alpha=None, color=(0, 0, 0)):
    a = np.clip(alpha, 0, 1)
    img = np.zeros(a.shape + (4,), np.uint8)
    img[..., :3] = bgr if bgr is not None else np.array(color, np.uint8)
    img[..., 3] = (a * 255 + 0.5).astype(np.uint8)
    cv2.imwrite(path, img)

# ---------------------------------------------------------------- baked stills
cards_png = []
for i, (t0, t1, kind, img, texts) in enumerate(S.CARDS):
    p = f"{A}/card{i + 1}_{img}.png"; cv2.imwrite(p, S.card_base(kind, img)); cards_png.append(p)
rgba_png(f"{A}/vignette.png", alpha=1 - S.VIGNETTE[..., 0])
rgba_png(f"{A}/lower_shade.png", alpha=np.repeat(1 - S.LOWER[:, 0, :], W, axis=1))
cv2.imwrite(f"{A}/paper.png", SC.PAPER)
rgba_png(f"{A}/shadow_after.png", alpha=SC.SH_A[..., 0]); rgba_png(f"{A}/shadow_before.png", alpha=SC.SH_B[..., 0])
# gold-card light sweep: a soft white band (triangle profile, half width 249.6 px), moved along the normal (0.832, 0.555)
HALF = 0.10 / (math.hypot(0.6, 0.4) / 1800)
bw, bh = int(2 * HALF) + 4, 4200
prof = np.clip(1 - np.abs(np.arange(bw) - bw / 2 + 0.5) / HALF, 0, 1)
rgba_png(f"{A}/sweep_band.png", alpha=np.repeat(prof[None, :], bh, axis=0), color=(255, 255, 255))
SWEEP = dict(angle=math.degrees(math.atan2(0.4, 0.6)), nx=0.6 / math.hypot(0.6, 0.4), ny=0.4 / math.hypot(0.6, 0.4),
             k=1800 / math.hypot(0.6, 0.4), opacity=22)

# ---------------------------------------------------------------- audio (same numbers as work/mix2.py)
SR = 48000; N = int(round(TOTAL * SR))
def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768
def rms_db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
voice = np.zeros((N, 2), np.float32); v = load("work/audio/cut.wav"); voice[:len(v)] = v[:N]
music = load("work/audio/openverse/echoes-b8a255.wav")[:N]; music = np.pad(music, ((0, N - len(music)), (0, 0)))
hop = SR // 100
env = np.array([rms_db(voice[i:i + hop]) for i in range(0, N, hop)])
act = (env > -40).astype(np.float32); sm = np.zeros_like(act); g = 0.0
for i, a in enumerate(act): g = g + (a - g) * (0.35 if a > g else 0.04); sm[i] = g
v_db, m_db = rms_db(voice[np.repeat(act, hop)[:N] > 0]), rms_db(music[:int(63 * SR)])
gain_db = (v_db - 10.0 - m_db) + (1 - sm) * 4.0
fade = np.clip((TOTAL - np.arange(len(gain_db)) / 100) / 2.5, 0, 1)
SFXL = [(3.90, "whoosh-02.wav", -14, 0.05), (9.95, "whoosh-01.wav", -12, 0.07), (17.55, "whoosh-03.wav", -12, 0.06),
        (24.16, "whoosh-01.wav", -13, 0.07), (35.15, "whoosh-02.wav", -15, 0.05), (44.40, "whoosh-03.wav", -13, 0.06),
        (62.50, "hit-01.wav", -9, 0.75)]
sfx = np.zeros((N, 2), np.float32)
for t, f, db, pk in SFXL:
    x = load("assets/sfx/openverse/" + f) * 10 ** (db / 20); i = int(round((t - pk) * SR)); j = min(N, i + len(x))
    sfx[max(i, 0):j] += x[max(0, -i):j - i]
gain = np.repeat(10 ** (gain_db / 20), hop)[:N] * np.clip((TOTAL - np.arange(N) / SR) / 2.5, 0, 1)
mix = (voice + music * gain[:, None] + sfx) * np.clip((TOTAL - np.arange(N) / SR) / S.TAIL, 0, 1)[:, None]
MASTER_DB = 20 * math.log10(min(1.0, 0.89 / np.abs(mix).max()))
endf = np.clip((TOTAL - np.arange(len(gain_db)) / 100) / S.TAIL, 0, 1)
mus_db = gain_db + 20 * np.log10(np.maximum(fade * endf, 1e-5)) + MASTER_DB
def thin(ts, vs, tol=0.25):
    """Keep the fewest keyframes so straight lines between them stay within tol dB of the curve."""
    keep = [0]; i = 0
    while i < len(ts) - 1:
        j = i + 2
        while j < len(ts):
            seg = vs[i] + (vs[i + 1:j + 1] - vs[i]) * (ts[i + 1:j + 1] - ts[i]) / (ts[j] - ts[i])
            if np.abs(seg - vs[i + 1:j + 1]).max() > tol: break
            j += 1
        i = j - 1; keep.append(i)
    return [[round(float(ts[k]), 3), round(float(max(vs[k], -96)), 2)] for k in keep]
tt = np.arange(len(mus_db)) / 100
MUSIC_KEYS = thin(tt, np.maximum(mus_db, -96))
shutil.copy("work/audio/openverse/echoes-b8a255.wav", f"{A}/music_echoes.wav")
sfx_layers = []
for t, f, db, pk in SFXL:
    shutil.copy("assets/sfx/openverse/" + f, f"{A}/{f}")
    keys = [[0, db + MASTER_DB]]
    if t - pk + 2 > VEND:          # the last hit fades with the picture
        for k in range(0, 7):
            tk = VEND + S.TAIL * k / 6; keys.append([round(tk - (t - pk), 3), max(db + MASTER_DB + 20 * math.log10(max(1 - k / 6, 1e-5)), -96)])
    sfx_layers.append(dict(file=f"{A}/{f}", start=t - pk, name=f"SFX {f[:-4]} @ {t:.2f}s", keys=keys))

# ---------------------------------------------------------------- picture: one layer per piece and punch-in
SRC = os.path.realpath("raw/source.mp4")
EDL = []; t = 0.0
for n, s, e in PIECES: EDL.append((n, s, e, t)); t += e - s
bounds = sorted({a for a, b, z in S.ZOOM} | {b for a, b, z in S.ZOOM})
segs = []
for n, s, e, ei in EDL:
    ee = ei + (e - s)
    cuts = [ei] + [b for b in bounds if ei < b < ee] + [ee]
    for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
        z = S.zoom_at((a + b) / 2); cw, ch = CROP_W / z, 1080 / z
        segs.append(dict(name=f"{n} {a:.2f}-{b:.2f}" + (f" punch-in {z:.2f}" if z != 1 else ""), start=ei - s, inp=a, outp=b,
                         anchor=[CROP_X[n] + CROP_W / 2, 540 - (1080 - ch) * 0.18], scale=[W / cw * 100, H / ch * 100],
                         fade_in=k == 0, fade_out=k == len(cuts) - 2, piece=n))
lastn, lasts, laste, lastei = EDL[-1]
FREEZE = dict(src_t=laste - 1 / FPS, inp=VEND, outp=TOTAL)

# ---------------------------------------------------------------- text: one layer per word (same geometry as style.draw_block)
def fspec(style): return S.STYLE_FONT[style]
PS = {S.F_GOLD: "BodoniSvtyTwoITCTT-BookIta", S.F_SERIF_BOLD: "BodoniSvtyTwoITCTT-Bold",
      S.F_SANS: "HelveticaNeue-Medium", S.F_SANS_B: "HelveticaNeue-Bold"}
def block_words(items, t_end, cx, cy, align="center", left=80, gap=8, out=True, lo=None, t_off=0.0):
    lays = [S.layout(st, tx) for (_, st, tx) in items]
    total = sum(h for _, h in lays) + gap * (len(lays) - 1); y = cy - total / 2
    wts = [[max(lo, x) if lo is not None else x for x in ts] for ts in S.word_times(items, t_end)]
    res = []
    for (ta, st, tx), (words, h), times in zip(items, lays, wts):
        size = S.SIZE[st]; fnt = S.font(fspec(st), size); asc = fnt.getmetrics()[0]
        lh_s = int(size * (1.02 if st in ("key", "gold", "serif") else 1.18)); pad = 40
        for (wd, wx, lw, ly), tw in zip(words, times):
            x = (left + wx) if align == "left" else (cx - lw / 2 + wx)
            cyw = y + ly + size * S.LINE.get(st, 1.12) / 2
            wl = fnt.getlength(wd); sw, sh = int(wl) + 2 * pad, lh_s + 2 * pad + int(size * 0.3)
            x0, y0 = int(round(x - sw / 2)), int(round(cyw - sh / 2))
            tx0 = pad if st in ("serif", "card_small") else (sw - wl) / 2
            res.append(dict(text=wd, style=st, font=PS[fspec(st)], size=size, x=x0 + tx0, base=y0 + pad + asc,
                            top=-(pad + asc), bot=sh - pad - asc, tin=tw - t_off, tend=t_end - t_off, out=out))
        y += h + gap
    return res
CAP_WORDS = []
for c0, c1, items in S._windows():
    CAP_WORDS += block_words(items, c1, W / 2, S.CAP_Y, gap=4, out=c1 < TOTAL - 0.01, lo=c0)
CARD_DATA = []
for i, (t0, t1, kind, img, texts) in enumerate(S.CARDS):
    if kind == "goldcard": wds = block_words(texts, t1, 0, 360, align="left", left=80, gap=14, lo=t0, t_off=t0)
    else: wds = block_words(texts, t1, W / 2, (960 if img == "halftone_gym" else 470) if kind == "halftone" else 700, gap=10, lo=t0, t_off=t0)
    CARD_DATA.append(dict(name=f"Card {i + 1} {kind} {img}", t0=t0, t1=t1, kind=kind, png=cards_png[i], words=wds,
                          src=os.path.abspath(f"assets/codex/{img}.png")))

STY = {  # AE looks per text style (colours 0..1 RGB)
    "key": dict(fill=[c / 255 for c in S.GOLD_TOP], fill2=[c / 255 for c in S.GOLD_BOT], gold=True),
    "gold": dict(fill=[c / 255 for c in S.GOLD_TOP], fill2=[c / 255 for c in S.GOLD_BOT], gold=True),
    "serif": dict(fill=[c / 255 for c in S.BROWN]), "card_small": dict(fill=[c / 255 for c in S.BROWN]),
}
for st in ("setup", "small", "line_s", "line_b"): STY[st] = dict(fill=[1, 1, 1], shadow=True)

# ---------------------------------------------------------------- showcase labels (same as showcase._draw_label)
def label_letters(sprites, text, fnt, x, y_bottom, cap_h, start=0.10, stagger=0.07, fade=0.18, track=-3):
    n = len(text); cx = x; out = []; asc = fnt.getmetrics()[0]
    for i, ch in enumerate(text):
        y0 = int(y_bottom - cap_h - 0.17 * cap_h * 1.6)
        out.append(dict(ch=ch, x=int(cx) + 2, base=y0 + asc, a0=start + i * stagger, a1=start + i * stagger + fade,
                        o0=TOTAL - 0.62 + (n - 1 - i) * stagger * 0.8, o1=TOTAL - 0.62 + (n - 1 - i) * stagger * 0.8 + fade))
        cx += fnt.getlength(ch) + track
    return out
LABELS = [dict(size=84, letters=label_letters(None, "AFTER", SC.F_LABEL, SC.AFTER[0] - 2, SC.AFTER[1] - 18, 62)),
          dict(size=62, letters=label_letters(None, "BEFORE", SC.F_LABEL_S, SC.BEFORE[0] - 2, SC.BEFORE[1] - 16, 46, start=0.16))]

DATA = dict(W=W, H=H, FPS=FPS, TOTAL=TOTAL, VEND=VEND, TAIL=S.TAIL, SRC=SRC, segs=segs, freeze=FREEZE,
            caps=CAP_WORDS, cards=CARD_DATA, sty=STY, IN_DUR=S.IN_DUR, IN_DX=S.IN_DX, OUT_DUR=S.OUT_DUR, OUT_DX=S.OUT_DX,
            music=dict(file=f"{A}/music_echoes.wav", keys=MUSIC_KEYS), sfx=sfx_layers, master_db=MASTER_DB,
            sweep=SWEEP, assets=A, crop_w=CROP_W, crop_x=CROP_X, pieces=[[n, s, e, ei] for n, s, e, ei in EDL],
            after_rect=list(SC.AFTER), before_rect=list(SC.BEFORE), radius=SC.RADIUS,
            label_col=[SC.LABEL_COL[2] / 255, SC.LABEL_COL[1] / 255, SC.LABEL_COL[0] / 255], labels=LABELS,
            GLOW_SOFT=float(os.environ.get("GLOW_SOFT", 16 * 2.5)), SHADOW_SOFT=float(os.environ.get("SHADOW_SOFT", 9 * 2.5)),
            WHITE_SOFT=float(os.environ.get("WHITE_SOFT", 6 * 2.5)),
            # style.grade as AE effects: S curve -> Brightness & Contrast + master black point (fitted on frames, mean error about 1 level), per-channel gain/offset -> Levels (exact lines)
            grade=dict(contrast=float(os.environ.get("CONTRAST", 22)), levels={
                "Input Black": 0.012, "Red Output Black": 0.02, "Red Input White": (1 - 0.02) / 1.03, "Green Output Black": 0.008,
                "Blue Input Black": 0.01 / 0.87, "Blue Output White": 0.87 * (1 - 0.01 / 0.87)}),
            before_levels=[3.81 / 255, 246.67 / 255],
            aep=os.path.join(HERE, "reel-18.aep"), check=CHECK, checkdir=os.path.join(HERE, "check"))
lib = open(os.path.join(HERE, "build_lib.jsx")).read()
open(os.path.join(HERE, "build_reel18.jsx"), "w").write("var D = " + json.dumps(DATA) + ";\n" + lib)
print(f"wrote ae/build_reel18.jsx: {len(segs)} clip layers, {len(CAP_WORDS)} caption words, "
      f"{sum(len(c['words']) for c in CARD_DATA)} card words, {len(MUSIC_KEYS)} music keys, master {MASTER_DB:.2f} dB")
