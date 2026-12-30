"""Full-size final: near-lossless cut (make_base.py) -> HDR on his skin only (skin 1.0, face + beard .4, clothes .3, room 0; as Day 81) -> scenes, chat, captions
-> bulking band DAY 82 on top, everything 200 px lower -> out/reel-37-final.mp4.   python3 work/make_base.py; python3 work/final.py    |    python3 work/final.py still t1 t2 ..."""
import sys, os, json, subprocess, multiprocessing as mp, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R, band as B, hdr_look as H
CUTS = [round(s["edit_in"] * 30) for s in json.load(open("work/cut_plan.json"))["segments"]] + [969]; FACE, CLOTH = .4, .3; _s = None
def mask(f):                                                           # f bgr 1080x1920 -> strength map at 540x960
    global _s
    import mediapipe as M; from mediapipe.tasks import python as t; from mediapipe.tasks.python import vision as v
    if _s is None: _s = v.ImageSegmenter.create_from_options(v.ImageSegmenterOptions(output_confidence_masks=True, base_options=t.BaseOptions(model_asset_path=os.path.expanduser("~/.cache/vibe/selfie_multiclass.tflite"))))
    m = [x.numpy_view().squeeze() for x in _s.segment(M.Image(image_format=M.ImageFormat.SRGB, data=np.ascontiguousarray(f[..., ::-1]))).confidence_masks]
    q = lambda x: cv2.resize(x, (540, 960)); p = q(np.clip(m[1] + m[2] + m[3] + m[4], 0, 1)); a = q(np.clip(np.clip(m[2] * 2, 0, 1) + FACE * (m[1] + m[3]) + CLOTH * m[4], 0, 1))
    n, l, st, _ = cv2.connectedComponentsWithStats((p > .3).astype(np.uint8))
    if n > 1: a = a * cv2.dilate(np.isin(l, [i for i in range(1, n) if st[i, 4] > .12 * st[1:, 4].max()]).astype(np.uint8), np.ones((13, 13)))
    return a.astype(np.float32)
def mix(f, a):
    a = cv2.resize(cv2.GaussianBlur(a, (0, 0), 4), (1080, 1920))[..., None]; return (H.hdr(f, 1.) * a + f * (1 - a) + .5).clip(0, 255).astype(np.uint8)
def read(lo, hi):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "work/final/base.mp4", "-vf", f"trim=start_frame={lo}:end_frame={hi},setpts=PTS-STARTPTS,scale=in_color_matrix=bt709:in_range=tv,format=bgr24", "-fps_mode", "passthrough", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(1080 * 1920 * 3)) == 1080 * 1920 * 3: yield np.frombuffer(b, np.uint8).reshape(1920, 1080, 3)
def person(lo, hi):                                                    # HDR frames lo..hi-1; mask averaged over 5 frames of the same piece: no flicker
    a = max(0, lo - 2); z = min(969, hi + 2); piece = lambda i: sum(i >= c for c in CUTS); q = {}
    it = enumerate(read(a, z), a); nxt = a
    for i in range(lo, min(hi, 969)):
        while nxt < min(z, i + 3): k, f = next(it); q[k] = (f, mask(f)); nxt = k + 1
        yield i, mix(q[i][0], np.mean([q[j][1] for j in range(i - 2, i + 3) if j in q and piece(j) == piece(i)], 0)); q.pop(i - 2, None)
    for i in range(max(lo, 969), hi): yield i, None
def part(j):
    cv2.setNumThreads(1); lo, hi = round(R.N * j / 4), round(R.N * (j + 1) / 4); C, clip, chat = R.load()
    p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 12 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv work/final/p{j}.mp4".split(), stdin=subprocess.PIPE)
    n = 0
    for i, f in person(lo, hi): p.stdin.write(B.apply(R.compose(None if f is None else f[..., ::-1], i, C, chat, clip)).tobytes()); n += 1
    p.stdin.close(); assert p.wait() == 0 and n == hi - lo, (j, n); return j
def still(t):
    i = round(float(t) * 30); C, clip, chat = R.load(); f = next(person(i, i + 1))[1]
    cv2.imwrite(f"out/final_stills/s_{float(t):05.2f}.png", B.apply(R.compose(None if f is None else f[..., ::-1], i, C, chat, clip))[..., ::-1])
if __name__ == "__main__":
    with mp.get_context("spawn").Pool(4) as P: P.map(still, sys.argv[2:], chunksize=1) if sys.argv[1:2] == ["still"] else P.map(part, range(4))
    if sys.argv[1:2] == ["still"]: sys.exit()
    open("work/final/list.txt", "w").write("".join(f"file 'p{j}.mp4'\n" for j in range(4)))
    subprocess.run("ffmpeg -y -v error -f concat -safe 0 -i work/final/list.txt -i work/audio/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 12M -bufsize 24M -g 30 -keyint_min 30 -sc_threshold 0 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart out/reel-37-final.mp4".split(), check=True); print("FINAL DONE")
