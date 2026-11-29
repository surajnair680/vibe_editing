"""transcribe_all: word timings for every reel in a style study -> <study>/words/<reel>.json

    python3 tools/style_study/transcribe_all.py studies/<creator>                  # ElevenLabs Scribe (default)
    python3 tools/style_study/transcribe_all.py studies/<creator> --engine whisper # local mlx-whisper, study only

Scribe goes through tools/transcribe_elevenlabs.py, 2 at a time (the ElevenLabs plan limit), with 429 back-off.
Whisper is allowed ONLY for a style study when Scribe is unavailable and the user says so: its word times are 0.2 to
0.8 s off, fine for tying scenes to lines, never for captions or cuts. Output format is the repo's words.json.
"""
import argparse, json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def scribe(mp4, out):
    for wait in (0, 5, 10, 20, 40):
        time.sleep(wait)
        r = subprocess.run([sys.executable, str(ROOT / "tools/transcribe_elevenlabs.py"), str(mp4), "-o", str(out)],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return True, ""
        if "429" not in r.stdout + r.stderr and "concurrent" not in r.stdout + r.stderr:
            return False, (r.stdout + r.stderr)[-300:]
    return False, "still rate limited"


def whisper(mp4, out, model):
    import mlx_whisper
    res = mlx_whisper.transcribe(str(mp4), path_or_hf_repo=model, word_timestamps=True)
    words = [{"w": w["word"].strip(), "s": round(w["start"], 3), "e": round(w["end"], 3),
              "p": round(w.get("probability", 1.0), 3)}
             for seg in res["segments"] for w in seg.get("words", []) if w["word"].strip()]
    json.dump(words, open(out, "w"))
    return True, ""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("study")
    ap.add_argument("--engine", choices=["scribe", "whisper"], default="scribe")
    ap.add_argument("--model", default="mlx-community/whisper-large-v3-turbo")
    a = ap.parse_args()
    study = Path(a.study); wd = study / "words"; wd.mkdir(exist_ok=True)
    reels = sorted((study / "raw").glob("*.mp4"))
    todo = [(m, wd / f"{m.stem}.json") for m in reels if not (wd / f"{m.stem}.json").exists()]
    print(f"{len(reels)} reels, {len(todo)} to transcribe with {a.engine}", flush=True)
    if a.engine == "whisper":  # MLX uses the GPU; one at a time is fastest
        results = []
        for m, o in todo:
            results.append((m, *whisper(m, o, a.model))); print("ok", m.stem, flush=True)
    else:
        with ThreadPoolExecutor(2) as ex:
            results = list(ex.map(lambda mo: (mo[0], *scribe(*mo)), todo))
    bad = [(m, n) for m, ok, n in results if not ok]
    for m, n in bad:
        print("FAILED", m.name, n)
    (study / "words" / "ENGINE.txt").write_text(a.engine + "\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
