"""reel-24 text + cards over the cut, in the look of refs/ref.mp4 (Brazilian podcast reel):
small Anton caps lines, a big yellow Bodoni italic accent word, big Anton punch words with a yellow glow,
one black card with Bodoni Bold caps wiping in, one light grid-paper card with a yellow word.
Two font families only (Anton + Bodoni 72), white + yellow #FFD41E.

usage (from projects/reel-24):
  python3 work/text_scene.py still 12.9        one full-size frame -> out/stills/still_12.90.jpg
  python3 work/text_scene.py stills            contact sheet every 2.5 s + beat frames
  python3 work/text_scene.py sample 7.8 12.8   1080x1920 range with music + SFX -> out/samples/
  python3 work/text_scene.py draft | full
"""
import sys, json, subprocess, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from text_fx import Word, punch, text_width, sprite, premul, place, ease, WHITE, YELLOW, FPS, F

FF = os.path.expanduser("~/.local/bin/ffmpeg")
CUT = "out/cut_1080.mp4"
WORDS = json.load(open("work/cut_words.json"))
END = 27.16
TAIL = 0.6           # last frame held while the fade to black plays
FADE = 0.5
LEAD = 0.04          # entrances start 1 frame before the word
CX = 610             # centre of her chest in the close-up
CXW = 540            # centre for the wide crop


def at(word, after=0.0):
    return next(t for t, w, e in WORDS if w == word and t >= after) - LEAD


def centred(text, fname, size, cx, y, t_in, t_out, color=WHITE, kind="rise", **kw):
    return Word(text, fname, size, color, cx - text_width(text, fname, size, kw.get("tracking", 0.0)) / 2, y,
                t_in, t_out, kind=kind, **kw)


class Card:
    """Full-frame card that dissolves in and out over 3 frames. style: black | grid"""

    def __init__(self, style, t_in, t_out):
        self.t_in, self.t_out = t_in, t_out
        H, W = 1920, 1080
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
        if style == "black":
            base = 34 - 26 * np.clip(r / 0.7, 0, 1)                           # soft centre light
            streak = 4 * (0.5 + 0.5 * np.cos(xx / W * np.pi * 46)) * np.clip(1 - r * 1.4, 0, 1)
            img = np.repeat((base + streak)[..., None], 3, 2)
        else:
            img = np.full((H, W, 3), 250, np.float32)
            g = ((xx % 72) < 2) | ((yy % 72) < 2)
            fade = np.clip(1 - r / 0.62, 0, 1) ** 0.8                            # grid fades out to the edges
            img -= (g * 38 * fade)[..., None]
        self.img = img.astype(np.uint8)

    def draw(self, f, t):
        if t < self.t_in or t > self.t_out:
            return
        a = min(1.0, (t - self.t_in) / (3 * F) + 1e-3, (self.t_out - t) / (3 * F))
        f[:] = (f * (1 - a) + self.img * a).astype(np.uint8)


class Wipe:
    """Bodoni Bold caps line revealed left to right with a soft edge (ref "NAO E BOM SUFICIENTE"),
    0.36 s, sharpening as it goes; floats up slowly; blur-fades out in 3 frames."""

    def __init__(self, text, size, cx, y, t_in, t_out, color=WHITE, dur=0.36):
        self.img, (ax, ay) = sprite(text, "bodoni_b", size, color, tracking=0.01)
        w = self.img.shape[1]
        self.x0 = cx - w / 2
        self.y0 = y - ay
        self.t_in, self.t_out, self.dur, self.size = t_in, t_out, dur, size
        self.pm = premul(self.img)
        self.xs = np.arange(w, dtype=np.float32)

    def draw(self, f, t):
        if t < self.t_in or t > self.t_out:
            return
        u = (t - self.t_in) / self.dur
        w = self.img.shape[1]
        edge = ease(u, 1.8) * (w * 1.15) - w * 0.08
        ramp = np.clip((edge - self.xs) / (w * 0.16), 0, 1)                   # soft reveal edge
        pm = self.pm * ramp[None, :, None]
        bl = (1 - ease(u, 2.0)) * self.size * 0.05
        vo = (t - (self.t_out - 3 * F)) / (3 * F)
        op = 1.0
        if vo > 0:
            op = 1 - min(vo, 1); bl += min(vo, 1) * self.size * 0.15
        place(f, pm, self.x0, self.y0 - 0.06 * self.size * (t - self.t_in), 1.0, bl, op)


