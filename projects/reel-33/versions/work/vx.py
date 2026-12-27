"""V1, V3, V4, V5 in one engine. Each version = its own places, look, pictures, colour (tables below). Used through v1.py, v3.py, v4.py, v5.py. Times are the original's (92.27 s)."""
from kit import *; import caps, liquid, v2 as B
SHOTS, shot, S_ = B.SHOTS, B.shot, B.S_
class NS: pass
def ext(im, w, h, x, y, feather=26, fade=False, flat=False):                                 # whole picture at (x, y) in a w x h field; around it only its own edge colours, soft (no part of anybody twice)
    ih, iw = im.shape[:2]; r, b = max(0, w - x - iw), max(0, h - y - ih); a = im.astype(np.float32)
    e = np.median(a[:, :8], 1, keepdims=True), np.median(a[:, -8:], 1, keepdims=True); sm = lambda c: cv2.GaussianBlur(np.repeat(c, 3, 1), (1, 0 * 2 + 201), 40)[:, :1]
    o = np.concatenate([np.repeat(sm(e[0]), x, 1), a, np.repeat(sm(e[1]), r, 1)], 1)[:, :w]; row = lambda q: cv2.GaussianBlur(q.mean(0, keepdims=True), (0, 0), 60, sigmaY=.1, borderType=cv2.BORDER_REPLICATE)
    top = np.repeat(np.median(o[:10], (0, 1), keepdims=True), w, 1) if flat else row(o[:10]); o = np.concatenate([np.repeat(top, y, 0), o, np.repeat(row(o[-10:]), b, 0)], 0)[:h]; m = np.ones((h, w), np.float32); X, Y = np.arange(w), np.arange(h)[:, None]
    if x: m *= np.clip((X - x) / feather, 0, 1)
    if r: m *= np.clip((x + iw - 1 - X) / feather, 0, 1)
    if y: m *= np.clip((Y - y) / feather, 0, 1)
    if b: m *= np.clip((y + ih - 1 - Y) / feather, 0, 1)
    if m.min() < 1: g = o.copy(); g[y:y + ih, x:min(w, x + iw)] = 0; soft = cv2.GaussianBlur(o, (0, 0), 24, borderType=cv2.BORDER_REPLICATE); o = o * m[..., None] + soft * (1 - m[..., None])
    if fade and b: k = np.clip((Y - y - ih) / 170, 0, 1)[..., None]; k = k * k * (3 - 2 * k); o = o * (1 - k) + np.float32([30, 26, 18]) * k
    return o.clip(0, 255).astype(np.uint8)
