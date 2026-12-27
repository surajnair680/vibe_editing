"""V2, 1.10x, orange: him on top, pictures and graphics below. picture(f, n, t): f = frame n of the talking cut, t = original time."""
from kit import *; import caps, liquid
SPEED, NAME, A = 1.10, "79_V2_1.10x", (236, 92, 0)
G = "versions/gen/v2/"
SPOT = {"open": (540, 1335, 66, 940, 0, 0), "tier": (540, 828, 60, 940, 0, 0), "bulk": (156, 420, 46, 285, 1, 1), "split": (540, 938, 66, 960, 0, 0), "machine": (540, 902, 62, 960, 0, 0), "chest": (540, 1490, 72, 960, 0, 0), "s8": (540, 844, 54, 940, 0, 1), "s7": (540, 742, 52, 940, 0, 1),
        "waist": (898, 560, 50, 330, 1, 0), "press": (380, 1500, 64, 620, 1, 0), "photo": (157, 600, 48, 290, 1, 0), "flex": (540, 1510, 70, 960, 0, 0)}
SPOTS = [(0, "open"), (1.40, "tier"), (6.533, "bulk"), (8.933, "split"), (16.467, "chest"), (18.70, "s8"), (28.767, "split"), (33.20, "chest"), (33.40, "s7"), (38.967, "chest"), (41.867, "split"), (45.90, "s8"), (51.567, "machine"), (55.40, "s7"),
         (62.233, "waist"), (73.133, "press"), (77.30, "chest"), (78.533, "photo"), (81.80, "s8"), (88.467, "flex")]
SHOTS = [(0, "open"), (1.40, "orange"), (4.133, "cj"), (6.533, "bulk"), (8.933, "shake"), (11.6, "greek"), (13.967, "dora"), (16.467, "chest"), (18.70, "food"), (22.4, "scale"), (28.767, "meal"), (33.20, "chest"), (33.40, "progress"), (38.967, "chest"),
         (41.867, "kali"), (45.90, "glasses"), (51.567, "machine"), (55.40, "pipe"), (62.233, "waist"), (73.133, "press"), (77.30, "chest"), (78.533, "photo"), (81.80, "graph"), (88.467, "flex")]
@lru_cache(None)
def S_(k, s0, h, s): i = SHOTS.index((s0, k)); e = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else 92.267; return fit_s(round(s0 * 30), round(e * 30), h, s)
def shot(t): return next((s, k) for s, k in reversed(SHOTS) if t >= s - 1e-3)
@lru_cache(None)
def dm():                                                            # the message: same words, now a light card with a thin orange line
    S = 3; w, h = 960, 150; im = Image.new("RGB", (w * S, h * S), (255, 255, 255)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 9 * S, h * S), fill=A)
    av = rgb("work/dm/bubbles_a.png")[136:258, 14:138]; k = Image.fromarray(av).resize((92 * S, 90 * S), Image.LANCZOS); a = np.asarray(k).astype(np.float32); m = (np.clip(a.max(2) / 60, 0, 1) * 255).astype(np.uint8); im.paste(k, (30 * S, 40 * S), Image.fromarray(m))
    d.rounded_rectangle((140 * S, 12 * S, 870 * S, 138 * S), 44 * S, fill=(236, 236, 238)); f = ImageFont.truetype("mg/panel/fonts/Inter-Variable.ttf", 41 * S)
    d.text((176 * S, 48 * S), "Bro, I just end up gaining fat", font=f, fill=(20, 20, 20), anchor="lm"); d.text((176 * S, 101 * S), "when I am bulking", font=f, fill=(20, 20, 20), anchor="lm")
    x = 176 * S + d.textlength("when I am bulking ", font=f); e = Image.fromarray(rgb("work/dm/bubbles_a.png")[144:200, 607:665]); e = e.resize((50 * S, 48 * S), Image.LANCZOS)
    q = np.asarray(e).astype(np.float32); m = Image.new("L", e.size, 0); ImageDraw.Draw(m).ellipse((3, 3, e.width - 4, e.height - 4), fill=255); im.paste(e, (int(x), 77 * S), m); return np.asarray(im.resize((w, h), Image.LANCZOS))
