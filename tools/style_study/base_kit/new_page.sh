#!/bin/sh
# Copy a child skill's panel kit into a page folder: sh <skill>/kit/new_page.sh projects/<name>/mg/panel
# Gives <dest>/stage.js, base.css, style.css, fonts/, bg/ and (if missing) a starter index.html from the example.
set -e
KIT="$(cd "$(dirname "$0")" && pwd)"; DEST="$1"; [ -n "$DEST" ] || { echo "usage: new_page.sh <dest>"; exit 1; }
mkdir -p "$DEST/fonts" "$DEST/bg"
cp "$KIT/stage.js" "$KIT/base.css" "$KIT/style.css" "$DEST/"
cp "$KIT/../assets/fonts/"* "$DEST/fonts/" 2>/dev/null || true
cp "$KIT/../assets/backgrounds/"* "$DEST/bg/" 2>/dev/null || true
[ -f "$DEST/index.html" ] || cp "$KIT/example/index.html" "$DEST/index.html"
echo "kit copied to $DEST"
