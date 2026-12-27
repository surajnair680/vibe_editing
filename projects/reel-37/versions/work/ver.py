"""5 trial versions of Day 82: same voice, cuts, sound, caption style and picture moments; new pictures, places and graphics. He is always WHOLE: the full phone frame, standing in front of his own wall
(versions/assets/wall.jpg: the same wall continued to the left and upwards; none of him is redrawn). Page coords = under the 200 px band (1080x1720).
python3 versions/work/ver.py still v1 t1 t2 ... | sheet [v..] | render v1 [low]"""
import sys, os, glob, subprocess, multiprocessing as mp
from functools import lru_cache
import cv2, numpy as np
from PIL import Image
sys.path.insert(0, "work")
import scenes as SC, captions as C, band as B
N, HOOK, BOOM, SRC = 1007, 205, 962, 28; HX = [0, 242, 484, 726, 969]; EXT, UP = 840, 960; H = 1720
G = (255, 226, 70)
# s, bottom = scale of his full frame and where its bottom edge sits (its right edge = screen right). pic = x, y, w of the picture; np = same for the scenes with no paper; pap = x, y, w of the paper;
# cap = caption for the picture scenes: centre x, y, size, max width, two lines; wall = the same for the full shots; hook = (s, bottom); fs = full shot (s, bottom)
V = {
 "v1": dict(hook=(.62, 1720), hs=(.5625, 1720), fs=(.896, 1720), pic=(0, 0, 1080), np=(0, 0, 1080), pap=(50, -885, 980), cap=(345, 1000, 66, 640, 1), wall=(540, 300, 76, 960, 0), mark=("fill", (255, 226, 70)), frame=None, inn="up", boom=556),
 "v2": dict(hook=(.75, 1720), hs=(.76, 1720), fs=(.86, 1720), pic=(34, 442, 400), np=(30, 170, 500), pap=(50, 24, 980), cap=(540, 392, 66, 960, 0), npcap=(540, 90, 66, 960, 0), wall=(540, 330, 76, 960, 0), mark=("fill", (150, 240, 150)), frame=("line", (255, 255, 255), 8), inn="left", boom=300),
 "v3": dict(hook=(.62, 1720), hs=(.5625, 1720), fs=(.896, 1720), pic=(120, 340, 840), np=(30, 60, 1020), pap=(50, 14, 980), cap=(345, 1080, 66, 640, 1), npcap=(345, 1000, 66, 640, 1), wall=(540, 320, 76, 960, 0), mark=("under", (224, 16, 42)), frame=("round", None, 40), inn="drop", boom=420),
 "v4": dict(hook=(.60, 1720), hs=(.60, 1720), fs=(.86, 1720), pic=(20, 352, 520), np=(30, 60, 610), pap=(50, 24, 980), cap=(840, 560, 62, 430, 1), npcap=(885, 420, 60, 370, 1), wall=(540, 350, 76, 960, 0), mark=("box", (24, 90, 235)), frame=("polaroid", (250, 249, 245), 20), inn="right", boom=700),
 "v5": dict(hook=(.58, 884), hs=(.5625, 1720), fs=(.88, 1720), pic=(110, 130, 860), np=(60, 130, 960), pap=(50, -885, 980), cap=(540, 66, 66, 960, 0), wall=(540, 310, 76, 960, 0), mark=("fill", (255, 176, 206)), frame=("line", (255, 210, 31), 10), inn="zoom", boom=200),
}
SPEED = {"v1": 1., "v2": 1.1, "v3": .95, "v4": 1.15, "v5": .9}                 # his speeds (same as Day 81)
PICX = {("v1", "bones"): (100, 8, 880), ("v5", "fall"): (160, 130, 760)}        # smaller here, so the study card covers nobody's hand
def place(v, n): return PICX.get((v, n)) or (V[v]["pic"] if SC.S[n][2] else V[v]["np"])
ease = lambda x: 1 - (1 - float(np.clip(x, 0, 1))) ** 3
@lru_cache(None)
def wall(): return cv2.imread("versions/assets/wall.jpg")[..., ::-1]
@lru_cache(None)
def feather():
    m = np.ones((1920, 1080), np.float32); r = np.linspace(0, 1, 70); m[:, :70] *= r; m[:70] *= r[:, None]; return m[..., None]