def paper(): return PAPER.copy()
@lru_cache(None)
def pic(n):
    if n == "orange":                                                # whole photo, nothing cut; its wall softly continued at the sides
        a = fit(rgb("assets/img/golden_ratio_belly.jpg")[2:547, 2:556], h=860); w = a.shape[1]; l = (1080 - w) // 2; o = cv2.copyMakeBorder(a, 0, 0, l, 1080 - w - l, cv2.BORDER_REFLECT_101).astype(np.float32); b = cv2.GaussianBlur(o, (0, 0), 28)
        x = np.arange(1080); m = np.clip(np.minimum(x - l, l + w - 1 - x) / 40, 0, 1)[None, :, None]; return (o * m + b * (1 - m)).astype(np.uint8)
    if n == "cj": return fit(rgb("assets/img/cj_hands_on_head.jpg")[1:, 1:531], w=1080)
    if n == "shake": a = rgb("assets/img/shake_kitchen.jpg"); w = round(720 * 1080 / 920); return cv2.resize(a[:, 150:150 + w], (1080, 920), interpolation=cv2.INTER_LANCZOS4)
    if n == "meal": return bubble(fit(rgb("assets/img/meal_10_meme.jpg")[115:499, 134:604], w=1080))
    if n == "greek": return backdrop(rgb("work/gen/greek_ref.png"), 1080, 920)
    if n == "dora": return backdrop(doraemon(rgb(G + "statue/statue.png"), 500, 566, 330)[150:], 1080, 920)
    if n == "food":
        a = rgb(G + "food/food.png").astype(np.float32); k = np.clip((a[..., 2] - np.maximum(a[..., 0], a[..., 1]) - 20) / 120, 0, 1); al = 1 - k; a[..., 2] = np.minimum(a[..., 2], np.maximum(a[..., 0], a[..., 1])); al = cv2.erode(al, np.ones((3, 3)))
        ys, xs = np.where(al > .5); p = 48; z = np.s_[ys.min() - p:ys.max() + p, xs.min() - p:xs.max() + p]; r = np.dstack([a * al[..., None], al * 255])[z]; s = 480 / r.shape[0]; return cv2.resize(r, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
def bubble(im):                                                      # "I'm bulking bro": now a straight thought box with two dots, on the dark wall beside his head
    S = 3; P = Image.fromarray(im).resize((im.shape[1] * S, im.shape[0] * S), Image.BICUBIC); d = ImageDraw.Draw(P); B = lambda b, **k: d.rounded_rectangle([v * S for v in b], **k)
    B((640, 36, 1040, 196), radius=28 * S, fill=(255, 255, 255), outline=A, width=7 * S)
    for x, y, r in ((628, 222, 17), (592, 246, 11)): d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=(255, 255, 255), outline=A, width=4 * S)
    for s, y in (("I'm bulking", 88), ("bro", 147)): d.text((840 * S, y * S), s, font=ImageFont.truetype(XB, 52 * S), fill=(15, 15, 15), anchor="mm")
    return np.asarray(P.resize(im.shape[1::-1], Image.LANCZOS))
def top(o, f, n, d, s): put(o, him(f, n, (0, BAND, W, d), S_(shot(n / 30)[1], shot(n / 30)[0], d - BAND, s)), 0, BAND)
def strip(o, f, n, d, s):                                            # graphics scenes: him in the rounded strip, hanging from the band
    put(o, him(f, n, (70, BAND, 1010, d), S_(shot(n / 30)[1], shot(n / 30)[0], d - BAND, s)), 70, BAND, 25, (False, False, True, True))
def title(o, t, s0, l1, l2, y, px=84, t2=.1): text(o, l1, 540, y, px, t, s0, .5); l2 and text(o, l2, 540, y + px * .98, px, t, s0 + t2, .5)
def stroke(o, x0, x1, y, p, c=A):                                    # brush line under a word
    if p <= 0: return
    X = x0 + (x1 - x0) * p
    def fn(d, S): n = 40; q = [(x0 + (X - x0) * i / n, y + 5 * np.sin(i / n * 5)) for i in range(n + 1)]; w = lambda i: 4 + 5 * np.sin(np.pi * min(1, i / n * 1.15 + .1)); d.polygon([((a - 60) * S, (b - w(i) - y + 30) * S) for i, (a, b) in enumerate(q)] + [((a - 60) * S, (b + w(i) - y + 30) * S) for i, (a, b) in reversed(list(enumerate(q)))], fill=c + (255,))
    shape(o, fn, (60, int(y) - 30, 1020, int(y) + 30))