els = []
# 1. 1.8-3.2 "how to stop comparing yourself to others"
els.append(centred("STOP", "anton", 74, CX, 1080, at("stop"), 3.22, tracking=0.04, shadow=True))
els.append(centred("comparing", "bodoni_it", 168, CX, 1235, at("comparing"), 3.22, color=YELLOW, kind="slide",
                   side=+1, shadow=True))
els.append(centred("YOURSELF TO OTHERS", "anton", 62, CX, 1330, at("yourself"), 3.22, tracking=0.03, shadow=True))
# 2. 3.9-5.6 "lots of tools in the book"
els.append(centred("LOTS OF", "anton", 70, CX, 1120, at("lots"), 5.6, tracking=0.04, shadow=True))
els.append(centred("tools", "bodoni_it", 190, CX, 1290, at("tools"), 5.6, color=YELLOW, kind="rise", shadow=True))
# 3. 6.9-8.1 "and I've used them lots myself"
els.append(centred("I'VE USED THEM", "anton", 70, CX, 1120, at("used"), 8.12, tracking=0.04, shadow=True))
els.append(centred("myself.", "bodoni_it", 170, CX, 1280, at("myself", 7.0), 8.12, color=WHITE, kind="slide", side=-1,
                   shadow=True))
# 4. 9.0-10.4 black card: TURN ENVY / INTO / INSPIRATION
els.append(Card("black", 8.96 - 2 * F, 10.43 + 2 * F))      # swaps under the light leak whiteouts
els.append(Wipe("TURN ENVY", 118, 540, 880, at("turn"), 10.42))
els.append(Wipe("INTO", 118, 540, 1010, at("into"), 10.42))
els.append(Wipe("INSPIRATION", 118, 540, 1140, at("inspiration"), 10.42, color=YELLOW, dur=0.42))
# 5. 11.9-13.6 "show you what's possible"
els.append(centred("SHOW YOU WHAT'S", "anton", 70, CX, 1060, at("show", 11.0), 13.62, tracking=0.04, shadow=True))
els.append(centred("POSSIBLE", "anton", 220, CX, 1310, at("possible", 12.0), 13.62, color=YELLOW, kind="punch",
                   glow=YELLOW))
# 6. 14.5-17.4 "scarcity mindset ... might mean less for you"
els.append(centred("SCARCITY", "anton", 220, CX, 1190, at("scarcity"), 16.45, kind="punch", shadow=True))
els.append(centred("mindset", "bodoni_it", 150, CX + 40, 1290, at("mindset"), 16.45, color=YELLOW, kind="slide",
                   side=+1, shadow=True))
els.append(centred("MIGHT MEAN", "anton", 70, CX, 1110, at("might"), 17.26, tracking=0.04, shadow=True))
els.append(centred("less for you", "bodoni_it", 150, CX, 1260, at("less"), 17.26, color=YELLOW, kind="rise",
                   shadow=True))
# 7. wide shot 18.3-19.6 "allowing someone else to show you what's possible"
els.append(centred("someone else", "bodoni_it", 150, CXW, 1420, at("someone", 18.0), 19.62, color=YELLOW,
                   kind="slide", side=-1, shadow=True))
els.append(centred("SHOWS YOU THE WAY", "anton", 64, CXW, 1520, at("show", 18.5), 19.62, tracking=0.04,
                   shadow=True))
# 8. 20.5-22.6 "watch your envy"
els.append(centred("WATCH", "anton", 200, CXW, 1400, at("watch"), 22.62, kind="punch", shadow=True))
els.append(centred("your envy", "bodoni_it", 150, CXW, 1530, at("your", 20.6), 22.62, color=YELLOW, kind="slide",
                   side=+1, shadow=True))
# 9. 22.66-24.25 grid card: "what is this showing me is possible?"
els.append(Card("grid", 22.66 - 2 * F, 24.26 + 2 * F))
els.append(centred("WHAT IS THIS SHOWING ME", "anton", 70, 540, 880, at("what", 22.6) + 0.06, 24.26,
                   color=(40, 40, 40), tracking=0.04))
els.append(centred("possible?", "bodoni_it", 200, 540, 1080, at("possible", 23.0), 24.26, color=(240, 190, 0),
                   kind="rise"))
