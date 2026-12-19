"""reel-31 rough cut: flex clip (maroon tee) then the wrist curl set.
One ffmpeg input per piece, audio cut from WAV decoded from the start.
Run from the project folder: python3 work/make_cut.py [--preview]
"""
import json, subprocess, sys
from pathlib import Path

FPS = 30
# (clip, source in, source out, note)
CUTS = [
    ("flex", 9.0, 12.0, "forearm raised, fist clenched, veins out"),
    ("flex", 12.8, 16.0, "closer clench, brachioradialis peak"),
    ("flex", 32.3, 35.0, "face in frame, looks at forearm"),
    ("flex", 40.0, 42.5, "long forearm, full length"),
    ("train", 20.0, 23.0, "grabs the dumbbell and sits down"),
    ("train", 24.0, 27.0, "first wrist curl reps"),
    ("train", 55.5, 61.0, "last grinding reps, drops the dumbbell"),
]


def snap(t):
    return round(t * FPS) / FPS


def main():
    preview = "--preview" in sys.argv
    out = Path("out/reel-31-rough-preview.mp4" if preview else "out/reel-31-rough.mp4")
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