GL = PI = None
def food(o, t, s0):
    title(o, t, s0, "200 to 300", (("calories", INK, True), (" extra", INK, False)), 966); a, w, _ = words((("calories", INK, True), (" extra", INK, False)), 84); wc = words((("calories", INK, True),), 84)[1]
    stroke(o, 540 - w / 2, 540 - w / 2 + wc, 1062, e3((t - 19.867) / .5)); u = t - s0; p = es((u - .08) / .5); r = pic("food"); X = 540 - r.shape[1] / 2; Y = 1096 + 20 * (1 - p)
    sh = r.copy(); sh[..., :3] = 0; over(o, cv2.GaussianBlur(sh, (0, 0), 14) * .35, X + 6, Y + 18, p); over(o, r, X, Y, p); text(o, "2 bananas + 1 spoon peanut butter", 540, 1618, 48, t, s0 + .7, .5, move=(0, 14))
def scale(o, t, s0):
    title(o, t, s0, "Gain weight", (("slowly", INK, True),), 966, t2=2.5); a = es((t - s0) / .5); ang = -52 + 36 * es((t - 22.73) / 4.3); cx, cy = 300, 1318
    def dial(d, S):                                                  # round bathroom scale dial
        P = lambda x, y: ((x - 80) * S, (y - 1090) * S); c = lambda r, **k: d.ellipse([*P(cx - r, cy - r), *P(cx + r, cy + r)], **k); c(200, fill=(40, 40, 42, 255)); c(184, fill=(252, 252, 252, 255))
        for i in range(37):
            q = np.radians(-135 + i * 7.5); r0 = 140 if i % 6 == 0 else 156; d.line([P(cx + np.sin(q) * r0, cy - np.cos(q) * r0), P(cx + np.sin(q) * 172, cy - np.cos(q) * 172)], fill=(70, 70, 70, 255), width=(5 if i % 6 == 0 else 3) * S)
        q = np.radians(-135 + 187.5 * .55); d.arc([*P(cx - 128, cy - 128), *P(cx + 128, cy + 128)], -90 - 52, -90 + ang, fill=A + (255,), width=16 * S)
        q = np.radians(ang); n = np.radians(ang + 90); d.polygon([P(cx + np.sin(n) * 9, cy - np.cos(n) * 9), P(cx + np.sin(q) * 150, cy - np.cos(q) * 150), P(cx - np.sin(n) * 9, cy + np.cos(n) * 9)], fill=INK + (255,)); c(20, fill=INK + (255,)); c(7, fill=(255, 255, 255, 255))
        d.text(P(cx, cy + 92), "kg", font=fnt(XB, 46 * S), fill=(85, 85, 85, 255), anchor="mm")
    shape(o, dial, (80, 1090, 520, 1540), a)
    def cal(d, S):                                                   # one month as a wall calendar page, days turn orange one by one
        P = lambda x, y: ((x - 550) * S, (y - 1090) * S); d.rounded_rectangle([*P(570, 1118), *P(1010, 1518)], 18 * S, fill=(252, 252, 252, 255), outline=(40, 40, 42, 255), width=4 * S); d.rounded_rectangle([*P(570, 1118), *P(1010, 1172)], 18 * S, fill=(40, 40, 42, 255)); d.rectangle([*P(570, 1150), *P(1010, 1172)], fill=(40, 40, 42, 255))
        for x in (660, 920): d.rounded_rectangle([*P(x - 9, 1098), *P(x + 9, 1140)], 9 * S, fill=(150, 150, 150, 255))
        for i in range(30):
            x, y = 590 + i % 6 * 68, 1192 + i // 6 * 63; p = es((t - (22.733 + i * 4.3 / 30)) / .16); c = tuple(int(232 * (1 - p) + v * p) for v in A); d.rounded_rectangle([*P(x, y), *P(x + 58, y + 52)], 8 * S, fill=c + (255,))
    shape(o, cal, (550, 1090, 1030, 1540), a); p = e3((t - 25.4) / .5)
    if p > 0:
        z = o[1552:1652, 160:160 + max(2, round(760 * p))]; q = np.zeros((100, 760, 3), np.uint8); q[:] = A; put(q, q.copy(), 0, 0); im = Image.fromarray(q); ImageDraw.Draw(im).text((380, 50), "0.5 to 1 kg a month", font=fnt(BK, 60), fill="white", anchor="mm"); z[:] = np.asarray(im)[:, :z.shape[1]]
