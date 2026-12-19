"""reel-31 rough cut: flex clip (maroon tee) then the wrist curl set.
One ffmpeg input per piece, audio cut from WAV decoded from the start.
Run from the project folder: python3 work/make_cut.py [--preview]
"""
import json, subprocess, sys
from pathlib import Path

FPS = 30
# (clip, source in, source out, note)
# v7: retimed to the song (assets/music/song.mp3, 126 BPM, drop hit at 19.72 s). Song starts at 11.32 s so the drop
# lands on the gym cut (edit 8.4); the walk-in/close-up cut sits 7 beats before the drop (edit 5.067); the gym part
# is exactly 5 bars (9.53 s) and ends at the bottom of the third rep.
CUTS = [
    ("flex", 5.3, 10.3667, "walks towards the camera into the flex, fist clenched"),
    ("flex", 12.6667, 16.0, "closest clench, forearm at its most muscular"),
    ("train", 23.4667, 33.0, "three clean wrist curl reps, one take, ends at the bottom of the third rep"),
]


def snap(t):
    return round(t * FPS) / FPS


def main():
    preview = "--preview" in sys.argv
    out = Path("out/reel-31-rough-v7-preview.mp4" if preview else "out/reel-31-rough-v7.mp4")
    out.parent.mkdir(exist_ok=True)
    W, H = (540, 960) if preview else (720, 1280)
    args = ["ffmpeg", "-v", "error", "-y"]
    fil = []
    for i, (clip, a, b, _) in enumerate(CUTS):
        a, b = snap(a), snap(b)
        args += ["-ss", f"{a:.4f}", "-t", f"{b - a:.4f}", "-i", f"raw/{clip}.mp4"]
    n = len(CUTS)
    for i, (clip, a, b, _) in enumerate(CUTS):
        a, b = snap(a), snap(b)
        args += ["-ss", f"{a:.4f}", "-t", f"{b - a:.4f}", "-i", f"work/audio/{clip}_48k.wav"]
    for i, (clip, a, b, _) in enumerate(CUTS):
        d = snap(b) - snap(a)
        fil.append(f"[{i}:v]scale={W}:{H},setsar=1,fps={FPS},trim=duration={d:.4f},setpts=PTS-STARTPTS[v{i}]")
        # short fades on the audio pieces so cuts don't click
        fil.append(f"[{n + i}:a]atrim=duration={d:.4f},asetpts=PTS-STARTPTS,"
                   f"afade=t=in:d=0.02,afade=t=out:st={d - 0.02:.4f}:d=0.02[a{i}]")
    fil.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
    args += ["-filter_complex", ";".join(fil), "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "26" if preview else "16",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)]
    subprocess.run(args, check=True)
    # cut list for the timeline
    t = 0.0
    rows = []
    for clip, a, b, note in CUTS:
        d = snap(b) - snap(a)
        rows.append({"clip": clip, "src_in": snap(a), "src_out": snap(b), "edit_in": round(t, 4),
                     "edit_out": round(t + d, 4), "note": note})
        t += d
    Path("work/cuts.json").write_text(json.dumps(rows, indent=1))
    print(out, f"{t:.2f}s")


if __name__ == "__main__":
    main()
