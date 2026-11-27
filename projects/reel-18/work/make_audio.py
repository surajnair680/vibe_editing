# Cut the voice from the WAV decoded from the start of the source (never seek into the MP4's AAC).
import numpy as np, wave, json, sys
sys.path.insert(0, "work"); from cuts import PIECES
w = wave.open("work/audio/source.wav"); sr = w.getframerate(); ch = w.getnchannels()
a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(np.float32)
FADE = int(0.012 * sr)
out, edl, t = [], [], 0.0
for name, s, e in PIECES:
    i, j = round(s * sr), round(e * sr)
    seg = a[i:j].copy()
    ramp = np.linspace(0, 1, FADE)[:, None]
    seg[:FADE] *= ramp; seg[-FADE:] *= ramp[::-1]
    out.append(seg); edl.append({"name": name, "src_in": s, "src_out": e, "edit_in": round(t, 3)})
    t += (j - i) / sr
mix = np.concatenate(out)
o = wave.open("work/audio/cut.wav", "wb"); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr)
o.writeframes(np.clip(mix, -32768, 32767).astype(np.int16).tobytes()); o.close()
json.dump(edl, open("work/edl.json", "w"), indent=1)
print(f"total {t:.2f} s"); [print(x) for x in edl]
