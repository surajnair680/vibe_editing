"""reel-25 hook in his ElevenLabs clone (ieMhoNnQQsDsyJ5Xo8jX), one request per model, never re-pays for an existing file."""
import json, base64, requests, time, os, sys
VID = "ieMhoNnQQsDsyJ5Xo8jX"
TEXT = "जो degree पसंद भी नहीं थी, उसको चार साल दे दिए। लेकिन अपनी body को चार साल नहीं दे सकते। जबकि ये उस degree से कहीं ज़्यादा तुम्हारी life बदल देगी।"
MODELS = {"v2": ("eleven_multilingual_v2", {"stability": 0.5, "similarity_boost": 0.85, "style": 0.2, "use_speaker_boost": True}),
          "v4": ("eleven_v4", {"stability": 0.5, "similarity_boost": 0.85, "use_speaker_boost": True}),
          "v3": ("eleven_v3", {"stability": 0.5, "similarity_boost": 0.85, "use_speaker_boost": True})}
for tag in sys.argv[1:]:
    out = f"assets/el/tts/hook_{tag}.mp3"
    if os.path.exists(out): print(tag, "exists, skipped"); continue
    model, vs = MODELS[tag]
    body = {"text": TEXT, "model_id": model, "voice_settings": vs}
    for wait in [0, 5, 10, 20, 40]:
        time.sleep(wait)
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VID}/with-timestamps?output_format=mp3_44100_128",
                          json=body, headers={"xi-api-key": "dummy"}, timeout=180)
        if r.status_code != 429: break
    print(tag, r.status_code, "" if r.ok else r.text[:300])
    if r.ok:
        d = r.json(); open(out, "wb").write(base64.b64decode(d["audio_base64"]))
        json.dump({"voice_id": VID, "body": body, "alignment": d.get("alignment")}, open(out[:-4] + ".json", "w"), ensure_ascii=False)
