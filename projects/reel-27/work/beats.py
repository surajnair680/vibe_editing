"""reel-27 reaction part, rendered beat by beat so a note on one beat re-renders only that beat.

  python3 work/beats.py render [B2 B3 ...] [--res 540]   render the named beats; with no names, only beats whose file
                                                          is missing (out/beats/<id or content key>_<res>.mp4)
  python3 work/beats.py join [--res 540]                  join every beat + the audio mix into out/edit_<res>.mp4
  python3 work/beats.py timeline                          write work/cut_plan.json, parts.json, words, audio, extra tracks

Beats are edit-frame ranges (30 fps). The hook box and the card span several beats: a change to them means every beat
they touch is re-rendered (say so before rendering)."""
import sys, os, json, subprocess, numpy as np, cv2, soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import scene
os.chdir(ROOT)
sys.path.insert(0, f"{ROOT}/work")
import broll, overlay, captions, listicle, memes

FPS = 30
BEATS = [  # id, first edit frame, end frame (exclusive), what happens
    ("B1", 0, 18, "Hook: he pulls the camera out"),
    ("B2", 18, 98, "Salman starts, card glides in: '12 se 15 reps effective nahi hai'"),
    ("B3", 98, 213, "'10 se 12 reps thoda bahut farak mil jayega'"),
    ("B4", 213, 288, "'lekin optimum level is 6 to 8 reps'"),
    ("B5", 288, 341, "His reply: 'Bhai, context kaha hai?'"),
]
VO_FIRST = 6                # voiceover beats are B6, B7 ... one per B-roll clip, in broll.BROLL order


def vo_beats():
    """[(id, file key, start frame, end frame, clip, src_in)]. The file key is the beat's content (clip, in-frame,
    length, crop), so a beat that only moves in time keeps its file and is never re-rendered."""
    out = []
    for k, (c, sin, f0, n) in enumerate(broll.plan()):
        z, cx = broll.CROP.get(c, (1.0, 0.5))
        key = f"V{c}_{round(sin * FPS)}_{n}" + (f"_z{z}x{cx}" if (z, cx) != (1.0, 0.5) else "")
        if c in broll.HDR: key += "_hdr1"                    # HDR look (bump to re-render those clips)
        if f0 < overlay.F_OUT and f0 + n > overlay.F_IN:      # the lateral raise card: depends on edit time too
            key += f"_lr{overlay.VER}at{f0}"
        if any(f0 < b and f0 + n > a for a, b in memes.FR):   # meme cards (his notes on list-v1)
            key += f"_m{memes.VER}at{f0}"
        key += f"_c{captions.sig(f0, f0 + n)}"
        if f0 < listicle.F_OUT and f0 + n > listicle.F_IN:   # the running list: its look and timing, plus where the beat sits
            key += f"_l{listicle.VER}at{f0}"
        out.append((f"B{VO_FIRST + k}", key, f0, f0 + n, c, sin))
    return out


SALMAN_AT = 0.6            # edit time where his video starts
SRC_R2 = 12.0              # react2 starts here in the joined source (react1 is 360 frames)


def arg(name, default):
    return type(default)(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def _enc(out, res):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s",
                             f"{res}x{res * 16 // 9}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf",
                             "20" if res < 1080 else "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", out],
                            stdin=subprocess.PIPE)


def render_vo(job):
    bid, key, a, b, c, sin, res = job
    out = f"{ROOT}/out/beats/{key}_{res}.mp4"; tmp = out[:-4] + ".part.mp4"; h = res * 16 // 9
    R = broll.Reader(); p = _enc(tmp, res); i0 = round(sin * FPS)
    for k in range(b - a):
        im = broll.fit(R.get(c, i0 + k), c); fe = a + k
        if c in broll.HDR: im = broll.hdr(im)          # HDR look on the physique and shirt-on clips
        if overlay.F_IN <= fe < overlay.F_OUT:
            im = overlay.apply(im, fe)                     # centred card over the B-roll (no cut-out since v2)
        im = memes.apply(np.ascontiguousarray(im), fe)
        im = listicle.apply(np.ascontiguousarray(im), fe)
        im = captions.apply(im, fe)
        if res != 1080: im = cv2.resize(im, (res, h), interpolation=cv2.INTER_AREA)
        p.stdin.write(np.ascontiguousarray(im).tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, out)
    return bid, out


