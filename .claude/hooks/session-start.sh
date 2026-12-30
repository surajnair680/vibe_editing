#!/bin/bash
# Installs what the Vibe Editing System skill needs in a fresh cloud session.
set -euo pipefail

if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi
touch /tmp/vibe-setup.started   # tools/start.sh checks this, so the installs never start twice

# System libraries the skia graphics engine needs, plus libGLESv2 for MediaPipe (person masks for cut-outs)
if ! ldconfig -p | grep -q 'libEGL.so.1' || ! ldconfig -p | grep -q 'libGLESv2.so.2'; then
  timeout 60 apt-get install -y -q libegl1 libgl1 libgles2 >/dev/null 2>&1 \
    || { timeout 60 apt-get update -q >/dev/null 2>&1 && timeout 60 apt-get install -y -q libegl1 libgl1 libgles2 >/dev/null 2>&1; } \
    || echo "Note: graphics libraries could not be installed (package server unreachable)."
fi

# Python packages (faster-whisper skipped: transcription goes through ElevenLabs)
if ! python3 -c "import scipy, imageio_ffmpeg, skia, soundfile, cv2" >/dev/null 2>&1; then
  timeout 180 python3 -m pip install -q --root-user-action=ignore \
    scipy imageio-ffmpeg skia-python soundfile opencv-python-headless \
    || echo "Note: some Python packages did not install in time."
fi

# Cut-out tools (rembg + MediaPipe + their models) in the background, so the session starts at once.
# Done when ~/.cache/vibe/extras.ok exists; log in /tmp/vibe-extras.log.
VIBE_CACHE="$HOME/.cache/vibe"
if [ ! -f "$VIBE_CACHE/extras.ok" ]; then
  mkdir -p "$VIBE_CACHE"
  nohup bash -c '
    set -e
    python3 -c "import rembg, onnxruntime, mediapipe" >/dev/null 2>&1 \
      || python3 -m pip install -q --root-user-action=ignore rembg onnxruntime mediapipe
    [ -s "$0/selfie_multiclass.tflite" ] || curl -sSfL -o "$0/selfie_multiclass.tflite" \
      https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite
    python3 -c "from rembg import new_session; new_session(\"u2net_human_seg\")"
    touch "$0/extras.ok"
  ' "$VIBE_CACHE" > /tmp/vibe-extras.log 2>&1 &
fi

# Photo parallax (skill photo-parallax, tools/parallax.py): depth model from GitHub releases (Hugging Face is blocked)
# and rembg's isnet-general-use cut-out model, in the background. Done when ~/.cache/vibe/parallax.ok exists;
# log in /tmp/parallax-setup.log.
if [ ! -f "$VIBE_CACHE/parallax.ok" ]; then
  nohup bash -c '
    set -e
    mkdir -p "$0/depth"
    [ -s "$0/depth/depth_anything_v2_vits.onnx" ] || curl -sSfL -o "$0/depth/depth_anything_v2_vits.onnx" \
      https://github.com/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vits.onnx
    for i in $(seq 180); do [ -f "$0/extras.ok" ] && break; sleep 5; done
    python3 -c "from rembg import new_session; new_session(\"isnet-general-use\")"
    touch "$0/parallax.ok"
  ' "$VIBE_CACHE" > /tmp/parallax-setup.log 2>&1 &
fi

# Lemo-Opuscar film style library (skill lemo-opuscar) in the background: clone to ~/lemo-opuscar, core packages.
# Done when ~/.cache/vibe/lemo.ok exists; log in /tmp/lemo-setup.log.
if [ ! -f "$VIBE_CACHE/lemo.ok" ]; then
  LEMO_SETUP="$(cd "$(dirname "$0")/.." && pwd)/skills/lemo-opuscar/scripts/setup.sh"
  nohup bash -c '
    set -e
    BIN=$HOME/.local/lemo-bin; mkdir -p "$BIN"
    ln -sf "$(python3 -c "import imageio_ffmpeg as i; print(i.get_ffmpeg_exe())")" "$BIN/ffmpeg"
    ln -sf "$(command -v ffprobe)" "$BIN/ffprobe"
    export PATH="$BIN:$PATH"
    cd "$HOME"
    sh "$0"
    sh "$0" deps
    touch "$1/lemo.ok"
  ' "$LEMO_SETUP" "$VIBE_CACHE" > /tmp/lemo-setup.log 2>&1 &
fi

# reanimate skill (clone an animation from a reel or a site and measure it): bun packages + static ffmpeg, in the
# background. Uses the preinstalled Chromium. Done when ~/.cache/vibe/reanimate.ok exists; log /tmp/reanimate-setup.log.
if [ ! -f "$VIBE_CACHE/reanimate.ok" ] && command -v bun >/dev/null 2>&1; then
  RE_SETUP="$(cd "$(dirname "$0")/.." && pwd)/skills/reanimate/scripts/setup.sh"
  nohup bash -c 'bash "$0" && touch "$1/reanimate.ok"' "$RE_SETUP" "$VIBE_CACHE" > /tmp/reanimate-setup.log 2>&1 &
fi

# earshot (sound tool: makes soft SFX in code, listens back to mixes) in its own venv, with the CPU build of PyTorch
# and its two listening models (about 1.1 GB, Hugging Face; HF_HUB_DISABLE_XET=1 avoids a transfer error here).
# Done when ~/.cache/vibe/earshot.ok exists; log /tmp/earshot-install.log. Binary: ~/.local/earshot/bin/earshot.
if [ ! -f "$VIBE_CACHE/earshot.ok" ]; then
  nohup bash -c '
    python3 -m venv ~/.local/earshot &&
    ~/.local/earshot/bin/python -m pip install -q --upgrade pip &&
    ~/.local/earshot/bin/python -m pip install -q torch --index-url https://download.pytorch.org/whl/cpu &&
    ~/.local/earshot/bin/python -m pip install -q "earshot[listen,mcp,measure] @ git+https://github.com/Leonxlnx/earshot" &&
    HF_HUB_DISABLE_XET=1 ~/.local/earshot/bin/earshot doctor --fetch &&
    touch "$0/earshot.ok"
  ' "$VIBE_CACHE" > /tmp/earshot-install.log 2>&1 &
fi

# OpenAI Codex CLI in the background (sign-in is per session: codex login --device-auth). Log in /tmp/codex-install.log.
if ! command -v codex >/dev/null 2>&1; then
  nohup npm install -g @openai/codex > /tmp/codex-install.log 2>&1 &
fi
echo "Reminder (user rule): in your reply to the user's first message, start the Codex device sign-in and give them the link and code. See the OpenAI Codex CLI rule in CLAUDE.md."
echo "Reminder (user rule): for any video, read docs/playbook/toolkit.md (every skill, tool and recipe in this repo) and offer the best 3 to 5 ideas from it, tied to times, in the first summary. Never treat raw footage as one skill only."

# Renderer path for HyperFrames
if [ -n "${CLAUDE_ENV_FILE:-}" ]; then
  # newest preinstalled headless shell (the folder name changes with the image: -1194/chrome-linux/headless_shell, later
  # -1243/chrome-headless-shell-linux64/chrome-headless-shell)
  HF=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-*/*headless*shell 2>/dev/null | grep -v '\.' | sort -V | tail -1)
  if [ -n "$HF" ]; then echo "export HYPERFRAMES_BROWSER_PATH=$HF" >> "$CLAUDE_ENV_FILE"; fi
fi
