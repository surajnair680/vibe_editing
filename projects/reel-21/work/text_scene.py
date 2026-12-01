"""reel-21 full text pass (v1): every beat of text_plan.md with the measured entrances of
reanimate/text/spec.md and his notes (big words straight up, sub-pixel motion, fade to black at the end).

usage:
  python3 work/text_scene.py stills          contact sheet every 2.5 s + full-size frames of each beat
  python3 work/text_scene.py draft           540x960 draft with sound (out/reel-21-text-draft.mp4)
  python3 work/text_scene.py full            1080x1920 master (only after his go on the stills)
"""
import sys, json, subprocess, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from text_fx import Word, Letters, punch, text_width, WHITE, AMBER, FPS

CUT = "out/reel-21-roughcut-full.mp4"
WORDS = json.load(open("work/cut_words.json"))
END = 30.74          # last frame before the camera cuts to Rich
TAIL = 0.8           # last frame held while the fade to black plays
FADE = 0.45
X = 96               # left margin of the chest zone
LEAD = 0.04          # each entrance starts 1 frame before the word so it is readable as it is said


def at(word, after=0.0):
    return next(t for t, x, *_ in WORDS if x == word and t >= after) - LEAD


els = []


def line(ws, y, after, t_out, size=46, x=X, fname="light", color=WHITE, alpha=0.85):
    """Small words that appear one by one in place as he says them (ref E7)."""
    for w in ws:
        els.append(Word(w, fname, size, color, x, y, at(w.strip(",."), after), t_out, kind="fade", alpha=alpha))
        x += text_width(w + " ", fname, size)


# 1. 0.0-0.8 "It's incredible, because": his face first, no text.

# 2. 0.8-4.75 the five-word list rises word by word
line(["if", "you", "think", "about"], 905, 0.5, 4.75)
for i, w in enumerate(["sensation", "perception", "feeling", "thought", "behavior"]):
    if w == "behavior":
        els.append(Word(w, "light_it", 96, AMBER, X, 1010 + i * 96, at(w, 3.6), 4.75, kind="rise"))
    else:
        els.append(Word(w, "medium", 88, WHITE, X, 1010 + i * 96, at(w, 1.0), 4.75, kind="rise", tracking=-0.025))

# 3. 4.9-9.1 "actually the way to control our nervous system / and feel the way we want to feel"
line(["the", "way", "to"], 935, 5.0, 7.0)
els.append(Word("control", "medium", 150, WHITE, X - 6, 1090, at("control", 5.5), 7.0, kind="rise", tracking=-0.03))
els.append(Word("our nervous system", "light_it", 74, AMBER, X, 1190, at("our", 6.2), 7.0, kind="slide", side=-1))
line(["and"], 935, 7.0, 9.15)
els.append(Word("feel", "medium", 150, WHITE, X - 6, 1090, at("feel", 7.3), 9.15, kind="rise", tracking=-0.03))
els.append(Word("the way we want to feel", "light_it", 74, AMBER, X, 1190, at("the", 7.7), 9.15, kind="slide",
                side=+1))

# 4. 9.2-11.15 "is to run that BACKWARDS", letter by letter
line(["is", "to", "run", "that"], 960, 9.0, 11.15)
els.append(Letters("BACKWARDS", "anton", 210, WHITE, 540, 1200, at("backwards", 10.0), 11.15))

# 5. 11.3-12.75 "Behavior, thoughts." from opposite sides
els.append(Word("behavior,", "medium", 110, WHITE, X, 1080, at("behavior", 11.0), 12.75, kind="slide", side=-1,
                tracking=-0.025))
els.append(Word("thoughts.", "light_it", 110, AMBER, X + 40, 1205, at("thoughts", 12.0), 12.75, kind="slide",
                side=+1, shadow=True))

# 6. 12.8-17.2 "So if you change your behavior, then generally your thoughts, your feelings and your
#    perceptions change."
line(["so", "if", "you"], 935, 12.4, 14.4)
els.append(Word("change", "medium", 150, WHITE, X - 6, 1090, at("change", 12.9), 14.4, kind="rise", tracking=-0.03))
els.append(Word("your behavior", "light_it", 74, AMBER, X, 1190, at("your", 13.2), 14.4, kind="slide", side=-1))
for i, (w, key) in enumerate([("thoughts,", "thoughts"), ("feelings", "feelings"), ("perceptions", "perceptions")]):
    els.append(Word(w, "medium", 88, WHITE, X, 1000 + i * 96, at(key, 14.5), 17.25, kind="rise", tracking=-0.025))
