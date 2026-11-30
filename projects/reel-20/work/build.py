"""reel-20 raw edit: cut list -> 1080x1920 vertical.

    python3 work/build.py stills --layout crop|fit       contact sheet, one frame every 2.5 s
    python3 work/build.py render --layout crop|fit       out/reel-20-v1-<layout>.mp4

Picture: raw/sinek_vp9.mkv (YouTube VP9 480p, highest bitrate). Audio: work/audio/full.wav (decoded from the
start, cut sample-accurately). Every in/out is snapped to the 29.97 fps frame grid; picture and audio use the same
snapped times. Cut points were measured on the voice envelope (silence before onsets, after decays): see PIECES.
"""
import json, subprocess, sys, wave
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FPS = 30000 / 1001
W, H = 1080, 1920
SRC = ROOT / "raw/sinek_vp9.mkv"
WAV = ROOT / "work/audio/full.wav"

# (source in, source out) seconds. Long pauses inside line 1 are tightened to about 0.45 s.
PIECES = [
    (208.55, 210.85),  # If Apple were like everyone else,
    (211.66, 213.97),  # a marketing message from them might sound like this.
    (214.77, 216.36),  # We make great computers.
    (217.45, 224.05),  # They're beautifully designed, simple to use, and user-friendly. Want to buy one? Meh.
    (250.40, 252.80),  # Here's how Apple actually communicates.
    (254.33, 262.00),  # Everything we do, we believe in challenging the status quo. We believe in thinking differently.
    (269.60, 272.75),  # We just happen to make great computers. Want to buy one?
    (337.45, 339.85),  # People don't buy what you do. They buy why you do it.  (5:37 take, medium shot)
]


def snap(t):
    return round(t * FPS)  # frame index


PIECES_F = [(snap(a), snap(b)) for a, b in PIECES]  # [in, out) source frames
TOTAL_F = sum(b - a for a, b in PIECES_F)


def out_to_src(n):
    """output frame index -> source frame index"""
    for a, b in PIECES_F:
        if n < b - a:
            return a + n
        n -= b - a
    return PIECES_F[-1][1] - 1


# ---------- face track for the crop layout ----------
_YUNET = str(Path.home() / ".cache/vibe/face_yunet.onnx")


def detect_face_x(f):
    det = cv2.FaceDetectorYN_create(_YUNET, "", (f.shape[1], f.shape[0]), 0.6)
    _, faces = det.detect(f)
    if faces is None or not len(faces):
        return None
    x, y, w, h = max(faces[:, :4], key=lambda r: r[2] * r[3])
    return x + w / 2


def face_track():
    """x centre of his face per piece, sampled every 0.25 s, smoothed; cached in work/face_track.json"""
    cache = ROOT / "work/face_track.json"
    if cache.exists():
        d = json.load(open(cache))
        if d.get("pieces") == PIECES_F:
            return {int(k): v for k, v in d["track"].items()}
    cap = cv2.VideoCapture(str(SRC))
    track = {}
    for a, b in PIECES_F:
        xs, ns = [], []
        for n in range(a, b, 8):
            cap.set(cv2.CAP_PROP_POS_FRAMES, n)
            ok, f = cap.read()
            fx = detect_face_x(f)
            if fx is not None:
                xs.append(fx); ns.append(n)
        xs = np.array(xs); ns = np.array(ns)
        # drop outliers, interpolate per frame, smooth over ~1.5 s
        med = np.median(xs)
        keep = np.abs(xs - med) < 90
        allf = np.arange(a, b)
        xi = np.interp(allf, ns[keep], xs[keep])
        k = 45
        pad = np.pad(xi, k, mode="edge")
        xs_s = np.convolve(pad, np.ones(2 * k + 1) / (2 * k + 1), "same")[k:-k]
        for n, x in zip(allf, xs_s):
            track[int(n)] = float(x)
    json.dump({"pieces": PIECES_F, "track": track}, open(cache, "w"))
    return track


def sharpen(img, amt=0.35):
    blur = cv2.GaussianBlur(img, (0, 0), 1.4)
    return cv2.addWeighted(img, 1 + amt, blur, -amt, 0)


