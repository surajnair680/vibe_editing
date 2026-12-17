"""reel-29 post section: the Reddit post on screen, him in a circle at the bottom left with his head popping out.
Used for edit 0 .. 18.85 s (talking about the post) and 47.31 .. end ("And yes, don't eat this").
  python3 scene.py stills            -> out/stills/post_*.png + contact sheet
  python3 scene.py frame <edit_t>    -> out/stills/f_<t>.png
Circle pop recipe from reel-23 (work/bubble.py there): one composite, alpha = circle + (1 - circle) * matte * free.
"""
import json, os, sys
import cv2, numpy as np

P = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
PLAN = json.load(open(f"{P}/work/cut_plan.json"))
SEGS = PLAN["segments"]

# ---------- layout ----------
BG = np.array([233, 230, 226], np.float32)          # BGR soft light grey (Reddit-ish page)
CARD = (40, 110, 1040, 1300)                          # x0, y0, x1, y1 of the post viewport
CARD_R = 34
CX, CY, R, RING = 540, 1590, 300, 12                  # bottom centre
SC = 0.60                                             # his 1080x1920 frame scale
SRC_FACE = (560, 860)                                 # face centre in his 1080x1920 frame
HEAD_AT = (CX + 10, CY - 205)                         # where the face centre lands on screen

POST = cv2.imread(f"{P}/refs/reddit_post.jpg")        # 1068 x 2576
PH, PW = POST.shape[:2]
PAD = 1400
POSTP = cv2.copyMakeBorder(POST, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT, value=(255, 255, 255))

# highlights in post pixels: (x0, y0, x1, y1), start, end (edit s)  -> yellow marker sweeps left to right
HL = [
    ((132, 40, 392, 92), 0.30, 0.90),         # r/Fitness_India
    ((38, 166, 1008, 228), 2.80, 4.10),       # title line 1
    ((38, 226, 148, 286), 4.10, 4.50),        # title line 2 "pain"
    ((38, 1726, 975, 1776), 11.85, 13.40),    # "Being a vegetarian you don't have many options to"
    ((38, 1774, 490, 1824), 13.40, 14.60),    # "meet your protein goals."
    ((132, 96, 496, 146), 18.20, 18.60),      # u/sleepinghardworker at "this guy"
]
# camera keys: (edit t, post x at card centre, post y at card centre, scale)
KEYS = [   # card is 1000 x 1190: centre y must stay >= 595 / scale so no blank shows above the post
    (0.00, 534, 640, 0.94), (0.30, 534, 640, 0.94), (1.30, 430, 350, 1.70),   # zoom on r/Fitness_India
    (2.30, 440, 360, 1.74),
    (2.60, 440, 360, 1.74), (3.40, 522, 600, 0.99), (5.90, 522, 600, 1.0),   # title, highlighted as he reads it
    (6.10, 522, 600, 1.0), (7.10, 535, 1040, 0.90),      # glide to the whole photo
    (8.20, 535, 1060, 0.92), (9.60, 560, 1230, 1.45),     # push into the soya chunks
    (10.90, 565, 1240, 1.52),
    (11.00, 565, 1240, 1.52), (11.80, 522, 1950, 1.00),   # glide to the text: the sentence sits high, clear of his head
    (14.90, 522, 1930, 1.03),
    (15.10, 522, 1930, 1.03), (16.10, 534, 640, 0.94),    # back to the top ("some of you vegetarian guys")
    (18.10, 534, 640, 0.96), (18.60, 420, 445, 1.35),     # "this guy" -> the username
    (18.90, 420, 445, 1.37),
]
END_KEYS = [(0.0, 535, 1150, 1.05), (1.6, 545, 1200, 1.25)]   # "And yes, don't eat this": the sandwich

def ease(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)

def cam(t, keys):
    if t <= keys[0][0]: return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if a[0] <= t <= b[0]:
            u = ease((t - a[0]) / max(b[0] - a[0], 1e-6))
            return tuple(a[i] + (b[i] - a[i]) * u for i in (1, 2, 3))
    return keys[-1][1:]

def post_with_highlights(t):
    img = POSTP.astype(np.float32)
    for (x0, y0, x1, y1), a, b in HL:
        if t < a: continue
        u = ease((t - a) / (b - a))
        xe = int(x0 + (x1 - x0) * u)
        if xe <= x0 + 2: continue
        m = np.zeros(img.shape[:2], np.float32)
        cv2.rectangle(m, (x0 + PAD, y0 + PAD), (xe + PAD, y1 + PAD), 1, -1)
        m = cv2.GaussianBlur(m, (0, 0), 2.5)
        yel = np.array([90, 225, 255], np.float32)               # BGR marker yellow, multiplied
        img = img * (1 - m[..., None]) + (img * yel / 255) * m[..., None]
    return img

yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt((xx + .5 - CX) ** 2 + (yy + .5 - CY) ** 2)
circ = np.clip(R - d + .5, 0, 1)
ring = np.clip(R + RING - d + .5, 0, 1)
# only the head breaks out: free above the centre line and within a column around the head
# (wider let his shoulder poke out of the circle and end in a hard line at his frame's edge)
free = cv2.GaussianBlur(((yy < CY) & (np.abs(xx - HEAD_AT[0]) < 290)).astype(np.float32), (0, 0), 8)   # 215 cut his hair when he leaned (reel-29 v4); his frame edge is at x 214
cmask = np.zeros((H, W), np.float32)
x0, y0, x1, y1 = CARD
cv2.rectangle(cmask, (x0 + CARD_R, y0), (x1 - CARD_R, y1), 1, -1)
cv2.rectangle(cmask, (x0, y0 + CARD_R), (x1, y1 - CARD_R), 1, -1)
for cx_, cy_ in [(x0 + CARD_R, y0 + CARD_R), (x1 - CARD_R, y0 + CARD_R), (x0 + CARD_R, y1 - CARD_R), (x1 - CARD_R, y1 - CARD_R)]:
    cv2.circle(cmask, (cx_, cy_), CARD_R, 1, -1, cv2.LINE_AA)
def down(a, n): b = np.zeros_like(a); b[n:] = a[:-n]; return b
cshadow = down(cv2.GaussianBlur(cmask, (0, 0), 22), 14) * 0.28
rshadow = down(cv2.GaussianBlur(ring, (0, 0), 18), 10) * 0.40

def card_view(t, keys):
    px, py, s = cam(t, keys)
    cw, ch = x1 - x0, y1 - y0
    M = np.float32([[s, 0, cw / 2 - (px + PAD) * s], [0, s, ch / 2 - (py + PAD) * s]])
    return cv2.warpAffine(post_with_highlights(t), M, (cw, ch), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC,
                          borderValue=(255, 255, 255))

# ---------- his frame + matte ----------
_cap = None
def src_frame(k):
    global _cap
    _cap = _cap or cv2.VideoCapture(f"{P}/raw/take1.mp4")
    _cap.set(cv2.CAP_PROP_POS_FRAMES, k); ok, f = _cap.read()
    return cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC)

_sess = _seg = None
def person(bgr, thresh=0.3, grow=6):
    global _seg
    import mediapipe as mp
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    if _seg is None:
        _seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=mpt.BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite")),
            output_confidence_masks=True))
    rgb = np.ascontiguousarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    bg = _seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)).confidence_masks[0].numpy_view()
    pm = cv2.resize((1 - bg).astype(np.float32), (bgr.shape[1], bgr.shape[0]))
    pm = cv2.dilate((pm > thresh).astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * grow + 1,) * 2))
    return cv2.GaussianBlur(pm, (0, 0), grow / 2).astype(np.float32) / 255

def matte(img, k):
    """rembg u2net_human_seg at half res, biggest blob, gated by the MediaPipe person mask. Cached per source frame."""
    global _sess
    p = f"{P}/work/matte/{k:05d}.png"
    if os.path.exists(p): return cv2.imread(p, 0)
    from rembg import new_session, remove
    _sess = _sess or new_session("u2net_human_seg")
    small = cv2.resize(img, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    a = np.array(remove(small, session=_sess, only_mask=True, post_process_mask=True))
    a = cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR)
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 128).astype(np.uint8))
    if n > 1:
        keep = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
        a = (a * cv2.dilate(keep, np.ones((9, 9), np.uint8))).astype(np.uint8)
    a = (a * person(img)).astype(np.uint8)
    os.makedirs(os.path.dirname(p), exist_ok=True); cv2.imwrite(p, a)
    return a

