"""reel-29 captions: Roman Hinglish, chunks of at most 4 words split evenly per sentence, each word slides in from the
right with an eased fade as it is spoken (his taste), white Inter Bold with a soft shadow, a few key words in yellow.
All captions centred on screen (his note); dark text where the centre is white.
Drawn at sub-pixel positions (warpAffine on premultiplied RGBA).
"""
import json, re
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import scene as S

FONTS = {}
def font(size):
    if size not in FONTS: FONTS[size] = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", size)
    return FONTS[size]
def layout(t):
    """(line centre y, font size, max line width). His notes: all captions in the centre of the screen, but moved down
    where they land on his beard (plain talking head) and a little down on the Before/Now photos."""
    if S.TF_T0 <= t < S.TF_T1:                                    # never on the physique photos (end at 1110): in his circle
        import reactions as R
        if R.CONF[0] <= t < R.CONF[1]: return 1650, 66, 600      # below the face meme box (ends 1584)
        return 1548, 66, 600                                     # just under his beard
    if S.REC_T0 <= t < S.REC_T1: return 1118, 60, 940            # on the recipe card's bottom border, above his head: recipe stays screenshot-clear
    if not S.is_scene(t): return 1225, 78, 940                    # plain talking head: just below the beard
    return 960, 78, 940

def dark_bg(t):
    """the centre is white there (recipe card text, the post's caption paragraph): use dark text"""
    return S.REC_T0 <= t < S.REC_T1 or 11.0 <= t < 15.1
WHITE, KEY = (255, 255, 255), (255, 211, 77)
INK, INK_KEY = (24, 24, 24), (214, 92, 28)      # dark text on the light grey page (whisper meme gap)
SPACE = 16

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
    for s in sents: out += split(s, *layout(s[0]["s"])[1:])
    return out

def split(s, size, maxw):
    """fewest lines (each <= 4 words, <= MAXW), then the most even widths"""
    from functools import lru_cache
    n = len(s)
    @lru_cache(None)
    def best(i):                       # (lines, worst width) for s[i:]
        if i == n: return (0, 0, ())
        r = None
        for j in range(i + 1, min(n, i + 4) + 1):
            w = line_w(s[i:j], size)
            if w > maxw and j > i + 1: break
            l, m, cuts = best(j)
            cand = (l + 1, max(m, w), (j,) + cuts)
            if r is None or cand[:2] < r[:2]: r = cand
        return r
    cuts, i, parts = best(0)[2], 0, []
    for j in cuts: parts.append(s[i:j]); i = j
    return parts

_d = ImageDraw.Draw(Image.new("L", (1, 1)))
def clean(w): return re.sub(r"[.,!?]+$", "", w)          # captions drop end punctuation
def word_w(w, size): return _d.textlength(clean(w), font=font(size))
def line_w(p, size): return sum(word_w(x["w"], size) for x in p) + SPACE * (len(p) - 1)

_spr = {}
def sprite(w, size, dark=False):
    """premultiplied BGRA float sprite with a soft shadow, padded"""
    if (w, size, dark) in _spr: return _spr[(w, size, dark)]
    t = clean(w); key = clean(w).lower() in KEYS
    col = (INK_KEY if key else INK) if dark else (KEY if key else WHITE)
    pw, ph = int(word_w(w, size)) + 40, size + 50
    a = Image.new("L", (pw, ph), 0); ImageDraw.Draw(a).text((20, 14), t, font=font(size), fill=255)
    al = np.array(a, np.float32) / 255
    rgb = np.zeros((ph, pw, 3), np.float32); rgb[:] = col[::-1]
    if dark:                                             # white halo so it lifts off the text behind it
        halo = np.array(a.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(5)), np.float32) / 255
        halo = halo * 0                                  # the pill does the job now
        A = al + halo * (1 - al)
        pre = np.dstack([rgb * al[..., None] + 255 * (halo * (1 - al))[..., None], A])
    else:
        sh = np.array(a.filter(ImageFilter.GaussianBlur(7)), np.float32) / 255 * 0.8
        sh = np.roll(sh, 4, axis=0)
        A = al + sh * (1 - al)
        pre = np.dstack([rgb * al[..., None], A])        # shadow is black: contributes alpha only
    _spr[(w, size, dark)] = pre; return pre

WORDS = load_words(); CHUNKS = chunks(WORDS)
SPANS = []
for i, c in enumerate(CHUNKS):
    end = CHUNKS[i + 1][0]["s"] if i + 1 < len(CHUNKS) and CHUNKS[i + 1][0]["s"] - c[-1]["e"] < 0.6 else c[-1]["e"] + 0.35
    SPANS.append((c[0]["s"] - 0.03, end))

def ease(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3

def draw(im, t):
    k = next((i for i, (a, b) in enumerate(SPANS) if a <= t < b), None)
    if k is None: return im
    c = CHUNKS[k]; size = layout(c[0]["s"])[1]; cy = layout(t)[0]; lw = line_w(c, size)   # y follows the frame at scene cuts
    out = im.astype(np.float32); x = S.W / 2 - lw / 2
    if dark_bg(t):                                       # over text: a white pill behind the whole line
        u0 = ease((t - (c[0]["s"] - 0.03)) / 0.18)
        px, ph2 = 30, int(size * 0.78)
        x0, x1, y0, y1 = int(x - px), int(x + lw + px), int(cy - ph2), int(cy + ph2)
        pill = np.zeros((S.H, S.W), np.float32)
        cv2.rectangle(pill, (x0 + ph2, y0), (x1 - ph2, y1), 1, -1)
        cv2.circle(pill, (x0 + ph2, cy), ph2, 1, -1, cv2.LINE_AA); cv2.circle(pill, (x1 - ph2, cy), ph2, 1, -1, cv2.LINE_AA)
        sh = cv2.GaussianBlur(np.roll(pill, 8, axis=0), (0, 0), 14) * 0.25 * u0
        out *= 1 - sh[..., None]
        out = out * (1 - pill[..., None] * u0) + 255 * pill[..., None] * u0
    for wd in c:
        u = ease((t - (wd["s"] - 0.03)) / 0.18)
        if u > 0:
            spr = sprite(wd["w"], size, dark_bg(t)); ph, pw = spr.shape[:2]
            dx = x - 20 + 26 * (1 - u); dy = cy - size * 0.62 - 14
            M = np.float32([[1, 0, dx], [0, 1, dy]])
            layer = cv2.warpAffine(spr, M, (S.W, S.H), flags=cv2.INTER_LINEAR)
            a = layer[..., 3:4] * u
            out = out * (1 - a) + layer[..., :3] * u
        x += word_w(wd["w"], size) + SPACE
    return np.clip(out, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    for c, (a, b) in zip(CHUNKS, SPANS): print(f"{a:6.2f}-{b:6.2f}  " + " ".join(clean(x["w"]) for x in c))
