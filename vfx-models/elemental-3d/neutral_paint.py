# Neutral (grey) versions of the wall's rock paint and dust sheets, so the game can tint them with the ground's own colour.
from PIL import Image
import numpy as np, os
R = r'C:\Users\matvo\Documents\Claude Game'
W = os.path.join(R, 'jutsufx', 'ink', 'wall')
P = os.path.join(R, 'jutsufx', 'ink', 'parts')
G = os.path.join(R, 'vfx-models', 'elemental-3d', 'ingame')
O = os.path.join(W, 'neutral')
os.makedirs(O, exist_ok=True)
rng = np.random.default_rng(4)

def lum(a):
    return a[..., 0] * .35 + a[..., 1] * .45 + a[..., 2] * .2

def load(p):
    return np.asarray(Image.open(p).convert('RGBA')).astype(float) / 255

for n in 'ABC':
    a = load(os.path.join(W, f'wall{n}_paint.png'))
    L = lum(a)
    m = np.median(L)
    L = .62 * (L / m) ** .85
    h, w = L.shape
    grain = 0
    for k in (2, 5, 14):   # fine stone grain, so it reads as rock and not as flat paint
        small = Image.fromarray((rng.random((h // k + 1, w // k + 1)) * 255).astype('uint8'))
        grain = grain + np.asarray(small.resize((w, h), Image.BICUBIC)).astype(float) / 255 - .5
    L = np.clip(L * (1 + .17 * grain), 0, 1)
    c = a[..., :3] / np.maximum(lum(a)[..., None], .02)
    out = np.clip(L[..., None] * (1 + .10 * (c - 1)), 0, 1)
    Image.fromarray((np.dstack([out, np.ones_like(L)]) * 255).astype('uint8')).save(os.path.join(O, f'wall{n}_paint.png'))
    print(n, round(float(m), 3), w, h)

for n in ('puffA', 'puffB', 'billow', 'curlA', 'curlB', 'curlC'):
    p = next(x for x in (os.path.join(d, n + '.png') for d in (G, W, P)) if os.path.exists(x))
    a = load(p)
    L = lum(a)
    hi = np.percentile(L[a[..., 3] > .5], 97)
    L = np.clip(L / hi, 0, 1) ** .8
    Image.fromarray((np.dstack([L, L, L, a[..., 3]]) * 255).astype('uint8')).save(os.path.join(O, n + '.png'))

c = load(os.path.join(W, 'cracks.png'))
top = c[:512]
print('cracks', c.shape, top[top[..., 3] > .5][:, :3].mean(0))
s = Image.new('RGB', (1680, 420), (90, 120, 160))
for i, n in enumerate(('wallA_paint', 'wallC_paint', 'puffA', 'curlA')):
    x = Image.open(os.path.join(O, n + '.png')).resize((420, 420))
    s.paste(x, (i * 420, 0), x)
s.save(os.path.join(O, 'sheet.jpg'))