def him(f, s, bot, W=1080):                                             # f = his full frame rgb -> page with his whole frame, right edge on the right, bottom at bot
    p = wall().copy() if f is not None else wall(); q = p[UP:, EXT:]; m = feather(); q[:] = (f * m + q * (1 - m) + .5).astype(np.uint8)
    M = np.float32([[s, 0, W - 1920 * s], [0, s, bot - 2880 * s]]); return cv2.warpAffine(cv2.GaussianBlur(p, (0, 0), .45 / s * .8) if s < .8 else p, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
@lru_cache(None)
def picture(v, n, w):                                                  # the WHOLE picture + its frame, rgba
    q = f"versions/assets/{v}/{n}"; im = Image.open(q + (".png" if os.path.exists(q + ".png") else ".jpg")).convert("RGB"); im = np.asarray(im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)); fr = V[v]["frame"]; h = im.shape[0]
    if fr and fr[0] == "line": im = cv2.copyMakeBorder(im, *[fr[2]] * 4, cv2.BORDER_CONSTANT, value=fr[1])
    if fr and fr[0] == "polaroid": im = cv2.copyMakeBorder(im, fr[2], fr[2] * 3, fr[2], fr[2], cv2.BORDER_CONSTANT, value=fr[1])
    a = np.full(im.shape[:2], 255, np.uint8)
    if fr and fr[0] == "round":
        from PIL import ImageDraw
        g = Image.new("L", (im.shape[1] * 2, h * 2), 0); ImageDraw.Draw(g).rounded_rectangle((0, 0, g.width - 1, g.height - 1), fr[2] * 2, fill=255); a = np.asarray(g.resize((im.shape[1], h), Image.LANCZOS))
    return np.dstack([im, a])
def paper(v, n, u):                                                    # the real paper, words untouched; only the marking differs
    c, Hs = SC.paper(n); kind, col = V[v]["mark"]; c = c.astype(np.uint8).copy(); d = u * sum(h[2] - h[0] for h in Hs)
    for x0, y0, x1, y1 in Hs:
        w = min(max(d, 0), x1 - x0); d -= x1 - x0; a = (int(x0), int(y0)); b = (int(x0 + w), int(y1))
        if w <= 2: continue
        if kind == "fill": q = c[a[1]:b[1], a[0]:b[0]]; q[:] = q.astype(np.uint16) * np.uint16(col) // 255
        if kind == "under": cv2.line(c, (a[0] + 4, b[1] - 1), (b[0] - 4, b[1] - 1), col, 5, cv2.LINE_AA)
        if kind == "box": cv2.rectangle(c, (a[0] - 2, a[1]), (b[0] + 2, b[1]), col, 4, cv2.LINE_AA)
    return np.dstack([c, np.full(c.shape[:2], 255, np.uint8)])
def lay(p, im, x, y, z=1., al=1., rot=0.):                             # sub-pixel paste with a soft shadow
    h, w = im.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, z); M[0, 2] += x; M[1, 2] += y
    q = im.astype(np.float32); q = np.dstack([q[..., :3] * (q[..., 3:] / 255), q[..., 3]]); g = cv2.warpAffine(q, M, (1080, H), flags=cv2.INTER_LINEAR); a = g[..., 3:] / 255 * al
    sh = cv2.resize(cv2.GaussianBlur(cv2.resize(a, (270, 430)), (0, 0), 5), (1080, H)); sh = np.roll(sh, 10, 0)[..., None] * .5
    p[:] = (p * (1 - sh * (1 - a)) * (1 - a) + g[..., :3] * al + .5).clip(0, 255).astype(np.uint8)
def move(v, u): return {"up": (0, 90 * (1 - u)), "left": (-160 * (1 - u), 0), "drop": (0, -90 * (1 - u)), "right": (160 * (1 - u), 0), "zoom": (0, 0)}[V[v]["inn"]]
def papxy(v, n):                                                       # y below 0 = the paper's bottom edge sits there
    x, y, w = V[v]["pap"]; return x, (y if y >= 0 else -y - SC.paper(n)[0].shape[0]), w
