"""reel-27 reaction part, rendered beat by beat so a note on one beat re-renders only that beat.

  python3 work/beats.py render [B2 B3 ...] [--res 540]   render the named beats (default: all) to out/beats/<id>_<res>.mp4
  python3 work/beats.py join [--res 540]                  join every beat + the audio mix into out/reaction_<res>.mp4
  python3 work/beats.py timeline                          write work/cut_plan.json, parts.json, words, audio, extra tracks

Beats are edit-frame ranges (30 fps). The hook box and the card span several beats: a change to them means every beat
they touch is re-rendered (say so before rendering)."""
import sys, os, json, subprocess, numpy as np, cv2, soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import scene

FPS = 30
BEATS = [  # id, first edit frame, end frame (exclusive), what happens
    ("B1", 0, 18, "Hook: he pulls the camera out"),
    ("B2", 18, 98, "Salman starts, card glides in: '12 se 15 reps effective nahi hai'"),
    ("B3", 98, 213, "'10 se 12 reps thoda bahut farak mil jayega'"),
    ("B4", 213, 288, "'lekin optimum level is 6 to 8 reps'"),
    ("B5", 288, 341, "His reply: 'Bhai, context kaha hai?'"),
]
SALMAN_AT = 0.6            # edit time where his video starts
SRC_R2 = 12.0              # react2 starts here in the joined source (react1 is 360 frames)


def arg(name, default):
    return type(default)(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def render(ids, res):
    os.makedirs(f"{ROOT}/out/beats", exist_ok=True)
    h = res * 16 // 9
    for bid, a, b, _ in BEATS:
        if ids and bid not in ids: continue
        out = f"{ROOT}/out/beats/{bid}_{res}.mp4"
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{res}x{h}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20" if res < 1080 else "14",
                              "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for fe in range(a, b):
            im = scene.frame(fe / FPS)
            if res != 1080: im = cv2.resize(im, (res, h), interpolation=cv2.INTER_AREA)
            p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait()
        print(bid, out, flush=True)


def wav(path, sr=48000):
    tmp = f"{ROOT}/work/audio/{os.path.basename(path)}.wav"
    if not os.path.exists(tmp):
        os.makedirs(os.path.dirname(tmp), exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), tmp], check=True)
    return sf.read(tmp)[0]


def mix(sr=48000):
    total = BEATS[-1][2] / FPS
    y = np.zeros(int(total * sr))
    room = wav(f"{ROOT}/raw/react1.mp4")[: int(SALMAN_AT * sr)].copy()
    f = int(0.04 * sr); room[-f:] *= np.linspace(1, 0, f)
    y[: len(room)] += room
    sal = wav(f"{ROOT}/raw/salman_cut.mp4")
    i = int(SALMAN_AT * sr); n = min(len(sal), int(288 / FPS * sr) - i); y[i:i + n] += sal[:n]
    c = wav(f"{ROOT}/raw/context.mp4")[int(15 / FPS * sr): int(68 / FPS * sr)].copy()
    g = int(0.01 * sr); c[:g] *= np.linspace(0, 1, g); c[-g:] *= np.linspace(1, 0, g)
    i = int(288 / FPS * sr); y[i:i + len(c)] = c[: len(y) - i]
    out = f"{ROOT}/work/audio/reaction_mix.wav"; sf.write(out, y, sr); return out


def join(res):
    lst = f"{ROOT}/out/beats/list_{res}.txt"
    open(lst, "w").write("".join(f"file '{bid}_{res}.mp4'\n" for bid, *_ in BEATS))
    out = f"{ROOT}/out/reaction_{res}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", mix(),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    print(out, round(os.path.getsize(out) / 2**20, 2), "MiB")


