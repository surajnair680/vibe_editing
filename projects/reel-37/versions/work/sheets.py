"""Still sheets from the rendered previews + check: frames, black frames, sound against the approved mix."""
import subprocess, numpy as np, sys, cv2
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ThreadPoolExecutor
T = [0, 2.5, 5.6, 7.4, 9.5, 12.4, 14.4, 16.6, 19.2, 20.8, 22, 23.2, 24.7, 26.4, 28.5, 31.5, 32.2, 33.3]; ft = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 34)
pcm = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(float)
def go(v):
    f = f"versions/out/reel-37-v{v}-lowres.mp4"; c = cv2.VideoCapture(f); n = dark = 0; S = Image.new("RGB", (9 * 440, 2 * 840), "white"); d = ImageDraw.Draw(S); I = {round(t * 30): k for k, t in enumerate(T)}
    while (r := c.read())[0]:
        dark += r[1][110:].mean() < 8
        if n in I: k = I[n]; x, y = k % 9 * 440, k // 9 * 840; S.paste(Image.fromarray(r[1][..., ::-1]).resize((430, 764), Image.LANCZOS), (x + 5, y + 62)); d.text((x + 12, y + 10), f"V{v}   {T[k]:.1f} s", font=ft, fill="black")
        n += 1
    S.save(f"versions/out/stills_v{v}.jpg", quality=90); a, b = pcm(f), pcm("work/audio/mix.wav"); m = min(len(a), len(b)); X = np.fft.irfft(np.fft.rfft(a[:m]) * np.conj(np.fft.rfft(b[:m]))); return f"v{v}: {n} frames, {dark} dark, sound lag {np.argmax(X)} samples, match {np.corrcoef(a[:m], b[:m])[0, 1]:.4f}"
with ThreadPoolExecutor(4) as e: print("\n".join(e.map(go, range(1, 6))))
