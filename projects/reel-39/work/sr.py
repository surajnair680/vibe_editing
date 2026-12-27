"""AI upscaler (Real-ESRGAN general x4v3, BSD-3). Weights in ~/.cache/vibe/sr from the project's GitHub releases.
dn: 1 = strong denoise model, 0 = gentle one that keeps texture; values between mix the two."""
import os, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
D = os.path.expanduser('~/.cache/vibe/sr/')
class Net(nn.Module):
    def __init__(s, nf=64, nc=32, up=4):
        super().__init__(); b = [nn.Conv2d(3, nf, 3, 1, 1), nn.PReLU(nf)]
        for _ in range(nc): b += [nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(nf)]
        s.body = nn.ModuleList(b + [nn.Conv2d(nf, 3 * up * up, 3, 1, 1)]); s.up = up
    def forward(s, x):
        y = x
        for m in s.body: y = m(y)
        return F.pixel_shuffle(y, s.up) + F.interpolate(x, scale_factor=s.up, mode='nearest')
def load(dn=.5):
    g = lambda n: torch.load(D + n, map_location='cpu', weights_only=True)['params']
    a, b = g('realesr-general-x4v3.pth'), g('realesr-general-wdn-x4v3.pth'); m = Net(); m.load_state_dict({k: dn * a[k] + (1 - dn) * b[k] for k in a})
    return m.eval().to(memory_format=torch.channels_last)
@torch.inference_mode()
def up(m, bgr):                                                 # uint8 BGR in, float32 BGR 0..1 out, 4x
    x = torch.from_numpy(bgr[..., ::-1].astype(np.float32) / 255).permute(2, 0, 1)[None].to(memory_format=torch.channels_last)
    return m(x)[0].clamp(0, 1).permute(1, 2, 0).numpy()[..., ::-1]
