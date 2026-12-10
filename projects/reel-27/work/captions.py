"""reel-27 captions in the edit-like-kallawaymarketing typography (kit/compose.py Captions): Inter Bold 56, tight
tracking, white, 2-3 word phrases (his reel-13 pick), key word in a brighter red #FF4655 (Kallaway's #E0102A was too dark on the pill over footage), on the kit's soft dark pill
for B-roll. Centred on screen (his ask, 2026-12-10). Each phrase appears on its first spoken word and holds.
Words in edit time: Salman (card plays from 0.6 s), "Bhai, context kaha hai?" (from 9.6 s), his voiceover (Roman
script from the approved transcript, aligned to Scribe's word times: work/transcripts/voice_clean/words_roman.json)."""
import os, sys, json, numpy as np
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, f"{ROOT}/../../.claude/skills/edit-like-kallawaymarketing/kit")
import compose
FPS = 30
Y = 960                       # centre line
VER = "6"
SALMAN_AT, CTX_AT, CTX_SRC0, VOICE_AT = 0.6, 288 / FPS, 15 / FPS, 341 / FPS
SALMAN = ("12 se 15 reps aapki body ke liye effective nahi hai. 10 se 12 reps thoda bahut aapko farak mil "
          "jayega, lekin optimum level is 6 to 8 reps.").split()
CONTEXT = "Bhai, context kaha hai?".split()


def words():
    out = []      # Salman too, even though his clip has burned-in captions (his call, 2026-12-10)
    s = [w for w in json.load(open(f"{ROOT}/work/transcripts/salman_words.json")) if w["w"].strip() and w["s"] < 9.2]
    assert len(s) == len(SALMAN), (len(s), len(SALMAN))
    out += [{"w": r, "s": w["s"] + SALMAN_AT, "e": w["e"] + SALMAN_AT} for r, w in zip(SALMAN, s)]
    c = [w for w in json.load(open(f"{ROOT}/work/transcripts/context/words.json")) if w["w"].strip()]
    out += [{"w": r, "s": w["s"] - CTX_SRC0 + CTX_AT, "e": w["e"] - CTX_SRC0 + CTX_AT} for r, w in zip(CONTEXT, c)]
    v = json.load(open(f"{ROOT}/work/transcripts/voice_clean/words_roman.json"))
    out += [{"w": w["w"], "s": w["s"] + VOICE_AT, "e": w["e"] + VOICE_AT} for w in v]
    return out


_caps = None


class Caps(compose.Captions):
    """compose's Captions, but the red key word is the one marked *like this* in phrases.txt (none if unmarked):
    the automatic pick chose Hindi fillers ("jaise", "nikalna" over "Panvel")."""
    keys = {}

    def image(self, text, dark_text):
        if text not in self.cache:
            key = self.keys.get(text)
            saved, self.accent = self.accent, (self.accent if key else None)
            stop = compose.STOP
            compose.STOP = set(w.strip(".,!?;:\"").lower() for w in text.split(" ")) - {key.strip(".,!?;:\"").lower()} if key else stop
            try:
                im = super().image(text, dark_text)    # (compose stores it under a reused variable, so keep our own)
            finally:
                compose.STOP, self.accent = stop, saved
            self.cache[text] = im
        return self.cache[text]


def caps():
    global _caps
    if _caps is None:
        _caps = Caps(words(), serif=[], hold=0.6, accent=(255, 70, 85))
        # hand-set phrase breaks (by meaning) from work/transcripts/voice_clean/phrases.txt, mapped onto the
        # word times in order; each phrase shows from its first word's start
        txt = open(f"{ROOT}/work/transcripts/voice_clean/phrases.txt").read().replace("\n", " | ")
        ph = [p.replace("*", "").split() for p in txt.split("|") if p.strip()]
        marks = [next((w.strip("*") for w in p.split() if w.startswith("*")), None) for p in txt.split("|") if p.strip()]
        ws = _caps.words; assert sum(map(len, ph)) == len(ws), (sum(map(len, ph)), len(ws))
        out, i = [], 0
        for p in ph:
            seg = ws[i:i + len(p)]; i += len(p)
            assert [w["w"] for w in seg] == p, (p, [w["w"] for w in seg])
            out.append({"w": " ".join(p), "s": seg[0]["s"], "e": seg[-1]["e"]})
        _caps.words = out
        _caps.keys = {o["w"]: k for o, k in zip(out, marks)}
    return _caps


def phrases():
    return caps().words


def y_at(fe):
    """Centre by default. Where the centre would cover his face, the card or his physique, the caption moves:
    reaction (his face and beard) -> on his chest below the beard; context clip (face + handheld mic) -> above his head;
    lateral raise card -> under the card; mirror flexing (clips 1, 3, 4, 2) -> above his head."""
    import overlay, broll, listicle
    if fe < CTX_AT * FPS: return 1450                                 # band (work/band.py) shifts everything 200 px down: screen 1650, under the beard
    if fe < VOICE_AT * FPS: return 330
    import memes
    if memes.centred(fe): return round(memes.bottom(memes.at(fe))) + 80      # under the meme card
    if listicle.active(fe) and listicle.compact(fe): return 1250   # flexing: below his hands, on the dumbbell rack (screen 1450 under the band)
    if overlay.F_IN <= fe < overlay.F_OUT: return overlay.Y + overlay.SZ + overlay.LAB + 80
    for c, sin, f0, n in broll.plan():
        if c in (1, 3, 4, 2) and f0 <= fe < f0 + n: return 300
        if c == 33 and f0 <= fe < f0 + n: return 1560                 # struggling rep: below his arms, on the machine base
    return Y


def apply(img, fe, y=None):
    """draw the caption for edit frame fe on a BGR frame"""
    y = y or y_at(fe)
    c = caps(); text = c.word_at(fe / FPS)
    if not text: return img
    ci = c.image(text, False); h_, w_ = ci.shape[:2]
    pill = Image.new("RGBA", (w_ + 36, h_ + 8), (0, 0, 0, 0))
    ImageDraw.Draw(pill).rounded_rectangle((0, 0, w_ + 35, h_ + 7), (h_ + 8) // 2, fill=(0, 0, 0, 125))
    out = img[..., ::-1].astype(np.float32)                    # compose draws in RGB
    compose.paste(out, np.asarray(pill).astype(np.float32) / 255, compose.W / 2, y)
    compose.paste(out, ci, compose.W / 2, y)
    return np.clip(out[..., ::-1], 0, 255).astype(np.uint8)


def sig(f0, f1):
    """fingerprint of everything caption-related inside edit frames [f0, f1): phrases, times, positions, look.
    Part of each beat's file key, so a caption change re-renders only the beats it touches."""
    import hashlib
    c = caps(); items = []
    for i, w in enumerate(c.words):
        nxt = c.words[i + 1]["s"] if i + 1 < len(c.words) else 1e9
        if w["s"] * FPS < f1 and min(nxt, w["e"] + c.hold + 1) * FPS > f0:
            items.append((w["w"], c.keys.get(w["w"]), round(w["s"], 3), round(w["e"], 3), y_at(max(f0, round(w["s"] * FPS)))))
    items.append(VER)
    return hashlib.md5(repr(items).encode()).hexdigest()[:6]
