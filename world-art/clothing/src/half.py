"""half.py <set> [...]: 1024-wide colour and normal maps from the 2048 sources (Lanczos, normals renormalised, no sharpening)."""
import sys, os
import numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'models')
for s in sys.argv[1:]:
    p = os.path.join(M, f'hq_{s}_')
    c = Image.open(p + 'color_game.png'); z = (1024, 1024 * c.height // c.width)
    Image.merge(c.mode, [b.resize(z, Image.LANCZOS) for b in c.split()]).save(p + 'color_game_1k.png')
    n = np.asarray(Image.open(p + 'normal.png').convert('RGB'), np.float32) / 127.5 - 1
    n = np.stack([np.asarray(Image.fromarray(n[..., i]).resize(z, Image.LANCZOS)) for i in range(3)], -1)
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-6)
    Image.fromarray(np.clip((n + 1) * 127.5 + .5, 0, 255).astype(np.uint8)).save(p + 'normal_1k.png')
    print(s, c.mode, c.size, '->', z)