def compose(frame, src_n, layout, track):
    fh, fw = frame.shape[:2]
    if layout == "crop":
        cw = int(round(fh * 9 / 16))  # 270
        cx = track.get(src_n, fw * 0.6)
        x0 = int(np.clip(cx - cw / 2, 0, fw - cw))
        out = cv2.resize(frame[:, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LANCZOS4)
        return sharpen(out)
    # fit: whole frame across the width, centred, over a blurred darkened fill of itself
    fg_h = int(round(fh * W / fw / 2)) * 2
    fg = sharpen(cv2.resize(frame, (W, fg_h), interpolation=cv2.INTER_LANCZOS4), 0.25)
    sc = H / fh
    bg = cv2.resize(frame, (int(fw * sc), H), interpolation=cv2.INTER_AREA)
    x0 = (bg.shape[1] - W) // 2
    bg = cv2.GaussianBlur(bg[:, x0:x0 + W], (0, 0), 30)
    bg = (bg * 0.45).astype(np.uint8)
    y0 = (H - fg_h) // 2
    bg[y0:y0 + fg_h] = fg
    return bg


def read_frames(ns):
    cap = cv2.VideoCapture(str(SRC))
    out = {}
    for n in sorted(set(ns)):
        cap.set(cv2.CAP_PROP_POS_FRAMES, n)
        ok, f = cap.read()
        out[n] = f
    return out


def stills(layout):
    track = face_track() if layout == "crop" else {}
    times = np.arange(0, TOTAL_F / FPS, 2.5)
    ns = [out_to_src(int(round(t * FPS))) for t in times]
    fr = read_frames(ns)
    tiles = []
    for t, n in zip(times, ns):
        img = compose(fr[n], n, layout, track)
        tile = cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA)
        cv2.rectangle(tile, (0, 0), (78, 30), (0, 0, 0), -1)
        cv2.putText(tile, f"{t:4.1f}s", (5, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 2)
        tiles.append(tile)
    cols = 6
    while len(tiles) % cols:
        tiles.append(np.full_like(tiles[0], 30))
    sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
    p = ROOT / f"out/stills/sheet-{layout}.jpg"
    p.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(p), sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
    # one full-size frame
    n = ns[3]
    cv2.imwrite(str(ROOT / f"out/stills/full-{layout}.jpg"), compose(fr[n], n, layout, track),
                [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(p, f"{TOTAL_F / FPS:.2f} s, {len(times)} stills")


def mix_audio(path):
    """cut each piece from the WAV at its snapped frame times, 8 ms fades at every splice"""
    w = wave.open(str(WAV))
    sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    parts = []
    f = int(0.008 * sr)
    for a, b in PIECES_F:
        s0 = int(round(a / FPS * sr)); s1 = int(round(b / FPS * sr))
        p = x[s0:s1].copy()
        p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f)
        parts.append(p)
    y = np.concatenate(parts)
    o = wave.open(str(path), "w")
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes(np.clip(y, -32768, 32767).astype(np.int16).tobytes())
    o.close()
    return len(y) / sr


def render(layout):
    track = face_track() if layout == "crop" else {}
    out = ROOT / f"out/reel-20-v1-{layout}.mp4"
    wav = ROOT / "work/audio/cut.wav"
    dur = mix_audio(wav)
    ff = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                           "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30000/1001", "-i", "-",
                           "-i", str(wav), "-map", "0:v", "-map", "1:a",
                           "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
                           "-g", "30", "-keyint_min", "30", "-sc_threshold", "0",
                           "-c:a", "aac", "-b:a", "256k", "-ac", "2", "-movflags", "+faststart", str(out)],
                          stdin=subprocess.PIPE)
    cap = cv2.VideoCapture(str(SRC))
    for a, b in PIECES_F:
        cap.set(cv2.CAP_PROP_POS_FRAMES, a)
        for n in range(a, b):
            ok, f = cap.read()
            ff.stdin.write(compose(f, n, layout, track).tobytes())
    ff.stdin.close(); ff.wait()
    print(out, f"video {TOTAL_F / FPS:.3f} s, audio {dur:.3f} s")


if __name__ == "__main__":
    mode = sys.argv[1]
    layout = sys.argv[sys.argv.index("--layout") + 1] if "--layout" in sys.argv else "fit"
    {"stills": stills, "render": render}[mode](layout)
