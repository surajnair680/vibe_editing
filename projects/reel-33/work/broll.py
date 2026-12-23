"""v7: his gym clips and photos, full screen, with the HDR look on his body only (never the gym or his talking shots).
body(rgb): soft matte of skin + clothes (MediaPipe multiclass, gated to the main person). grade(rgb, s): hdr inside it.
Selfie beat: tape around the waist, then the waist grows week 1 to 4 (work/gen/waist_2..4.png, made with Codex)."""
import cv2, numpy as np, os, sys
sys.path.insert(0, "work"); import hdr as H
from PIL import Image, ImageDraw, ImageFont
W, HH = 1080, 1920
_seg = None
FACE = 0.5                                                  # his note: a little HDR on the face too, so its skin matches the arms
def body(rgb, face=None):
    global _seg
    face = FACE if face is None else face
    import mediapipe as mp
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    if _seg is None:
        _seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(output_confidence_masks=True,
            base_options=mpt.BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite"))))
    m = _seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb))).confidence_masks
    v = [x.numpy_view().squeeze() for x in m]               # 1 hair + beard, 2 body skin, 3 face skin, 4 clothes
    a = np.clip(v[2] + v[4] + face * (v[1] + v[3]), 0, 1).astype(np.float32)
    a = cv2.resize(a, (rgb.shape[1], rgb.shape[0]))
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .2).astype(np.uint8))
    if n > 1:                                               # keep pieces of him, drop small far-away people
        keep = [i for i in range(1, n) if st[i, 4] > .12 * st[1:, 4].max()]
        a = a * cv2.dilate(np.isin(lab, keep).astype(np.uint8), np.ones((25, 25))).astype(np.float32)
    return cv2.GaussianBlur(a, (0, 0), 9)
def grade(rgb, s=1.0):
    g = cv2.cvtColor(H.hdr(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), s), cv2.COLOR_BGR2RGB)
    a = body(rgb)[..., None]
    return (g * a + rgb * (1 - a) + .5).clip(0, 255).astype(np.uint8)
# clip: file, start in the clip, crop (x, y, w) at 9:16 in upright source pixels
CLIPS = {"machine": ("raw/gym1.mp4", 1.15, (190, 250, 720)), "press": ("raw/gym2.mp4", 42.5, (0, 60, 680)),
         "flex": ("raw/gym4.mp4", 10.0, (150, 210, 860))}
def crop(f, name):
    x, y, w = CLIPS[name][2]; h = round(w * 16 / 9)
    return cv2.resize(f[y:y+h, x:x+w], (W, HH), interpolation=cv2.INTER_LANCZOS4)
FONT = lambda n: ImageFont.truetype("fonts/Inter-Bold.ttf" if os.path.exists("fonts/Inter-Bold.ttf") else __import__('subprocess').run(['fc-match','-f','%{file}','Inter:bold'],capture_output=True,text=True).stdout, n)
def selfie(k):                                              # k = week 1..4, whole height, his face and waist in frame
    im = cv2.cvtColor(cv2.imread("assets/img/selfie_lean.jpg" if k == 1 else f"work/gen/waist_{k}.png"), cv2.COLOR_BGR2RGB)
    im = cv2.resize(im, (1080, 1622), interpolation=cv2.INTER_LANCZOS4)[10:]
    s = 1920 / im.shape[0]; im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_LANCZOS4)[:1920]
    im = im[:, 165:1245]
    return grade(im, .7) if k == 1 else im.copy()
# tape ends on screen: (left x, right x where his arm starts, y, sag)
TAPE = {1: (262, 712, 1425, 26), 2: (250, 712, 1425, 28), 3: (205, 722, 1425, 34), 4: (62, 745, 1425, 48)}
def tape(im, k, p=1.0):
    S = 3; xl, xr, y, sag = TAPE[k]; n = 240; T = 23
    t = np.linspace(0, p, n); x = xl + (xr - xl) * t; yy = y + sag * np.sin(np.pi * np.clip(t, 0, 1)) - 14 * t
    L = Image.new("RGBA", (W * S, 260 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); oy = y - 120
    P = lambda a, b: (a * S, (b - oy) * S)
    d.polygon([P(a, b - T) for a, b in zip(x, yy)] + [P(a, b + T) for a, b in zip(x[::-1], yy[::-1])], fill=(255, 208, 40, 255))
    for i, a in enumerate(np.arange(xl + 9, x[-1], 13)):    # ticks, no numbers
        b = np.interp(a, x, yy); d.line([P(a, b - T), P(a, b - T + (24 if i % 5 == 0 else 13))], fill=(25, 25, 25, 255), width=3 * S)
    L = np.array(L.resize((W, 260), Image.LANCZOS)).astype(np.float32); a = L[..., 3:] / 255
    sh = cv2.GaussianBlur(np.roll(a[..., 0], 8, 0), (0, 0), 7)[..., None] * .45
    curve = 1 - .28 * np.clip(1 - np.minimum(np.arange(W) - xl, 400) / 70, 0, 1)[None, :, None]      # darker as it turns away
    r = im[oy:oy+260].astype(np.float32); r = r * (1 - sh); im[oy:oy+260] = (r * (1 - a) + L[..., :3] * curve * a).clip(0, 255)
    return im
def label(im, txt):
    P = Image.fromarray(im); d = ImageDraw.Draw(P); f = FONT(76); w = d.textlength(txt, font=f)
    d.rectangle((1020 - w - 52, 300, 1020, 412), fill=(0, 0, 0)); d.text((1020 - w - 26, 356), txt, font=f, fill="white", anchor="lm")
    return np.array(P)
def bubble(im):                                             # cloud on the meal panel: "I'm bulking bro"
    S = 3; L = Image.new("L", (W * S, 760 * S), 0); d = ImageDraw.Draw(L)
    for x, y, r in [(700, 130, 62), (765, 88, 66), (850, 76, 68), (935, 92, 66), (995, 138, 58), (940, 185, 62), (850, 196, 66), (760, 188, 62), (850, 135, 90), (640, 214, 20), (606, 238, 12)]:
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    m = np.array(L.resize((W, 760), Image.LANCZOS)); o = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    f = im.astype(np.float32); o = o[..., None] / 255.; m = m[..., None] / 255.
    f = f * (1 - o) + 20 * o; f = f * (1 - m) + 255 * m; P = Image.fromarray(f.astype(np.uint8)); d = ImageDraw.Draw(P)
    for t, y in (("I'm bulking", 108), ("bro", 164)): d.text((850, y), t, font=FONT(50), fill=(15, 15, 15), anchor="mm")
    return np.array(P)
def photo():
    im = cv2.cvtColor(cv2.imread("assets/img/red_tee_cable.jpg"), cv2.COLOR_BGR2RGB)
    return grade(im[200:2120], 1.0)
