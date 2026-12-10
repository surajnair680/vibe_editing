"""reel-27 voiceover part: his day as a vlog, in order (approved 2026-12-09). Voice runs unchanged from VOICE_AT.
Each entry: (clip number, source in-point s, length s). Lengths are laid end to end from VOICE_AT; the last one
is stretched/cut to end with the voice. Clips play at 30 fps from their in-point (frame index = round(in*30) + k)."""
import cv2, numpy as np
FPS, W, H = 30, 1080, 1920
VOICE_AT = 341 / FPS            # right after "Bhai, context kaha hai?" (edit frame 341)
VOICE_LEN = 98.18
BROLL = [
    (5, 2.0, 3.0),   # home, shirtless back (first second of the clip is blurry phone set-up)
    (6, 4.5, 3.0),   # shirt on
    (7, 0.0, 1.5),   # turns to leave (cut before he walks to the phone)
    (8, 1.5, 2.5),   # out the door
    (9, 0.2, 2.0),   # lift selfie with bag
    (19, 0.5, 3.0),  # sits down with the dumbbells (bystander legs cropped)
    (21, 2.5, 4.0),  # kick up, lie back
    (22, 3.0, 5.5),  # side reps
    (23, 4.0, 4.5),  # last reps, sits up
    (10, 8.0, 2.5),  # front angle, getting set
    (11, 3.5, 4.0),  # kick up, pressing
    (13, 4.0, 3.5),  # reps slowing
    (14, 0.5, 6.5),  # hardest last reps
    (16, 2.0, 3.0),  # next set
    (18, 2.0, 4.0),  # last reps, sits up
    (24, 2.0, 3.5),  # forearm close-up
    (1, 5.0, 5.0),   # mirror front flex
    (3, 4.0, 3.0),   # side turn
    (4, 4.0, 5.0),   # back double biceps
    (2, 11.5, 2.0),  # relaxes in the mirror
    (25, 1.0, 3.0),  # gym pan, after the workout
    (26, 4.5, 5.5),  # birthday song (landscape: fitted on a blurred copy)
    (27, 0.5, 2.5),  # cake cutting (landscape)
    (28, 1.0, 2.5),  # walking to the restaurant
    (29, 0.0, 4.5),  # restaurant: menu, room pan, brother sits (ends before grandma yawns at 5.9 s)
    (30, 2.0, 3.4),  # table pan (the struggling rep plays over 97.47-101.43 as a card: work/memes.py)
    (32, 0.2, 2.5),  # soup
    (31, 0.05, 3.3), # beer, last shot
]
# HDR look (his note, 2026-12-10): only the physique clips and the shirt-on clip; the struggling rep card gets it too
HDR = (5, 6, 1, 3, 4, 2)          # 5 too: his back appears first, HDR starting at the next cut was too obvious


def hdr(img):
    """local contrast + detail so the muscles look sharp: CLAHE on L blended in, unsharp mask, a touch of saturation"""
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB); L = lab[..., 0]
    cl = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(8, 8)).apply(L)
    lab[..., 0] = cv2.addWeighted(L, 0.35, cl, 0.65, 0)
    out = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    blur = cv2.GaussianBlur(out, (0, 0), 2.2); out = cv2.addWeighted(out, 1.7, blur, -0.7, 0)
    hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 1] = np.clip(hsv[..., 1] * 1.08, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)


CROP = {19: (1.15, 0.62), 20: (1.15, 0.62),   # zoom, horizontal centre (0..1): pushes the left-edge legs out
        33: (1.22, 0.45)}                          # struggling rep: the file has black bars (rows 0-160, 1759-1919)


def plan():
    """[(clip, src_in, edit_start_frame, n_frames)]"""
    out, f = [], round(VOICE_AT * FPS)
    end = round((VOICE_AT + VOICE_LEN) * FPS)
    for k, (c, sin, d) in enumerate(BROLL):
        n = round(d * FPS) if k < len(BROLL) - 1 else end - f
        out.append((c, sin, f, n)); f += n
    return out


class Reader:
    def __init__(self): self.caps = {}

    def get(self, clip, idx):
        cap, pos = self.caps.get(clip, (None, -10))
        if cap is None or idx < pos or idx > pos + 30:
            cap = cap or cv2.VideoCapture(f"raw/new/part{clip}.mp4")
            cap.set(cv2.CAP_PROP_POS_FRAMES, idx); pos = idx - 1
        img = None
        while pos < idx:
            ok, img = cap.read(); pos += 1
            if not ok: break
        if img is None or not ok:
            cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, idx - 1)); ok, img = cap.read(); pos = idx
        self.caps[clip] = (cap, pos); self.last = img
        return img


def fit(img, clip):
    h, w = img.shape[:2]
    if w > h:                                    # landscape: full frame across, blurred copy behind
        s = max(W / w, H / h); bg = cv2.resize(img, (int(w * s), int(h * s)))
        y0, x0 = (bg.shape[0] - H) // 2, (bg.shape[1] - W) // 2
        bg = cv2.GaussianBlur(bg[y0:y0 + H, x0:x0 + W], (0, 0), 30) * 0.55
        fg = cv2.resize(img, (W, int(h * W / w)), interpolation=cv2.INTER_AREA)
        y = (H - fg.shape[0]) // 2; bg[y:y + fg.shape[0]] = fg
        return bg.astype(np.uint8)
    z, cx = CROP.get(clip, (1.0, 0.5))
    if (w, h) != (W, H) or z != 1.0:
        s = max(W / w, H / h) * z
        r = cv2.resize(img, (round(w * s), round(h * s)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4)
        x0 = int(np.clip(cx * r.shape[1] - W / 2, 0, r.shape[1] - W)); y0 = (r.shape[0] - H) // 2
        img = r[y0:y0 + H, x0:x0 + W]
    return img


_R = Reader()


def frame(fe):
    for c, sin, f0, n in plan():
        if f0 <= fe < f0 + n:
            return fit(_R.get(c, round(sin * FPS) + fe - f0), c)
    raise ValueError(fe)