HEADS = [("assets/img/progress_1.jpg", 526, 0, 860), ("assets/img/progress_2.jpg", 309, 150, 820), ("assets/img/selfie_lean.jpg", 555, 0, 1080)]    # file, his head height in the photo, columns used (photo 2: only empty room left away)
@lru_cache(None)
def progress(i, hp=157): f, h, x0, x1 = HEADS[i]; a = rgb(f)[:, x0:x1]; s = hp / h; return cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
def slow(o, t, s0):
    title(o, t, s0, "Building muscle", (("is ", INK, False), ("slow", INK, True)), 846, 80); w = words((("is ", INK, False), ("slow", INK, True)), 80)[1]; wi = words((("is ", INK, False),), 80)[1]; stroke(o, 540 - w / 2 + wi, 540 + w / 2, 944, e3((t - 34.5) / .5))
    W3 = [progress(i).shape[1] for i in range(3)]; x = (1080 - sum(W3) - 48) // 2
    for i, t0 in enumerate((33.483, 34.503, 35.403)):
        p = e3((t - t0) / .5); q = progress(i)
        if p > 0: put(o, q, x, 985 + round(30 * (1 - p)), a=p)
        x += W3[i] + 24
def glasses(o, t, s0):
    global GL; u = t - s0
    if GL is None: GL = liquid.Glass(G + "glass", 463, 216, 556, 1024, 44, 14, (168, 112, 88), 420, 400)
    title(o, t, s0, "Eat only what", (("your ", INK, False), ("muscles", INK, True), (" need", INK, False)), 966); a = es(u / .35); s, Y = .52, 948
    for cx, small in ((270, True), (752, False)): liquid.mult(o, GL.draw(u, small, 300), s, cx - 463 * s, Y, 1640, a)
    y = Y + GL.need * s; p = es((u - 1.25) / .4)
    if p > 0:
        x1 = 120 + (875 - 120) * e3((u - 1.25) / .6); shape(o, lambda d, S: [d.rounded_rectangle([(x - 100) * S, 12 * S, (min(x + 20, x1) - 100) * S, 18 * S], 3 * S, fill=RED + (255,)) for x in range(120, int(x1), 33)], (100, int(y) - 15, 900, int(y) + 15))
        for i, w in enumerate(("What muscles", "need")): text(o, ((w, RED, False),), 270, y - 48 + i * 32, 30, t, s0 + 1.35, .4, move=(0, 0))
    text(o, "Small surplus", 270, 1622, 50, t, s0 + .23, .4, move=(0, 0)); text(o, "Huge surplus", 752, 1622, 50, t, s0 + .23, .4, move=(0, 0))
@lru_cache(None)
def way(k):                                                          # lean photo whole; orange man whole, only wall left away
    if k == 0: return fit(rgb("assets/img/selfie_lean.jpg"), h=375)
    a = rgb("assets/img/golden_ratio_belly.jpg")[2:547, 100:463]; return fit(a, h=375)
def pipe(o, t, s0):
    global PI; u = t - s0
    if PI is None: PI = liquid.Pipe(G + "pipe", 768, 122, (500, 578), 580, [(645, 630), (583, 632), (517, 650), (458, 700), (428, 780), (425, 865), (425, 1024)], [(893, 630), (950, 632), (1010, 650), (1060, 700), (1080, 780), (1083, 865), (1083, 1024)], 3.20)
    if t < 58.798: title(o, t, s0, "Train hard?", (("It builds ", INK, False), ("muscle", INK, True)), 842, 74)
    else: title(o, t, 58.798, "No hard training?", (("It's stored as ", INK, False), ("fat", RED, True)), 842, 74)
    a = es(u / .35); s, X, Y = .43, 540 - 768 * .43, 948; on = (es((u - .95) / .3) * (1 - es((u - 3.7) / .4)), es((u - 4.15) / .3))
    for k, cx in ((0, X + 425 * s), (1, X + 1083 * s)): q = way(k); v = a * (.28 + .72 * on[k]); put(o, q, round(cx - q.shape[1] / 2), 1365, a=v)
    liquid.mult(o, PI.draw(u), s, X, Y, 1365, a); text(o, "Surplus", 735, 1010, 46, t, s0 + .08, .35, "l", (0, 0))
    for k, x, w, c in ((0, 156, "Muscle", INK), (1, 912, "Fat", RED)):
        col = tuple(int(169 * (1 - on[k]) + v * on[k]) for v in c); tw = words(((w, (255,) * 3, False),), 42)[1]; shape(o, lambda d, S: d.rounded_rectangle([0, 0, (tw + 44) * S, 64 * S], 32 * S, fill=col + (255,)), (int(x - tw / 2 - 22), 1520, int(x + tw / 2 + 24), 1586), a); text(o, ((w, (255, 255, 255), False),), x, 1567, 42, t, s0, .35, move=(0, 0))
