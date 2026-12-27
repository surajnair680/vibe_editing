"""python3 versions/work/final_check.py v2 : checks the finished file. Format, every frame (day bar, black), sound timing against the approved mix, pitch, loudness, spoken words against the script, caption times."""
import sys, os, json, re, subprocess, difflib; sys.path[:0] = ["work", "versions/work"]
import cv2, numpy as np, scipy.signal as ss, ver as X
from PIL import Image, ImageDraw, ImageFont
v = sys.argv[1]; sp = X.SPEED[v]; F = f"versions/out/82_{v.upper()}_{sp:.2f}x.mp4"; M = round(X.N / sp); SR = 16000; bad = []
J = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=codec_name,width,height,duration,nb_read_packets,r_frame_rate,pix_fmt:format=size", "-of", "json", F], capture_output=True, text=True).stdout); V, A = J["streams"][:2]
print(v, V["codec_name"], A["codec_name"], f"{V['width']}x{V['height']}", V["pix_fmt"], V["r_frame_rate"], f"{int(J['format']['size']) / 1e6:.0f} MB, picture {float(V['duration']):.3f} s, sound {float(A['duration']):.3f} s, expected {X.N / 30 / sp:.3f} s")
if abs(float(V["duration"]) - float(A["duration"])) > .035 or int(V["nb_read_packets"]) != M: bad.append("length")
L = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
o, n = L("work/audio/mix.wav"), L(F); h = 80; env = lambda x: np.log(np.sqrt(np.mean(x[:len(x) // h * h].reshape(-1, h) ** 2, 1)) + 1e-4); a, b = env(o), env(n); w = np.interp(np.arange(len(b)) * sp, np.arange(len(a)), a); r = []
for s in range(0, len(b) - 400, 200): x, y = b[s:s + 400], w[s:s + 400]; r.append((int(np.argmax(ss.correlate(x - x.mean(), y - y.mean(), "full"))) - 399) * 5)
f = lambda x: ss.welch(x, SR, nperseg=8192); fa, pa = f(o); _, pb = f(n); la, lb = [np.interp(np.arange(np.log(90), np.log(3000), .002), np.log(fa[1:]), np.log(p[1:])) for p in (pa, pb)]; c = [np.corrcoef(la[60:-60], np.roll(lb, -k)[60:-60])[0, 1] for k in range(-60, 61)]; ps = 100 * (np.argmax(c) - 60) * .002
e = subprocess.run(["ffmpeg", "-hide_banner", "-i", F, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]; print(f"  sound timing max {max(map(abs, r))} ms off, pitch {ps:.1f} %, {e.split('I:')[1].split()[0]} LUFS, peak {e.split('Peak:')[1].split()[0]} dBFS")
if max(map(abs, r)) > 45 or abs(ps) > .8: bad.append("sound")
C = cv2.VideoCapture(F); ref = X.B.BG[:190, :, ::-1].astype(np.int16); T = [k * 1.5 for k in range(int(M / 30 / 1.5) + 1)]; I = {min(round(t * 30), M - 1): k for k, t in enumerate(T)}; S = Image.new("RGB", (9 * 300, 3 * 570), "white"); d = ImageDraw.Draw(S); ft = ImageFont.truetype(X.B.XB, 24); worst = q = 0; dark = 255
while (g := C.read())[0]:
    g = g[1]; worst = max(worst, np.abs(g[:190].astype(np.int16) - ref).mean()); dark = min(dark, g[200:].mean())
    if q in I: k = I[q]; S.paste(Image.fromarray(g[..., ::-1]).resize((294, 523), Image.LANCZOS), (k % 9 * 300, k // 9 * 570 + 40)); d.text((k % 9 * 300 + 8, k // 9 * 570 + 6), f"{v} {q / 30:.1f}s", font=ft, fill="black")
    q += 1
S.save(f"versions/out/final_{v}.jpg", quality=88); print(f"  {q} frames read, day bar differs max {worst:.2f} of 255, darkest frame {dark:.0f}")
if q != M or worst > 3 or dark < 8: bad.append("picture")
wd = f"versions/out/scribe_{v}.json"
if not os.path.exists(wd): subprocess.run([sys.executable, "../../tools/transcribe_elevenlabs.py", F, "-o", wd], check=True, stdout=subprocess.DEVNULL)
W = json.load(open(wd)); base = json.load(open("versions/out/scribe_v1.json")) if v != "v1" and os.path.exists("versions/out/scribe_v1.json") else None
print("  heard:", " ".join(x["w"] for x in W)); X.setcap(v); K = [(s / sp, t) for c in X.C.CAPS for s, t in zip(c["s"], c["w"])]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); A1 = [norm(t) for _, t in K]; B1 = [norm(x["w"]) for x in W]; D = [(W[m.b + z]["s"] - K[m.a + z][0]) for m in difflib.SequenceMatcher(None, A1, B1, autojunk=False).get_matching_blocks() for z in range(m.size) if A1[m.a + z]]
print(f"  captions: {len(D)} of {len(K)} words matched to the new transcript in order, median {1000 * np.median(D):.0f} ms, 90 % within {1000 * np.percentile(np.abs(D), 90):.0f} ms"); print("  RESULT", "FAIL " + str(bad) if bad else "all automatic checks pass")
