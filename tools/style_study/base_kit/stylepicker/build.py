"""Build the style picker page for one video (reel-13 origin). A live 9:16 frame of the user's own reel with 4 to 12
options per element (accent colour, ground and text colour, accent and title font, caption style, image shape,
talking strip, background, transition, badge); Kallaway's original is always the first option; contrast warnings;
"Save my picks" writes picks/current to the page's db (publish with capabilities {"db": {}}), Copy as text otherwise.
    python3 .claude/skills/edit-like-kallawaymarketing/kit/stylepicker/build.py \
        --a raw/me.jpg --b raw/other.jpg --b2 raw/other2.jpg --face out/strip_frame.png -o work/stylepicker/style-picker.html
--a / --b: the two side-by-side cards (scene 1), --b2: the single card of scene 2, --face: a frame of the talking
head cropped from hair to beard (shown in the strip). Then publish the HTML as an artifact and read picks/current back."""
import argparse, base64, io, urllib.parse
from pathlib import Path
from PIL import Image

def du(p, w):
    im = Image.open(p).convert("RGB"); h = round(im.height * w / im.width); b = io.BytesIO()
    im.resize((w, h), Image.LANCZOS).save(b, "JPEG", quality=78); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

def grain(rgb, a):
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' "
           f"baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 {rgb}  0 0 0 0 {rgb}  0 0 0 0 {rgb}  "
           f"0 0 0 {a} 0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>")
    return "data:image/svg+xml," + urllib.parse.quote(svg)

ap = argparse.ArgumentParser(); ap.add_argument("--a", required=True); ap.add_argument("--b", required=True)
ap.add_argument("--b2", required=True); ap.add_argument("--face", required=True); ap.add_argument("-o", "--out", required=True)
a = ap.parse_args()
s = (Path(__file__).parent / "template.html").read_text()
s = s.replace("GRAINLIGHT", grain(1, .09)).replace("GRAINDARK", grain(0, .12))
s = s.replace("IMG_YOU", du(a.a, 330)).replace("IMG_TOJI2", du(a.b2, 420)).replace("IMG_TOJI", du(a.b, 330)).replace("IMG_FACE", du(a.face, 560))
Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.out).write_text(s); print("wrote", a.out)
