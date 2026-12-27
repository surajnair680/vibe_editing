"""V4, 1.15x, green: him bigger, pictures and graphics as smaller cards above him."""
from vx import *
class R4(Reel):
    def card_(s, o, y1): shape(o, lambda d, S: d.rounded_rectangle([0, 0, 1020 * S - 1, (y1 - 220) * S - 1], 26 * S, fill=(255, 255, 255, 255), outline=s.A + (255,), width=5 * S), (30, 220, 1050, y1))
    def scene(s, o, f, n, t, s0, k, fr):
        if k == "open": s.me(o, f, n, (0, BAND, W, H), 1.); s.msg(o, 100, 1590, 880)
        elif k in ("orange", "cj"): s.msg(o, 60, 220); put(o, s.pic(k, 960, 490, ph=490), 60, 385); s.me(o, f, n, (0, 965, 1080, 1920), .80)
        elif k in ("shake", "greek", "dora", "meal"): put(o, s.pic(k, 960, 600, ph=600 if k in ("shake", "meal") else None), 60, 224); s.me(o, f, n, (0, 915, 1080, 1920), .82)
        elif k == "kali": put(o, s.kal(t - s0, 960, 600, 0, ph=600), 60, 224); s.me(o, f, n, (0, 915, 1080, 1920), .82)
        elif k == "chest": s.me(o, f, n, (0, BAND, W, H), 1.)
        elif k == "bulk": put(o, fit(rgb("assets/img/first_bulk.jpg"), w=769)[:1720], 0, BAND)
        elif k in ("food", "scale", "graph"): s.card_(o, 828); s.me(o, f, n, (0, 920, 1080, 1920), .82); getattr(s, k)(o, t, s0)
        elif k in ("glasses", "progress", "pipe"): y = {"glasses": 922, "progress": 950, "pipe": 1010}[k]; s.card_(o, y); s.me(o, f, n, (0, y + 92, 1080, 1920), .80); getattr(s, k)(o, t, s0)
        elif k == "machine":
            for c, x in (("machine_a", 170), ("machine_c", 556)): put(o, fit(clip(c, fr), w=354), x, 220)
            s.me(o, f, n, (0, 945, 1080, 1920), .80)
        elif k == "waist": s.waist(o, t)
        elif k == "press": put(o, fit(clip("press3", fr), w=967)[:1718], 113, 201)
        elif k == "photo": s.whole(o, B.tee(), 740, 340, 230, None)
        elif k == "flex": s.whole(o, clip("flex", fr), 967, 56, BAND)
GR, WHT = (8, 128, 66), (255, 255, 255)
M = R4(v="v4", A=GR, CA=GR, head=(540, 296, 66), mk="ring", card=dict(bg=(16, 40, 28), line=None, bub=(34, 70, 50), ink=WHT, r=75, br=61), bub=dict(kind="cloud", fill=WHT, line=GR, ink=INK),
    statues={"greek": dict(top=330), "dora": dict(top=170, head=(515, 550, 300))}, gfx={"*": (160, 400, .76), "graph": (110, 408, .86), "progress": (0, 392, 114)}, fh=440, fy=505, dkind="ring", dpos=(205, 215, 185), cpos=(475, 22, 86, 76, 6, "check"), tag=(500, 478, 60), tagk="line", pal="base", frame=False,
    gls=dict(geo=(512, 134, 488, 1112, 20, 14, (184, 206, 112), 335, 390), s=.50, y=208, x=(330, 750), end=828, **{"from": 340}, label="mid", lp=32, cap=890, cpx=44),
    pip=dict(geo=(768, 130, (486, 560), 562, [(638, 620), (580, 630), (520, 660), (470, 720), (447, 800), (443, 870), (443, 1023)], [(898, 620), (955, 630), (1010, 660), (1060, 720), (1082, 800), (1086, 870), (1086, 1023)]), s=.375, y=384, ph=220, tpx=64, lp=40, lab="side", sx=1005),
    gkind="hbars", gh=380, tp=(21, WHT, GR, INK), wst=(1050, 15, 216), wbg="paper", wl=(890, 330, 54, "round"),
    SPOT={"open": (540, 1500, 68, 940, 0, 0), "tier": (540, 922, 54, 940, 0, 1), "split": (540, 872, 56, 940, 0, 1), "s": (540, 876, 54, 940, 0, 1), "gl": (540, 970, 54, 940, 0, 1), "pr": (540, 998, 54, 940, 0, 1), "pi": (540, 1058, 54, 940, 0, 1), "machine": (540, 900, 54, 940, 0, 1), "bulk": (925, 420, 46, 285, 1, 1), "chest": (540, 1490, 72, 960, 0, 0), "waist": (890, 480, 50, 320, 1, 0), "press": (400, 1500, 64, 560, 1, 0), "photo": (170, 620, 48, 310, 1, 1), "flex": (540, 1510, 68, 900, 0, 0)})
M.SPOTS = spots({"open": "open", "orange": "tier", "cj": "tier", "shake": "split", "greek": "split", "dora": "split", "meal": "split", "kali": "split", "glasses": "gl", "progress": "pr", "pipe": "pi", "machine": "machine", "bulk": "bulk", "chest": "chest", "waist": "waist", "press": "press", "photo": "photo", "flex": "flex", "*": "s"})
SPEED, NAME = 1.15, "79_V4_1.15x"; compose, him_rows = M.compose, M.him_rows; CROPS = crops(("machine_a", "machine_c", "flex"), ("press3", (0, 0, 720, 1280)))
