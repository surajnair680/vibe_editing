"""V1, 1.00x, red: places close to the original, all pictures and graphics new."""
from vx import *
class R1(Reel):
    def scene(s, o, f, n, t, s0, k, fr):
        if k == "open": s.me(o, f, n, (0, 385, 1080, 1920), .90); s.msg(o, 60, 218)
        elif k in ("orange", "cj"): put(o, s.pic(k, 1080, 860, ph=860) if k == "orange" else s.pic(k, 1080, 860, y=104), 0, 385); s.msg(o, 60, 218); s.me(o, f, n, (0, 1245, 1080, 1920), .52, pad=86)
        elif k in ("shake", "greek", "dora", "meal"): put(o, s.pic(k, 1080, 760, ph=760 if k in ("shake", "meal") else None), 0, 200); s.me(o, f, n, (0, 960, 1080, 1920), .72, pad=100)
        elif k == "kali": put(o, s.kal(t - s0, 1080, 760, 0, ph=760), 0, 200); s.me(o, f, n, (0, 960, 1080, 1920), .72, pad=100)
        elif k == "chest": s.me(o, f, n, (0, BAND, W, H), 1.)
        elif k == "bulk": s.whole(o, rgb("assets/img/first_bulk.jpg"), 769, 0, BAND)
        elif k in ("food", "scale", "glasses", "graph", "progress", "pipe"): s.me(o, f, n, (70, 1385, 1010, 1920), .44, 25, (True, True, False, False)); getattr(s, k)(o, t, s0)
        elif k == "machine": s.whole(o, clip("machine_c", fr), 967, 56, BAND)
        elif k == "waist": s.waist(o, t)
        elif k == "press": put(o, fit(clip("press4", fr)[90:1237], w=1080)[:1720], 0, BAND)
        elif k == "photo": s.whole(o, B.tee(), 760, 320, 210)
        elif k == "flex": put(o, clip("flex_c", fr)[120:1840], 0, BAND)
RD, WHT = (214, 14, 40), (255, 255, 255)
M = R1(v="v1", A=RD, CA=RD, head=(540, 302, 90), mk="double", card=dict(bg=WHT, line=RD, bub=RD, ink=WHT, r=26, br=26), bub=dict(kind="oval", fill=WHT, line=RD, ink=INK),
    statues={"greek": dict(top=320), "dora": dict(top=170, head=(480, 545, 330))}, gfx={"*": (40, 450, 1.), "scale": (40, 440, 1.), "progress": (0, 455, 165)}, fh=600, fy=700, dkind="half", dpos=(500, 250, 225), cpos=(112, 400, 78, 78, 10, "dots"), tag=(500, 725, 62), tagk="sq", pal="mid", frame=False,
    gls=dict(geo=(511, 262, 526, 1022, 26, 14, (240, 150, 165), 450, 370), s=.64, y=300, x=(248, 758), end=1110, **{"from": 330}, label="in", lp=38, cap=1172, cpx=52),
    pip=dict(geo=(762, 116, (466, 546), 548, [(646, 583), (585, 590), (520, 610), (455, 660), (415, 730), (408, 860), (408, 1023)], [(882, 583), (945, 590), (1010, 610), (1070, 665), (1110, 730), (1115, 860), (1115, 1023)]), s=.49, y=425, ph=300, tpx=84, lp=44, lab="side", sx=1050),
    gkind="steps", gh=690, tp=(22, RD, (255, 255, 255), (255, 255, 255)), wst=(1080, 0, 312), wl=(898, 590, 60, "white"),
    SPOT={"open": (540, 1580, 66, 940, 0, 0), "tier": (540, 1290, 62, 960, 0, 0), "split": (540, 1012, 66, 960, 0, 0), "bulk": (925, 420, 46, 285, 1, 0), "chest": (540, 1490, 72, 960, 0, 0), "s": (540, 1318, 58, 940, 0, 1), "machine": (540, 300, 64, 960, 0, 0), "waist": (898, 440, 50, 330, 1, 0), "press": (380, 1500, 64, 620, 1, 0), "photo": (160, 620, 48, 290, 1, 0), "flex": (540, 1510, 70, 960, 0, 0)})
M.SPOTS = spots({"open": "open", "orange": "tier", "cj": "tier", "shake": "split", "greek": "split", "dora": "split", "meal": "split", "kali": "split", "bulk": "bulk", "chest": "chest", "machine": "machine", "waist": "waist", "press": "press", "photo": "photo", "flex": "flex", "*": "s"})
SPEED, NAME = 1.00, "79_V1_1.00x"; compose, him_rows = M.compose, M.him_rows; CROPS = crops(("machine_c", "flex_c"), ("press4", (0, 90, 720, 1237)))