def graph(o, t, s0):                                                 # body weight as bars that climb, strength as a flat line of dots
    title(o, t, s0, "Weight up,", None, 966); L = (("strength ", INK, False),); w = words(L + (("stuck", INK, True),), 84)[1]; wa = words(L, 84)[1]
    text(o, L, 540 - w / 2, 1048, 84, t, s0 + .1, .5, "l"); text(o, (("stuck", INK, True),), 540 - w / 2 + wa, 1048, 84, t, 83.133, .5, "l")
    q = lambda x: 1575 - (40 + 380 * x ** 1.7); N = 9
    def fn(d, S):
        P = lambda x, y: ((x - 60) * S, (y - 1090) * S); d.line([P(90, 1575), P(1000, 1575)], fill=(60, 60, 60, 255), width=4 * S)
        for i in range(N):
            p = e3((t - (82.13 + i * .17)) / .45); g = es((t - 84.13 - i * .06) / .4); x = 118 + i * 98
            if p <= 0: continue
            y = min(1572, 1575 - (1575 - q(i / (N - 1))) * p); d.rectangle([*P(x, y), *P(x + 66, 1573)], fill=A + (255,)); yb = 1575 - 40
            if g > 0 and y < yb - 2: c = tuple(int(v * (1 - g) + r * g) for v, r in zip(A, RED)); d.rectangle([*P(x, y), *P(x + 66, yb)], fill=c + (255,))
        X = [151 + i * 98 for i in range(N)]; k = np.clip((t - 82.13) / 1.6, 0, 1) * (N - 1)
        if k > 0: xe = 151 + k * 98; d.line([P(151, 1555), P(xe, 1555)], fill=INK + (255,), width=9 * S); [d.ellipse([*P(x - 13, 1542), *P(x + 13, 1568)], fill=(255, 255, 255, 255), outline=INK + (255,), width=6 * S) for x in X if x <= xe + 1]
    shape(o, fn, (60, 1090, 1030, 1640), es((t - s0) / .4)); text(o, (("Body weight", A if t < 84.6 else RED, False),), 110, 1290, 46, t, 82.8, .5, "l", (0, 0)); text(o, "Strength", 110, 1632, 46, t, 82.8, .5, "l", (0, 0)); text(o, "Mostly fat", 110, 1370, 66, t, 84.863, .4, "l", (0, 0))
WK = (65.9, 68.3, 70.733); TAPE = {1: (358, 738, 26), 2: (348, 738, 28), 3: (310, 746, 34), 4: (190, 766, 48)}       # tape ends in the whole photo (1080 wide)
@lru_cache(None)
def week(k):
    import broll
    a = fit(rgb("assets/img/selfie_lean.jpg" if k == 1 else f"work/gen/waist_{k}.png"), w=1080, h=None); a = cv2.resize(a, (1080, 1622)); return broll.grade(a, .7) if k == 1 else a