def stat(im, w, h, top):                                             # statue photo, plain wall continued; top = rows of empty wall above the head left away
    return ext(fit(im[top:], h=h), w, h, max(0, (w - round(im.shape[1] * h / (im.shape[0] - top))) // 2), 0, 60)
class Reel:
    def __init__(s, **k): s.__dict__.update(k); s.G = f"versions/gen/{s.v}/"; s.cache = {}; s.gl = s.pi = None
    def memo(s, k, f):
        if k not in s.cache: s.cache[k] = f()
        return s.cache[k]
    # ---- him ----
    def me(s, o, f, n, box, sc, r=0, corners=(True,) * 4, pad=26, line=0):
        x0, y0, x1, y1 = box; k0, k = shot(n / 30); i = SHOTS.index((k0, k)); e = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else 92.267; q = s.memo(("s", k0, box, sc, pad), lambda: fit_s(round(k0 * 30), round(e * 30), y1 - y0, sc, pad))
        if getattr(s, 'dry', False): s.last = (q, box, pad); raise StopIteration
        if line: shape(o, lambda d, S: d.rounded_rectangle([0, 0, (x1 - x0 + 2 * line) * S - 1, (y1 - y0 + 2 * line) * S - 1], (r + line) * S, fill=s.A + (255,)), (x0 - line, y0 - line, x1 + line, y1 + line))
        put(o, him(f, n, box, q, pad), x0, y0, r, corners)
    # ---- message card ----
    def dm(s):
        c = s.card; S = 3; w, h = 960, 150; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), c["r"] * S, fill=c["bg"] + (255,), outline=(c["line"] + (255,)) if c["line"] else None, width=5 * S)
        av = Image.fromarray(rgb("work/dm/bubbles_a.png")[136:258, 14:138]).resize((92 * S, 90 * S), Image.LANCZOS); m = (np.clip(np.asarray(av).astype(np.float32).max(2) / 60, 0, 1) * 255).astype(np.uint8); im.paste(av, (30 * S, 34 * S), Image.fromarray(m))
        d.rounded_rectangle((140 * S, 14 * S, 880 * S, 136 * S), c["br"] * S, fill=c["bub"] + (255,)); f = ImageFont.truetype("mg/panel/fonts/Inter-Variable.ttf", 41 * S); d.text((176 * S, 50 * S), "Bro, I just end up gaining fat", font=f, fill=c["ink"], anchor="lm"); d.text((176 * S, 101 * S), "when I am bulking", font=f, fill=c["ink"], anchor="lm")
        x = 176 * S + d.textlength("when I am bulking ", font=f); e = Image.fromarray(rgb("work/dm/bubbles_a.png")[144:200, 607:665]).resize((50 * S, 48 * S), Image.LANCZOS); m = Image.new("L", e.size, 0); ImageDraw.Draw(m).ellipse((3, 3, e.width - 4, e.height - 4), fill=255); im.paste(e, (int(x), 77 * S), m)
        a = np.asarray(im.resize((w, h), Image.LANCZOS)).astype(np.float32); return a
    def msg(s, o, x, y, w=960):
        a = s.memo(("dm", w), lambda: (lambda a: cv2.resize(a, (w, round(150 * w / 960)), interpolation=cv2.INTER_AREA if w < 960 else cv2.INTER_CUBIC))(s.dm())); h = a.shape[0]; m = a[..., 3:] / 255; q = o[y:y + h, x:x + w]; q[:] = (q * (1 - m) + a[..., :3] * m).clip(0, 255)
    # ---- pictures: whole, in a field w x h ----
    def pic(s, k, w, h, x=None, y=0, ph=None, pw=None):
        def mk():
            im = {"orange": lambda: rgb("assets/img/golden_ratio_belly.jpg")[2:547, 2:556], "cj": lambda: rgb("assets/img/cj_hands_on_head.jpg")[1:, 1:531], "shake": lambda: rgb("assets/img/shake_kitchen.jpg")[:, 60:1060], "meal": lambda: rgb("assets/img/meal_10_meme.jpg")[115:499, 134:604]}
            if k in ("greek", "dora"):
                t = s.statues[k]; a = rgb(s.G + ("statue/greek.png" if k == "greek" else "statue/fat.png")); a = a if k == "greek" else doraemon(a, *t["head"]); return stat(a[:t.get("bot", 1536)], w, h, t["top"]) if ph is None else ext(fit(a[t["top"]:t.get("bot", 1536)], h=ph), w, h, (w - round(1024 * ph / (t.get("bot", 1536) - t["top"]))) // 2, y, 60)
            a = im[k](); a = a[:, 90:935] if k == "shake" and pw and not ph else a; a = fit(a, h=ph) if ph else fit(a, w=pw or w); a = s.bubble(a) if k == "meal" else a; X = (w - a.shape[1]) // 2 if x is None else x
            if a.shape[1] > w: a = a[:, (a.shape[1] - w) // 2:][:, :w]; X = 0
            return ext(a, w, h, X, y, fade=s.v == "v5", flat=k == "meal")
        return s.memo((k, w, h, x, y, ph, pw), mk)
    def bubble(s, im):                                               # "I'm bulking bro", on the dark wall beside his head
        S, z, b = 3, im.shape[1] / 1080, s.bub; P = Image.fromarray(im).resize((im.shape[1] * S, im.shape[0] * S), Image.BICUBIC); d = ImageDraw.Draw(P); R = lambda q: [v * z * S for v in q]; F, L, T = b["fill"], b["line"], b["ink"]
        if b["kind"] == "oval": d.ellipse(R((610, 20, 1060, 214)), fill=F, outline=L, width=int(6 * S * z)); tail = ((616, 236, 18), (582, 258, 11))
        elif b["kind"] == "talk": d.rounded_rectangle(R((632, 30, 1046, 194)), 18 * S * z, fill=F); d.polygon(R((672, 190, 736, 190, 600, 262)), fill=F); tail = ()
        elif b["kind"] == "cloud":
            C = ((700, 100, 74), (780, 76, 66), (870, 70, 66), (960, 82, 66), (1000, 134, 58), (930, 160, 62), (840, 166, 62), (740, 156, 62))
            for g, c in ((6, L), (0, F)): [d.ellipse(R((x - r - g, y - r - g, x + r + g, y + r + g)), fill=c) for x, y, r in C]
            d.rectangle(R((690, 70, 1000, 165)), fill=F); tail = ((640, 240, 16), (604, 262, 10))
        else: d.rectangle(R((634, 34, 1046, 194)), fill=F, outline=L, width=int(8 * S * z)); tail = ((622, 220, 15), (588, 246, 10))
        for x, y, r in tail: d.ellipse(R((x - r, y - r, x + r, y + r)), fill=F, outline=L, width=int(4 * S * z))
        cx, cy = {"oval": (835, 117), "talk": (839, 112), "cloud": (850, 118)}.get(b["kind"], (840, 114))
        for t, dy in (("I'm bulking", -28), ("bro", 28)): d.text((cx * z * S, (cy + dy) * z * S), t, font=ImageFont.truetype(XB, int(50 * S * z)), fill=T, anchor="mm")
        return np.asarray(P.resize(im.shape[1::-1], Image.LANCZOS))
    # ---- graphics in local units, placed at (ox, oy) with scale k ----
    def place(s, key): return s.gfx.get(key, s.gfx["*"])
    def tx(s, o, g, line, x, y, px, t=9., t0=0., d=.5, al="m", mv=(0, 20)): ox, oy, k = g; return text(o, line, ox + x * k, oy + y * k, round(px * k), t, t0, d, al, mv)
    def sh(s, o, g, fn, box, a=1.):
        ox, oy, k = g; b = (int(ox + box[0] * k), int(oy + box[1] * k), int(np.ceil(ox + box[2] * k)), int(np.ceil(oy + box[3] * k))); b = (max(0, b[0]), max(0, b[1]), min(W, b[2]), min(H, b[3]))
        if a > 0: shape(o, lambda d, S: fn(d, lambda x, y: ((ox + x * k - b[0]) * S, (oy + y * k - b[1]) * S), S * k), b, a)
    def title(s, o, t, s0, l1, l2, t2=.1, mark=None, px=None, ink=INK):       # mark = (word index in l2, start time): underline, box, ring or wave behind the accent word
        x, y, p0 = s.head; px = px or p0; c = lambda L: tuple((a, ink if b == INK else b, m) for a, b, m in L); l1 = ((l1, INK, False),) if isinstance(l1, str) else l1; text(o, c(l1), x, y, px, t, s0, .5)
        if not l2: return
        yy = y + px * .98; w = words(c(l2), px)[1]
        if mark:
            i, tm = mark; tm = min(tm, s0 + t2) if s.mk == "box" else tm; a = x - w / 2 + (words(c(l2[:i]), px)[1] if i else 0); b = x - w / 2 + words(c(l2[:i + 1]), px)[1]; s.mark(o, a, b, yy, px, e3((t - tm) / .5))
        text(o, c(l2), x, yy, px, t, s0 + t2, .5)
    def mark(s, o, x0, x1, y, px, p):
        if p <= 0: return
        A = s.A + (255,); X0, X1, Y0, Y1 = int(x0 - 40), int(x1 + 46), int(y - px), int(y + px * .42); P = lambda x, yy, S: ((x - X0) * S, (yy - Y0) * S); X = x0 + (x1 - x0) * p
        def fn(d, S):
            if s.mk == "double": [d.line([P(x0 + g, y + px * h, S), P(x0 + g + (X - x0), y + px * h - 3, S)], fill=A, width=int(6 * S)) for g, h in ((0, .15), (14, .27))]
            if s.mk == "box": d.rectangle([*P(x0 - 7, y - px * .80, S), *P(x0 - 7 + (x1 - x0 + 13) * p, y + px * .14, S)], fill=A)
            if s.mk == "ring":
                q = [P((x0 + x1) / 2 + (x1 - x0 + 30) / 2 * np.cos(a) * (1 + .02 * np.sin(3 * a)), y - px * .29 + px * .52 * np.sin(a), S) for a in np.linspace(-2.2, -2.2 + 6.6 * p, 60)]; d.line(q, fill=A, width=int(6 * S), joint="curve")
            if s.mk == "wave": q = [P(x, y + px * .22 + 6 * np.sin((x - x0) / 13), S) for x in np.arange(x0, X, 2)]; len(q) > 1 and d.line(q, fill=A, width=int(7 * S), joint="curve")
        shape(o, fn, (max(0, X0), Y0, min(W, X1), Y1))
    def food(s, o, t, s0):
        dark = s.v == "v5"; W_ = (255, 255, 255)
        s.title(o, t, s0, "200 to 300", (("calories", W_ if s.mk == "box" else INK, True), (" extra", INK, False)), mark=(0, 19.867), ink=W_ if dark else INK); g = s.place("food"); p = es((t - s0 - .08) / .5)
        if not dark:
            def mk():
                a = rgb(s.G + "food/food.png").astype(np.float32); k = np.clip((a[..., 2] - np.maximum(a[..., 0], a[..., 1]) - 20) / 120, 0, 1); al = cv2.erode(1 - k, np.ones((3, 3))); a[..., 2] = np.minimum(a[..., 2], np.maximum(a[..., 0], a[..., 1])); ys, xs = np.where(al > .5); q = 48; r = np.dstack([a * al[..., None], al * 255]); r = cv2.copyMakeBorder(r, q, q, q, q, cv2.BORDER_CONSTANT)[ys.min():ys.max() + 2 * q, xs.min():xs.max() + 2 * q]
                z = min(s.fh * g[2] / r.shape[0], 960 / r.shape[1]); r = cv2.resize(r, None, fx=z, fy=z, interpolation=cv2.INTER_AREA); h = r.copy(); h[..., :3] = 0; return r, cv2.GaussianBlur(h, (0, 0), 14) * .32
            r, h = s.memo("food", mk); X, Y = g[0] + 500 * g[2] - r.shape[1] / 2, g[1] - 20 + 20 * (1 - p); over(o, h, X + 6, Y + 18, p); over(o, r, X, Y, p)
        s.tx(o, g, (("2 bananas + 1 spoon peanut butter", W_ if dark else INK, False),), 500, s.fy, 48, t, s0 + .7, .5, mv=(0, 14))
    def dial(s, o, g, t, a):
        cx, cy, R = s.dpos; an = -52 + 36 * es((t - 22.73) / 4.3); A = s.A + (255,)
        def fn(d, P, k):
            c = lambda r, **q: d.ellipse([*P(cx - r, cy - r), *P(cx + r, cy + r)], **q); L = lambda q, r0, r1, col, w: d.line([P(cx + np.sin(np.radians(q)) * r0, cy - np.cos(np.radians(q)) * r0), P(cx + np.sin(np.radians(q)) * r1, cy - np.cos(np.radians(q)) * r1)], fill=col, width=int(w * k)); arc = lambda r, q0, q1, col, w: d.arc([*P(cx - r, cy - r), *P(cx + r, cy + r)], q0 - 90, q1 - 90, fill=col, width=int(w * k)); D = s.dkind
            if D == "half":                                          # half round gauge, thick band
                arc(R, -90, 90, (205, 205, 203, 255), 44); arc(R, -90, an, A, 44); [L(q, R - 70, R - 54, (90, 90, 90, 255), 4) for q in range(-90, 91, 15)]; L(an, 0, R - 30, INK + (255,), 12); c(20, fill=INK + (255,)); d.text(P(cx, cy + 56), "kg", font=fnt(XB, int(46 * k)), fill=(85, 85, 85, 255), anchor="mm")
            elif D == "scale":                                       # bathroom scale from above: a plate with a window
                d.rounded_rectangle([*P(cx - R, cy - R), *P(cx + R, cy + R * .92)], 46 * k, fill=A); d.rounded_rectangle([*P(cx - R * .84, cy - R * .84), *P(cx + R * .84, cy + R * .10)], 26 * k, fill=(252, 252, 252, 255)); yy = cy - R * .08; r = R * .66
                for q in range(-60, 61, 10): d.line([P(cx + np.sin(np.radians(q)) * r * .86, yy - np.cos(np.radians(q)) * r * .86), P(cx + np.sin(np.radians(q)) * r, yy - np.cos(np.radians(q)) * r)], fill=(80, 80, 80, 255), width=int(4 * k))
                d.line([P(cx, yy), P(cx + np.sin(np.radians(an)) * r * .94, yy - np.cos(np.radians(an)) * r * .94)], fill=RED + (255,), width=int(9 * k)); d.ellipse([*P(cx - 15, yy - 15), *P(cx + 15, yy + 15)], fill=INK + (255,)); d.text(P(cx, cy + R * .5), "kg", font=fnt(XB, int(64 * k)), fill=(255, 255, 255, 255), anchor="mm")
            elif D == "ring":                                        # open ring that fills
                arc(R, -135, 135, (222, 226, 220, 255), 34); arc(R, -135, -135 + (an + 135) * 1., A, 34); q = np.radians(an); d.ellipse([*P(cx + np.sin(q) * (R - 17) - 25, cy - np.cos(q) * (R - 17) - 25), *P(cx + np.sin(q) * (R - 17) + 25, cy - np.cos(q) * (R - 17) + 25)], fill=(255, 255, 255, 255), outline=INK + (255,), width=int(8 * k)); d.text(P(cx, cy), "kg", font=fnt(XB, int(74 * k)), fill=INK + (255,), anchor="mm")
            else:                                                    # dark dial
                c(R, fill=(34, 30, 24, 255)); c(R - 12, outline=A, width=int(8 * k)); [L(q, R - (62 if q % 45 == 0 else 48), R - 32, (240, 236, 226, 255), 6 if q % 45 == 0 else 3) for q in range(-135, 136, 9)]; arc(R - 82, -52, an, A, 16); L(an, 0, R - 66, (255, 255, 255, 255), 10); c(18, fill=A); d.text(P(cx, cy + R * .48), "kg", font=fnt(XB, int(50 * k)), fill=(240, 236, 226, 255), anchor="mm")
        s.sh(o, g, fn, (cx - R - 34, cy - R - 34, cx + R + 34, cy + (R + 34 if s.dkind != "half" else 100)), a)
    def cal(s, o, g, t, a):                                          # one month of 30 days, one after the other
        x0, y0, cw, ch, n, K = s.cpos; rows = 30 // n; w, h = n * cw, rows * ch; A = s.A
        def fn(d, P, k):
            if K == "page": d.rounded_rectangle([*P(x0 - 22, y0 - 74), *P(x0 + w + 10, y0 + h + 12)], 20 * k, fill=(252, 252, 252, 255), outline=A + (255,), width=int(6 * k)); d.rounded_rectangle([*P(x0 - 22, y0 - 74), *P(x0 + w + 10, y0 - 18)], 20 * k, fill=A + (255,)); d.rectangle([*P(x0 - 22, y0 - 40), *P(x0 + w + 10, y0 - 18)], fill=A + (255,))
            if K == "dark": d.rounded_rectangle([*P(x0 - 24, y0 - 24), *P(x0 + w + 12, y0 + h + 12)], 24 * k, fill=(34, 30, 24, 255))
            for i in range(30):
                x, y = x0 + i % n * cw, y0 + i // n * ch; p = es((t - (22.733 + i * 4.3 / 30)) / .16); off = (72, 66, 56) if K == "dark" else (232, 232, 230) if K in ("page", "check") else (205, 205, 203); c = tuple(int(u * (1 - p) + v * p) for u, v in zip(off, A)) + (255,); b = [*P(x, y), *P(x + cw - 12, y + ch - 12)]
                if K == "dots": m = min(cw, ch) - 14; d.ellipse([*P(x, y), *P(x + m, y + m)], fill=c)
                elif K == "check":
                    d.rounded_rectangle(b, 10 * k, fill=(250, 250, 248, 255), outline=(190, 195, 188, 255), width=int(3 * k)); u, v = cw - 12, ch - 12
                    if p > 0: d.line([P(x + u * .2, y + v * .52), P(x + u * .42, y + v * .76), P(x + u * .82, y + v * .24)], fill=A + (int(255 * p),), width=int(8 * k), joint="curve")
                else: d.rounded_rectangle(b, 9 * k, fill=c)
        s.sh(o, g, fn, (x0 - 34, y0 - 84, x0 + w + 24, y0 + h + 24), a)
    def scale(s, o, t, s0):
        s.title(o, t, s0, "Gain weight", (("slowly", (255,) * 3 if s.mk == "box" else INK, True),), t2=2.5, mark=(0, s0 + 2.5) if s.mk == "box" else None); g = s.place("scale"); a = es((t - s0) / .5); s.dial(o, g, t, a); s.cal(o, g, t, a); p = e3((t - 25.4) / .5); x, y, px = s.tag
        if p > 0:
            w = words((("0.5 to 1 kg a month", INK, False),), px)[1]
            def fn(d, P, k):
                b = [*P(x - w / 2 - 34, y - px * .74), *P(x - w / 2 - 34 + (w + 68) * p, y + px * .74)]
                if s.tagk == "line": d.rectangle([b[0], b[3] - 9 * k, b[2], b[3]], fill=s.A + (255,))
                else: d.rounded_rectangle(b, (px * .74 if s.tagk == "pill" else 6) * k, fill=(INK if s.tagk == "dark" else s.A) + (255,))
            s.sh(o, g, fn, (x - w / 2 - 40, y - px, x + w / 2 + 40, y + px)); s.tx(o, g, (("0.5 to 1 kg a month", INK if s.tagk == "line" else s.A if s.tagk == "dark" else (255, 255, 255), False),), x, y + px * .36, px, t, 25.55, .4, mv=(0, 0))
    def progress(s, o, t, s0):
        s.title(o, t, s0, "Building muscle", (("is ", INK, False), ("slow", (255,) * 3 if s.mk == "box" else INK, True)), mark=(1, 34.5)); ox, y, hp = s.gfx["progress"]; q = [s.memo(("pr", i), lambda i=i: B.progress(i, hp)) for i in range(3)]; gap = 22; x = 540 - (sum(a.shape[1] for a in q) + 2 * gap) // 2; hm = max(a.shape[0] for a in q)
        for a, t0 in zip(q, (33.483, 34.503, 35.403)):
            p = e3((t - t0) / .5); yy = y + {"top": 0, "base": hm - a.shape[0], "mid": (hm - a.shape[0]) // 2}[s.pal]
            if p > 0:
                if s.frame: put(o, np.full((a.shape[0] + 12, a.shape[1] + 12, 3), s.A, np.uint8), x - 6, yy - 6 + round(30 * (1 - p)), a=p)
                put(o, a, x, yy + round(30 * (1 - p)), a=p)
            x += a.shape[1] + gap
    def glasses(s, o, t, s0):
        u = t - s0; m = s.gls
        if s.gl is None: s.gl = liquid.Glass(s.G + "glass", *m["geo"]); s.gl.synth = m.get("synth"); s.gl.spread()
        G = s.gl; s.title(o, t, s0, "Eat only what", (("your ", INK, False), ("muscles", (255,) * 3 if s.mk == "box" else INK, True), (" need", INK, False)), mark=(1, s0 + .5) if s.mk == "box" else None); a = es(u / .35); z, Y, xs = m["s"], m["y"], m["x"]
        for cx, small in zip(xs, (True, False)): liquid.mult(o, G.draw(u, small, m["from"]), z, cx - G.cx * z, Y, m["end"], a)
        y = Y + G.need * z; p = es((u - 1.25) / .4); x0, x9 = xs[0] - G.half * z - 26, xs[1] + G.half * z + 26
        if p > 0:
            x1 = x0 + (x9 - x0) * e3((u - 1.25) / .6); shape(o, lambda d, S: [d.rounded_rectangle([(x - x0 + 10) * S, 12 * S, (min(x + 20, x1) - x0 + 10) * S, 18 * S], 3 * S, fill=RED + (255,)) for x in np.arange(x0, x1, 33)], (int(x0) - 10, int(y) - 15, int(x9) + 10, int(y) + 15)); lx = (xs[0] + xs[1]) / 2 if m["label"] == "mid" else xs[0]; L = ("What", "muscles", "need") if m["label"] == "mid" else ("What muscles", "need")
            for i, w in enumerate(L): text(o, ((w, RED, False),), lx, y - m.get("lift", 22) - (len(L) - 1 - i) * m["lp"] * 1.05, m["lp"], t, s0 + 1.35, .4, move=(0, 0))
        for cx, w in zip(xs, ("Small surplus", "Huge surplus")): text(o, w, cx, m["cap"], m["cpx"], t, s0 + .23, .4, move=(0, 0))
    def pipe(s, o, t, s0):
        u = t - s0; m = s.pip
        if s.pi is None: s.pi = liquid.Pipe(s.G + "pipe", *m["geo"], 3.20)
        if t < 58.798: s.title(o, t, s0, "Train hard?", (("It builds ", INK, False), ("muscle", (255,) * 3 if s.mk == "box" else INK, True)), mark=(1, s0 + .5) if s.mk == "box" else None, px=m["tpx"])
        else: s.title(o, t, 58.798, "No hard training?", (("It's stored as ", INK, False), ("fat", RED, True)), px=m["tpx"])
        a = es(u / .35); z, Y, hx = m["s"], m["y"], s.pi.hx; X = 540 - hx * z; end = int(Y + 1023 * z); on = (es((u - .95) / .3) * (1 - es((u - 3.7) / .4)), es((u - 4.15) / .3)); xs = [X + m["geo"][4][-1][0] * z, X + m["geo"][5][-1][0] * z]
        for k, cx in enumerate(xs):
            q = s.memo(("way", k), lambda: fit(rgb("assets/img/selfie_lean.jpg") if k == 0 else rgb("assets/img/golden_ratio_belly.jpg")[2:547, 100:463], h=m["ph"])); put(o, q, round(cx - q.shape[1] / 2), end, a=a * (.28 + .72 * on[k]))
        liquid.mult(o, s.pi.draw(u), z, X, Y, end, a); text(o, "Surplus", X + m["sx"] * z, Y + 120 * z, m["lp"], t, s0 + .08, .35, "l", (0, 0))
        for k, w, c in ((0, "Muscle", INK), (1, "Fat", RED)):
            col = tuple(int(169 * (1 - on[k]) + v * on[k]) for v in c); px = m["lp"]; tw = words(((w, (255,) * 3, False),), px)[1]; pw = m["ph"] * (.6658 if True else 1); side = -1 if k == 0 else 1; lx, ly = (xs[k] + side * (pw / 2 + tw / 2 + 34), end + m["ph"] / 2) if m["lab"] == "side" else (xs[k], end + m["ph"] + px * .85); rad = {"pill": 99, "sq": 4, "dark": 14, "line": 4}[s.tagk]
            shape(o, lambda d, S: d.rounded_rectangle([0, 0, (tw + 40) * S, px * 1.45 * S], min(rad, px * .72) * S, fill=col + (255,)), (int(lx - tw / 2 - 20), int(ly - px * .72), int(lx - tw / 2 - 20) + int(tw + 41), int(ly - px * .72) + int(px * 1.45) + 1), a); text(o, ((w, (255, 255, 255), False),), lx, ly + px * .36, px, t, s0, .35, move=(0, 0))
    def graph(s, o, t, s0):
        g = s.place("graph"); x, y, px = s.head; L = (("strength ", INK, False),); wh = (255,) * 3 if s.mk == "box" else INK; s.title(o, t, s0, "Weight up,", None); w = words(L + (("stuck", INK, True),), px)[1]; wa = words(L, px)[1]; yy = y + px * .98; text(o, L, x - w / 2, yy, px, t, s0 + .1, .5, "l"); s.mark(o, x - w / 2 + wa, x + w / 2, yy, px, e3((t - 83.133) / .5)); text(o, (("stuck", wh, True),), x - w / 2 + wa, yy, px, t, 83.133, .5, "l")
        k = float(np.clip((t - 82.13) / 1.75, 0, 1)); f = es((t - 84.13) / .6); a = es((t - s0) / .4); K = s.gkind; A = s.A; mix = tuple(int(v * (1 - f) + r * f) for v, r in zip(A, RED)); hh = s.gh; cur = lambda q: hh - 40 - (hh - 80) * q ** 1.7; tl = lambda *z, **q: s.tx(o, g, *z, al=q.pop("al", "l"), mv=(0, 0), **q)
        if K == "hbars":                                             # two bars side by side in time: one runs away, one stays
            def fn(d, P, kk):
                for yb, v, c in ((70, .16 + .84 * es(k), mix), (250, .16, INK)): d.rounded_rectangle([*P(20, yb), *P(980, yb + 92)], 14 * kk, fill=(228, 231, 226, 255)); d.rounded_rectangle([*P(20, yb), *P(20 + 960 * v, yb + 92)], 14 * kk, fill=c + (255,))
            s.sh(o, g, fn, (0, 20, 1000, 380), a); tl((("Body weight", mix, False),), 20, 54, 46, t=t, t0=82.8); tl("Strength", 20, 234, 46, t=t, t0=82.8); tl((("Mostly fat", (255, 255, 255), False),), 590, 137, 60, t=t, t0=84.863, al="m"); return
        def fn(d, P, kk):
            q = [(60 + 880 * v, cur(v)) for v in np.linspace(0, max(k, .001), 60)]; flat = hh - 40
            if K == "dark": d.rounded_rectangle([*P(0, 0), *P(1000, hh + 62)], 30 * kk, fill=(34, 30, 24, 255)); [d.line([P(60, y_), P(940, y_)], fill=(66, 60, 50, 255), width=int(2 * kk)) for y_ in np.linspace(60, flat, 5)]
            if K != "dark": d.line([P(60, 20), P(60, flat), P(960, flat)], fill=(150, 150, 150, 255), width=int(4 * kk))
            if f > 0 and K != "steps":
                h_ = [(60 + 880 * v, cur(v)) for v in np.linspace(0, f, 60)]; col = tuple(int(255 * .62 + v * .38) for v in RED) if K != "dark" else (140, 26, 40); d.polygon([P(*v) for v in h_] + [P(h_[-1][0], flat), P(60, flat)], fill=col + (255,))
            up = mix if K != "dark" else tuple(int(v * (1 - f) + r * f) for v, r in zip(A, (255, 70, 84))); ST = INK if K != "dark" else (255, 255, 255)
            if K == "steps":                                         # a staircase
                N = 8; e = k * N
                for i in range(N):
                    v = min(1, max(0, e - i)); 
                    if v <= 0: continue
                    y1, y2 = cur(i / N), cur((i + 1) / N); X = 60 + 880 * i / N
                    if f > 0: d.rectangle([*P(X, y2), *P(X + 880 / N * v, flat)], fill=tuple(int(226 * (1 - f) + c * f) for c in (244, 176, 182)) + (255,))
                    d.line([P(X, y1), P(X, y2), P(X + 880 / N * v, y2)], fill=up + (255,), width=int(11 * kk), joint="curve")
            else:
                d.line([P(*v) for v in q], fill=up + (255,), width=int((26 if K == "arrows" else 12) * kk), joint="curve")
                if K == "arrows" and k > .05: (xa, ya), (xb, yb) = q[-4], q[-1]; an = np.arctan2(yb - ya, xb - xa); T = lambda r, w_: (xb + r * np.cos(an) - w_ * np.sin(an), yb + r * np.sin(an) + w_ * np.cos(an)); d.polygon([P(*T(-10, 40)), P(*T(52, 0)), P(*T(-10, -40))], fill=up + (255,))
            xe = 60 + 880 * k; d.line([P(60, flat - 6), P(xe, flat - 6)], fill=ST + (255,), width=int((26 if K == "arrows" else 11) * kk))
            if K == "arrows" and k > .05: d.polygon([P(xe - 10, flat - 46), P(xe + 44, flat - 6), P(xe - 10, flat + 34)], fill=ST + (255,))
            if K == "dark" and k > 0: [d.ellipse([*P(X - 15, Y_ - 15), *P(X + 15, Y_ + 15)], fill=c + (255,)) for X, Y_, c in ((q[-1][0], q[-1][1], up), (xe, flat - 6, ST))]
        s.sh(o, g, fn, (0, 0, 1010, hh + 70), a); D = K == "dark"; tl((("Body weight", tuple(int(v * (1 - f) + r * f) for v, r in zip(A, RED if not D else (255, 110, 120))), False),), 100, hh * .30, 48, t=t, t0=82.8); tl((("Strength", (255, 255, 255) if D else INK, False),), 60, hh + 26, 46, t=t, t0=82.8); tl((("Mostly fat", (255, 255, 255) if D else INK, False),), 930, hh * .80, 60, t=t, t0=84.863, al="r")
    # ---- waist weeks: 4 whole photos at one scale ----
    def tape(s, im, k, p):
        xl, xr, sag = B.TAPE[k]; y = 1206; n = 200; q = np.linspace(0, p, n); x = xl + (xr - xl) * q; yy = y + sag * .84 * np.sin(np.pi * q) - 12 * q; T, body, edge, tick = s.tp; S = 3; L = Image.new("RGBA", (1080 * S, 200 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); P = lambda a, b: (a * S, (b - y + 80) * S)
        d.polygon([P(a, b - T) for a, b in zip(x, yy)] + [P(a, b + T) for a, b in zip(x[::-1], yy[::-1])], fill=body + (255,)); [d.polygon([P(a, b + z0) for a, b in zip(x, yy)] + [P(a, b + z1) for a, b in zip(x[::-1], yy[::-1])], fill=edge + (255,)) for z0, z1 in ((-T, -T + 5), (T - 5, T))]
        for i, a in enumerate(np.arange(xl + 8, x[-1], 13)): b = np.interp(a, x, yy); d.line([P(a, b + T - 5), P(a, b + T - (26 if i % 5 == 0 else 16))], fill=tick + (255,), width=2 * S)
        L = np.asarray(L.resize((1080, 200), Image.LANCZOS)).astype(np.float32); a = L[..., 3:] / 255; r = im[y - 80:y + 120].astype(np.float32); r *= 1 - cv2.GaussianBlur(np.roll(a[..., 0], 7, 0), (0, 0), 7)[..., None] * .45; c = 1 - .28 * np.clip(1 - (np.arange(1080) - xl) / 60, 0, 1)[None, :, None]; im[y - 80:y + 120] = (r * (1 - a) + L[..., :3] * c * a).clip(0, 255)
    def waist(s, o, t):
        k = 1 + sum(t >= x - 1e-3 for x in B.WK); im = B.week(k).copy(); p = e3((t - 64.233) / .6)
        if p > .02: s.tape(im, k, p)
        im = im[14:]; w, x, y = s.wst; q = fit(im, w=w); h = q.shape[0]
        if w < 1080: o[BAND:] = s.memo(("wb", k), lambda: (cv2.GaussianBlur(cv2.resize(im, (108, 172)), (0, 0), 9), 0)[0].repeat(10, 0).repeat(10, 1)) * .55 if s.wbg == "blur" else s.ground()[BAND:]; o[BAND:] = cv2.GaussianBlur(o[BAND:], (0, 0), 12) if s.wbg == "blur" else o[BAND:]; put(o, q[:H - y], x, y)
        else: r = y - BAND + 24; o[BAND:BAND + r + 30] = cv2.GaussianBlur(cv2.resize(im[12:42], (1080, r + 30)), (0, 0), 14); m = np.clip(np.arange(H - y) / 36, 0, 1)[:, None, None]; z = o[y:]; z[:] = z * (1 - m) + q[:H - y] * m
        if k > 1: s.wlabel(o, k)
    def wlabel(s, o, k):
        x, y, px, kind = s.wl; f = lambda S: fnt(XB, int(px * S)); w = fnt(XB, 100).getlength(f"Week {k}") * px / 100; b = (int(x - w / 2 - 34), int(y - px * .85), int(x + w / 2 + 34), int(y + px * .85)); bw, bh = b[2] - b[0], b[3] - b[1]
        F, L, T, r = {"white": ((255,) * 3, s.A, s.A, 0), "solid": (s.A, None, (255,) * 3, 0), "round": ((255,) * 3, None, s.A, 99), "dark": ((30, 27, 22), s.A, s.A, 16)}[kind]
        shape(o, lambda d, S: (d.rounded_rectangle([0, 0, bw * S - 1, bh * S - 1], min(r, bh / 2) * S, fill=F + (255,), outline=L + (255,) if L else None, width=6 * S), d.text((bw * S / 2, bh * S / 2), f"Week {k}", font=f(S), fill=T + (255,), anchor="mm")), b)
    # ---- whole upright picture or clip, anywhere ----
    def whole(s, o, im, w, x, y, bg="blur"):
        if bg == "blur": b = cv2.GaussianBlur(cv2.resize(im, (108, 192), interpolation=cv2.INTER_AREA), (0, 0), 9); o[:] = cv2.resize(b, (W, H), interpolation=cv2.INTER_CUBIC) * .5
        put(o, fit(im, w=w)[:H - y], x, y)
    def him_rows(s, n):                                              # for check_crop.py: which source rows of the talking video are on screen
        s.dry = True
        try: s.picture(np.zeros((8, 8, 3), np.uint8), n, n / 30)
        except StopIteration:
            q, (x0, y0, x1, y1), pad = s.last; h, w = y1 - y0, x1 - x0; top, bot, cx = span(seg(n)); sy = min(max(0., top - pad / q), max(0., 1920 - h / q)); yield sy, sy + h / q
            r = HEAD[HEAD[:, 0] == n]
            if len(r) and 1080 * q > w: ox = float(np.clip(w / 2 - cx * q, w - 1080 * q, 0)); L, R = r[0, 1] * q + ox, r[0, 3] * q + ox; assert L > -2 and R < w + 2, ("head cut at the side", n, L, R, w)
        finally: s.dry = False
    def kal(s, u, w, h, y, pw=None, ph=None):                       # cookie clip, bottom rows (food logo) left away
        if "kali" not in s.cache: B.kali(0); s.cache["kali"] = [fit(q[:, :], h=ph) if ph else fit(q, w=pw or w) for q in B._k]; s.cache["kbg"] = ext(s.cache["kali"][0], w, h, max(0, (w - s.cache["kali"][0].shape[1]) // 2), y, fade=s.v == "v5", flat=True)
        K = s.cache["kali"]; a = K[int(u * 10 + 1e-6) % len(K)]; x = max(0, (w - a.shape[1]) // 2); o = s.cache["kbg"].astype(np.float32); m = np.ones(a.shape[:2], np.float32); X = np.arange(a.shape[1]); Y = np.arange(a.shape[0])[:, None]
        if x: m *= np.clip(np.minimum(X, a.shape[1] - 1 - X) / 26, 0, 1)
        if y: m *= np.clip((Y - 16) / 40, 0, 1)
        if y + a.shape[0] < h: m *= np.clip((a.shape[0] - 1 - Y) / 26, 0, 1)
        q = o[y:y + a.shape[0], x:x + a.shape[1]]; q[:] = q * (1 - m[..., None]) + a * m[..., None]; return o.astype(np.uint8)
    def ground(s): return s.memo("ground", lambda: s.grd()) if getattr(s, "grd", None) else PAPER
    def picture(s, f, n, t):
        s0, k = shot(t); o = s.ground().copy(); s.scene(o, f, n, t, s0, k, n - round(s0 * 30)); return o
    def compose(s, f, n, t): return finish(caps.draw(s.picture(f, n, t), t, s.SPOTS, s.SPOT, s.CA))
def spots(m):                                                        # caption place per shot kind
    r = []
    for s0, k in SHOTS:
        v = m.get(k, m.get("*"))
        if not r or r[-1][1] != v: r.append((s0, v))
    return r

def crops(clips, press, zoom=False):                                  # for check_crop.py: what each crop keeps, in raw pixels
    g = lambda n, N: (f"clip {n}", f"versions/work/clips/{n}.mp4", [int(v) for v in np.linspace(0, N - 1, 5)])
    r = [("orange man", "assets/img/golden_ratio_belly.jpg", [0], (2, 2, 556, 547)), ("man holding head", "assets/img/cj_hands_on_head.jpg", [0], (1, 1, 531, 374)), ("old photo", "assets/img/first_bulk.jpg", [0], (0, 0, 1080, 2414)), ("kitchen man", "assets/img/shake_kitchen.jpg", [0], (150, 0, 995, 720) if not zoom else (225, 0, 920, 720)),
         ("table man", "assets/img/meal_10_meme.jpg", [0], (134, 115, 604, 499)), ("cookie clip", "raw/kali.mp4", [0, 10, 20, 30, 39], (0, 0, 640, 500)), ("progress 1", "assets/img/progress_1.jpg", [0], (0, 0, 860, 1664)), ("progress 2", "assets/img/progress_2.jpg", [0], (150, 0, 820, 1434)), ("progress 3", "assets/img/selfie_lean.jpg", [0], (0, 0, 1080, 1622)), ("red T-shirt photo", "assets/img/red_tee_cable.jpg", [0], (0, 0, 1080, 2414))]
    r += [(*g(n, 115 if "machine" in n else 113), (0, 0, 1080, 1920)) for n in clips] + [(*g(press[0], 125), press[1])]
    return r + [(f"waist week {k}", "assets/img/selfie_lean.jpg" if k == 1 else f"work/gen/waist_{k}.png", [0], (0, 15, 1080, 1622) if k == 1 else (0, 14, 1024, 1537)) for k in (1, 2, 3, 4)]
