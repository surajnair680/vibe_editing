"""V5, 0.90x, dark yellow: pictures fill the screen, him in a window with a yellow line in front of them."""
from vx import *
WIN = (310, 1330, 770, 1885)
class R5(Reel):
    def win(s, o, f, n): s.me(o, f, n, WIN, .43, 30, line=7, pad=20)
    def grd(s): y = np.linspace(0, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]; return (np.float32([246, 240, 226]) - 26 * y - 14 * x ** 2 * np.float32([1, 1.1, 1.5])).clip(0, 255).repeat(1, 0).astype(np.uint8)
    def scene(s, o, f, n, t, s0, k, fr):
        if k == "open": s.me(o, f, n, (100, 240, 980, 1260), .84, 40, line=9); s.msg(o, 60, 1310)
        elif k in ("orange", "cj"): put(o, s.pic(k, 1080, 1720, y=190, ph=850 if k == "orange" else None), 0, BAND); s.msg(o, 60, 222); s.win(o, f, n)
        elif k in ("shake", "greek", "dora", "meal"): put(o, s.pic(k, 1080, 1720, y=0 if k != "meal" else 60, ph={"shake": 1120, "meal": None}.get(k, 1070)), 0, BAND); s.win(o, f, n)
        elif k == "kali": put(o, s.kal(t - s0, 1080, 1720, 90), 0, BAND); s.win(o, f, n)
        elif k == "chest": s.me(o, f, n, (0, BAND, W, H), .92)
        elif k == "bulk": s.whole(o, rgb("assets/img/first_bulk.jpg"), 740, 340, BAND + 20)
        elif k == "food":
            def wood(): a = rgb(s.G + "food/food.png"); z = 1.25; y0 = 308; a = cv2.copyMakeBorder(a, 0, 260, 0, 0, cv2.BORDER_REFLECT_101)[y0:y0 + 1376, 78:942]; a = cv2.resize(a, (1080, 1720), interpolation=cv2.INTER_CUBIC); return a
            put(o, s.memo("wood", wood), 0, BAND); s.win(o, f, n); s.food(o, t, s0)
        elif k in ("scale", "glasses", "graph", "progress", "pipe"): s.win(o, f, n); getattr(s, k)(o, t, s0)
        elif k == "machine": s.whole(o, clip("machine_d", fr), 585, 248, 206); s.win(o, f, n)
        elif k == "waist": s.waist(o, t)
        elif k == "press": s.whole(o, clip("press4", fr), 967, 113, BAND)
        elif k == "photo": s.whole(o, B.tee(), 752, 328, 215)
        elif k == "flex": put(o, clip("flex_d", fr)[60:1780], 0, BAND)
YL, WHT, DK = (190, 130, 0), (255, 255, 255), (30, 26, 18)
M = R5(v="v5", A=YL, CA=(172, 114, 0), head=(540, 302, 88), mk="wave", card=dict(bg=DK, line=YL, bub=YL, ink=WHT, r=14, br=10), bub=dict(kind="box", fill=DK, line=YL, ink=WHT),
    statues={"greek": dict(top=240), "dora": dict(top=170, head=(512, 545, 320))}, gfx={"*": (40, 450, 1.), "food": (40, 450, 1.), "progress": (0, 450, 158)}, fh=600, fy=705, dkind="dark", dpos=(275, 270, 245), cpos=(600, 62, 78, 74, 5, "dark"), tag=(500, 640, 66), tagk="dark", pal="mid", frame=False,
    gls=dict(geo=(528, 202, 546, 986, 38, 14, (224, 168, 84), 365, 442), s=.80, y=128, x=(325, 772), end=1045, **{"from": 400}, label="in", lp=36, lift=34, cap=1112, cpx=52),
    pip=dict(geo=(768, 146, (530, 604), 604, [(618, 645), (560, 652), (500, 680), (440, 740), (405, 810), (392, 900), (390, 1023)], [(914, 645), (970, 652), (1030, 680), (1090, 740), (1118, 810), (1127, 900), (1127, 1023)]), s=.49, y=425, ph=265, tpx=84, lp=44, lab="side", sx=1035),
    gkind="dark", gh=660, tp=(22, DK, YL, (255, 236, 170)), wst=(1050, 15, 216), wbg="blur", wl=(890, 340, 56, "dark"),
    SPOT={"open": (540, 1555, 68, 940, 0, 1), "w": (540, 1270, 60, 960, 0, 0), "s": (540, 1262, 58, 940, 0, 1), "food": (540, 1262, 58, 940, 0, 0), "bulk": (170, 560, 48, 310, 1, 0), "chest": (540, 1560, 72, 960, 0, 0), "waist": (890, 490, 50, 310, 1, 0), "press": (400, 1500, 64, 560, 1, 0), "photo": (164, 620, 48, 300, 1, 0), "flex": (540, 1560, 70, 960, 0, 0)})
M.SPOTS = spots({"open": "open", "food": "food", "scale": "s", "glasses": "s", "graph": "s", "progress": "s", "pipe": "s", "bulk": "bulk", "chest": "chest", "waist": "waist", "press": "press", "photo": "photo", "flex": "flex", "*": "w"})
SPEED, NAME = .90, "79_V5_0.90x"; compose, him_rows = M.compose, M.him_rows; CROPS = crops(("machine_d", "flex_d"), ("press4", (0, 0, 720, 1280)), True)
