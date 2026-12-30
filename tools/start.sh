#!/bin/bash
# Start of every video thread or chat: loads the latest rules, then installs the editing tools.
# Threads in a claude.ai project open one folder above this repo, so the repo's own hooks (.claude/hooks) don't run
# there. This runs the same two scripts by hand. Safe to run again at any time: it only does what is missing.
#   bash tools/start.sh          rules + tools (background installs; logs in /tmp)
#   bash tools/start.sh rules    only fetch and merge the latest rules (before each new step)
#   bash tools/start.sh status   what is ready
cd "$(dirname "$0")/.." || exit 1
export CLAUDE_PROJECT_DIR="$PWD"
C="$HOME/.cache/vibe"
if [ "${1:-}" != status ]; then
  bash .claude/hooks/sync-rules.sh
fi
if [ -z "${1:-}" ]; then
  if [ -f /tmp/vibe-setup.started ]; then
    echo "Tool setup was already started in this session."
  else
    bash .claude/hooks/session-start.sh
  fi
fi
if [ "${1:-}" != rules ]; then
  for t in extras:cut-outs parallax:photo-parallax lemo:lemo-opuscar reanimate:reanimate earshot:earshot; do
    [ -f "$C/${t%%:*}.ok" ] && echo "ready:       ${t#*:}" || echo "not ready:   ${t#*:}"
  done
  python3 -c "import scipy, imageio_ffmpeg, skia, soundfile, cv2" 2>/dev/null && echo "ready:       core Python packages" || echo "not ready:   core Python packages"
  command -v codex >/dev/null && echo "ready:       codex (check sign-in: codex login status)" || echo "not ready:   codex"
  HF=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-*/*headless*shell 2>/dev/null | grep -v '\.' | sort -V | tail -1)
  [ -n "${HYPERFRAMES_BROWSER_PATH:-}" ] || echo "HyperFrames: put this before its commands: HYPERFRAMES_BROWSER_PATH=$HF"
fi
exit 0