# 10. 24.7-end "what is it showing me I need to heal more, right, in myself?"
els.append(centred("I NEED TO", "anton", 70, CXW, 1260, at("need"), END + TAIL, tracking=0.04, shadow=True))
els.append(centred("HEAL", "anton", 260, CXW, 1530, at("heal"), END + TAIL, color=YELLOW, kind="punch", glow=YELLOW))
els.append(centred("in myself", "bodoni_it", 120, CXW, 1650, at("myself", 26.0), END + TAIL, kind="slide", side=-1,
                   shadow=True))


class LightLeak:
    """Light leak flash on a cut (ref 2.9 s, 6.3 s, 8.5 s): a warm amber flare sweeps in diagonally from the
    top right with soft light rays, blooms to near white on the cut (`peak`), then cools to a blue-white
    glow as the next shot comes back. Screen blend over picture and text. strength 1 = full white-out
    (card and shot changes), ~0.5 = a soft warm leak that only hides a jump cut. hold = extra white frames."""

    def __init__(self, peak, strength=1.0, hold=0.0, pre=0.16, post=0.24):
        self.peak, self.s, self.hold, self.pre, self.post = peak, strength, hold, pre, post
        h, w = 480, 270                                   # built small, smooth by nature, resized up
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        self.u, self.v = xx / w, yy / h

    def draw(self, f, t):
        a, b = self.peak - self.pre, self.peak + self.hold + self.post
        if t < a or t > b:
            return
        if t <= self.peak:
            p = (t - a) / self.pre; env = p ** 1.6; warm = 1.0          # building, warm
        elif t <= self.peak + self.hold:
            p = 1.0; env = 1.0; warm = 1.0
        else:
            p = min(2.0, 1 + (t - self.peak - self.hold) / self.post); env = max(0.0, 2 - p) ** 1.4; warm = 2 - p   # cooling
        u, v = self.u, self.v
        # flare centre travels from top right towards the middle
        cx, cy = 1.05 - 0.45 * min(p, 1.6), -0.05 + 0.35 * min(p, 1.6)
        d = np.sqrt(((u - cx) * 1.0) ** 2 + ((v - cy) * 0.56) ** 2)
        blob = np.exp(-(d / (0.22 + 0.35 * env)) ** 2)
        rays = 0.5 + 0.5 * np.cos((u * 0.8 + v * 0.45) * 38 + p * 3.0)          # diagonal light bands
        rays = rays ** 3 * np.exp(-(d / 0.75) ** 2)
        lum = np.clip(blob * 1.1 + rays * 0.35, 0, 1) * env
        whiteout = max(0.0, env - 0.55) / 0.45 * (1.0 if self.s >= 0.9 else 0.0)   # full flashes only
        lum = np.clip(lum + whiteout * 0.95, 0, 1) * self.s
        warmc = np.array([90, 175, 255], np.float32) / 255                       # BGR amber
        coolc = np.array([255, 225, 205], np.float32) / 255                      # BGR blue-white
        col = warmc * warm + coolc * (1 - warm)
        col = col + (1 - col) * whiteout                                          # white at the peak
        layer = lum[..., None] * col[None, None, :]
        layer = cv2.resize(layer, (f.shape[1], f.shape[0]), interpolation=cv2.INTER_CUBIC)
        x = f.astype(np.float32) / 255
        f[:] = (np.clip(1 - (1 - x) * (1 - np.clip(layer, 0, 1)), 0, 1) * 255).astype(np.uint8)


# light leaks between the cuts (his note: "textures between the cuts, like the reference")
LEAKS = [LightLeak(3.28, 0.5), LightLeak(5.68, 0.5), LightLeak(8.24, 0.45),   # soft leaks on the jump cuts
         LightLeak(8.96, 1.0),                    # into the black card (hides the 8.92 cut too)
         LightLeak(10.43, 1.0),                   # out of the black card
         LightLeak(14.04, 0.5),
         LightLeak(17.24, 1.0), LightLeak(17.52, 0.5),   # close-up -> wide, then a soft leak on the 17.52 jump cut
         LightLeak(22.66, 1.0),                   # into the grid card
         LightLeak(24.26, 1.0)]                   # out of the grid card
els += LEAKS