def render(ids, res, force=False):
    os.makedirs(f"{ROOT}/out/beats", exist_ok=True)
    jobs = [(bid, key, a, b, c, sin, res) for bid, key, a, b, c, sin in vo_beats()
            if (not ids or bid in ids) and (force or ids or not os.path.exists(f"{ROOT}/out/beats/{key}_{res}.mp4"))]
    if jobs:
        from multiprocessing import Pool
        with Pool(min(4, len(jobs))) as pool:
            for bid, out in pool.imap_unordered(render_vo, jobs): print(bid, out, flush=True)
    if ids and not any(i in [b[0] for b in BEATS] for i in ids): return
    h = res * 16 // 9
    for bid, a, b, _ in BEATS:
        out = f"{ROOT}/out/beats/{bid}_{res}.mp4"
        if (ids and bid not in ids) or (not ids and not force and os.path.exists(out)): continue
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{res}x{h}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20" if res < 1080 else "14",
                              "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for fe in range(a, b):
            im = captions.apply(np.ascontiguousarray(scene.frame(fe / FPS)[..., :3]), fe)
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
    total = vo_beats()[-1][3] / FPS
    y = np.zeros(int(total * sr))
    room = wav(f"{ROOT}/raw/react1.mp4")[: int(SALMAN_AT * sr)].copy()
    f = int(0.04 * sr); room[-f:] *= np.linspace(1, 0, f)
    y[: len(room)] += room
    sal = wav(f"{ROOT}/raw/salman_cut.mp4")
    i = int(SALMAN_AT * sr); n = min(len(sal), int(288 / FPS * sr) - i); y[i:i + n] += sal[:n]
    c = wav(f"{ROOT}/raw/context.mp4")[int(15 / FPS * sr): int(68 / FPS * sr)].copy()
    g = int(0.01 * sr); c[:g] *= np.linspace(0, 1, g); c[-g:] *= np.linspace(1, 0, g)
    i = int(288 / FPS * sr); y[i:i + len(c)] = c[: len(y) - i]
    v = wav(f"{ROOT}/assets/audio/voice_clean.mp3")
    i = int(broll.VOICE_AT * sr); v = v[: len(y) - i].copy(); f = int(0.03 * sr); v[-f:] *= np.linspace(1, 0, f)
    y[i:i + len(v)] += v
    import music                                                    # his track, ducked under every voice
    st = np.repeat(y[:, None], 2, 1) + music.bed(y, sr)
    print("dialogue peak", round(np.abs(y).max(), 3), "mix peak", round(np.abs(st).max(), 3))
    st = np.where(np.abs(st) > 0.95, np.sign(st) * (0.95 + 0.05 * np.tanh((np.abs(st) - 0.95) / 0.05)), st)   # soft ceiling, voice level untouched
    out = f"{ROOT}/work/audio/reaction_mix.wav"; sf.write(out, st, sr); return out


def join(res):
    lst = f"{ROOT}/out/beats/list_{res}.txt"
    names = [f"{bid}_{res}.mp4" for bid, *_ in BEATS] + [f"{key}_{res}.mp4" for _, key, *_ in vo_beats()]
    miss = [n for n in names if not os.path.exists(f"{ROOT}/out/beats/{n}")]
    assert not miss, f"render these first: {miss}"
    open(lst, "w").write("".join(f"file '{n}'\n" for n in names))
    out = f"{ROOT}/out/edit_{res}.mp4"
    import band                                                     # series band, last pass (work/band.py)
    b, sh = band.make()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", mix(),
                    "-i", b, "-i", sh, "-filter_complex", band.ffmpeg_filter(res),
                    "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-crf", "16" if res == 1080 else "20",
                    "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    print(out, round(os.path.getsize(out) / 2**20, 2), "MiB")


