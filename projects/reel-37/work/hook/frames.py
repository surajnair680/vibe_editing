"""opening frames of the rough cut at 1080x1920 plus a person cut-out (u2net_human_seg gated by MediaPipe) for the hook options"""
import cv2, numpy as np, os
from rembg import remove, new_session
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); s = new_session("u2net_human_seg")
c = cv2.VideoCapture(D + "/../../out/reel-37-rough-cut.mp4")
want = {0: "a", 75: "b", 180: "c"}
for i in range(181):
    ok, f = c.read()
    if i in want:
        f = cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
        cv2.imwrite(f"{D}/frames/{want[i]}.jpg", f, [1, 95])
        m = np.array(remove(Image.fromarray(f[..., ::-1]), session=s, only_mask=True))
        cv2.imwrite(f"{D}/frames/{want[i]}_cut.png", np.dstack([f, m]))