def rects(v, n):                                                       # where picture and paper end up (page coords), for the check
    L = V[v]; k = place(v, n); q = picture(v, n, k[2]); R = [(k[0], k[1], k[0] + q.shape[1], k[1] + q.shape[0])]
    if SC.S[n][2]: x, y, w = papxy(v, n); R.append((x, y, x + w, y + SC.paper(n)[0].shape[0]))
    return R
@lru_cache(None)
def hooks(v): return {int(p[-7:-4]): cv2.imread(p, -1)[..., [2, 1, 0, 3]] for p in glob.glob(f"versions/work/hook/{v}_*.png")}
@lru_cache(None)
def boom():
    c = cv2.VideoCapture("raw/explosion.mp4"); o = {}
    for j in range(SRC + N - BOOM):
        ok, f = c.read(); assert ok
        if j >= SRC: o[BOOM + j - SRC] = f[..., ::-1]
    return o
def setcap(v):
    L = V[v]; C.SPOT.update(wall=L["wall"], split=L["cap"], np=L.get("npcap", L["cap"])); C.SPOTS[:] = [(s, "np" if k == "split" and 10.79 < s < 14.9 else k) for s, k in C.SPOTS]; C.layout.cache_clear()
def compose(v, f, i, t=None):                                                  # f = his full 1080x1920 frame rgb (None in the meme) -> finished 1080x1920 frame
    t = i / 30 if t is None else t; L = V[v]
    if i >= BOOM:                                                      # sideways clip: whole, full width; its own blurred copy fills the rest
        b = boom()[i]; p = cv2.GaussianBlur(cv2.resize(cv2.resize(b, (108, 172), interpolation=cv2.INTER_AREA), (1080, H), interpolation=cv2.INTER_CUBIC), (0, 0), 30); y = L["boom"]
        e = np.clip(np.minimum(np.arange(608), 607 - np.arange(608)) / 60, 0, 1)[:, None, None]; q = cv2.resize(b, (1080, 608), interpolation=cv2.INTER_AREA); p[y:y + 608] = (q * e + p[y:y + 608] * (1 - e) + .5).astype(np.uint8)
    else:
        n = next((k for k, q in SC.S.items() if q[0] - 1e-3 <= t < q[1] - 1e-3), None); s, bot = L["hook"] if i < HOOK else L["hs"] if n else L["fs"]; p = him(f, s, bot)
        if i < HOOK:
            if bot < H: p[bot:] = 0
            K = hooks(v); k = K[max(x for x in K if x <= i)]; a = k[..., 3:].astype(np.float32) / 255; p = (p * (1 - a) + k[..., :3] * a + .5).astype(np.uint8)
        if n:
            a, b = SC.S[n][:2]; q = ease((t - a + 1 / 30) / .28); dx, dy = move(v, q); k = place(v, n); al = 1. if v == "v1" else q
            lay(p, picture(v, n, k[2]), k[0] + (0 if v == "v1" else dx), k[1] + (0 if v == "v1" else dy), .93 + .07 * q if L["inn"] == "zoom" else 1, al)
            if SC.S[n][2]: x, y, w = papxy(v, n); r = ease((t - a - .03) / .28); dx, dy = move(v, r); lay(p, paper(v, n, float(np.clip((t - a - .25) / .5, 0, 1))), x + dx, y + dy, .93 + .07 * r if L["inn"] == "zoom" else 1, r)
    o = np.zeros((1920, 1080, 3), np.uint8); o[:H] = p; return B.apply(C.draw(o, t))
def frames(lo, hi):
    for j in range(4):
        a, b = max(lo, HX[j]), min(hi, HX[j + 1])
        if a >= b: continue
        P = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"work/final/hdr{j}.mp4", "-vf", f"trim=start_frame={a - HX[j]}:end_frame={b - HX[j]},setpts=PTS-STARTPTS,scale=in_color_matrix=bt709:in_range=tv,format=rgb24", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], stdout=subprocess.PIPE); i = a
        while len(x := P.stdout.read(1080 * 1920 * 3)) == 1080 * 1920 * 3: yield i, np.frombuffer(x, np.uint8).reshape(1920, 1080, 3); i += 1
        assert i == b, (i, b)
    for i in range(max(lo, 969), hi): yield i, None
