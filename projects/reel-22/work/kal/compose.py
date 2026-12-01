"""compose: build the Kallaway-style video from the rendered panel, the talking head, its matte and the words.

    python3 compose.py plan.json -o out/v1.mp4                     # full render (with the speaker's audio)
    python3 compose.py plan.json --stills 0,2.5,5 --dir out/stills  # chosen frames as PNG (stills-first rule)
    python3 compose.py plan.json --every 2.5 --sheet out/sheet.jpg  # contact sheet every 2.5 s
    python3 compose.py plan.json -o out/part.mp4 --start 10 --end 14   # one range (revisions)

Layouts per segment (plan.json "segments"):
    split  panel frame + rounded speaker strip at the bottom + pop-out cut-out + caption above the strip
    full   talking head full frame (punched in) + caption over the chest
    broll  full-frame clip ("src", "src_start") + caption

plan.json (paths relative to the plan file):
{
  "fps": 30, "duration": 15.0,
  "speaker": "raw/cut.mp4",               the cut talking head; timeline time = speaker time
  "matte": "work/matte/cut_alpha.mp4",    vibe/matte.py output (white = person), same size and fps as speaker
  "panel": "out/panel.mp4",               the kit page rendered with tools/seek_render.mjs, same timeline
  "words": "work/words_cut.json",         [{"w","s","e"}] re-timed to the cut
  "strip": {"scale": 0.7, "band_top": "auto", "popout": 60},   scale 1.0 for 16:9 footage, ~0.7 for 9:16;
                                          band_top "auto" = head pokes out popout px above the strip
  "full": {"zoom": 1.1, "anchor": [0.5, 0.33]},
  "serif": ["Comprehension", "Maxing", "\"hooks\""],   words shown in the serif italic
  "caption_hold": 0.6,                     keep a word up to this long after it ends if no next word
  "segments": [{"start": 0, "end": 3.0, "layout": "split"}, {"start": 3.0, "end": 4.2, "layout": "full"}]
}
Added on reel-13 (all optional):
  layouts: "panel" (the panel full frame: placeholders, a silent end card) and "broll" with "tag" ("text *accent*"),
           "tag_in", "tag_y", "caption_y" (B-roll captions sit on a soft dark pill); "captions": false on a segment
  "caption_phrases": {"max_words": 3, "max_chars": 20, "gap": 0.25}   2 to 3 word phrases split evenly per sentence
           and at every cut (pass "cuts": [edit times]) instead of one word at a time
  "caption_accent": "#E0102A"   the key word of each phrase (longest non-filler word) in the accent colour
  "accent_font": "marker"       Permanent Marker for the accent parts of tags (theme light-tone); default "serif"
  "full": {"caption_y": 400}    FULL caption height (above the head when face and beard fill the middle)
  "strip": {"popout_limit": 66, "popout_dark": 105}   only hair (dark pixels) within 66 px above the window pops out

Needs numpy, opencv-python, Pillow and ffmpeg (all in the vibe setup). Fonts are read from ../assets/fonts.
"""
import argparse, json, os, subprocess, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
STRIP_X0, STRIP_X1, STRIP_TOP, RADIUS = 70, 1010, 1410, 25   # re-measured over 112 frames
CAP_Y_SPLIT, CAP_Y_FULL = 1285, 1248          # caption centre lines (FULL: median of 155 scenes)
FONT_DIR = Path(__file__).resolve().parents[4] / ".claude/skills/edit-like-kallawaymarketing/assets/fonts"  # reel-22 copy
FF = os.environ.get("FFMPEG", "ffmpeg")


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height", "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout
    w, h = out.strip().split("\n")[0].split(",")
    return int(w), int(h)


class Reader:
    """Sequential frame reader with cheap forward seeking (re-opens on backward jumps)."""
    def __init__(self, path, fps, gray=False):
        self.path, self.fps, self.gray = str(path), fps, gray
        self.w, self.h = probe(path)
        self.proc, self.idx, self.last = None, -1, None

    def _open(self, t):
        if self.proc: self.proc.kill()
        pix = "gray" if self.gray else "rgb24"
        self.proc = subprocess.Popen([FF, "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", self.path, "-vf", f"fps={self.fps}",
                                      "-f", "rawvideo", "-pix_fmt", pix, "-"], stdout=subprocess.PIPE,
                                     stderr=subprocess.DEVNULL)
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