def matte2(img, k):
    """v2 matte (his note: head pop not looking proper; dark hair on the dark brick wall gave blobby rembg edges).
    max(rembg, MediaPipe person confidence) -> guided filter on the frame (snaps the edge to real curls)
    -> keep the biggest piece, kill wall specks outside it. Cached in work/matte2/."""
    p = f"{P}/work/matte2/{k:05d}.png"
    if os.path.exists(p): return cv2.imread(p, 0)
    import mediapipe as mp
    global _seg
    person(img)                                                   # makes sure _seg exists
    rb = matte(img, k).astype(np.float32) / 255
    rgb = np.ascontiguousarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    cm = _seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)).confidence_masks
    pm = cv2.resize(1 - cm[0].numpy_view(), (W, H), interpolation=cv2.INTER_LINEAR)
    comb = np.maximum(rb, np.clip((pm - 0.35) / 0.4, 0, 1)).astype(np.float32)
    gf = np.clip(cv2.ximgproc.guidedFilter(img, comb, 8, 8e-4), 0, 1)
    lim = cv2.dilate((comb > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    gf *= cv2.GaussianBlur(lim.astype(np.float32), (0, 0), 2.0)   # never grow more than ~6 px past the models (wall specks)
    n, lab, st, _ = cv2.connectedComponentsWithStats((gf > 0.5).astype(np.uint8))
    if n > 1:
        keep = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
        keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        gf *= cv2.GaussianBlur(cv2.dilate(keep, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.5)
    # brick specks stuck to the hair edge: an opening removes bits under ~9 px, then a 1 px soften
    gf = cv2.morphologyEx(gf.astype(np.float32), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    n, lab, st, _ = cv2.connectedComponentsWithStats((gf > 0.08).astype(np.uint8))   # loose wall/lamp dots
    if n > 1: gf *= (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]))
    gf = cv2.GaussianBlur(gf, (0, 0), 1.0)
    a = (np.clip(gf, 0, 1) * 255).astype(np.uint8)
    os.makedirs(os.path.dirname(p), exist_ok=True); cv2.imwrite(p, a)
    return a

def edit_to_src(t):
    for g in SEGS:
        L = (g["src_out"] - g["src_in"]) / g["speed"]
        if g["edit_in"] - 1e-6 <= t < g["edit_in"] + L: return g["src_in"] + (t - g["edit_in"]) * g["speed"]
    g = SEGS[-1]; return g["src_out"] - 1 / FPS

END_T0 = SEGS[-1]["edit_in"]
POST_END = SEGS[4]["edit_in"]          # 18.85: start of "But reality..."

TF_T0, TF_T1 = SEGS[7]["edit_in"], SEGS[8]["edit_in"]     # 36.03 .. 42.51 "main khud bahut saal soya chunks ... transformation"

def person_on(out, t):
    """his circle with the head breaking out, composited once over `out`"""
    k = int(round(edit_to_src(t) * FPS))
    me = src_frame(k).astype(np.float32)
    a = matte2(me.astype(np.uint8), k).astype(np.float32) / 255
    M = np.float32([[SC, 0, HEAD_AT[0] - SRC_FACE[0] * SC], [0, SC, HEAD_AT[1] - SRC_FACE[1] * SC]])
    me_s = cv2.warpAffine(me, M, (W, H), flags=cv2.INTER_AREA)
    a_s = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA)
    out *= 1 - rshadow[..., None]
    out = out * (1 - ring[..., None]) + 255 * ring[..., None]
    al = circ + (1 - circ) * a_s * free
    out = out * (1 - al[..., None]) + me_s * al[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)

def compose_post(t):
    keys, tt = (END_KEYS, t - END_T0) if t >= END_T0 else (KEYS, t)
    out = np.empty((H, W, 3), np.float32); out[:] = BG
    out *= 1 - cshadow[..., None]
    view = card_view(tt, keys)
    cm = cmask[y0:y1, x0:x1, None]
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - cm) + view * cm
    return person_on(out, t)

# ---------- transformation: before / now side by side, both clear of his head ----------
TW, TH, TGAP, TTOP = 480, 940, 40, 170               # two 480 x 940 cards, bottom at 1110 (his head starts ~1170)
TX = [(W - 2 * TW - TGAP) // 2, (W + TGAP) // 2]
def photo_card(path, cx_frac):
    im = cv2.imread(path); h, w = im.shape[:2]
    cw = int(h * TW / TH)                            # crop to the card's shape, keep the full height (face + abs)
    x = int(np.clip(cx_frac * w - cw / 2, 0, w - cw)) if cw < w else 0
    return im[:, x:x + cw] if cw < w else im
PHOTOS = [photo_card(f"{P}/assets/photos/before.jpg", 0.50), photo_card(f"{P}/assets/photos/after.jpg", 0.60)]
PIN = [TF_T0 - 0.35, TF_T0 + 3.30]                   # before nearly in at the cut (no empty first frame), now with "And as you can see"
LABELS = ["Before", "Now"]
_lbl = {}
def label_img(text):
    if text in _lbl: return _lbl[text]
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(f"{P}/../../.claude/skills/vox-explainer/example/fonts/Inter-600.ttf", 38)
    bw = int(f.getlength(text)) + 44
    im = Image.new("RGBA", (bw, 62), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, bw - 1, 61), 31, fill=(255, 255, 255, 255))
    d.text((22, 9), text, font=f, fill=(20, 20, 20, 255))
    a = np.array(im).astype(np.float32); _lbl[text] = (a[..., 2::-1], a[..., 3] / 255); return _lbl[text]

