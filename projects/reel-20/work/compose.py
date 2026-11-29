"""compose: build an edit-like-<creator> video from the rendered panel, the talking head, its matte and the words.
Base kit of the style-to-skill parent skill. The look comes from the child skill's kit/style.json (layouts, caption
font, sizes, colours); this code is the same for every creator.

    python3 compose.py plan.json -o out/v1.mp4                         # full render (with the speaker's audio)
    python3 compose.py plan.json --stills 0,2.5,5 --dir out/stills      # chosen frames as PNG (stills-first rule)
    python3 compose.py plan.json --every 2.5 --sheet out/sheet.jpg      # contact sheet every 2.5 s
    python3 compose.py plan.json -o out/part.mp4 --start 10 --end 14    # one range (revisions)

style.json (next to this file; a plan can override any key under "style"):
{
  "size": [1080, 1920],
  "fonts": {"caption": "Inter-Variable.ttf", "caption_variation": "Bold", "accent": "InstrumentSerif-Italic.ttf"},
  "caption": {"size": 56, "accent_size": 66, "tracking": -0.03, "light": "#FFFFFF", "dark": "#111111",
              "shadow": true, "upper": false, "words": 1, "max_chars": 18, "hold": 0.6},
  "layouts": {
    "split": {"panel": true, "caption_y": 1285,
              "speaker": {"box": [68, 1403, 1012, 1920], "radius": 50, "popout": 60, "scale_wide": 1.0, "scale_tall": 0.7}},
    "full":  {"panel": false, "speaker": "cover", "zoom": 1.1, "anchor": [0.5, 0.33], "caption_y": 1165},
    "panel": {"panel": true, "caption_y": 1500},
    "broll": {"caption_y": 1165}
  }
}
A layout is drawn from its keys: "panel": true puts the panel frame behind; "speaker": "cover" fills the frame with
the talking head; "speaker": {"box": [x0, y0, x1, y1], ...} puts it in a rounded window (popout > 0 lets the cut-out
head break the window's top edge by that many px; needs the matte); no "speaker" = none. "caption_y": null = no
caption. Captions turn dark ("dark" colour) automatically over a bright background.

plan.json (paths relative to the plan file):
{
  "fps": 30, "duration": 15.0,
  "speaker": "raw/cut.mp4",               the cut talking head; timeline time = speaker time
  "matte": "work/matte/cut_alpha.mp4",    white = person, same size and fps as speaker (only for popout)
  "panel": "out/panel.mp4",               the kit page rendered on the same timeline
  "words": "work/words_cut.json",         [{"w","s","e"}] re-timed to the cut
  "accent": ["Comprehension", "Maxing"],  words shown in the accent font
  "segments": [{"start": 0, "end": 3.0, "layout": "split"}, {"start": 3.0, "end": 4.2, "layout": "full"},
               {"start": 4.2, "end": 5.0, "layout": "broll", "src": "raw/broll1.mp4", "src_start": 2.0}],
  "style": {}                             optional overrides of style.json keys
}
Added from reel-13 (all optional):
  style "caption": {"words": 3, "max_chars": 20, "phrases": true, "gap": 0.25, "key_color": "#E0102A"}  2 to 3 word
       phrases split evenly per sentence and at every cut (plan "cuts": [edit times]), key word in the accent colour
  style layouts.<name>: "pill": true (caption on a soft dark pill, for busy B-roll);
       speaker "popout_limit": 66, "popout_dark": 105 (only hair within 66 px pops out; a wall frame behind stays out)
  style "tag": {"bg": "#A80007", "font": ..., "accent_font": "PermanentMarker-Regular.ttf"} for segment tags
  segment keys: "tag": "text *accent*", "tag_in", "tag_y", "caption_y", "captions": false
Added from edit-like-cordia (all optional):
  layout "overlay": "screen" with "speaker": "cover": the panel (drawn on pure black there) is screen-blended over the
       talking head, so light titles sit on the A-roll and black leaves it untouched
  layout "front": true (with overlay + matte): the speaker is painted back on top, so the head stands in front of the word
Needs numpy, opencv-python, Pillow and ffmpeg. Fonts are read from ../assets/fonts.
"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# reel-20 copy of the edit-like-cordia compose.py (project copy, shared kit untouched). Changes, all marked "reel-20":
#   layout "overlay": "over"  the key page is luma-keyed and laid OVER him with a soft dark shadow (his light salmon
#                             shirt swallowed screen-blended light titles); coloured words keep their colour
#   plan "panel_dir" / "matte_dir"  PNG frames named <frame index>.png (headless Chrome renders on a Mac without Node)
#   plan "fade_out": [t0, t1]  fade to black
KIT = Path(__file__).resolve().parents[3] / ".claude/skills/edit-like-cordia/kit"
FONT_DIR = KIT.parent / "assets" / "fonts"
FF = os.environ.get("FFMPEG", "ffmpeg")


def merge(a, b):
    out = dict(a)
    for k, v in (b or {}).items():
        out[k] = merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def hex2rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def probe(path):
    err = subprocess.run([FF, "-hide_banner", "-i", str(path)], capture_output=True, text=True).stderr
    m = re.search(r"Video: .*?(\d{2,5})x(\d{2,5})", err)
    return int(m[1]), int(m[2])


class Reader:
    """Sequential frame reader with cheap forward seeking (re-opens on backward jumps)."""
    def __init__(self, path, fps, gray=False):
        self.path, self.fps, self.gray = str(path), fps, gray
        self.w, self.h = probe(path)
        self.proc, self.idx, self.last = None, -1, None

    def _open(self, t):
        if self.proc: self.proc.kill()
        pix = "gray" if self.gray else "rgb24"
        self.proc = subprocess.Popen([FF, "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", self.path, "-vf",
                                      f"fps={self.fps}", "-f", "rawvideo", "-pix_fmt", pix, "-"],
                                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.idx = int(round(max(t, 0) * self.fps)) - 1

    def at(self, t):
        want = int(round(t * self.fps))
        if self.proc is None or want <= self.idx - 1 or want > self.idx + 3 * self.fps:
            self._open(t)
        n = self.w * self.h * (1 if self.gray else 3)
        while self.idx < want:
            buf = self.proc.stdout.read(n)
            if len(buf) < n: break
            self.idx += 1
            a = np.frombuffer(buf, np.uint8)
            self.last = a.reshape(self.h, self.w) if self.gray else a.reshape(self.h, self.w, 3)
        return self.last


class FrameDir:
    """reel-20: frames as <dir>/<index>.png (index = round(t * fps)); missing frames read as black."""
    def __init__(self, d, fps, gray=False, size=(1080, 1920)):
        self.d, self.fps, self.gray, self.size = Path(d), fps, gray, size
        self.w, self.h = size

    def at(self, t):
        n = int(round(t * self.fps)); im = None
        for k in range(n, n - 3, -1):   # draft renders hold every 3rd frame; full renders have them all
            im = cv2.imread(str(self.d / f"{k:05d}.png"), cv2.IMREAD_GRAYSCALE if self.gray else cv2.IMREAD_COLOR)
            if im is not None: break
        if im is None:
            return np.zeros((self.h, self.w) if self.gray else (self.h, self.w, 3), np.uint8)
        if im.shape[1] != self.w or im.shape[0] != self.h:
            im = cv2.resize(im, (self.w, self.h), interpolation=cv2.INTER_LINEAR)
        return im if self.gray else cv2.cvtColor(im, cv2.COLOR_BGR2RGB)


def grunge(out, t, k=1.0):
    """reel-20: film grain that moves every frame, a few dust specks, a faint scratch, lifted blacks, warm-pink tint."""
    H_, W_ = out.shape[:2]; n = int(round(t * 30))
    rng = np.random.default_rng(n * 7919 + 13)
    small = rng.normal(0, 1, (H_ // 2, W_ // 2)).astype(np.float32)
    grain = cv2.resize(small, (W_, H_), interpolation=cv2.INTER_LINEAR)[..., None] * 13 * k
    o = out * (1 - 0.10 * k) + 20 * k + grain
    o = o * np.array([1.02, 0.995, 0.97], np.float32)
    lum = o.mean(2, keepdims=True); o = lum + (o - lum) * (1 - 0.18 * k)   # a touch desaturated
    for _ in range(int(rng.integers(3, 9))):   # dust: small soft dark or light specks
        x, y, r = int(rng.integers(0, W_)), int(rng.integers(0, H_)), int(rng.integers(1, 4))
        cv2.circle(o, (x, y), r, (35, 35, 35) if rng.random() < .6 else (235, 230, 225), -1, cv2.LINE_AA)
    if rng.random() < 0.35:   # a faint vertical scratch now and then
        x = int(rng.integers(40, W_ - 40)); y0 = int(rng.integers(0, H_ // 2))
        cv2.line(o, (x, y0), (x + int(rng.integers(-6, 6)), y0 + int(rng.integers(300, 1200))), (210, 205, 200), 1, cv2.LINE_AA)
    return o


def rounded_mask(w, h, r, bottom_round):
    m = np.zeros((h, w), np.uint8)
    cv2.rectangle(m, (r, 0), (w - r, h), 255, -1)
    cv2.rectangle(m, (0, r), (w, h - (r if bottom_round else 0)), 255, -1)
    corners = [(r, r), (w - r - 1, r)] + ([(r, h - r - 1), (w - r - 1, h - r - 1)] if bottom_round else [])
    for cx, cy in corners: cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    return m.astype(np.float32) / 255


STOP = set(("i am a an the to of and but so is it its it's i'm in on at for with this that be been have has was were will can "
            "you your my me how what if from into all like just also not don't until whenever already going after since type full").split())


class Captions:
    def __init__(self, words, accent, cfg, fonts, cuts=()):
        self.cfg = cfg
        self.accent = {s.strip('"').lower() for s in accent}
        self.cache = {}
        self.sans = ImageFont.truetype(str(FONT_DIR / fonts["caption"]), cfg["size"])
        if fonts.get("caption_variation"):
            try: self.sans.set_variation_by_name(fonts["caption_variation"])
            except Exception: pass
        acc = fonts.get("accent")
        self.acc = ImageFont.truetype(str(FONT_DIR / acc), cfg.get("accent_size", cfg["size"])) if acc else self.sans
        # group words: up to cfg.words words and max_chars characters per caption
        n, mc, self.groups, cur = cfg.get("words", 1), cfg.get("max_chars", 18), [], []
        if cfg.get("reveal") and cfg.get("lines"):   # reel-20: hand-set lines, matched to the words in order
            i = 0
            for line in cfg["lines"]:
                n = len(line.split()); self.groups.append(words[i:i + n]); i += n
            if i < len(words): self.groups.append(words[i:])
            return
        if cfg.get("reveal"):   # reel-20: one line per sentence (split evenly only if too long), words fade in
            gap, runs = cfg.get("gap", 0.5), []
            for w in words:
                if cur and (cur[-1]["w"][-1:] in ".?!" or w["s"] - cur[-1]["e"] > gap
                            or any(cur[-1]["s"] < c_ <= w["s"] + 0.02 for c_ in cuts)):
                    runs.append(cur); cur = []
                cur.append(w)
            if cur: runs.append(cur)
            for r in runs:
                k = 1
                while True:
                    q, rem = divmod(len(r), k); parts, i0 = [], 0
                    for m in [q + (i < rem) for i in range(k)]: parts.append(r[i0:i0 + m]); i0 += m
                    if all(len(" ".join(x["w"] for x in p_)) <= mc for p_ in parts) or k >= len(r): break
                    k += 1
                self.groups += parts
            return
        if cfg.get("phrases"):   # reel-13: split each sentence (and at every cut) evenly into phrases of up to n words
            gap, runs = cfg.get("gap", 0.25), []
            for w in words:
                if cur and (cur[-1]["w"][-1:] in ".,?!" or w["s"] - cur[-1]["e"] > gap
                            or any(cur[-1]["s"] < c_ <= w["s"] + 0.02 for c_ in cuts)):
                    runs.append(cur); cur = []
                cur.append(w)
            if cur: runs.append(cur)
            for r in runs:
                k = -(-len(r) // n)
                while True:
                    q, rem = divmod(len(r), k); parts, i0 = [], 0
                    for m in [q + (i < rem) for i in range(k)]: parts.append(r[i0:i0 + m]); i0 += m
                    if all(len(" ".join(x["w"] for x in p_)) <= mc for p_ in parts) or k >= len(r): break
                    k += 1
                self.groups += parts
            return
        for w in words:
            txt = " ".join(x["w"] for x in cur + [w])
            if cur and (len(cur) >= n or len(txt) > mc):
                self.groups.append(cur); cur = []
            cur.append(w)
        if cur: self.groups.append(cur)

    def at(self, t):
        hold = self.cfg.get("hold", 0.6)
        for i, g in enumerate(self.groups):
            nxt = self.groups[i + 1][0]["s"] if i + 1 < len(self.groups) else 1e9
            if g[0]["s"] <= t < min(nxt, g[-1]["e"] + hold) or (g[0]["s"] <= t < nxt and nxt - g[-1]["e"] < hold):
                return " ".join(w["w"] for w in g if w["s"] <= t + 1e-6) if self.cfg.get("build") else \
                    " ".join(w["w"] for w in g)
        return None

    def group_at(self, t):   # reel-20
        hold = self.cfg.get("hold", 0.6)
        for i, g in enumerate(self.groups):
            nxt = self.groups[i + 1][0]["s"] if i + 1 < len(self.groups) else 1e9
            if g[0]["s"] - 0.02 <= t < min(nxt, g[-1]["e"] + hold):
                return g
        return None

    def reveal_image(self, g, t, dark_text):   # reel-20: the full line, each word's alpha from its spoken time
        text = " ".join(w["w"] for w in g)
        arr = self.image(text, dark_text).copy()
        c = self.cfg; f = self.sans
        track = c.get("tracking", 0) * f.size
        xs, x, i0 = [], 24.0, 0
        for w in g:
            ln = sum(f.getlength(ch) + track for ch in w["w"])
            xs.append((x, x + ln)); x += ln + f.getlength(" ") + track
        fade = c.get("reveal_fade", 0.16)
        for k, (w, (a, b)) in enumerate(zip(g, xs)):
            lo = 0 if k == 0 else int((xs[k - 1][1] + a) / 2)
            hi = arr.shape[1] if k == len(g) - 1 else int((b + xs[k + 1][0]) / 2)
            u = min(1.0, max(0.0, (t - w["s"] + 0.03) / fade))
            arr[:, lo:hi, 3] *= u * u * (3 - 2 * u)
        return arr

    def image(self, text, dark_text):
        key = (text, dark_text)
        if key in self.cache:
            return self.cache[key]
        c = self.cfg
        if c.get("upper"): text = text.upper()
        bare = text.strip('.,!?;:').strip('"“”').lower()
        f = self.acc if bare in self.accent else self.sans
        track = c.get("tracking", 0) * f.size if f is self.sans else 0.0
        widths = [f.getlength(ch) + track for ch in text]
        box = f.getbbox(text)
        tw = int(sum(widths) - track) + 24
        im = Image.new("RGBA", (max(tw, 2) + 24, box[3] - box[1] + 54), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        col = hex2rgb(c["dark"] if dark_text else c["light"]) + (255,)
        layers = ([(2, 3, (0, 0, 0, 90))] if c.get("shadow") and not dark_text else []) + [(0, 0, col)]
        hot = set()   # cfg.key_color: the key word (longest non-filler word) in the accent colour (reel-13)
        if c.get("key_color"):
            ws = text.split(" "); key, best = -1, 0
            for i, w_ in enumerate(ws):
                b_ = w_.strip('.,!?;:"').lower()
                if b_ not in STOP and len(b_) >= best: key, best = i, len(b_)
            if key >= 0:
                st = len(" ".join(ws[:key])) + (1 if key else 0); hot = set(range(st, st + len(ws[key])))
        kc = hex2rgb(c["key_color"]) + (255,) if c.get("key_color") else None
        for dx, dy, cc in layers:
            x = 12
            for i, (ch, wch) in enumerate(zip(text, widths)):
                d.text((x + dx + 12, 24 - box[1] + dy), ch, font=f, fill=kc if (cc is col and i in hot) else cc); x += wch
        arr = np.asarray(im).astype(np.float32) / 255
        if c.get("soft_shadow") and not dark_text:   # reel-20: soft drop shadow under white captions
            a_ = arr[..., 3]
            sh = cv2.GaussianBlur(np.roll(a_, 3, axis=0), (0, 0), 3.2) * 0.85
            sh = np.maximum(sh, cv2.GaussianBlur(a_, (0, 0), 7) * 0.45)
            out_a = a_ + sh * (1 - a_)
            rgb = arr[..., :3] * (a_ / np.maximum(out_a, 1e-4))[..., None]
            arr = np.dstack([rgb, out_a])
        self.cache[key] = arr
        return self.cache[key]


_TAGS = {}
def tag_image(text, S):
    """A red box label (style "tag": {"bg", "font", "accent_font", "size"}); *...* parts in the accent font."""
    if text in _TAGS: return _TAGS[text]
    T = S.get("tag", {})
    sans = ImageFont.truetype(str(FONT_DIR / T.get("font", S["fonts"]["caption"])), T.get("size", 46))
    try: sans.set_variation_by_name(S["fonts"].get("caption_variation", "Bold"))
    except Exception: pass
    af = T.get("accent_font", S["fonts"].get("accent"))
    ser = ImageFont.truetype(str(FONT_DIR / af), T.get("accent_size", 50)) if af else sans
    parts = [(p_, i % 2 == 1) for i, p_ in enumerate(text.split("*")) if p_]
    widths = [(ser if it else sans).getlength(p_) for p_, it in parts]
    w, h = int(sum(widths)) + 44, 76
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 8, fill=hex2rgb(T.get("bg", "#A80007")) + (255,))
    x = 22
    for (p_, it), wd in zip(parts, widths):
        d.text((x, 38), p_, font=ser if it else sans, fill=(255, 255, 255, 255), anchor="lm"); x += wd
    _TAGS[text] = np.asarray(im).astype(np.float32) / 255
    return _TAGS[text]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("-o", "--out")
    ap.add_argument("--start", type=float, default=0); ap.add_argument("--end", type=float)
    ap.add_argument("--stills"); ap.add_argument("--dir", default="out/stills")
    ap.add_argument("--every", type=float); ap.add_argument("--sheet")
    ap.add_argument("--crf", default="14")
    a = ap.parse_args()

    base = Path(a.plan).resolve().parent
    P = json.loads(Path(a.plan).read_text())
    S = merge(json.loads((KIT / "style.json").read_text()), P.get("style"))
    W, H = S.get("size", [1080, 1920])
    rp = lambda k: str((base / P[k]).resolve()) if P.get(k) else None
    fps, dur = P.get("fps", 30), P["duration"]
    spk = Reader(rp("speaker"), fps) if P.get("speaker") else None
    mat = Reader(rp("matte"), fps, gray=True) if P.get("matte") else None
    pan = Reader(rp("panel"), fps) if P.get("panel") else None
    if P.get("panel_dir"): pan = FrameDir(rp("panel_dir"), fps)            # reel-20
    if P.get("matte_dir"): mat = FrameDir(rp("matte_dir"), fps, gray=True)  # reel-20
    words = json.loads(Path(rp("words")).read_text()) if P.get("words") else []
    words = [{"w": w.get("w", w.get("word", "")), "s": float(w.get("s", w.get("start", 0))),
              "e": float(w.get("e", w.get("end", 0)))} for w in words]
    caps = Captions(words, P.get("accent", P.get("serif", [])), S["caption"], S["fonts"],
                    cuts=[g_["start"] for g_ in P["segments"]] + P.get("cuts", []))
    segs, brolls = P["segments"], {}

    def paste(dst, rgba, cx, cy):
        h, w = rgba.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
        xs, ys = max(0, x0), max(0, y0); xe, ye = min(W, x0 + w), min(H, y0 + h)
        if xe <= xs or ye <= ys: return
        src = rgba[ys - y0:ye - y0, xs - x0:xe - x0]; al = src[..., 3:4]
        dst[ys:ye, xs:xe] = dst[ys:ye, xs:xe] * (1 - al) + src[..., :3] * 255 * al

    def cover(frame, zoom, anchor):
        fh, fw = frame.shape[:2]; s = max(W / fw, H / fh) * zoom
        rw, rh = int(fw * s), int(fh * s)
        big = cv2.resize(frame, (rw, rh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
        x0 = int(np.clip(anchor[0] * rw - W / 2, 0, rw - W)); y0 = int(np.clip(anchor[1] * rh - H * 0.4, 0, rh - H))
        return big[y0:y0 + H, x0:x0 + W].astype(np.float32)

    # speaker windows: geometry per layout, measured once (head top from the matte so the pop-out never jitters)
    win = {}
    head_top = None
    for name, L in S["layouts"].items():
        sp = L.get("speaker")
        if not isinstance(sp, dict) or spk is None:
            continue
        x0, y0, x1, y1 = sp["box"]; bw, bh = x1 - x0, y1 - y0
        s = bw / spk.w * sp.get("scale_wide" if spk.w > spk.h else "scale_tall", 1.0)
        fw, fh = int(spk.w * s), int(spk.h * s)
        if sp.get("popout") and mat is not None and head_top is None:
            tops = []
            for tt in np.linspace(0, min(dur, 6), 7):
                m = mat.at(tt)
                if m is None: continue
                rows = np.where((m > 128).mean(1) > 0.01)[0]
                if len(rows): tops.append(rows[0] / m.shape[0])
            head_top = float(np.median(tops)) if tops else 0.1
            mat._open(0)
        if sp.get("popout") and head_top is not None:
            oy = int(y0 - sp["popout"] - head_top * fh)          # canvas y of the scaled frame's top edge
        else:
            oy = int(y0 - sp.get("frame_top", 0.06) * fh)
        win[name] = dict(x0=x0, y0=y0, x1=x1, y1=y1, bw=bw, bh=bh, fw=fw, fh=fh, fx=(bw - fw) // 2, oy=oy,
                         popout=sp.get("popout", 0), popout_limit=sp.get("popout_limit"), popout_dark=sp.get("popout_dark"),
                         mask=rounded_mask(bw, bh, sp.get("radius", 0), y1 < H))

    def seg_at(t):
        for g in segs:
            if g["start"] <= t < g["end"]: return g
        return segs[-1]

    def window(out, t, g):
        src = spk.at(t)
        sp = cv2.resize(src, (g["fw"], g["fh"]), interpolation=cv2.INTER_AREA).astype(np.float32)
        bw, bh, y0, oy, fx, fw = g["bw"], g["bh"], g["y0"], g["oy"], g["fx"], g["fw"]
        fill = cv2.GaussianBlur(cv2.resize(src, (bw, int(src.shape[0] * bw / src.shape[1])),
                                           interpolation=cv2.INTER_AREA), (0, 0), 25).astype(np.float32)
        fy = int(np.clip((y0 - oy) * bw / fw, 0, max(fill.shape[0] - bh, 0)))
        content = fill[fy:fy + bh]
        if content.shape[0] < bh:
            content = np.pad(content, ((0, bh - content.shape[0]), (0, 0), (0, 0)), mode="edge")
        content = content.copy()
        part = sp[max(y0 - oy, 0):max(y0 - oy, 0) + bh]
        if fx > 0:   # feather the frame's side edges into the blurred fill (no hard seam)
            ramp = np.clip(np.minimum(np.arange(fw), np.arange(fw)[::-1]) / 40.0, 0, 1)[None, :, None]
            tgt = content[:part.shape[0], fx:fx + fw]
            content[:part.shape[0], fx:fx + fw] = tgt * (1 - ramp) + part * ramp
        else:
            content[:part.shape[0], max(fx, 0):max(fx, 0) + min(fw, bw)] = part[:, max(-fx, 0):max(-fx, 0) + min(fw, bw)]
        m = g["mask"][:, :, None]
        region = out[y0:y0 + bh, g["x0"]:g["x1"]]
        region[:] = region * (1 - m) + content * m
        if g["popout"] and mat is not None and oy < y0:   # the cut-out above the window's top edge
            al = cv2.resize(mat.at(t), (g["fw"], g["fh"]), interpolation=cv2.INTER_LINEAR).astype(np.float32)[:, :, None] / 255
            top = max(0, oy); s0 = top - oy
            a_up, s_up = al[s0:y0 - oy], sp[s0:y0 - oy]
            if g.get("popout_limit"):   # only the head pops out: nothing higher than this above the window (reel-13: 66)
                ys = np.arange(top, y0)[:, None, None]; a_up = a_up * np.clip((ys - (y0 - g["popout_limit"])) / 20.0, 0, 1)
            if g.get("popout_dark"):    # and only dark pixels (hair): a lighter wall frame behind the head stays out (105)
                a_up = a_up * np.clip((g["popout_dark"] - s_up.mean(2, keepdims=True)) / 35.0, 0, 1)
            xa, xb = g["x0"] + fx, g["x0"] + fx + fw
            ca, cb = max(xa, 0), min(xb, W)
            reg = out[top:y0, ca:cb]
            reg[:] = reg * (1 - a_up[:, ca - xa:cb - xa]) + s_up[:, ca - xa:cb - xa] * a_up[:, ca - xa:cb - xa]

    def frame(t):
        g = seg_at(t); name = g.get("layout", "split"); L = merge(S["layouts"][name], g.get("override"))
        if name == "broll" or g.get("src"):
            src = g["src"]
            if src not in brolls: brolls[src] = Reader(str((base / src).resolve()), fps)
            out = cover(brolls[src].at(g.get("src_start", 0) + t - g["start"]), g.get("zoom", 1.0), g.get("anchor", [.5, .5]))
        elif L.get("speaker") == "cover" and spk is not None:
            zoom_, anc_ = g.get("zoom", L.get("zoom", 1.1)), g.get("anchor", L.get("anchor", [.5, .33]))
            out = cover(spk.at(t), zoom_, anc_)
            if L.get("overlay") == "over" and pan is not None:   # reel-20: luma key + soft shadow, normal blend
                person = out.copy(); p_ = pan.at(t).astype(np.float32)
                al = np.clip(p_.max(2, keepdims=True) / 70.0, 0, 1)
                col = np.clip(p_ / np.maximum(al, 1e-3), 0, 255)
                sh = np.clip(cv2.GaussianBlur(al[..., 0], (0, 0), 22) * 1.6, 0, 1)[..., None] * 0.72
                out = out * (1 - sh)
                out = out * (1 - al) + col * al
                if L.get("front") and mat is not None:
                    am = np.clip(cover(mat.at(t), zoom_, anc_) / 255, 0, 1)
                    am = am[..., None] if am.ndim == 2 else am[..., :1]
                    out = out * (1 - am) + person * am
            elif L.get("overlay") == "screen" and pan is not None:   # cordia: titles drawn on black, laid over the A-roll
                person = out.copy(); p_ = pan.at(t).astype(np.float32)
                out = 255 - (255 - out) * (255 - p_) / 255
                if L.get("front") and mat is not None:   # the speaker stands in front of the word (head over the title)
                    al = np.clip(cover(mat.at(t), zoom_, anc_) / 255, 0, 1)[:, :, None]
                    out = out * (1 - al) + person * al
        elif L.get("panel") and pan is not None:
            out = pan.at(t).astype(np.float32).copy()
        else:
            out = np.full((H, W, 3), 7, np.float32)
        if g.get("overlay_panel") and pan is not None:   # reel-20: white titles over a b-roll clip
            p_ = pan.at(t).astype(np.float32)
            al = np.clip(p_.max(2, keepdims=True) / 70.0, 0, 1)
            col = np.clip(p_ / np.maximum(al, 1e-3), 0, 255)
            sh = np.clip(cv2.GaussianBlur(al[..., 0], (0, 0), 22) * 1.6, 0, 1)[..., None] * 0.6
            out = out * (1 - sh); out = out * (1 - al) + col * al
        if g.get("grunge"):   # reel-20: slight grunge like cordia's B-roll (grain, dust, faint scratches, faded blacks)
            out = grunge(out, t, g["grunge"])
        if name in win:
            window(out, t, win[name])
        if g.get("tag"):   # a label on the segment, e.g. "Type 1 diabetic since age *12*" (reel-13), soft fade + rise in
            u = min(1.0, max(0.0, (t - g.get("tag_in", g["start"])) / 0.55)); e = 1 - (1 - u) ** 5
            im = tag_image(g["tag"], S).copy(); im[..., 3] *= min(1.0, u * 1.4)
            paste(out, im, W / 2, g.get("tag_y", 370) + (1 - e) * 26)
        cy = g.get("caption_y", L.get("caption_y"))
        if S["caption"].get("reveal"):   # reel-20
            grp = caps.group_at(t) if (cy is not None and g.get("captions", True)) else None
            if grp:
                bright = bool(g.get("caption_dark"))
                paste(out, caps.reveal_image(grp, t, bright), W / 2, cy)
            grp = None; cap = None
        else:
            cap = caps.at(t) if (cy is not None and g.get("captions", True)) else None   # "captions": false = none here
        if cap:
            bright = bool(g.get("caption_dark")) if "caption_dark_only" in P else \
                out[max(cy - 40, 0):cy + 40, W // 5:W - W // 5].mean() > 140 and not L.get("pill")   # reel-20
            ci = caps.image(cap, bright)
            if L.get("pill"):   # busy B-roll: the caption sits on a soft dark pill so it reads over anything
                h_, w_ = ci.shape[:2]; pill = Image.new("RGBA", (w_ + 36, h_ + 8), (0, 0, 0, 0))
                ImageDraw.Draw(pill).rounded_rectangle((0, 0, w_ + 35, h_ + 7), (h_ + 8) // 2, fill=(0, 0, 0, 125))
                paste(out, np.asarray(pill).astype(np.float32) / 255, W / 2, cy)
            paste(out, ci, W / 2, cy)
        if P.get("fade_out"):   # reel-20
            f0, f1 = P["fade_out"]; out = out * (1 - min(1.0, max(0.0, (t - f0) / (f1 - f0))))
        return np.clip(out, 0, 255).astype(np.uint8)

    if a.stills or a.every:
        ts = [float(x) for x in a.stills.split(",")] if a.stills else list(np.arange(0, dur, a.every))
        os.makedirs(a.dir, exist_ok=True); ims = []
        for t in ts:
            im = Image.fromarray(frame(t)); im.save(f"{a.dir}/still_{t:06.2f}.png"); ims.append((t, im))
        if a.sheet:
            cols, tw = 6, 180; th = int(tw * H / W); rows = (len(ims) + cols - 1) // cols
            sheet = Image.new("RGB", (cols * tw, rows * (th + 24)), (30, 30, 30)); d = ImageDraw.Draw(sheet)
            for i, (t, im) in enumerate(ims):
                x, y = (i % cols) * tw, (i // cols) * (th + 24)
                sheet.paste(im.resize((tw, th)), (x, y + 24)); d.text((x + 4, y + 4), f"{t:.1f}s", fill=(255, 220, 0))
            sheet.save(a.sheet, quality=88)
        print(f"{len(ims)} stills -> {a.dir}" + (f", sheet {a.sheet}" if a.sheet else ""))
        return

    end = a.end if a.end is not None else dur
    out = a.out or "out/edit.mp4"; os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    cmd = [FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-"]
    if spk is not None and not os.environ.get("NO_AUDIO"):   # reel-20: NO_AUDIO=1 for video-only range renders
        cmd += ["-ss", f"{a.start:.3f}", "-t", f"{end - a.start:.3f}", "-i", rp("speaker"), "-map", "0:v", "-map", "1:a?",
                "-af", "apad", "-c:a", "aac", "-b:a", "256k", "-shortest"]   # apad: a silent end card keeps its length
    cmd += ["-c:v", "libx264", "-crf", a.crf, "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(round((end - a.start) * fps))
    for i in range(n):
        enc.stdin.write(frame(a.start + i / fps).tobytes())
        if i % (fps * 5) == 0: print(f"  {a.start + i / fps:6.1f}s / {end:.1f}s", file=sys.stderr)
    enc.stdin.close(); enc.wait()
    print("wrote", out)


if __name__ == "__main__":
    main()
