"""make_backgrounds: the two cordia papers, made in code from the measured colours (study: studies/cordia/notes.md).
    python3 make_backgrounds.py            -> ../assets/backgrounds/paper-light.png, paper-dark.png (1080 x 1920)
Light paper #DEDEDB (3 frames: #DCDEDB #DFDEDC #DDDEDC) with a fine grain and faint fibre blotches.
Dark paper #1C1B1B (#181817 to #222022) with a soft crumple (low-frequency light and shade) and grain."""
from pathlib import Path
import numpy as np, cv2

OUT = Path(__file__).resolve().parent.parent / "assets" / "backgrounds"
W, H = 1080, 1920
rng = np.random.default_rng(7)

def lowfreq(scale, amp):
    small = rng.normal(0, 1, (H // scale + 2, W // scale + 2)).astype(np.float32)
    big = cv2.resize(small, (W, H), interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(big, (0, 0), scale / 2) * amp

def paper(base, grain, blotch, crumple):
    img = np.zeros((H, W, 3), np.float32) + np.array(base[::-1], np.float32)   # BGR
    tone = lowfreq(160, crumple) + lowfreq(40, blotch)
    fine = cv2.GaussianBlur(rng.normal(0, grain, (H, W)).astype(np.float32), (0, 0), 0.6)
    img += (tone + fine)[:, :, None]
    return np.clip(img, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(OUT / "paper-light.png"), paper((0xDE, 0xDE, 0xDB), grain=2.2, blotch=1.6, crumple=1.2))
    cv2.imwrite(str(OUT / "paper-dark.png"), paper((0x1C, 0x1B, 0x1B), grain=2.6, blotch=1.4, crumple=3.5))
    for n in ("paper-light.png", "paper-dark.png"):
        im = cv2.imread(str(OUT / n)); print(n, "mean #%02X%02X%02X" % tuple(int(v) for v in im.reshape(-1, 3).mean(0)[::-1]))