def rrect(w, h, r):
    m = np.zeros((h, w), np.float32)
    cv2.rectangle(m, (r, 0), (w - r, h), 1, -1); cv2.rectangle(m, (0, r), (w, h - r), 1, -1)
    for c in [(r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1)]: cv2.circle(m, c, r, 1, -1, cv2.LINE_AA)
    return m
TMASK = rrect(TW, TH, 30)

def compose_tf(t):
    out = np.empty((H, W, 3), np.float32); out[:] = BG
    for i in range(2):
        u = ease((t - PIN[i]) / 0.55)                 # glide up 60 px + fade in
        if u <= 0: continue
        z = 1.0 + 0.035 * ease((t - PIN[i]) / 6.0)    # slow push inside the card
        ph = PHOTOS[i]; s = max(TW / ph.shape[1], TH / ph.shape[0]) * z
        M = np.float32([[s, 0, TW / 2 - ph.shape[1] * s / 2], [0, s, TH / 2 - ph.shape[0] * s / 2]])
        card = cv2.warpAffine(ph, M, (TW, TH), flags=cv2.INTER_AREA).astype(np.float32)
        x, y = TX[i], int(TTOP + 60 * (1 - u))
        sh = np.zeros((H, W), np.float32); sh[y:y + TH, x:x + TW] = TMASK
        out *= 1 - (down(cv2.GaussianBlur(sh, (0, 0), 20), 12) * 0.30 * u)[..., None]
        m = TMASK[..., None] * u
        out[y:y + TH, x:x + TW] = out[y:y + TH, x:x + TW] * (1 - m) + card * m
        li, la = label_img(LABELS[i]); lh, lw = la.shape                 # pill above the card, never on his body
        lx, ly = x + (TW - lw) // 2, y - lh - 18
        la = la[..., None] * u
        out[ly:ly + lh, lx:lx + lw] = out[ly:ly + lh, lx:lx + lw] * (1 - la) + li * la
    return person_on(out, t)

REC_T0, REC_T1 = SEGS[6]["edit_in"], SEGS[7]["edit_in"]     # 28.83 .. 36.03, built in recipes.py
MEME_T0, MEME_T1 = SEGS[8]["edit_in"], SEGS[9]["edit_in"]   # 42.51 .. 47.31, built in meme.py

def compose(t):
    if MEME_T0 <= t < MEME_T1:
        import meme; return meme.compose_meme(t)
    if REC_T0 <= t < REC_T1:
        import recipes; return recipes.compose_recipe(t)
    if TF_T0 <= t < TF_T1:
        im = compose_tf(t)
        import reactions as R
        return R.conf_overlay(im, t) if R.CONF[0] <= t < R.CONF[1] else im
    return compose_post(t)

def is_scene(t): return t < POST_END or t >= REC_T0

if __name__ == "__main__":
    os.makedirs(f"{P}/out/stills", exist_ok=True)
    if sys.argv[1] == "frame":
        t = float(sys.argv[2]); cv2.imwrite(f"{P}/out/stills/f_{t:05.2f}.png", compose(t))
    elif sys.argv[1] == "stills":
        ts = [float(x) for x in sys.argv[2:]] or [0, 2.5, 5, 7.5, 10, 12.5, 15, 17.5]
        from PIL import Image, ImageDraw, ImageFont
        f = ImageFont.truetype(f"{P}/../../.claude/skills/vox-explainer/example/fonts/Inter-600.ttf", 30)
        th = []
        for t in ts:
            im = compose(t); cv2.imwrite(f"{P}/out/stills/post_{t:05.2f}.png", im)
            pi = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).resize((360, 640)); dr = ImageDraw.Draw(pi)
            dr.rectangle((0, 0, 120, 44), fill="black"); dr.text((10, 5), f"{t:.2f}s", font=f, fill="white"); th.append(pi)
        cols = 4; rows = (len(th) + cols - 1) // cols
        sh = Image.new("RGB", (cols * 370, rows * 650), "white")
        for i, im in enumerate(th): sh.paste(im, ((i % cols) * 370, (i // cols) * 650))
        sh.save(f"{P}/out/stills/post_contact.jpg", quality=88)
