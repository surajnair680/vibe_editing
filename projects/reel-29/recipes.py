"""reel-29 recipe part (edit 28.83 .. 36.03): "You can follow this tasty recipe, this, this, or even this. Screenshot kar lo".
One screenshot-ready card per recipe (Codex dish photo, title, macros, ingredients, method, credit), him in the circle below.
Card PNGs are drawn once and cached in work/recipe_cards/. Recipe text condensed from assets/recipes/*.md.
"""
import os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import scene as S

P = S.P
T0, T1 = S.SEGS[6]["edit_in"], S.SEGS[7]["edit_in"]          # 28.83 .. 36.03
# card switches on "this" (31.14), "this" (32.40), "even this" (33.55)
SWITCH = [T0, T0 + 2.27, T0 + 3.53, T0 + 4.68]
SLIDE = 0.38
FD = "/usr/share/fonts/opentype/inter/"
F = lambda w, s: ImageFont.truetype(FD + f"Inter-{w}.otf", s)
INK, GREY, ACC = (24, 24, 24), (110, 110, 110), (214, 92, 28)      # accent: warm masala orange

RECIPES = [
    dict(img="dish1_cheesy", title="Cheesy Soya Chunks", macros=["57 g protein", "586 kcal", "15 min"],
         ing=["100 g dry soya chunks", "30 g onion, 2 garlic cloves", "1 packet Maggi masala", "2 tbsp malai",
              "1 cheese slice", "1 tsp butter, salt, pepper"],
         steps=["Boil soya 10 min. Squeeze dry, add salt and pepper.", "Fry onion and garlic in butter.",
                "Add 50 ml water and the Maggi masala.", "Stir in malai, then the cheese slice till it melts.",
                "Add the soya. Toss for 2 min."],
         credit="Recipe: Bhaarat Chaudhary"),
    dict(img="dish2_lemon", title="Lemon Garlic Soya", macros=["60 g protein", "776 kcal", "25 min"],
         ing=["110 g dry soya chunks", "2 tsp ginger-garlic paste", "Cornflour, chilli, coriander powder",
              "3 tsp ghee, 2 tsp butter", "7 garlic cloves, 2 green chillies", "1 lemon, fresh coriander"],
         steps=["Boil soya 5 min with salt, sugar and ginger-garlic paste. Squeeze.",
                "Coat in cornflour, spices and ghee. Pan fry 12 min till crisp.",
                "Fry garlic and chillies in oil and butter.",
                "Add coriander, cornflour, 60 ml water, lemon juice.", "Toss the soya in the thick sauce."],
         credit="Recipe: Ralston D'Souza (@feastlyfit)"),
    dict(img="dish3_chukauni", title="Soya Chukauni", macros=["42 g protein", "467 kcal", "20 min"],
         ing=["60 g dry soya chunks", "200 g low fat curd", "40 g onion, 1 green chilli",
              "Ginger-garlic paste, 2 garlic cloves", "Turmeric, chilli, coriander powder", "Ghee, oil, kasuri methi"],
         steps=["Boil soya 5 min. Squeeze.", "Ghee, spices, ginger-garlic paste. Add soya, cook 5 min.",
                "Add onion, chilli and coriander.", "Whisk curd with salt and garlic.",
                "Tadka of turmeric, chilli, methi into the curd. Pour over the soya."],
         credit="Recipe: @aishwaryasonvane via @feastlyfit"),
    dict(img="dish4_tikki", title="Soya Tikki", macros=["41 g protein", "494 kcal", "40 min"],
         ing=["50 g dry soya chunks", "100 g boiled potato", "20 g besan", "30 g onion",
              "Salt, chilli, house spices", "1 tsp ghee, 200 g dahi"],
         steps=["Boil soya, drain, grind in a mixer.", "Mash with potato, besan, onion and spices.",
                "Shape into 4 to 5 flat tikkis.", "Cook in ghee, 10 min a side, till crisp.", "Serve with dahi."],
         credit="Recipe: Alay Shah"),
]

