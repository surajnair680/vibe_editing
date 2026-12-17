"""reel-29 captions: Roman Hinglish, chunks of at most 4 words split evenly per sentence, each word slides in from the
right with an eased fade as it is spoken (his taste), white Inter Bold with a soft shadow, a few key words in yellow.
Centred at y CAP_Y on every frame (over his chest in the plain parts, over the circle in the post / recipe scenes).
Drawn at sub-pixel positions (warpAffine on premultiplied RGBA).
"""
import json, re
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import scene as S

CAP_Y = 1640                    # line centre; circle spans 1290..1890, face meme box ends 1584
SIZE = 56
FONT = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", SIZE)
WHITE, KEY = (255, 255, 255), (255, 211, 77)
SPACE = 16
MAXW = 580                      # fits inside the circle at CAP_Y

TR = {"पे": "pe", "मैंने": "maine", "एक": "ek", "देखा": "dekha", "यहाँ": "yahan", "इसने": "isne", "के": "ke",
      "अंदर": "andar", "डाला": "daala", "है": "hai", "और": "aur", "वो": "woh", "ऐसे": "aise", "ही": "hi", "खा": "kha",
      "रहा": "raha", "है।": "hai.", "ये": "ye", "कि": "ki", "कुछ": "kuch", "खास": "khaas", "नहीं": "nahi", "कर": "kar",
      "लो,": "lo,", "लो।": "lo.", "मैं": "main", "खुद": "khud", "बहुत": "bahut", "साल": "saal", "खाकर": "khaakar",
      "मेरा": "mera", "किया": "kiya", "अगर": "agar", "कोई": "koi", "तुम्हें": "tumhe", "बोलता": "bolta",
      "अच्छा": "accha", "बनाने": "banane", "लिए": "liye", "करना": "karna", "पड़ेगा,": "padega,"}
KEYS = {"soya", "protein", "boring", "bland", "taste", "cooking", "skills", "transformation", "tasty", "vegetarian",
        "pain", "screenshot", "physique", "listen"}

def load_words():
    out = []
    for x in json.load(open(f"{S.P}/work/edit_words.json")):
        w = TR.get(x["w"], x["w"]).replace('"', "").replace("“", "").replace("”", "")
        if w == "r/fitnessindia": w = "r/Fitness_India"
        out.append(dict(w=w, s=x["s"], e=x["e"]))
    return out

def chunks(words):
    sents, cur = [], []
    for i, x in enumerate(words):
        if cur and x["s"] - cur[-1]["e"] > 0.28: sents.append(cur); cur = []
        cur.append(x)
        if re.search(r"[.,!?]$", x["w"]): sents.append(cur); cur = []
    if cur: sents.append(cur)
    out = []
    for s in sents: out += split(s)
    return out

def split(s):
    """fewest lines (each <= 4 words, <= MAXW), then the most even widths"""
    from functools import lru_cache
    n = len(s)
    @lru_cache(None)
    def best(i):                       # (lines, worst width) for s[i:]
        if i == n: return (0, 0, ())
        r = None
        for j in range(i + 1, min(n, i + 4) + 1):
            w = line_w(s[i:j])
            if w > MAXW and j > i + 1: break
            l, m, cuts = best(j)
            cand = (l + 1, max(m, w), (j,) + cuts)
            if r is None or cand[:2] < r[:2]: r = cand
        return r
    cuts, i, parts = best(0)[2], 0, []
    for j in cuts: parts.append(s[i:j]); i = j
    return parts

_d = ImageDraw.Draw(Image.new("L", (1, 1)))
def clean(w): return re.sub(r"[.,!?]+$", "", w)          # captions drop end punctuation
def word_w(w): return _d.textlength(clean(w), font=FONT)
def line_w(p): return sum(word_w(x["w"]) for x in p) + SPACE * (len(p) - 1)

_spr = {}
def sprite(w):
    """premultiplied BGRA float sprite with a soft shadow, padded"""
    if w in _spr: return _spr[w]
    t = clean(w); col = KEY if clean(w).lower() in KEYS else WHITE
    pw, ph = int(word_w(w)) + 40, SIZE + 50
    a = Image.new("L", (pw, ph), 0); ImageDraw.Draw(a).text((20, 14), t, font=FONT, fill=255)
    sh = a.filter(ImageFilter.GaussianBlur(7)); sh = np.array(sh, np.float32) / 255 * 0.55
    sh = np.roll(sh, 4, axis=0)
    al = np.array(a, np.float32) / 255
    A = al + sh * (1 - al)
    rgb = np.zeros((ph, pw, 3), np.float32); rgb[:] = col[::-1]
    pre = np.dstack([rgb * al[..., None], A])            # shadow is black: contributes alpha only
    _spr[w] = pre; return pre

WORDS = load_words(); CHUNKS = chunks(WORDS)
SPANS = []
for i, c in enumerate(CHUNKS):
    end = CHUNKS[i + 1][0]["s"] if i + 1 < len(CHUNKS) and CHUNKS[i + 1][0]["s"] - c[-1]["e"] < 0.6 else c[-1]["e"] + 0.35
    SPANS.append((c[0]["s"] - 0.03, end))

def ease(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3

def draw(im, t):
    k = next((i for i, (a, b) in enumerate(SPANS) if a <= t < b), None)
    if k is None: return im
    c = CHUNKS[k]; lw = line_w(c)
    out = im.astype(np.float32); x = S.W / 2 - lw / 2
    for wd in c:
        u = ease((t - (wd["s"] - 0.03)) / 0.18)
        if u > 0:
            spr = sprite(wd["w"]); ph, pw = spr.shape[:2]
            dx = x - 20 + 26 * (1 - u); dy = CAP_Y - SIZE * 0.62 - 14
            M = np.float32([[1, 0, dx], [0, 1, dy]])
            layer = cv2.warpAffine(spr, M, (S.W, S.H), flags=cv2.INTER_LINEAR)
            a = layer[..., 3:4] * u
            out = out * (1 - a) + layer[..., :3] * u
        x += word_w(wd["w"]) + SPACE
    return np.clip(out, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    for c, (a, b) in zip(CHUNKS, SPANS): print(f"{a:6.2f}-{b:6.2f}  " + " ".join(clean(x["w"]) for x in c))