els.append(Word("change.", "light_it", 110, AMBER, X, 1300, at("change", 16.5), 17.25, kind="rise"))

# 7. 17.3-19.6 "And everyone tries to come at it from the other end."
line(["everyone", "tries", "to", "come", "at", "it"], 960, 17.2, 19.65)
els.append(Word("from the other end.", "medium", 92, WHITE, X, 1080, at("from", 18.5), 19.65, kind="slide", side=+1,
                tracking=-0.025))

# 8. 19.8-23.5 "It's absolutely foolish for any of us, me included"
line(["it's", "absolutely"], 845, 19.8, 23.5)
els += punch("FOOLISH", 250, 540, 1150, at("foolish", 21.0), 23.5)
els.append(Word("me included", "light_it", 96, AMBER, 540 - text_width("me included", "light_it", 96) / 2, 1290,
                at("me", 22.6), 23.5, kind="rise", shadow=True))

# 9. 23.6-26.2 "to think that we can do that by changing our thoughts first"
line(["by", "changing", "our"], 960, 24.5, 26.2)
els.append(Word("thoughts", "medium", 140, WHITE, X - 6, 1090, at("thoughts", 25.4), 26.2, kind="rise", tracking=-0.03))
els.append(Word("first", "light_it", 120, AMBER, X, 1215, at("first", 25.6), 26.2, kind="rise"))

# 10. 26.3-28.05 BEHAVIOR (straight up, with outlined copies) + "first."
els += punch("BEHAVIOR", 250, 540, 1150, at("behavior", 26.4) - 0.04, 28.05)
els.append(Word("first.", "light_it", 104, AMBER, 540 - text_width("first.", "light_it", 104) / 2, 1290,
                at("first", 26.8), 28.05, kind="rise", shadow=True))

# 11. 28.2-end "Thoughts, feelings and perceptions follow." then fade to black
for w, y, key in [("thoughts,", 1000, "thoughts"), ("feelings", 1085, "feelings"), ("and perceptions", 1170, "and")]:
    els.append(Word(w, "light_it", 74, AMBER, X, y, at(key, 28.0), END + TAIL, kind="slide", side=-1))
els.append(Word("follow.", "medium", 150, WHITE, 92, 1340, at("follow", 30.0), END + TAIL, kind="rise", tracking=-0.03))


def frames(size=(1080, 1920)):
    """Yield (t, frame) for the whole reel, text drawn at 1080x1920 then resized."""
    cap = cv2.VideoCapture(CUT)
    n_src = int(round(END * FPS))
    n_all = n_src + int(round(TAIL * FPS))
    last = None
    for fr in range(n_all):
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


def encode(path, size, crf):
    tmp = path.replace(".mp4", "_v.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{size[0]}x{size[1]}",
                          "-r", "24000/1001", "-i", "-", "-c:v", "libx264", "-crf", str(crf), "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for t, f in frames(size):
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", "work/audio/cut.wav", "-filter_complex",
                    f"[1:a]atrim=0:{END},apad=pad_dur={TAIL}[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", path], check=True)
    os.remove(tmp)
    print("wrote", path)


def stills():
    os.makedirs("out/stills/text_v1", exist_ok=True)
    grid = list(np.arange(0, END + TAIL, 2.5))
    beats = [3.9, 6.6, 8.8, 10.6, 12.5, 13.9, 16.9, 19.4, 22.0, 23.3, 26.0, 27.6, 30.6]
    want = {round(t * FPS): t for t in grid + beats}
    sheet = []
    for t, f in frames():
        fr = round(t * FPS)
        if fr in want:
            tt = want[fr]
            if tt in beats:
                cv2.imwrite(f"out/stills/text_v1/beat_{tt:05.2f}.jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 90])
            if tt in grid:
                g = cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA)
                cv2.rectangle(g, (0, 0), (74, 26), (0, 0, 0), -1)
                cv2.putText(g, f"{tt:.1f}s", (5, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                sheet.append(g)
    while len(sheet) % 7:
        sheet.append(np.zeros_like(sheet[0]))
    cv2.imwrite("out/stills/text_v1/contact_sheet.jpg",
                np.vstack([np.hstack(sheet[i:i + 7]) for i in range(0, len(sheet), 7)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print("stills in out/stills/text_v1")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if mode == "stills":
        stills()
    elif mode == "draft":
        encode("out/reel-21-text-draft.mp4", (540, 960), 24)
    elif mode == "full":
        encode("out/reel-21-text-v1.mp4", (1080, 1920), 14)
