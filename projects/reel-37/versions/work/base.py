"""HDR on his skin once for all versions (same settings as the posted final) -> work/final/hdr{0..3}.mp4, near-lossless. python3 versions/work/base.py"""
import sys, subprocess, multiprocessing as mp, cv2
sys.path.insert(0, "work"); import final as F
E = [0, 242, 484, 726, 969]
def go(j):
    cv2.setNumThreads(1); p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 8 -g 15 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 work/final/hdr{j}.mp4".split(), stdin=subprocess.PIPE)
    for i, f in F.person(E[j], E[j + 1]): p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait() == 0
if __name__ == "__main__":
    with mp.get_context("spawn").Pool(4) as P: P.map(go, range(4))