def vo_notes():
    """clip number -> the comment written next to it in broll.BROLL"""
    import re
    return {int(m[1]): m[2].strip() for m in re.finditer(r"^\s*\((\d+),[^#\n]*#\s*(.*)$",
                                                          open(f"{ROOT}/work/broll.py").read(), re.M)}


def vo_part(VO, res=540):
    """the voiceover picture as one file, the timeline's 4th source part"""
    lst = f"{ROOT}/out/beats/vo_list_{res}.txt"
    open(lst, "w").write("".join(f"file '{key}_{res}.mp4'\n" for _, key, *_ in VO))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                    f"{ROOT}/out/beats/vo_part_{res}.mp4"], check=True)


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
    SRC_V = SRC_C + 82 / FPS                    # voiceover part (the joined B-roll beats) starts here
    VO = vo_beats(); v0 = VO[0][2]; notes = vo_notes()
    for bid, key, a, b, c, sin in VO:
        segs.append({"src_in": SRC_V + (a - v0) / FPS, "src_out": SRC_V + (b - v0) / FPS,
                     "text": f"{bid}: clip {c}, {notes.get(c, '')}"})
    vo_part(VO)
    W("cut_plan.json", {"fps": FPS, "segments": segs})
    W("parts.json", {"parts": ["raw/react1.mp4", "raw/react2.mp4", "raw/context.mp4", "out/beats/vo_part_540.mp4"],
                     "offsets": [0, SRC_R2, SRC_C, SRC_V], "length": SRC_V + (VO[-1][3] - v0) / FPS})
    sr = 48000; L = int(SRC_C * sr); y = np.zeros(L)
    r1 = wav(f"{ROOT}/raw/react1.mp4"); s0 = int(280 / FPS * sr); y[:s0] = r1[:s0]
    sal = wav(f"{ROOT}/raw/salman_cut.mp4"); y[s0:s0 + len(sal)] = sal[: L - s0]
    r2 = wav(f"{ROOT}/raw/react2.mp4"); e = s0 + len(sal); k = e - int(SRC_R2 * sr); y[e:] = r2[k:k + L - e]
    ctx = wav(f"{ROOT}/raw/context.mp4"); y = np.concatenate([y, ctx[: int(82 / FPS * sr)]])
    voice = wav(f"{ROOT}/assets/audio/voice_clean.mp3")[: int((VO[-1][3] - v0) / FPS * sr)]
    y = np.concatenate([y, voice])
    sf.write(f"{ROOT}/work/audio/full_iso.wav", y, sr)
    words = json.load(open(f"{ROOT}/work/transcripts/salman_words.json"))
    cw = json.load(open(f"{ROOT}/work/transcripts/context/words.json"))
    vw = json.load(open(f"{ROOT}/work/transcripts/voice_clean/words.json"))
    from roman import roman
    W("words_full.json", [{"w": w["w"], "s": w["s"] + 280 / FPS, "e": w["e"] + 280 / FPS} for w in words
                          if w["w"].strip() and w["s"] < 9.0] +
      [{"w": w["w"], "s": w["s"] + SRC_C, "e": w["e"] + SRC_C} for w in cw if w["w"].strip()] +
      [{"w": roman(w["w"]), "s": w["s"] + SRC_V, "e": w["e"] + SRC_V} for w in vw if w["w"].strip()])
    W("timeline_extra.json", {"tracks": [
        {"id": "beats", "label": "Beats", "items": [
            {"id": bid, "label": bid, "start": a / FPS, "end": b / FPS, "anchor": "edit", "detail": d}
            for bid, a, b, d in BEATS] +
            [{"id": bid, "label": bid, "start": a / FPS, "end": b / FPS, "anchor": "edit",
              "detail": f"clip {c} from {sin:.2f} s: {notes.get(c, '')}"} for bid, key, a, b, c, sin in VO]},
        {"id": "graphics", "label": "Graphics", "items": [
            {"id": "band", "label": "Series band: BULKING SERIES / DAY 67", "start": 0, "end": VO[-1][3] / FPS, "anchor": "edit",
             "detail": "reel-25 paper band on top (200 px), video pushed down with square corners (work/band.py)"},
            {"id": "card", "label": "Salman card", "start": 0, "end": 9.6, "anchor": "edit",
             "detail": "his clip 0:00-0:09 in a tilted card top right, behind him, paused on his first frame until 0.6 s, then plays"},
            {"id": "hook", "label": "Hook box", "start": 0, "end": 341 / FPS, "anchor": "edit",
             "detail": "white box: '12-15 reps are USELESS? ❌' (placeholder text)"},
            {"id": "lr_card", "label": "Lateral raise card", "start": overlay.T_IN, "end": overlay.T_OUT, "anchor": "edit",
             "detail": "his GIF (now moving) in a white card in the centre, over the B-roll (work/overlay.py); rises in on 'lateral', fades before 'Second is training experience'"}] +
            [{"id": f"meme{k}", "label": ("Struggling rep card" if f == "VIDEO" else f.split(".")[0].replace("_", " ")),
              "start": a, "end": b, "anchor": "edit",
              "detail": f"{why}; {'small, top right' if pl == 'tr' else 'centred, caption under it; cuts straight in and out'} (work/memes.py)"}
             for k, (f, a, b, w, pl, why) in enumerate(memes.CARDS)] +
            [{"id": f"hdr{c}", "label": "HDR look", "start": f0 / FPS, "end": (f0 + n) / FPS, "anchor": "edit",
              "detail": f"clip {c}: local contrast + sharpening so the muscles look sharp (broll.hdr)"}
             for c, sin, f0, n in broll.plan() if c in broll.HDR]},
        {"id": "list", "label": "List", "items": [
            {"id": f"list{i}", "label": l[1], "start": l[2],
             "end": min([at for at, k in listicle.SECTION_AT if k > l[3]] + [listicle.T_END]),
             "anchor": "edit", "detail": ("point" if l[0] == "h" else "sub-point") +
                       " in the top left list (work/listicle.py); only the current point and its subs show"}
            for i, l in enumerate(listicle.LINES)]},
        {"id": "captions", "label": "Captions", "items": [
            {"id": f"cap{i}", "label": p["w"], "start": round(p["s"], 3),
             "end": round(captions.phrases()[i + 1]["s"] if i + 1 < len(captions.phrases()) else p["e"] + 0.6, 3),
             "anchor": "edit", "detail": f"red: {captions.caps().keys.get(p['w']) or '-'}; y {captions.y_at(round(p['s'] * FPS))}"}
            for i, p in enumerate(captions.phrases())]},
        {"id": "audio", "label": "Audio", "items": [
            {"id": "room", "label": "room", "start": 0, "end": SALMAN_AT, "anchor": "edit", "detail": "his clip's own sound"},
            {"id": "salman", "label": "Salman audio", "start": SALMAN_AT, "end": 9.6, "anchor": "edit",
             "detail": "clean audio from his clip, synced"},
            {"id": "ctx", "label": "his voice", "start": 9.6, "end": END, "anchor": "edit",
             "detail": "'Bhai, context kaha hai?' from his clip"},
            {"id": "voice", "label": "voiceover", "start": broll.VOICE_AT, "end": VO[-1][3] / FPS, "anchor": "edit",
             "detail": "assets/audio/voice_clean.mp3 (cleaned take 2), unchanged; B-roll runs over it in vlog order"},
            {"id": "music", "label": "The Box (instrumental)", "start": 0, "end": VO[-1][3] / FPS, "anchor": "edit",
             "detail": "intro under the reaction (about 29 dB under the voices), 808 drop on the first B-roll cut (11.37 s), about 13 dB under the voice, fades out in the last second (work/music.py)"}]}]})
    print("timeline inputs written")


if __name__ == "__main__":
    cmd = sys.argv[1]; res = arg("--res", 540)          # pass the size as --res 1080 (a bare 1080 is ignored)
    ids = [x for x in sys.argv[2:] if x.startswith("B")]
    {"render": lambda: render(ids, res), "join": lambda: join(res), "timeline": timeline}[cmd]()
