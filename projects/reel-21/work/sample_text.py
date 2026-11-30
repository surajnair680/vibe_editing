"""Motion sample of the text style on two beats of the rough cut:
 beat A 0.9-5.2 s  "if you think about sensation, perception, feeling, thought and behavior"
 beat B 25.9-30.7 s "It's behavior first. Thoughts, feelings and perceptions follow."
Word times: YouTube caption times snapped to the nearest voice onset in the cut's own audio.
"""
import sys, json, subprocess, numpy as np, cv2, wave
sys.path.insert(0, "work")
from text_fx import El, punch, text_width, WHITE, AMBER, FPS

CUT = "out/reel-21-roughcut-full.mp4"

# --- word times on the cut timeline -------------------------------------------------------------
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", CUT, "-ac", "1", "-ar", "48000", "work/audio/cut.wav"], check=True)
w = wave.open("work/audio/cut.wav")
a = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
n = len(a) // 480
db = 20 * np.log10(np.sqrt((a[:n * 480].reshape(n, 480) ** 2).mean(1)) + 1e-9)
onsets = [i / 100 for i in range(3, n) if db[i] > -36 and db[i - 1] <= -36 and (db[i - 3:i] < -38).all()]

P = [(4335.915, 4353.182, 0.0), (4353.849, 4356.352, 17.267), (4407.695, 4418.664, 19.770)]
words = []
for t, x in json.load(open("work/yt_words.json")):
    t /= 1000
    for s, e, o in P:
        if s - 0.05 <= t < e:
            ct = t - s + o
            prev = words[-1][0] if words else -1
            near = [q for q in onsets if abs(q - ct) < 0.25 and q > prev + 0.08]
            words.append((min(near, key=lambda q: abs(q - ct)) if near else max(ct, prev + 0.12), x))
json.dump(words, open("work/cut_words.json", "w"), indent=0)


def at(word, after=0.0):
    return next(t for t, x in words if x == word and t >= after)


# --- beat A: the five-word list, stacked on the chest -------------------------------------------
els = []
X = 96
t_iy = at("if", 0.5)
els.append(El("if you think about", "light", 46, WHITE, X, 905, t_iy, 4.75, alpha=0.85))
lst = ["sensation", "perception", "feeling", "thought", "behavior"]
for i, word in enumerate(lst):
    t = at(word, 1.0)
    if word == "behavior":
        els.append(El("behavior", "light_it", 96, AMBER, X, 1010 + i * 96, t, 4.75))
    else:
        els.append(El(word, "medium", 88, WHITE, X, 1010 + i * 96, t, 4.75, tracking=-0.025))

# --- beat B: BEHAVIOR (punch) first. / thoughts feelings perceptions / follow. -------------------
tb = at("behavior", 26.0)
els += punch("BEHAVIOR", 250, 540, 1150, tb - 0.04, 28.05)
tf = at("first", 26.8)
els.append(El("first.", "light_it", 104, AMBER, 540 - text_width("first.", "light_it", 104) / 2, 1290, tf, 28.05, shadow=True))
for word, x, y in [("thoughts,", 96, 1000), ("feelings", 96, 1085), ("and perceptions", 96, 1170)]:
    t = at(word.split()[-1].strip(","), 28.0)
    if word == "and perceptions":
        t = at("and", 29.0)
    els.append(El(word, "light_it", 74, AMBER, x, y, t, 31.5))
els.append(El("follow.", "medium", 150, WHITE, 92, 1340, at("follow", 30.0), 31.5, tracking=-0.03))

if __name__ == "__main__":
    import os
    os.makedirs("out/samples", exist_ok=True)
    cap = cv2.VideoCapture(CUT)
    ranges = [(0.9, 5.2), (25.9, 30.74)]
    out = "work/pieces/sample_v.mp4"
    W, H = 1080, 1920
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", "24000/1001", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for a0, a1 in ranges:
        f0, f1 = int(round(a0 * FPS)), int(round(a1 * FPS))
        cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
        for fr in range(f0, f1):
            ok, frame = cap.read()
            t = fr / FPS
            for e in els:
                e.draw(frame, t)
            if t > 30.30:  # end on a fade to black
                frame = (frame * max(0.0, 1 - (t - 30.30) / 0.42)).astype(np.uint8)
            if abs(t - 3.95) < 0.5 / FPS or abs(t - 27.6) < 0.5 / FPS or abs(t - 30.2) < 0.5 / FPS:
                cv2.imwrite(f"out/samples/still_{t:.1f}.jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 92])
            p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()
    # audio: the same two ranges from the cut, joined
    flt = ";".join(f"[0:a]atrim={a0}:{a1},asetpts=PTS-STARTPTS[a{i}]" for i, (a0, a1) in enumerate(ranges))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/audio/cut.wav", "-i", out, "-filter_complex",
                    flt + ";[a0][a1]concat=n=2:v=0:a=1[a]", "-map", "1:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "out/samples/text_style_sample.mp4"], check=True)
    print("words:", [(round(t, 2), x) for t, x in words if 0.5 < t < 5 or t > 26])