CW, CH, CX0, CY0 = 1000, 1020, 40, 95           # card bottom 1115, his hair starts ~1170
PH = 440                                        # photo height

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def make_card(i):
    p = f"{P}/work/recipe_cards/card{i + 1}.png"
    if os.path.exists(p): return Image.open(p)
    r = RECIPES[i]
    im = Image.new("RGBA", (CW, CH), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    ph = cv2.cvtColor(cv2.imread(f"{P}/assets/recipes/{r['img']}.png"), cv2.COLOR_BGR2RGB)
    h, w = ph.shape[:2]; s = max(CW / w, PH / h)
    ph = cv2.resize(ph, (int(w * s + .5), int(h * s + .5)), interpolation=cv2.INTER_AREA)
    y = (ph.shape[0] - PH) // 2; x = (ph.shape[1] - CW) // 2
    im.paste(Image.fromarray(ph[y:y + PH, x:x + CW]), (0, 0))
    # number chip on the photo
    d.rounded_rectangle((24, 24, 24 + 92, 24 + 52), 26, fill=(255, 255, 255, 235))
    d.text((70, 50), f"{i + 1}/4", font=F("Bold", 28), fill=INK, anchor="mm")
    yy = PH + 26
    d.text((40, yy), r["title"], font=F("Bold", 50), fill=INK); yy += 70
    x = 40
    for k, m in enumerate(r["macros"]):
        f = F("SemiBold", 26); tw = d.textlength(m, font=f)
        fill, col = ((255, 236, 222), ACC) if k == 0 else ((241, 241, 241), INK)
        d.rounded_rectangle((x, yy, x + tw + 32, yy + 44), 22, fill=fill); d.text((x + 16, yy + 22), m, font=f, fill=col, anchor="lm")
        x += tw + 44
    yy += 68
    colw, gap = 400, 40
    d.text((40, yy), "Ingredients", font=F("Bold", 28), fill=ACC)
    d.text((40 + colw + gap, yy), "Method", font=F("Bold", 28), fill=ACC)
    yy += 44
    f = F("Medium", 25); lh = 33
    yl = yy
    for t in r["ing"]:
        for j, line in enumerate(wrap(d, t, f, colw - 22)):
            if j == 0: d.ellipse((42, yl + 12, 50, yl + 20), fill=ACC)
            d.text((62, yl), line, font=f, fill=INK); yl += lh
        yl += 6
    yr, xr = yy, 40 + colw + gap
    for k, t in enumerate(r["steps"]):
        d.text((xr, yr), f"{k + 1}", font=F("Bold", 25), fill=ACC)
        for line in wrap(d, t, f, CW - xr - 40 - 30):
            d.text((xr + 30, yr), line, font=f, fill=INK); yr += lh
        yr += 6
    d.text((40, CH - 46), r["credit"], font=F("Regular", 22), fill=GREY)
    os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p)
    return im

_cards = {}
def card_arr(i):
    if i not in _cards:
        a = np.array(make_card(i).convert("RGB"))[..., ::-1].astype(np.float32)
        _cards[i] = a
    return _cards[i]

CM = S.rrect(CW, CH, 34)
def compose_recipe(t):
    out = np.empty((S.H, S.W, 3), np.float32); out[:] = S.BG
    k = max(j for j in range(4) if t >= SWITCH[j])
    u = S.ease((t - SWITCH[k]) / SLIDE) if k > 0 else 1.0
    layers = [(k, (1 - u) * (S.W + 20))]                     # new card slides in from the right
    if k > 0 and u < 1: layers.insert(0, (k - 1, -u * (S.W + 20)))   # old one leaves to the left
    for i, dx in layers:
        x = int(round(CX0 + dx))
        sh = np.zeros((S.H, S.W + 2400), np.float32)
        sh[CY0:CY0 + CH, x + 1200:x + 1200 + CW] = CM
        out *= 1 - (S.down(cv2.GaussianBlur(sh[:, 1200:1200 + S.W], (0, 0), 22), 14) * 0.28)[..., None]
        xa, xb = max(0, x), min(S.W, x + CW)
        if xb <= xa: continue
        m = CM[:, xa - x:xb - x, None]
        out[CY0:CY0 + CH, xa:xb] = out[CY0:CY0 + CH, xa:xb] * (1 - m) + card_arr(i)[:, xa - x:xb - x] * m
    return S.person_on(out, t)

def in_range(t): return T0 <= t < T1