def timeline():
    END = BEATS[-1][2] / FPS
    """Joined source = react1 (0-12 s) + react2 (12-20.37 s); Salman's clean audio sits where it played in the room."""
    W = lambda p, o: json.dump(o, open(f"{ROOT}/work/{p}", "w"), indent=1, ensure_ascii=False)
    segs = []
    for clip, f0, n in scene.EDIT:
        off = 0 if clip == "react1" else SRC_R2
        segs.append({"src_in": off + f0 / FPS, "src_out": off + (f0 + n) / FPS, "text": clip})
    SRC_C = SRC_R2 + 250 / FPS                  # context clip starts here in the joined source
    c0, cn = scene.CONTEXT
    segs.append({"src_in": SRC_C + c0 / FPS, "src_out": SRC_C + (c0 + cn) / FPS, "text": "Bhai, context kaha hai?"})
    W("cut_plan.json", {"fps": FPS, "segments": segs})
    W("parts.json", {"parts": ["raw/react1.mp4", "raw/react2.mp4", "raw/context.mp4"],
                     "offsets": [0, SRC_R2, SRC_C], "length": SRC_C + 82 / FPS})
    sr = 48000; L = int(SRC_C * sr); y = np.zeros(L)
    r1 = wav(f"{ROOT}/raw/react1.mp4"); s0 = int(280 / FPS * sr); y[:s0] = r1[:s0]
    sal = wav(f"{ROOT}/raw/salman_cut.mp4"); y[s0:s0 + len(sal)] = sal[: L - s0]
    r2 = wav(f"{ROOT}/raw/react2.mp4"); e = s0 + len(sal); k = e - int(SRC_R2 * sr); y[e:] = r2[k:k + L - e]
    ctx = wav(f"{ROOT}/raw/context.mp4"); y = np.concatenate([y, ctx[: int(82 / FPS * sr)]])
    sf.write(f"{ROOT}/work/audio/full_iso.wav", y, sr)
    words = json.load(open(f"{ROOT}/work/transcripts/salman_words.json"))
    cw = json.load(open(f"{ROOT}/work/transcripts/context/words.json"))
    W("words_full.json", [{"w": w["w"], "s": w["s"] + 280 / FPS, "e": w["e"] + 280 / FPS} for w in words
                          if w["w"].strip() and w["s"] < 9.0] +
      [{"w": w["w"], "s": w["s"] + SRC_C, "e": w["e"] + SRC_C} for w in cw if w["w"].strip()])
    W("timeline_extra.json", {"tracks": [
        {"id": "beats", "label": "Beats", "items": [
            {"id": bid, "label": bid, "start": a / FPS, "end": b / FPS, "anchor": "edit", "detail": d}
            for bid, a, b, d in BEATS]},
        {"id": "graphics", "label": "Graphics", "items": [
            {"id": "card", "label": "Salman card", "start": 0, "end": 9.6, "anchor": "edit",
             "detail": "his clip 0:00-0:09 in a tilted card top right, behind him, paused on his first frame until 0.6 s, then plays"},
            {"id": "hook", "label": "Hook box", "start": 0, "end": END, "anchor": "edit",
             "detail": "white box: '12-15 reps are USELESS? ❌' (placeholder text)"}]},
        {"id": "audio", "label": "Audio", "items": [
            {"id": "room", "label": "room", "start": 0, "end": SALMAN_AT, "anchor": "edit", "detail": "his clip's own sound"},
            {"id": "salman", "label": "Salman audio", "start": SALMAN_AT, "end": 9.6, "anchor": "edit",
             "detail": "clean audio from his clip, synced"},
            {"id": "ctx", "label": "his voice", "start": 9.6, "end": END, "anchor": "edit",
             "detail": "'Bhai, context kaha hai?' from his clip"}]}]})
    print("timeline inputs written")


if __name__ == "__main__":
    cmd = sys.argv[1]; res = arg("--res", 540)
    ids = [x for x in sys.argv[2:] if x.startswith("B")]
    {"render": lambda: render(ids, res), "join": lambda: join(res), "timeline": timeline}[cmd]()
