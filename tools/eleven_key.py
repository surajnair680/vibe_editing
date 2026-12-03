"""eleven_key: the ElevenLabs API key on a local Mac.

Cloud sessions get the xi-api-key header from the environment's network secret, so they need nothing.
On the local Mac the key comes from $ELEVENLABS_API_KEY or the private file ~/.config/elevenlabs/key
(chmod 600, saved by the user; never print it, never commit it).

    from eleven_key import api_key, headers
    headers()  -> {"xi-api-key": "..."} or {} when no key is stored (cloud proxy adds it)
"""
import os
from pathlib import Path

KEY_FILE = Path.home() / ".config" / "elevenlabs" / "key"


def api_key():
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not k and KEY_FILE.exists():
        k = KEY_FILE.read_text().strip()
    return k or None


def headers():
    k = api_key()
    return {"xi-api-key": k} if k else {}


def curl_config():
    """Text for `curl -K -` on stdin, so the key never shows in the process list."""
    k = api_key()
    return f'header = "xi-api-key: {k}"\n' if k else ""
