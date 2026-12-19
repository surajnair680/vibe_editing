"""Foreground matte for "card behind him and his bench" (reel-27 B15-B18): him + his bench + dumbbells in front,
other gym-goers behind. Person cut-out (rembg u2net_human_seg) keeps only the parts that are near the camera
(Depth Anything V2), plus near non-person objects (dumbbells, bench) from depth snapped to the picture's edges.
  python3 work/fg_matte.py <first edit frame> <last edit frame> [step]   -> work/matte/fg/<edit frame>.png"""
import sys, os, cv2, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
sys.path.insert(0, f"{ROOT}/work"); sys.path.insert(0, f"{ROOT}/../../tools")
import broll, parallax
from rembg import new_session, remove
T_NEAR = 0.29                      # nearness: him and his dumbbells 0.32-0.5, people behind him 0.2-0.27
sess = new_session("u2net_human_seg")


def matte(bgr):
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    d = parallax.depth_map(rgb)
    person = np.asarray(remove(rgb, session=sess, only_mask=True)).astype(np.float32) / 255
    # only the near person (him) stays in front, pixel by pixel; people standing behind him go behind the card
    person_raw = person
    person = np.clip((person - 0.25) / 0.5, 0, 1) * np.clip((d - T_NEAR) / 0.025, 0, 1)
    g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    obj = (d > T_NEAR + 0.015).astype(np.float32)                  # everything near, hard
    obj = np.clip(parallax.guided(g, obj, 6, 2e-4), 0, 1)           # snapped to the picture's edges
    obj = np.clip((obj - 0.3) / 0.4, 0, 1)
    # his thin parts (forearms) read a little farther in depth: grow the near core through person pixels
    # that are still nearer than the people behind him
    core = ((np.maximum(person, obj) > 0.5)).astype(np.uint8)
    zone = ((person_raw > 0.5) & (d > T_NEAR - 0.04)).astype(np.uint8) | core
    for _ in range(40):
        grown = cv2.dilate(core, np.ones((5, 5), np.uint8)) & zone
        if (grown == core).all(): break
        core = grown
    person = np.maximum(person, np.clip((person_raw - 0.25) / 0.5, 0, 1) * cv2.GaussianBlur(core.astype(np.float32), (5, 5), 0))
    a = np.maximum(person, obj)
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))   # drop small specks
    small = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] < 3000])
    a[small] = 0
    return a


if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2]); step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    os.makedirs("work/matte/fg", exist_ok=True)
    for fe in range(a, b + 1, step):
        out = f"work/matte/fg/{fe:05d}.png"
        if os.path.exists(out): continue
        cv2.imwrite(out, (matte(broll.frame(fe)) * 255).astype(np.uint8)); print(fe, flush=True)
