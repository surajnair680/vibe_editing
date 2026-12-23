"""python3 work/render_range.py A B out.mp4 : new-clock frames A..B of the edit, low res with voice (4 parts at once)."""
import sys, subprocess; sys.path.insert(0, "work"); from render_preview import chunk
if __name__ == "__main__":
    from multiprocessing import Pool
    a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; e = [a + round((b - a) * i / 4) for i in range(5)]
    with Pool(4) as p: p.starmap(chunk, [(f"r{k}", e[k], e[k + 1]) for k in range(4)], chunksize=1)
    open("work/frames/lr.txt", "w").write("".join(f"file 'pr{k}.mp4'\n" for k in range(4)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "work/frames/lr.txt", "-ss", f"{a / 30:.5f}", "-t", f"{(b - a) / 30:.5f}", "-i", "work/audio/cut_voice.wav",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], check=True)
