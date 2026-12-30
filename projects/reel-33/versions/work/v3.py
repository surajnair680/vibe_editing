"""V3, 0.95x, blue: pictures and graphics bigger, him smaller in a card at the bottom left, words beside him."""
from vx import *
ME = (60, 1375, 480, 1885)
class R3(Reel):
    def small(s, o, f, n): s.me(o, f, n, ME, .40, 34, line=7, pad=20)
    def scene(s, o, f, n, t, s0, k, fr):
        if k == "open": s.msg(o, 20, 226, 1040); s.me(o, f, n, (105, 430, 975, 1490), .84, 44, line=9)
        elif k in ("orange", "cj"): put(o, s.pic(k, 1080, 975, ph=975) if k == "orange" else s.pic(k, 1080, 975, y=219), 0, 200); s.msg(o, 20, 1190, 1040); s.small(o, f, n)
        elif k in ("shake", "greek", "dora", "meal"): put(o, s.pic(k, 1080, 1120, y={"meal": 238}.get(k, 0), ph=1120 if k == "shake" else None), 0, 200); s.small(o, f, n)
        elif k == "kali": put(o, s.kal(t - s0, 1080, 1120, 276), 0, 200); s.small(o, f, n)
        elif k == "chest": s.me(o, f, n, (0, BAND, W, H), .86)
        elif k == "bulk": s.whole(o, rgb("assets/img/first_bulk.jpg"), 769, 311, BAND)
        elif k in ("food", "scale", "glasses", "graph", "progress", "pipe"): s.small(o, f, n); getattr(s, k)(o, t, s0)
        elif k == "machine": put(o, fit(clip("machine_d", fr), w=618), 0, 200); put(o, fit(clip("machine_a", fr), w=454), 626, 200 + 1099 - 807); s.small(o, f, n)
        elif k == "waist": s.waist(o, t)
        elif k == "press": s.whole(o, clip("press5", fr), 967, 56, BAND)
        elif k == "photo": s.whole(o, B.tee(), 768, 312, 201, None)
        elif k == "flex": put(o, clip("flex_front", fr)[60:1780], 0, BAND)
BL, WHT = (20, 88, 220), (255, 255, 255); SIDE = (780, 1610, 64, 520, 1, 1)
M = R3(v="v3", A=BL, CA=BL, head=(540, 314, 96), mk="box", card=dict(bg=BL, line=None, bub=WHT, ink=INK, r=40, br=60), bub=dict(kind="talk", fill=BL, line=BL, ink=WHT),
    statues={"greek": dict(top=370), "dora": dict(top=210, head=(505, 545, 300))}, gfx={"*": (10, 480, 1.06), "graph": (10, 450, 1.06), "progress": (0, 465, 172)}, fh=610, fy=715, dkind="scale", dpos=(240, 300, 232), cpos=(545, 160, 73, 73, 6, "page"), tag=(500, 690, 74), tagk="pill", pal="top", frame=True,
    gls=dict(geo=(510, 186, 590, 1108, 26, 14, (128, 112, 160), 330, 430), s=.90, y=112, x=(262, 742), end=1190, **{"from": 380}, label="mid", lp=31, cap=1262, cpx=58, synth=True),
    pip=dict(geo=(765, 110, (508, 582), 585, [(655, 620), (600, 630), (540, 665), (490, 730), (473, 800), (470, 890), (470, 1023)], [(876, 620), (930, 628), (985, 660), (1035, 730), (1045, 800), (1047, 890), (1047, 1023)]), s=.59, y=436, ph=300, tpx=90, lp=50, lab="side", sx=1005),
    gkind="arrows", gh=715, tp=(23, BL, (255, 255, 255), (255, 255, 255)), wst=(1080, 0, 312), wl=(168, 420, 58, "solid"),
    SPOT={"open": (540, 1575, 68, 960, 0, 1), "side": SIDE, "bulk": (156, 420, 46, 285, 1, 0), "chest": (540, 1560, 72, 960, 0, 0), "waist": (898, 470, 54, 330, 1, 0), "press": (380, 1500, 64, 620, 1, 0), "photo": (157, 600, 48, 290, 1, 1), "flex": (540, 1560, 70, 960, 0, 0)})
M.SPOTS = spots({"open": "open", "bulk": "bulk", "chest": "chest", "waist": "waist", "press": "press", "photo": "photo", "flex": "flex", "*": "side"})
SPEED, NAME = .95, "79_V3_0.95x"; compose, him_rows = M.compose, M.him_rows; CROPS = crops(("machine_d", "machine_a", "flex_front"), ("press5", (0, 0, 720, 1280)), True)
