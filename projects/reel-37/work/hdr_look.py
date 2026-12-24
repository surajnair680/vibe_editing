"""HDR / clarity look for reel-31: local contrast on lightness (large-radius clarity + mild CLAHE),
fine sharpening for muscle detail and veins, a touch of saturation. Highlights and shadows are protected.
  python3 work/hdr.py in.mp4 out.mp4 [--strength 1.0]      (picture only; audio copied from in.mp4)
  import hdr; hdr.hdr(bgr_frame, strength)"""
import cv2, numpy as np, subprocess, sys

_clahe = cv2.createCLAHE(clipLimit=1.6, tileGridSize=(8, 14))


def hdr(bgr, s=1.0):
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)
    L = lab[..., 0].astype(np.float32)
    # clarity: boost mid-size detail (muscle shapes) against a wide blur
    base = cv2.GaussianBlur(L, (0, 0), 22)
    detail = L - base
    mid = 1.0 - np.abs(L / 255.0 - 0.5) * 1.6          # weaker in deep shadow and bright highlight
    mid = np.clip(mid, 0.25, 1.0)
    L2 = L + s * 0.9 * detail * mid
    # mild CLAHE for that HDR tonal lift, blended in
    Lc = _clahe.apply(np.clip(L2, 0, 255).astype(np.uint8)).astype(np.float32)
    L2 = L2 * (1 - 0.35 * s) + Lc * (0.35 * s)
    # fine sharpening: veins, hair, skin texture
    fine = L2 - cv2.GaussianBlur(L2, (0, 0), 1.4)
    L2 = L2 + s * 0.8 * fine
    lab[..., 0] = np.clip(L2, 0, 255).astype(np.uint8)
    # a little saturation
    ab = lab[..., 1:].astype(np.float32) - 128
    lab[..., 1:] = np.clip(ab * (1 + 0.12 * s) + 128, 0, 255).astype(np.uint8)
    return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    s = float(sys.argv[sys.argv.index("--strength") + 1]) if "--strength" in sys.argv else 1.0
    cap = cv2.VideoCapture(src)
    w, h = int(cap.get(3)), int(cap.get(4))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}",
                            "-r", "30", "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                            "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy",
                            "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    while True:
        ok, f = cap.read()
        if not ok:
            break
        enc.stdin.write(hdr(f, s).tobytes())
    enc.stdin.close(); enc.wait()


if __name__ == "__main__":
    main()
