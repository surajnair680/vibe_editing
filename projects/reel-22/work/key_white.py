"""Key the white ground of Codex manga ink drawings to real alpha (ink on white): alpha = 1 - min(R,G,B)/255,
colour un-premultiplied against white, so greys and screentone stay soft and the red stays red.
Usage: python3 work/key_white.py assets/codex/manga/x.png mg/panel/img/x.png"""
import sys
import numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(np.float32)
a = 1 - im.min(axis=2) / 255
a[a < 0.04] = 0
rgb = (im - (1 - a[..., None]) * 255) / np.maximum(a[..., None], 1e-3)
out = np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8)
Image.fromarray(out, "RGBA").save(sys.argv[2])
print(sys.argv[2], out.shape)
