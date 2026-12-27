"""Mono (one phone speaker) level every 100 ms against the approved mix; `fix` rebuilds the sound with channels=together and swaps it in, picture untouched. python3 versions/work/resound.py [fix] (lesson from reel-32)"""
import sys, os, subprocess, numpy as np; sys.path[:0] = ["work", "versions/work"]
from concurrent.futures import ThreadPoolExecutor
SP = {"v1": 1., "v2": 1.1, "v3": .95, "v4": 1.15, "v5": .9}; SR = 16000
P = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
def meas(f, sp):
    a, b = P("work/audio/mix.wav"), P(f); h = SR // 10; n = len(b) // h; lv = lambda x: 10 * np.log10(np.mean(x ** 2) + 1e-9); L = [(lv(b[k * h:k * h + h]), lv(a[int(k * h * sp):int((k * h + h) * sp)])) for k in range(n)]; d = np.array([x - y for x, y in L if y > -35]); d -= np.median(d); return f"mono level against the approved mix: worst {d.min():.1f} dB, 5 % point {np.percentile(d, 5):.1f} dB"
def loud(af): e = subprocess.run(["ffmpeg", "-hide_banner", "-i", "work/audio/mix.wav", "-af", af + ",ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]; return float(e.split("I:")[1].split()[0]), float(e.split("Peak:")[1].split()[0])
def go(v):
    sp = SP[v]; f = f"versions/out/82_{v.upper()}_{sp:.2f}x.mp4"; r = f"{v} {meas(f, sp)}"
    if "fix" in sys.argv and sp != 1:
        M = round(1007 / sp); rb = f"rubberband=tempo={sp}:pitchq=quality:channels=together,"; tail = f"apad,atrim=end_sample={M * 1600}"; I, pk = loud(rb + tail); g = min(-13.9 - I, -1 - pk); w = f"versions/out/{v}.wav"; t = f"versions/out/{v}_new.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/audio/mix.wav", "-af", f"{rb}volume={g:.2f}dB,{tail}", "-ar", "48000", w], check=True); subprocess.run(f"ffmpeg -v error -y -i {f} -i {w} -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart {t}".split(), check=True); os.replace(t, f); os.remove(w); r += f"\n   fixed, gain {g:.1f} dB: {meas(f, sp)}"
    return r
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as e: print("\n".join(e.map(go, SP)))
