"""Two framed versions of a finished reel-25 master, for him to choose (2026-12-05):
band  = slim paper band on top ("BULKING SERIES" left, red "DAY 62" chip right), video full width under it
frame = video in a rounded box inside a paper frame, labels above the box
The frame glides in at T_IN (after the series intro) over 0.45 s; before that the reel is full screen.
python3 frame_versions.py <master.mp4> <mix.wav> <out_prefix> [--lo]"""
import sys, subprocess, numpy as np, cv2
sys.path.insert(0, '/home/user/vibe_editing/projects/reel-25/work')
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
T_IN, DUR = -1.0, 0.45            # frame on the whole reel (his call, 2026-12-05)
XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; KRED = (224, 16, 42)
src, mix, pre = sys.argv[1], sys.argv[2], sys.argv[3]; lo = '--lo' in sys.argv
OW, OH = (540, 960) if lo else (W, H)
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def ground():
    g = np.zeros((H, W, 3), np.float32); g[:] = (226, 226, 225)
    yy, xx = np.mgrid[0:H, 0:W]; dots = ((xx % 18 - 9) ** 2 + (yy % 18 - 9) ** 2) <= 9
    d = (xx * np.cos(np.radians(70)) + yy * np.sin(np.radians(70))); d = d / d.max()
    m = np.interp(d, [0, 0.55, 1], [1, 0.25, 0.6]) * 0.11
    g[dots] = g[dots] * (1 - m[dots, None]) + 17 * m[dots, None]; return g.astype(np.uint8)
G = ground()
def labels(img, x0, x1, cy, a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); al = int(255 * a)
    d.text((x0, cy), 'BULKING SERIES', font=ImageFont.truetype(XB, 46), fill=(17, 17, 17, al), anchor='lm')
    f = ImageFont.truetype(XB, 40); tw = d.textlength('DAY 62', font=f)
    d.rounded_rectangle((x1 - tw - 44, cy - 34, x1, cy + 34), radius=34, fill=KRED + (al,))
    d.text((x1 - 22 - tw / 2, cy), 'DAY 62', font=f, fill=(255, 255, 255, al), anchor='mm')
    img.alpha_composite(lay)
def rr_mask(w, h, r, top_only=False):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1 + (2 * r if top_only else 0)), radius=r, fill=255); return m
# geometry at full frame-in (u=1)
BAND = 200
FT, FS = 250, 79; FW = W - 2 * FS; FH = int(FW * 16 / 9)
def comp(f, u, kind):
    if u <= 0: return f
    bg = Image.fromarray(G).convert('RGBA')
    if kind == 'band':
        top = int(round(BAND * u)); v = Image.fromarray(f[:H - top]); m = rr_mask(W, H - top, int(32 * u), True)
        sh = Image.new('L', (W, H), 0); sh.paste(m.point(lambda x: int(x * 0.35 * u)), (0, top - 6)); sh = sh.filter(ImageFilter.GaussianBlur(12))
        bg.alpha_composite(Image.merge('RGBA', (Image.new('L', (W, H), 0),) * 3 + (sh,)))
        bg.paste(v, (0, top), m); labels(bg, 44, W - 44, top - BAND / 2 + 30, u)
    else:
        s = 1 + (FW / W - 1) * u; vw, vh = int(round(W * s)), int(round(H * s)); x = int(round(FS * u)); y = int(round(FT * u))
        v = Image.fromarray(cv2.resize(f, (vw, vh), interpolation=cv2.INTER_AREA)); m = rr_mask(vw, vh, int(28 * u))
        sh = Image.new('L', (W, H), 0); sh.paste(m.point(lambda q: int(q * 0.4 * u)), (x, y + 10)); sh = sh.filter(ImageFilter.GaussianBlur(14))
        bg.alpha_composite(Image.merge('RGBA', (Image.new('L', (W, H), 0),) * 3 + (sh,)))
        bg.paste(v, (x, y), m); labels(bg, FS, W - FS, FT / 2 + 60 - (1 - u) * 20, u)
    return np.array(bg.convert('RGB'))
n = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
encs = {}
for k in ('band', 'frame'):
    encs[k] = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-', '-i', mix,
        '-c:v', 'libx264', '-crf', '24' if lo else '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', f'{pre}_{k}.mp4'], stdin=subprocess.PIPE)
for i in range(n):
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3); u = ease((i / FPS - T_IN) / DUR)
    for k, e in encs.items():
        o = comp(f, u, k)
        if lo: o = cv2.resize(o, (OW, OH), interpolation=cv2.INTER_AREA)
        e.stdin.write(o.tobytes())
for e in encs.values(): e.stdin.close(); e.wait()
print('ok')
