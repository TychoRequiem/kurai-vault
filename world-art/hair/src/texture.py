"""strand texture, greyscale, 8 columns: 0-4 strands, 5 scalp, 6 underside, 7 tie. v = root to tip."""
import numpy as np, os, sys
from PIL import Image
from scipy.ndimage import gaussian_filter1d as g1, gaussian_filter
H, W = 1024, 1024; r = np.random.default_rng(5); c = W // 8; img = np.zeros((H, W)); y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, c)[None]
def strands(seed, k):
    r = np.random.default_rng(seed); o = np.zeros((H, c))
    for s, a in ((1.1, .35), (2.6, .5), (6, .55)):
        n = g1(r.standard_normal((H // 64, c)), s, axis=1, mode='wrap'); n /= n.std(); n = np.repeat(n, 64, 0); n = g1(n, 90, axis=0); o += a * n
    return o / o.std() * k
def lines(seed, n):
    r = np.random.default_rng(seed); o = np.zeros((H, c))
    for _ in range(n):
        p = r.uniform(.08, .92) + .05 * np.sin(y * r.uniform(1, 3) + r.uniform(0, 6)); w = r.uniform(.008, .016); a, b = sorted(r.uniform(-.2, 1.2, 2)); b = max(b, a + .45)
        fade = np.clip((y - a) / .12, 0, 1) * np.clip((b - y) / .12, 0, 1); o -= np.exp(-((x - p) / w) ** 2) * fade * r.uniform(.16, .3)
    return o
for i in range(8):
    if i < 5:
        edge = 1 - .34 * np.clip(np.abs(x * 2 - 1) - .55, 0, 1) / .45                      # darker where a strand meets the next
        run = .70 + .16 * np.clip(y / .35, 0, 1) + .10 * np.exp(-((y - .42) / .16) ** 2) + .05 * np.clip((y - .7) / .3, 0, 1)
        t = run * edge * (1 + strands(10 + i, .075)) + lines(30 + i, 7) * .8
    elif i == 5: t = (.50 + .05 * y) * (1 + strands(50, .10)) + lines(51, 9) * .6
    elif i == 6: t = (.40 + .10 * y) * (1 + strands(60, .06))
    else: t = .20 * (1 + .25 * np.sin(y * 2 * np.pi * 9)) * (1 + .1 * r.standard_normal((H, c)))
    img[:, i * c:(i + 1) * c] = t
img = np.clip(img, 0, 1); p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'hair-strands.png'); a = (img * 255).astype(np.uint8); Image.fromarray(np.dstack([a] * 3)).save(p)
import hair; d = hair.studio_dir(); os.makedirs(d, exist_ok=True); Image.open(p).save(os.path.join(d, 'strands%s.png' % (sys.argv[1] if len(sys.argv) > 1 else '')))
