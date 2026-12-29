#!/usr/bin/env python3
"""Photos of a person -> manga character, through Codex image generation. See ../SKILL.md."""
import argparse, json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

KIT = Path(__file__).resolve().parent
CHAR = {
    "signature": "FILL IN: hair, brows, eyes, lips, smile, jewellery",
    "face": "FILL IN: e.g. soft oval face, full cheeks, small rounded chin, nose with a rounded tip",
    "skin": "FILL IN: e.g. medium-brown", "eyes": "FILL IN: e.g. nearly black iris with one small highlight",
    "build": "FILL IN: the person's own natural build",
    "outfit": "FILL IN: e.g. black high-neck long-sleeve top, utility harness, gloves, heavy belt with pouches",
    "mood": "FILL IN: e.g. cool, calm, detached",
    "avoid": "Do not copy the face, hair or body of the style image. Both eyes visible, no eyepatch, no scars.",
}
CROPS = {"front": {"file": "/absolute/path/photo.jpg", "box": [0, 0, 1000, 1000]}}


def init(a):
    p = Path(a.project)
    for d in ("refs", "out", "logs"):
        (p / d).mkdir(parents=True, exist_ok=True)
    for name, text in ((".gitignore", "*\n"), ("character.json", json.dumps(CHAR, indent=2)),
                       ("crops.json", json.dumps(CROPS, indent=2))):
        if not (p / name).exists():
            (p / name).write_text(text)
    print(f"{p}: ready, nothing in it is committed. Fill in character.json and crops.json.")


def crop(a):
    from PIL import Image, ImageOps
    p, tiles = Path(a.project), []
    for name, c in json.loads((p / "crops.json").read_text()).items():
        im = ImageOps.exif_transpose(Image.open(c["file"])).convert("RGB")
        x0, y0, x1, y1 = c["box"]
        if not (0 <= x0 < x1 <= im.width and 0 <= y0 < y1 <= im.height):
            sys.exit(f"{name}: box {c['box']} is outside the {im.width}x{im.height} photo")
        im = im.crop((x0, y0, x1, y1))
        k = 1000 / max(im.size)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        im.save(p / "refs" / f"{name}.jpg", quality=95)
        im.thumbnail((500, 500))
        tiles.append(im)
    board = Image.new("RGB", (min(4, len(tiles)) * 500, (len(tiles) + 3) // 4 * 500))
    for i, t in enumerate(tiles):
        board.paste(t, (i % 4 * 500, i // 4 * 500))
    board.save(p / "refs" / "board.jpg")
    print(f"{len(tiles)} crops, look at {p}/refs/board.jpg")


def own_image(log):
    """The image this Codex session made. Parallel sessions once copied each other's newest file."""
    m = re.search(r"session id: ([0-9a-f-]+)", log.read_text(errors="replace"))
    home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    made = list((home / "generated_images" / m.group(1)).glob("*.png")) if m else []
    return max(made, key=lambda f: f.stat().st_mtime, default=None)


def gen(a):
    p = Path(a.project).resolve()
    char = json.loads((p / "character.json").read_text())
    todo = [k for k, v in char.items() if "FILL IN" in v]
    if todo:
        sys.exit("character.json still has FILL IN for: " + ", ".join(todo))
    imgs, roles = [], []
    if a.stage == "manga":
        if a.style:
            imgs.append(p / "refs" / a.style)
            roles.append("image 1 is the ART STYLE only: match this artist's hand exactly.")
        else:
            roles.append("no style image: use a modern seinen action manga look with dramatic solid blacks.")
    if a.stage == "fix":
        if not (a.base and a.fix):
            sys.exit("--stage fix needs --base and at least one --fix")
        imgs.append(p / "out" / a.base)
        roles.append("image 1 is the approved drawing.")
    if not a.ref:
        sys.exit("give at least one --ref photo from refs/")
    first = len(imgs) + 1
    imgs += [p / "refs" / r for r in a.ref]
    span = f"image {first}" if len(a.ref) == 1 else f"images {first} to {len(imgs)}"
    roles.append(f"Photos of the real person: {span}.")
    missing = [str(i) for i in imgs if not i.exists()]
    if missing:
        sys.exit("missing: " + ", ".join(missing))
    prompt = (KIT / "prompts" / f"{a.stage}.txt").read_text().format(
        images=" ".join(roles), format=a.format, fixes="\n".join(f"- {f}" for f in a.fix), **char)
    takes = a.take or [""]
    names = [a.out if len(takes) == 1 else f"{a.out}-{i}" for i in range(1, len(takes) + 1)]
    if a.dry:
        print("\n".join(map(str, imgs)), "\n\n" + prompt, "\nTAKES:", *takes, sep="\n")
        return
    clash = [n for n in names if (p / "out" / f"{n}.png").exists()]
    if clash:
        sys.exit("already exists, pick a new --out: " + ", ".join(clash))

    def one(job):
        name, take = job
        text = prompt + (f"\nTHIS TAKE: {take}" if take else "")
        text += f"\nGenerate once, save as out/{name}.png in the current folder, then stop and report."
        cmd = ["codex", "exec", "--skip-git-repo-check", "--sandbox", "workspace-write"]
        for i in imgs:
            cmd += ["-i", str(i)]
        with open(p / "logs" / f"{name}.log", "w") as log:
            try:
                subprocess.run(cmd + ["--", text], cwd=p, stdin=subprocess.DEVNULL, stdout=log,
                               stderr=subprocess.STDOUT, timeout=540)
            except subprocess.TimeoutExpired:
                log.write("\ntimed out after 540 s\n")
        src = own_image(p / "logs" / f"{name}.log")
        if src:
            shutil.copyfile(src, p / "out" / f"{name}.png")
        return name, src is not None

    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(one, zip(names, takes)))
    for name, ok in res:
        print(f"out/{name}.png" if ok else f"FAILED {name}, see logs/{name}.log")
    sys.exit(0 if all(ok for _, ok in res) else 1)


ap = argparse.ArgumentParser(description=__doc__)
sub = ap.add_subparsers(required=True)
for fn in (init, crop, gen):
    s = sub.add_parser(fn.__name__)
    s.add_argument("project")
    s.set_defaults(fn=fn)
s.add_argument("--stage", required=True, choices=["manga", "fix", "sheet-face", "sheet-body"])
s.add_argument("--out", required=True, help="name without .png")
s.add_argument("--style", help="style reference in refs/")
s.add_argument("--base", help="approved drawing in out/ (fix)")
s.add_argument("--ref", action="append", default=[], help="photo in refs/, repeatable")
s.add_argument("--fix", action="append", default=[], help="one change, repeatable")
s.add_argument("--take", action="append", default=[], help="pose / expression, one image each")
s.add_argument("--format", default="square", choices=["square", "portrait", "landscape"])
s.add_argument("--dry", action="store_true", help="print the prompt only")
a = ap.parse_args()
a.fn(a)
