"""Text style sample v2: varied entrances measured from the reference (reanimate/text/spec.md).
Three beats of the rough cut:
 A 0.7-5.2   "if you think about" word by word, then the 5 words RISE one by one
 B 8.9-12.9  "is to run that" word by word, BACKWARDS built LETTER BY LETTER, then
             "behavior," SLIDES in from the left and "thoughts." from the right
 C 25.9-end  BEHAVIOR PUNCHES up from below with ghost copies, "first." rises,
             thoughts / feelings / and perceptions SLIDE in from the left, "follow." rises,
             last frame held 0.8 s while it fades to black
Word times: work/cut_words.json (caption times snapped to voice onsets).
"""
import sys, json, subprocess, os, numpy as np, cv2
sys.path.insert(0, "work")
from text_fx import Word, Letters, punch, text_width, WHITE, AMBER, FPS

CUT = "out/reel-21-roughcut-full.mp4"
words = json.load(open("work/cut_words.json"))


def at(word, after=0.0):
    return next(t for t, x in words if x == word and t >= after)


els = []
X = 96


def line(ws, y, after, t_out, size=46, x=X, fname="light"):
    """Small words that appear one by one as spoken, in place (ref E7)."""
    for w in ws:
        els.append(Word(w, fname, size, WHITE, x, y, at(w, after) - 0.04, t_out, kind="fade", alpha=0.85))
        x += text_width(w + " ", fname, size)


# A: list rises word by word
line(["if", "you", "think", "about"], 905, 0.5, 4.75)
for i, w in enumerate(["sensation", "perception", "feeling", "thought", "behavior"]):
    t = at(w, 1.0) - 0.04
    if w == "behavior":
        els.append(Word(w, "light_it", 96, AMBER, X, 1010 + i * 96, t, 4.75, kind="rise"))
    else:
        els.append(Word(w, "medium", 88, WHITE, X, 1010 + i * 96, t, 4.75, kind="rise", tracking=-0.025))

# B: backwards, letter by letter; then the reversed pair slides in from opposite sides
line(["is", "to", "run", "that"], 960, 9.0, 11.15)
els.append(Letters("BACKWARDS", "anton", 210, WHITE, 540, 1200, at("backwards", 10.0) - 0.04, 11.15))
els.append(Word("behavior,", "medium", 110, WHITE, X, 1080, at("behavior", 11.0) - 0.04, 12.75, kind="slide", side=-1,
                tracking=-0.025))
els.append(Word("thoughts.", "light_it", 110, AMBER, X + 40, 1205,
                at("thoughts", 12.0) - 0.04, 12.75, kind="slide", side=+1, shadow=True))

# C: the payoff
tb = at("behavior", 26.0)
els += punch("BEHAVIOR", 250, 540, 1150, tb - 0.08, 28.05)
els.append(Word("first.", "light_it", 104, AMBER, 540 - text_width("first.", "light_it", 104) / 2, 1290,
                at("first", 26.8) - 0.04, 28.05, kind="rise", shadow=True))
for w, y, key in [("thoughts,", 1000, "thoughts"), ("feelings", 1085, "feelings"), ("and perceptions", 1170, "and")]:
    els.append(Word(w, "light_it", 74, AMBER, X, y, at(key, 28.0) - 0.04, 31.6, kind="slide", side=-1))
els.append(Word("follow.", "medium", 150, WHITE, 92, 1340, at("follow", 30.0) - 0.04, 31.6, kind="rise",
                tracking=-0.03))

END = 30.74
TAIL = 0.8           # last frame held while the fade to black plays
FADE = 0.45

if __name__ == "__main__":
    os.makedirs("out/samples", exist_ok=True)
    cap = cv2.VideoCapture(CUT)
    ranges = [(0.7, 5.2), (8.9, 12.9), (25.9, END)]
    out = "work/pieces/sample4_v.mp4"
    W, H = 1080, 1920
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", "24000/1001", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    snaps = [1.3, 2.4, 3.9, 9.9, 10.3, 10.6, 11.45, 12.4, 26.62, 26.75, 27.4, 29.5, 30.5, 31.2]
    for ri, (a0, a1) in enumerate(ranges):
        f0, f1 = int(round(a0 * FPS)), int(round(a1 * FPS))
        cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
        last = None
        n_tail = int(round(TAIL * FPS)) if ri == len(ranges) - 1 else 0
        for fr in range(f0, f1 + n_tail):
            if fr < f1:
                ok, src = cap.read()
                last = src
            frame = last.copy()
            t = fr / FPS
            for e in els:
                e.draw(frame, t)
            if ri == len(ranges) - 1 and t > END + TAIL - FADE:
                frame = (frame * max(0.0, 1 - (t - (END + TAIL - FADE)) / FADE)).astype(np.uint8)
            for s in snaps:
                if abs(t - s) < 0.5 / FPS:
                    cv2.imwrite(f"out/samples/v2_{s:05.2f}.jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 90])
            p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()
    flt = ";".join(f"[0:a]atrim={a0}:{a1},asetpts=PTS-STARTPTS[a{i}]" for i, (a0, a1) in enumerate(ranges))
    flt += f";[a2]apad=pad_dur={TAIL}[a2p];[a0][a1][a2p]concat=n=3:v=0:a=1[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/audio/cut.wav", "-i", out, "-filter_complex", flt,
                    "-map", "1:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "out/samples/text_style_sample_v4.mp4"], check=True)
    print("ok")
