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
Needs numpy, opencv-python, Pillow and ffmpeg. Fonts are read from ../assets/fonts.
"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

KIT = Path(__file__).resolve().parent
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


def rounded_mask(w, h, r, bottom_round):
    m = np.zeros((h, w), np.uint8)
    cv2.rectangle(m, (r, 0), (w - r, h), 255, -1)
    cv2.rectangle(m, (0, r), (w, h - (r if bottom_round else 0)), 255, -1)
    corners = [(r, r), (w - r - 1, r)] + ([(r, h - r - 1), (w - r - 1, h - r - 1)] if bottom_round else [])
    for cx, cy in corners: cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    return m.astype(np.float32) / 255


class Captions:
    def __init__(self, words, accent, cfg, fonts):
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
        im = Image.new("RGBA", (max(tw, 2), box[3] - box[1] + 30), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        col = hex2rgb(c["dark"] if dark_text else c["light"]) + (255,)
        layers = ([(2, 3, (0, 0, 0, 90))] if c.get("shadow") and not dark_text else []) + [(0, 0, col)]
        for dx, dy, cc in layers:
            x = 12
            for ch, wch in zip(text, widths):
                d.text((x + dx, 12 - box[1] + dy), ch, font=f, fill=cc); x += wch
        self.cache[key] = np.asarray(im).astype(np.float32) / 255
        return self.cache[key]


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
    words = json.loads(Path(rp("words")).read_text()) if P.get("words") else []
    words = [{"w": w.get("w", w.get("word", "")), "s": float(w.get("s", w.get("start", 0))),
              "e": float(w.get("e", w.get("end", 0)))} for w in words]
    caps = Captions(words, P.get("accent", P.get("serif", [])), S["caption"], S["fonts"])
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
                         popout=sp.get("popout", 0),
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
            out = cover(spk.at(t), g.get("zoom", L.get("zoom", 1.1)), g.get("anchor", L.get("anchor", [.5, .33])))
        elif L.get("panel") and pan is not None:
            out = pan.at(t).astype(np.float32).copy()
        else:
            out = np.full((H, W, 3), 7, np.float32)
        if name in win:
            window(out, t, win[name])
        cy = L.get("caption_y")
        cap = caps.at(t) if cy is not None else None
        if cap:
            bright = out[max(cy - 40, 0):cy + 40, W // 5:W - W // 5].mean() > 140
            paste(out, caps.image(cap, bright), W / 2, cy)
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
    if spk is not None:
        cmd += ["-ss", f"{a.start:.3f}", "-t", f"{end - a.start:.3f}", "-i", rp("speaker"), "-map", "0:v", "-map", "1:a?",
                "-c:a", "aac", "-b:a", "256k", "-shortest"]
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
