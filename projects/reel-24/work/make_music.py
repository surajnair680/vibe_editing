"""Generate violin build-up options with ElevenLabs Music (one request at a time). Never regenerates an existing file."""
import json, sys, time, urllib.request, urllib.error
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from eleven_key import headers

OUT = Path(__file__).resolve().parents[1] / "assets" / "music"
OPTIONS = {
    "violin-a-pizzicato-build": "Instrumental only, no vocals. Cinematic solo violin and string ensemble, 92 BPM. "
        "Starts with soft curious pizzicato violin and a sustained low cello note, mysterious and intimate. "
        "Gradually builds tension: tremolo violins rise, a gentle pulse of staccato strings, steady crescendo, "
        "warm and hopeful, curiosity and anticipation. Peaks softly near the end, then resolves. Subtle, sits under a voice.",
    "violin-b-legato-swell": "Instrumental only, no vocals. Emotional modern classical piece, solo violin melody over "
        "soft piano ostinato and string pads, 80 BPM. Opens quiet and questioning, a single violin line asking a question. "
        "Slowly layers more strings, swelling crescendo and rising suspense, a sense of discovery and inspiration. "
        "Builds to an uplifting lift in the last third, then holds. Leaves room for a spoken voice.",
}
for name, prompt in OPTIONS.items():
    f = OUT / f"{name}.mp3"
    if f.exists():
        print("exists", f.name); continue
    body = json.dumps({"prompt": prompt, "music_length_ms": 33000}).encode()
    for wait in (0, 5, 10, 20, 40):
        time.sleep(wait)
        req = urllib.request.Request("https://api.elevenlabs.io/v1/music", data=body,
                                     headers={**headers(), "Content-Type": "application/json"})
        try:
            f.write_bytes(urllib.request.urlopen(req, timeout=300).read()); print("saved", f.name); break
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code == 429: print("busy, retrying"); continue
            sys.exit(f"{name}: HTTP {e.code} {msg}")