class PaintBurst:
    """Grunge paint burst (ref 8.43-8.8 s, over "CHORA nao"): ~8 frames, each a different hand-made-looking
    texture, with clean frames between: dry-brush white wash, thin rough ring, black/white photocopy speckle
    with a white ring, a scratchy white disc, a disc of vertical scratches. Built in code per frame (seeded)."""
    SEQ = ["ring", "wash", None, "speckle", None, "scratch"]          # toned down (his note): 6 frames, no white disc
    MIX = {"ring": 0.7, "wash": 0.55, "speckle": 0.4, "disc": 0.5, "scratch": 0.55}   # how much texture shows

    def __init__(self, t0, seed=1, cx=0.62, cy=0.36):
        self.t0, self.seed, self.cx, self.cy = t0, seed, cx, cy
        H, W = 1920, 1080
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        self.xx, self.yy = xx, yy

    def _rough(self, rng, shape, sx, sy, k=1.0):
        """Anisotropic noise: blurred along one axis so it reads as brush or scratch streaks."""
        n = rng.random(shape).astype(np.float32)
        return cv2.GaussianBlur(n, (0, 0), sigmaX=sx, sigmaY=sy) * k

    def draw(self, f, t):
        i = int(round((t - self.t0) * FPS))
        if i < 0 or i >= len(self.SEQ) or self.SEQ[i] is None:
            return
        kind = self.SEQ[i]
        rng = np.random.default_rng(self.seed * 100 + i)
        H, W = f.shape[:2]
        # rough circle around the subject, its edge broken up by brush noise
        r0 = 470 + 40 * rng.random()
        cx, cy = self.cx * W + rng.normal(0, 25), self.cy * H + rng.normal(0, 25)
        d = np.sqrt((self.xx - cx) ** 2 + (self.yy - cy) ** 2)
        edge_n = self._rough(rng, (H, W), 6, 1.5) * 0 + cv2.resize(
            self._rough(rng, (H // 4, W // 4), 3, 0.6), (W, H)) - 0.5
        dd = d + cv2.GaussianBlur(edge_n, (0, 0), 3) * 110
        ring = np.clip(1 - np.abs(dd - r0) / (10 + 14 * rng.random()), 0, 1)
        x = f.astype(np.float32) / 255
        lum = x.mean(2, keepdims=True)
        if kind == "ring":
            out = x * (1 - ring[..., None] * 0.9) + ring[..., None] * 0.95
        elif kind == "wash":
            brush = cv2.resize(self._rough(rng, (H // 4, W // 4), 16, 1.6), (W, H))  # long soft dry-brush strokes
            brush = cv2.warpAffine(brush, cv2.getRotationMatrix2D((W / 2, H / 2), -28, 1.25), (W, H),
                                   borderMode=cv2.BORDER_REFLECT)
            m = np.clip((brush - 0.48) * 9 + (1 - d / (r0 * 1.6)) * 1.0, 0, 1)
            m = np.maximum(m, ring)
            out = x * (1 - m[..., None] * 0.86) + m[..., None] * np.array([0.93, 0.97, 0.98])
        elif kind == "speckle":
            g = rng.random((H // 2, W // 2)).astype(np.float32)
            g = cv2.resize(g, (W, H), interpolation=cv2.INTER_NEAREST)
            photo = (lum > (0.25 + 0.5 * g[..., None])).astype(np.float32)       # photocopy dither
            outside = np.clip((dd - r0) / 40, 0, 1)[..., None]
            tint = x * 0.55 + photo * 0.45
            inside = np.clip(1 - outside - 0.0, 0, 1)
            mix = photo * 0.85 + x * 0.15
            out = mix * (0.55 + 0.45 * outside) + tint * (0.45 - 0.45 * outside) * inside
            out = out * (1 - ring[..., None]) + ring[..., None]
            dots = (rng.random((H, W)) > 0.9993).astype(np.float32)
            out = np.maximum(out, cv2.GaussianBlur(dots, (0, 0), 2.2)[..., None] * 6)
        elif kind == "disc":
            disc = np.clip((r0 * 0.85 - dd) / 30, 0, 1)
            scr = cv2.resize(self._rough(rng, (H // 2, W // 2), 0.6, 14), (W, H))
            dark = (scr < 0.47).astype(np.float32) * disc
            out = x * (1 - disc[..., None] * 0.62) + disc[..., None] * 0.62   # her face still shows through
            out = out * (1 - dark[..., None] * 0.75)
            out = out * (1 - ring[..., None]) + ring[..., None]
        else:  # scratch: vertical scratches inside a disc, picture still readable
            disc = np.clip((r0 * 1.05 - dd) / 30, 0, 1)
            scr = cv2.resize(self._rough(rng, (H // 2, W // 2), 0.5, 20), (W, H))
            light = np.clip((scr - 0.52) * 25, 0, 1) * disc
            dark = np.clip((0.48 - scr) * 25, 0, 1) * disc
            out = x * (1 - dark[..., None] * 0.7)
            out = out * (1 - light[..., None] * 0.7) + light[..., None] * 0.7
            out = out * (1 - ring[..., None] * 0.8) + ring[..., None] * 0.8
        k = self.MIX[kind]
        out = x * (1 - k) + out * k
        f[:] = (np.clip(out, 0, 1) * 255).astype(np.uint8)


# paint bursts on two punch words only (his ask: brush / paint texture, "or will it look too much?")
BURSTS = [PaintBurst(at("scarcity") + 0.02, seed=3), PaintBurst(at("watch") + 0.02, seed=7, cx=0.72, cy=0.30)]
els += BURSTS


def frames(size=(1080, 1920), t0=0.0, t1=None):
    t1 = END + TAIL if t1 is None else t1
    cap = cv2.VideoCapture(CUT)
    n_src = int(round(END * FPS))
    f0 = int(round(t0 * FPS)); f1 = max(f0 + 1, int(round(t1 * FPS)))
    cap.set(cv2.CAP_PROP_POS_FRAMES, min(f0, n_src - 1))
    last = None
    for fr in range(f0, f1):
        if fr < n_src:
            ok, src = cap.read()
            last = src if ok else last
        f = last.copy()
        t = fr / FPS
        for e in els:
            e.draw(f, t)
        if t > END + TAIL - FADE:
            f = (f * max(0.0, 1 - (t - (END + TAIL - FADE)) / FADE)).astype(np.uint8)
        if size != (1080, 1920):
            f = cv2.resize(f, size, interpolation=cv2.INTER_AREA)
        yield t, f


def encode(path, size, crf, t0=0.0, t1=None, audio="work/audio/mix_final.wav"):
    t1 = END + TAIL if t1 is None else t1
    tmp = path.replace(".mp4", "_v.mp4")
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{size[0]}x{size[1]}",
                          "-r", "25", "-i", "-", "-c:v", "libx264", "-crf", str(crf), "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for t, f in frames(size, t0, t1):
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    subprocess.run([FF, "-v", "error", "-y", "-i", tmp, "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", audio,
                    "-filter_complex", f"[1:a]apad=whole_dur={t1 - t0:.3f}[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", path], check=True)
    os.remove(tmp)
    print("wrote", path)


def stills(tag="v1"):
    d = f"out/stills/{tag}"; os.makedirs(d, exist_ok=True)
    grid = [round(x, 2) for x in np.arange(0, END + TAIL, 2.5)]
    beats = [2.9, 4.6, 7.9, 10.2, 13.0, 15.4, 17.2, 19.3, 21.8, 24.0, 26.8]
    want = {int(round(t * FPS)): t for t in grid + beats}
    sheet = []
    for t, f in frames():
        fr = int(round(t * FPS))
        if fr in want:
            tt = want[fr]
            if tt in beats:
                cv2.imwrite(f"{d}/beat_{tt:05.2f}.jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 90])
            if tt in grid:
                g = cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA)
                cv2.rectangle(g, (0, 0), (74, 26), (0, 0, 0), -1)
                cv2.putText(g, f"{tt:.1f}s", (5, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                sheet.append(g)
    while len(sheet) % 6:
        sheet.append(np.zeros_like(sheet[0]))
    cv2.imwrite(f"{d}/contact_sheet.jpg", np.vstack([np.hstack(sheet[i:i + 6]) for i in range(0, len(sheet), 6)]),
                [cv2.IMWRITE_JPEG_QUALITY, 88])
    print("stills in", d)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if mode == "still":
        os.makedirs("out/stills", exist_ok=True)
        for x in sys.argv[2:]:
            T = float(x)
            for t, f in frames(t0=T, t1=T + F * 0.9):
                cv2.imwrite(f"out/stills/still_{T:05.2f}.jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 92])
        print("ok")
    elif mode == "stills":
        stills()
    elif mode == "sample":
        a, b = float(sys.argv[2]), float(sys.argv[3])
        os.makedirs("out/samples", exist_ok=True)
        encode(f"out/samples/sample_{a:g}-{b:g}.mp4", (1080, 1920), 18, a, b)
    elif mode == "draft":
        encode("out/reel-24-draft.mp4", (540, 960), 24)
    elif mode == "full":
        encode("out/reel-24-v1.mp4", (1080, 1920), 14)