def tape(im, k, p):                                                  # new tape: white with an orange edge and dark ticks, same place
    xl, xr, sag = TAPE[k]; y = 1206; n = 200; q = np.linspace(0, p, n); x = xl + (xr - xl) * q; yy = y + sag * .84 * np.sin(np.pi * q) - 12 * q; T = 21; S = 3; L = Image.new("RGBA", (1080 * S, 200 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); P = lambda a, b: (a * S, (b - y + 80) * S)
    d.polygon([P(a, b - T) for a, b in zip(x, yy)] + [P(a, b + T) for a, b in zip(x[::-1], yy[::-1])], fill=(250, 250, 246, 255)); d.polygon([P(a, b + T - 9) for a, b in zip(x, yy)] + [P(a, b + T) for a, b in zip(x[::-1], yy[::-1])], fill=A + (255,))
    for i, a in enumerate(np.arange(xl + 8, x[-1], 12)): b = np.interp(a, x, yy); d.line([P(a, b - T), P(a, b - T + (22 if i % 5 == 0 else 12))], fill=(25, 25, 25, 255), width=2 * S)
    L = np.asarray(L.resize((1080, 200), Image.LANCZOS)).astype(np.float32); a = L[..., 3:] / 255; r = im[y - 80:y + 120].astype(np.float32); r *= 1 - cv2.GaussianBlur(np.roll(a[..., 0], 7, 0), (0, 0), 7)[..., None] * .45
    c = 1 - .28 * np.clip(1 - (np.arange(1080) - xl) / 60, 0, 1)[None, :, None]; im[y - 80:y + 120] = (r * (1 - a) + L[..., :3] * c * a).clip(0, 255)
def waist(o, t):
    k = 1 + sum(t >= x - 1e-3 for x in WK); im = week(k).copy(); p = e3((t - 64.233) / .6)
    if p > .02: tape(im, k, p)
    o[BAND:366] = cv2.GaussianBlur(cv2.resize(im[26:56], (1080, 166)), (0, 0), 14); m = np.clip((np.arange(1598) - 1) / 36, 0, 1)[:, None, None]; q = o[322:1920]; q[:] = q * (1 - m) + im[24:] * m     # whole photo down to its own end; above it only soft wall
    if k > 1:
        def fn(d, S):
            d.rounded_rectangle([0, 0, 300 * S, 104 * S], 52 * S, fill=A + (255,)); d.text((150 * S, 52 * S), f"Week {k}", font=fnt(XB, 64 * S), fill=(255, 255, 255, 255), anchor="mm")
        shape(o, fn, (748, 346, 1050, 452))
def two(o, a, b, y):                                                 # two whole upright clips side by side
    put(o, cv2.resize(a, (536, 953), interpolation=cv2.INTER_AREA), 0, y); put(o, cv2.resize(b, (536, 953), interpolation=cv2.INTER_AREA), 544, y); o[y:, 536:544] = 255
def floating(o, im, u, d, w0, w1, y0, x="c", bg=.5):                 # whole upright photo over a soft copy of itself, comes slowly closer but always stays whole
    b = cv2.GaussianBlur(cv2.resize(im, (108, 192)), (0, 0), 9); o[:] = cv2.resize(b, (W, H), interpolation=cv2.INTER_CUBIC) * bg; s = (w0 + (w1 - w0) * min(1, u / d)) / im.shape[1]; h, w = im.shape[0] * s, im.shape[1] * s; X = W - w if x == "r" else (W - w) / 2; Y = BAND + (H - BAND - h) / 2 if y0 is None else y0
    a = cv2.warpAffine(im, np.float32([[s, 0, X], [0, s, Y]]), (W, H), flags=cv2.INTER_AREA); m = cv2.warpAffine(np.ones(im.shape[:2], np.float32), np.float32([[s, 0, X], [0, s, Y]]), (W, H))[..., None]; o[:] = (o * (1 - m) + a * m).astype(np.uint8)
def picture(f, n, t):
    s0, k = shot(t); o = paper(); fr = n - round(s0 * 30)
    if k == "open": top(o, f, n, 1396, 1.); put(o, dm(), 60, 1436)
    elif k in ("orange", "cj"): top(o, f, n, 880, .52); put(o, dm(), 60, 895); p = pic(k); put(o, p, 0, 1060)
    elif k in ("shake", "greek", "dora", "meal"): top(o, f, n, 1000, .58); put(o, pic(k), 0, 1000)
    elif k == "kali": import overlays as v; top(o, f, n, 1000, .58); put(o, kali(t - s0), 0, 1000)
    elif k == "chest": put(o, him(f, n, (0, BAND, W, H), 1.), 0, BAND)
    elif k == "bulk": o = paper(); put(o, bulk(t - s0), 1080 - bulk(0).shape[1], BAND)
    elif k in ("food", "scale", "glasses", "graph"): strip(o, f, n, 800, .5); {"food": food, "scale": scale, "glasses": glasses, "graph": graph}[k](o, t, s0)
    elif k in ("progress", "pipe"): strip(o, f, n, 700, .42); (slow if k == "progress" else pipe)(o, t, s0)
    elif k == "machine": top(o, f, n, 965, .56); two(o, clip("machine_a", fr), clip("machine_b", fr), 965)
    elif k == "waist": waist(o, t)
    elif k == "press": put(o, cv2.resize(clip("press3", fr)[90:1237], (1080, 1720), interpolation=cv2.INTER_LANCZOS4), 0, BAND)
    elif k == "photo": floating(o, tee(), t - s0, 3.3, 740, 768, None, "r")
    elif k == "flex": put(o, clip("flex", fr)[120:1840], 0, BAND)
    return o
@lru_cache(None)
def bulk(u): return fit(rgb("assets/img/first_bulk.jpg"), h=1720)
@lru_cache(None)
def tee(): import broll; return broll.grade(rgb("assets/img/red_tee_cable.jpg"), 1.)
_k = None
def kali(u):
    global _k
    if _k is None: import subprocess; b = subprocess.run(["ffmpeg", "-v", "error", "-i", "raw/kali.mp4", "-vf", "crop=640:500:0:0,scale=1080:844:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout; _k = np.frombuffer(b, np.uint8).reshape(-1, 844, 1080, 3)
    return _k[int(u * 10 + 1e-6) % len(_k)]
def compose(f, n, t): return finish(caps.draw(picture(f, n, t), t, SPOTS, SPOT, A))
# --- for check_crop.py: what each crop keeps, in raw pixels (x0, y0, x1, y1)
CROPS = [("orange man", "assets/img/golden_ratio_belly.jpg", [0], (2, 2, 556, 547)), ("man holding head", "assets/img/cj_hands_on_head.jpg", [0], (1, 1, 531, 374)), ("his old photo", "assets/img/first_bulk.jpg", [0], (0, 0, 1080, 2414)),
         ("kitchen man", "assets/img/shake_kitchen.jpg", [0], (150, 0, 995, 720)), ("table man", "assets/img/meal_10_meme.jpg", [0], (134, 115, 604, 499)), ("cookie clip", "raw/kali.mp4", [0, 10, 20, 30, 39], (0, 0, 640, 500)),
         ("progress 1", "assets/img/progress_1.jpg", [0], (0, 0, 860, 1664)), ("progress 2", "assets/img/progress_2.jpg", [0], (150, 0, 820, 1434)), ("progress 3", "assets/img/selfie_lean.jpg", [0], (0, 0, 1080, 1622)),
         ("machine left", "versions/work/clips/machine_a.mp4", [0, 28, 57, 86, 114], (0, 0, 1080, 1920)), ("machine right", "versions/work/clips/machine_b.mp4", [0, 28, 57, 86, 114], (0, 0, 1080, 1920)), ("dumbbell press", "versions/work/clips/press3.mp4", [0, 31, 62, 93, 124], (0, 90, 720, 1237)),
         ("red T-shirt photo", "assets/img/red_tee_cable.jpg", [0], (0, 0, 1080, 2414)), ("last clip", "versions/work/clips/flex.mp4", [0, 28, 57, 86, 113], (0, 120, 1080, 1840))] + \
        [(f"waist week {k}", "assets/img/selfie_lean.jpg" if k == 1 else f"work/gen/waist_{k}.png", [0], (0, 23, 1080, 1622) if k == 1 else (0, 23, 1024, 1537)) for k in (1, 2, 3, 4)]
HIM = {"open": (1196, 1.), "orange": (680, .52), "cj": (680, .52), "chest": (1720, 1.), "machine": (765, .56), "progress": (500, .42), "pipe": (500, .42), **{k: (800, .58) for k in ("shake", "greek", "dora", "meal", "kali")}, **{k: (600, .5) for k in ("food", "scale", "glasses", "graph")}}
def him_rows(n):
    s0, k = shot(n / 30)
    if k in HIM: h, s = HIM[k]; s = S_(k, s0, h, s); top, bot, _ = span(seg(n)); y = min(max(0., top - 26 / s), max(0., 1920 - h / s)); yield y, y + h / s