def rounded_mask(w, h, r):
    m = np.zeros((h, w), np.uint8)
    cv2.rectangle(m, (r, 0), (w - r, h), 255, -1); cv2.rectangle(m, (0, r), (w, h), 255, -1)
    for cx, cy in [(r, r), (w - r - 1, r)]: cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    return m.astype(np.float32) / 255


STOP = set("i am a an the to of and but so is it its it's i'm in on at for with this that be been have has was were will can you your my me how what if from into all like just also not don't until whenever already going after since been type full".split())


class Captions:
    def __init__(self, words, serif, hold, accent=None):
        self.words, self.hold = words, hold
        self.accent = tuple(accent) + (255,) if accent else None
        self.serif = {s.strip('"').lower() for s in serif}
        self.cache = {}
        self.sans = ImageFont.truetype(str(FONT_DIR / "Inter-Variable.ttf"), 56)
        try: self.sans.set_variation_by_name("Bold")
        except Exception: pass
        self.ser = ImageFont.truetype(str(FONT_DIR / "InstrumentSerif-Italic.ttf"), 66)

    def chunk(self, max_words=3, max_chars=18, gap=0.25, cuts=()):
        """Short phrases instead of one word at a time, so each caption stays up long enough to read.
        Words are first split into runs at punctuation, pauses and cut points, then each run is divided into
        even phrases of up to max_words ("This is" / "Toji Fushiguro."). A phrase appears on its first word."""
        runs, cur = [], []
        for w in self.words:
            if cur and (cur[-1]["w"][-1:] in ".,?!" or w["s"] - cur[-1]["e"] > gap
                        or any(cur[-1]["s"] < c <= w["s"] + 0.02 for c in cuts)):
                runs.append(cur); cur = []
            cur.append(w)
        if cur: runs.append(cur)
        out = []
        for r in runs:
            k = -(-len(r) // max_words)
            while True:   # even split into k phrases (7 words -> 3 + 2 + 2), more phrases if one is too long
                q, rem = divmod(len(r), k); sizes = [q + (i < rem) for i in range(k)]
                parts, i0 = [], 0
                for n in sizes: parts.append(r[i0:i0 + n]); i0 += n
                if all(len(" ".join(x["w"] for x in p_)) <= max_chars for p_ in parts) or k >= len(r): break
                k += 1
            out += parts
        self.words = [{"w": " ".join(x["w"] for x in c), "s": c[0]["s"], "e": c[-1]["e"]} for c in out]

    def word_at(self, t):
        for i, w in enumerate(self.words):
            nxt = self.words[i + 1]["s"] if i + 1 < len(self.words) else 1e9
            if w["s"] <= t < min(nxt, w["e"] + self.hold) or (w["s"] <= t < nxt and nxt - w["e"] < self.hold):
                return w["w"]
        return None

    def image(self, text, dark_text):
        key = (text, dark_text)
        if key not in self.cache:
            bare = text.strip('.,!?;:').strip('"“”').lower()
            f = self.ser if bare in self.serif else self.sans
            track = -0.03 * f.size if f is self.sans else 0.0       # tight tracking like the reference
            widths = [f.getlength(ch) + track for ch in text]
            box = f.getbbox(text)
            tw = int(sum(widths) - track) + 24
            im = Image.new("RGBA", (tw, box[3] - box[1] + 30), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            col = (17, 17, 17, 255) if dark_text else (255, 255, 255, 255)
            # caption_accent: the key word of the phrase in the accent red. Key word = the longest word that is
            # not a filler word (ties go to the later word); phrases made only of filler words stay plain.
            words = text.split(" "); key = -1; best = 0
            for i, w_ in enumerate(words):
                b_ = w_.strip(".,!?;:\"").lower()
                if self.accent and b_ not in STOP and len(b_) >= best: key, best = i, len(b_)
            hot = set()
            if key >= 0:
                start = len(" ".join(words[:key])) + (1 if key else 0); hot = set(range(start, start + len(words[key])))
            for dx, dy, c in ([(2, 3, (0, 0, 0, 90))] if not dark_text else []) + [(0, 0, col)]:
                x = 12
                for i, (ch, wch) in enumerate(zip(text, widths)):
                    fill = self.accent if (c is col and i in hot) else c
                    d.text((x + dx, 12 - box[1] + dy), ch, font=f, fill=fill); x += wch
            self.cache[key] = np.asarray(im).astype(np.float32) / 255
        return self.cache[key]


_TAGS = {}
ACCENT_FONT = "serif"   # "serif" (Instrument Serif Italic, original) or "marker" (Permanent Marker); set from plan.json
def tag_image(text):
    """Red box label, Inter Bold with *serif* parts, like the panel's .k-redbox."""
    if text in _TAGS: return _TAGS[text]
    sans = ImageFont.truetype(str(FONT_DIR / "Inter-Variable.ttf"), 46)
    try: sans.set_variation_by_name("Bold")
    except Exception: pass
    mk = FONT_DIR / "PermanentMarker-Regular.ttf"   # theme "light-tone" uses the marker accent (plan.json "accent_font")
    ser = ImageFont.truetype(str(mk), 46) if ACCENT_FONT == "marker" else ImageFont.truetype(str(FONT_DIR / "InstrumentSerif-Italic.ttf"), 54)
    parts = [(p_, i % 2 == 1) for i, p_ in enumerate(text.split("*")) if p_]
    widths = [(ser if it else sans).getlength(p_) for p_, it in parts]
    w, h = int(sum(widths)) + 44, 76
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 8, fill=(141, 0, 3, 255))
    x = 22
    for (p_, it), wd in zip(parts, widths):
        d.text((x, 38), p_, font=ser if it else sans, fill=(255, 255, 255, 255), anchor="lm"); x += wd
    _TAGS[text] = np.asarray(im).astype(np.float32) / 255
    return _TAGS[text]


def paste(dst, rgba, cx, cy):
    h, w = rgba.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xs, ys = max(0, x0), max(0, y0); xe, ye = min(W, x0 + w), min(H, y0 + h)
    if xe <= xs or ye <= ys: return
    src = rgba[ys - y0:ye - y0, xs - x0:xe - x0]
    a = src[..., 3:4]
    dst[ys:ye, xs:xe] = dst[ys:ye, xs:xe] * (1 - a) + src[..., :3] * 255 * a


def cover(frame, zoom, anchor):
    fh, fw = frame.shape[:2]; s = max(W / fw, H / fh) * zoom
    rw, rh = int(fw * s), int(fh * s)
    big = cv2.resize(frame, (rw, rh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    x0 = int(np.clip(anchor[0] * rw - W / 2, 0, rw - W)); y0 = int(np.clip(anchor[1] * rh - H * 0.4, 0, rh - H))
    return big[y0:y0 + H, x0:x0 + W].astype(np.float32)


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
    rp = lambda k: str((base / P[k]).resolve()) if P.get(k) else None
    fps, dur = P.get("fps", 30), P["duration"]
    spk = Reader(rp("speaker"), fps); mat = Reader(rp("matte"), fps, gray=True) if P.get("matte") else None
    pan = Reader(rp("panel"), fps) if P.get("panel") else None
    words = json.loads(Path(rp("words")).read_text()) if P.get("words") else []
    words = [{"w": w.get("w", w.get("word", "")), "s": float(w.get("s", w.get("start", 0))), "e": float(w.get("e", w.get("end", 0)))} for w in words]
    global ACCENT_FONT; ACCENT_FONT = P.get("accent_font", "serif")
    acc = P.get("caption_accent")
    caps = Captions(words, P.get("serif", []), P.get("caption_hold", 0.6),
                    tuple(int(acc[i:i + 2], 16) for i in (1, 3, 5)) if acc else None)
    if P.get("caption_phrases"): caps.chunk(cuts=[g["start"] for g in P["segments"]] + P.get("cuts", []), **P["caption_phrases"])
    segs = P["segments"]; brolls = {}

    # strip geometry. The speaker frame is scaled by strip.scale x (strip width / frame width): 1.0 for wide
    # (16:9) footage like Kallaway's, about 0.7 for vertical phone footage so the shot is chest-up. Any gap at the
    # sides is filled with a blurred copy of the same frame. band_top "auto" puts the top of the head about
    # strip.popout px above the window's top edge (measured once from the matte, so it never jitters).
    scfg = P.get("strip", {})
    sw = STRIP_X1 - STRIP_X0
    s = sw / spk.w * scfg.get("scale", 1.0 if spk.w > spk.h else 0.7)
    fw, sh = int(spk.w * s), int(spk.h * s)
    fx = (sw - fw) // 2                                # x offset of the scaled frame inside the window
    band_top = scfg.get("band_top", "auto")
    if band_top == "auto" and mat is not None:
        tops = []
        for tt in np.linspace(0, min(dur, 6), 7):
            m = mat.at(tt)
            if m is None: continue
            rows = np.where((m > 128).mean(1) > 0.01)[0]
            if len(rows): tops.append(rows[0] / m.shape[0])
        head = float(np.median(tops)) if tops else 0.1
        oy = int(STRIP_TOP - scfg.get("popout", 60) - head * sh)
        mat._open(0)
    else:
        oy = int(STRIP_TOP - (0.06 if band_top == "auto" else band_top) * sh)
    win = rounded_mask(sw, H - STRIP_TOP, RADIUS)
    full_cfg = P.get("full", {})

    def seg_at(t):
        for g in segs:
            if g["start"] <= t < g["end"]: return g
        return segs[-1]

    def frame(t):
        g = seg_at(t); lay = g.get("layout", "split")
        cap = caps.word_at(t) if g.get("captions", True) else None   # "captions": false on a segment (e.g. a silent end card)
        if lay == "split":
            out = pan.at(t).astype(np.float32).copy() if pan else np.full((H, W, 3), 7, np.float32)
            src = spk.at(t)
            sp = cv2.resize(src, (fw, sh), interpolation=cv2.INTER_AREA).astype(np.float32)
            winh = H - STRIP_TOP
            # window content: blurred fill, then the scaled frame (top edge at oy on the canvas)
            fill = cv2.GaussianBlur(cv2.resize(src, (sw, int(src.shape[0] * sw / src.shape[1])), interpolation=cv2.INTER_AREA), (0, 0), 25).astype(np.float32)
            fy = int(np.clip((STRIP_TOP - oy) * sw / fw, 0, max(fill.shape[0] - winh, 0)))
            content = fill[fy:fy + winh]
            if content.shape[0] < winh: content = np.pad(content, ((0, winh - content.shape[0]), (0, 0), (0, 0)), mode="edge")
            y0 = STRIP_TOP - oy; part = sp[max(y0, 0):max(y0, 0) + winh]
            content = content.copy()
            if fx > 0:   # feather the frame's side edges into the blurred fill (no hard seam)
                ramp = np.clip(np.minimum(np.arange(fw), np.arange(fw)[::-1]) / 40.0, 0, 1)[None, :, None]
                tgt = content[:part.shape[0], fx:fx + fw]
                content[:part.shape[0], fx:fx + fw] = tgt * (1 - ramp) + part * ramp
            else:
                content[:part.shape[0], fx:fx + fw] = part
            m = win[:, :, None]
            region = out[STRIP_TOP:H, STRIP_X0:STRIP_X1]
            region[:] = region * (1 - m) + content * m
            # pop-out: the cut-out above the window's top edge (inside the window it matches the footage exactly)
            if mat is not None and oy < STRIP_TOP:
                al = cv2.resize(mat.at(t), (fw, sh), interpolation=cv2.INTER_LINEAR).astype(np.float32)[:, :, None] / 255
                top = max(0, oy); src0 = top - oy
                al_up, sp_up = al[src0:STRIP_TOP - oy], sp[src0:STRIP_TOP - oy]
                # the matte can also catch things behind the speaker (a wall frame, a lamp): only the head and hair may pop
                # out, so drop everything more than popout_limit px above the window, with a soft edge (reel-13: 66)
                lim = scfg.get("popout_limit", 110)
                ys = np.arange(top, STRIP_TOP)[:, None, None]
                al_up = al_up * np.clip((ys - (STRIP_TOP - lim)) / 20.0, 0, 1)
                # and only dark pixels (his hair) pop out: the brown frame edge right behind his hair is lighter
                lum = sp_up.mean(2, keepdims=True)
                al_up = al_up * np.clip((scfg.get("popout_dark", 105) - lum) / 35.0, 0, 1)
                # reel-22: keep only what is connected to the head at the window edge (wall specks above the strip
                # are separate pieces); hair joins the head below the edge, so it touches the last row
                if scfg.get("popout_connected", True) and al_up.shape[0] > 1:
                    bm = (al_up[:, :, 0] > 0.06).astype(np.uint8)
                    nl, lab = cv2.connectedComponents(bm, connectivity=8)
                    keep = np.isin(lab, [v for v in np.unique(lab[-1]) if v]) if nl > 1 else bm.astype(bool)
                    al_up = al_up * keep[:, :, None]
                reg = out[top:STRIP_TOP, STRIP_X0 + fx:STRIP_X0 + fx + fw]
                reg[:] = reg * (1 - al_up) + sp_up * al_up
            if cap:
                bright = out[CAP_Y_SPLIT - 40:CAP_Y_SPLIT + 40, 200:880].mean() > 140
                paste(out, caps.image(cap, bright), W / 2, CAP_Y_SPLIT)
        elif lay == "panel":   # the panel full frame (placeholders, a silent end card), caption at FULL height
            out = pan.at(t).astype(np.float32).copy()
            if cap: paste(out, caps.image(cap, False), W / 2, CAP_Y_FULL)
        elif lay == "broll":
            src = g["src"]
            if src not in brolls: brolls[src] = Reader(str((base / src).resolve()), fps)
            out = cover(brolls[src].at(g.get("src_start", 0) + t - g["start"]), g.get("zoom", 1.0), g.get("anchor", [.5, .5]))
            if g.get("tag"):   # a red label on the B-roll, e.g. "Type 1 diabetic since age *12*" (*...* = accent font), soft fade + rise in
                u = min(1.0, max(0.0, (t - g.get("tag_in", g["start"])) / 0.55)); e = 1 - (1 - u) ** 5
                im = tag_image(g["tag"]).copy(); im[..., 3] *= min(1.0, u * 1.4)
                paste(out, im, W / 2, g.get("tag_y", 370) + (1 - e) * 26)
            if cap:   # B-roll is busy (shirt prints, screens), so its captions sit on a soft dark pill
                ci = caps.image(cap, False); h_, w_ = ci.shape[:2]
                pill = Image.new("RGBA", (w_ + 36, h_ + 8), (0, 0, 0, 0))
                ImageDraw.Draw(pill).rounded_rectangle((0, 0, w_ + 35, h_ + 7), (h_ + 8) // 2, fill=(0, 0, 0, 125))
                paste(out, np.asarray(pill).astype(np.float32) / 255, W / 2, g.get("caption_y", CAP_Y_FULL))
                paste(out, ci, W / 2, g.get("caption_y", CAP_Y_FULL))
        else:
            out = cover(spk.at(t), g.get("zoom", full_cfg.get("zoom", 1.1)), g.get("anchor", full_cfg.get("anchor", [.5, .33])))
            # full.caption_y moves the FULL caption: vertical phone footage where the face and beard fill the middle and a
            # handheld mic sits on the chest needs it above the head (reel-13: 400)
            if cap: paste(out, caps.image(cap, False), W / 2, full_cfg.get("caption_y", CAP_Y_FULL))
        return np.clip(out, 0, 255).astype(np.uint8)

    if a.stills or a.every:
        ts = [float(x) for x in a.stills.split(",")] if a.stills else list(np.arange(0, dur, a.every))
        os.makedirs(a.dir, exist_ok=True); ims = []
        for t in ts:
            im = Image.fromarray(frame(t)); im.save(f"{a.dir}/still_{t:06.2f}.png"); ims.append((t, im))
        if a.sheet:
            cols, tw = 6, 180; th = 320; rows = (len(ims) + cols - 1) // cols
            sheet = Image.new("RGB", (cols * tw, rows * (th + 24)), (30, 30, 30)); d = ImageDraw.Draw(sheet)
            for i, (t, im) in enumerate(ims):
                x, y = (i % cols) * tw, (i // cols) * (th + 24)
                sheet.paste(im.resize((tw, th)), (x, y + 24)); d.text((x + 4, y + 4), f"{t:.1f}s", fill=(255, 220, 0))
            sheet.save(a.sheet, quality=88)
        print(f"{len(ims)} stills -> {a.dir}" + (f", sheet {a.sheet}" if a.sheet else ""))
        return

    end = a.end if a.end is not None else dur
    out = a.out or "out/kallaway.mp4"; os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    cmd = [FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-ss", f"{a.start:.3f}", "-t", f"{end - a.start:.3f}", "-i", rp("speaker"), "-map", "0:v", "-map", "1:a?",
           "-c:v", "libx264", "-crf", a.crf, "-preset", "veryfast", "-pix_fmt", "yuv420p", "-af", "apad", "-c:a", "aac", "-b:a", "256k",
           "-shortest", "-movflags", "+faststart", out]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(round((end - a.start) * fps))
    for i in range(n):
        enc.stdin.write(frame(a.start + i / fps).tobytes())
        if i % (fps * 5) == 0: print(f"  {a.start + i / fps:6.1f}s / {end:.1f}s", file=sys.stderr)
    enc.stdin.close(); enc.wait()
    print("wrote", out)


if __name__ == "__main__":
    main()