def still(a):
    v, t = a; cv2.setNumThreads(1); setcap(v); i = round(t * 30); i, f = next(frames(i, i + 1)); os.makedirs("versions/out/st", exist_ok=True); o = compose(v, f, i); cv2.imwrite(f"versions/out/st/{v}_{t:05.2f}.png", o[..., ::-1]); return o
def part(a):
    v, j, low = a; cv2.setNumThreads(1); setcap(v); sp = SPEED[v]; M = round(N / sp); lo, hi = round(M * j / 4), round(M * (j + 1) / 4); src = lambda q: min(int(q * sp + 1e-6), N - 1); W = (540, 960) if low else (1080, 1920); o = f"versions/out/{v}_p{j}.mp4"
    P = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W[0]}x{W[1]} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset {'veryfast -crf 24' if low else 'veryfast -crf 12'} -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv {o}".split(), stdin=subprocess.PIPE); n = 0
    g = frames(src(lo), src(hi - 1) + 1); i, f = next(g)
    for q in range(lo, hi):
        while i < src(q): i, f = next(g)
        x = compose(v, f, i, q * sp / 30); P.stdin.write((cv2.resize(x, W, interpolation=cv2.INTER_AREA) if low else x).tobytes()); n += 1
    P.stdin.close(); assert P.wait() == 0 and n == hi - lo; return o
if __name__ == "__main__":
    m, A = sys.argv[1], sys.argv[2:]
    with mp.get_context("spawn").Pool(4) as P:
        if m == "still": P.map(still, [(A[0], float(t)) for t in A[1:]], chunksize=1)
        if m == "sheet":
            from PIL import ImageDraw, ImageFont
            for v in A or V:
                T = [k * 2.5 for k in range(14)] if "grid" not in os.environ else [float(x) for x in os.environ["grid"].split(",")]; R = P.map(still, [(v, t) for t in T], chunksize=1); k = 7; S = Image.new("RGB", (k * 366, (len(T) + k - 1) // k * 700), "white"); d = ImageDraw.Draw(S); ft = ImageFont.truetype(B.XB, 30)
                for q, (t, r) in enumerate(zip(T, R)): x, y = q % k * 366, q // k * 700; S.paste(Image.fromarray(r).resize((360, 640), Image.LANCZOS), (x + 3, y + 50)); d.text((x + 10, y + 8), f"{v[1]}  {t:.1f} s", font=ft, fill="black")
                S.save(f"versions/out/sheet_{v}.png")
        if m == "render":
            v = A[0]; low = "low" in A; Q = P.map(part, [(v, j, low) for j in range(4)], chunksize=1); l = f"versions/out/{v}.txt"; open(l, "w").write("".join(f"file '{os.path.basename(x)}'\n" for x in Q)); o = f"versions/out/82_{v.upper()}_{SPEED[v]:.2f}x{'-lowres' if low else ''}.mp4"
            enc = "-c:v copy" if low else "-c:v libx264 -preset medium -crf 18 -maxrate 12M -bufsize 24M -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
            sp = SPEED[v]; M = round(N / sp); rb = f"rubberband=tempo={sp}:pitchq=quality:channels=together," if sp != 1 else ""; tail = f"apad,atrim=end_sample={M * 1600}"; w = f"versions/out/{v}.wav"
            def loud(af): e = subprocess.run(["ffmpeg", "-hide_banner", "-i", "work/audio/mix.wav", "-af", af + ",ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]; return float(e.split("I:")[1].split()[0]), float(e.split("Peak:")[1].split()[0])
            I, pk = loud(rb + tail); g = min(-13.9 - I, -1 - pk); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/audio/mix.wav", "-af", f"{rb}volume={g if sp != 1 else 0:.2f}dB,{tail}", "-ar", "48000", w], check=True)   # same loudness as the posted reel
            subprocess.run(f"ffmpeg -y -v error -f concat -safe 0 -i {l} -i {w} -map 0:v -map 1:a {enc} -c:a aac -b:a 256k -movflags +faststart {o}".split(), check=True); [os.remove(x) for x in Q + [l, w]]; print(o, M, "frames", round(I, 1), "LUFS before gain")
