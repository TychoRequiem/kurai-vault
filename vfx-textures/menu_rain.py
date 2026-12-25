"""Textures of the title screen's rain (KuraiRain3D 2026-12-23). White, shape in the alpha; tinted in Roblox.   python menu_rain.py"""
import os, numpy as np
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(7)
S = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def save(name, a):
    a = np.clip(a, 0, 1); im = np.full(a.shape + (4,), 255, np.uint8); im[..., 3] = (a * 255 + rng.random(a.shape)).clip(0, 255).astype(np.uint8)
    im[..., 3][a <= .002] = 0; Image.fromarray(im).save(os.path.join(OUT, 'menurain_' + name + '.png')); print(name, a.shape, round(float(a.max()), 2))
def uv(w, h):
    return np.meshgrid((np.arange(w) + .5) / w * 2 - 1, (np.arange(h) + .5) / h)
# a falling drop in focus: thin, long faint tail, brightest near the lower end
x, y = uv(32, 256); along = S(0, .8, y) ** 1.6 * (1 - S(.9, 1, y)); save('streak', np.exp(-(x / .34) ** 2) * along * S(1, .8, abs(x)))
# close to the camera, out of focus: a wide soft band, a little brighter at both edges (light bends round a drop)
x, y = uv(64, 512); along = S(0, .4, y) * (1 - S(.62, 1, y)); band = S(1, .45, abs(x)) * (.62 + .38 * np.exp(-((abs(x) - .5) / .2) ** 2)); save('soft', band * along)
# ring on the water: a crest and a weaker one inside it
u, v = np.meshgrid(*[(np.arange(256) + .5) / 128 - 1] * 2); r = np.hypot(u, v); a = np.arctan2(v, u)
save('ring', (np.exp(-((r - .82) / .075) ** 2) + .35 * np.exp(-((r - .5) / .07) ** 2)) * (.72 + .28 * np.sin(a * 2 + .6)) * S(1, .92, r))
# splash: a low broken crown with thin jets and a few loose drops; the foot is the lower edge
n = 256; X, Y = np.meshgrid(np.arange(n) + .5, np.arange(n) + .5); a = np.zeros((n, n))
for i in range(11):
    t = -1 + 2 * i / 10 + rng.normal(0, .05); h = (.42 + .3 * rng.random()) * (1 - .35 * abs(t)) * n; q = np.linspace(0, 1, 60)
    px = n / 2 + t * n * (.13 + .24 * q); py = n - 4 - h * (1 - (1 - q) ** 1.7)
    for k in range(60):
        s = 4.6 * (1 - q[k]) + 1.6; a = np.maximum(a, np.exp(-((X - px[k]) ** 2 + (Y - py[k]) ** 2) / (2 * s * s)) * (.85 - .45 * q[k]))
    if i % 2 == 0:
        s = 3.4 + 2 * rng.random(); a = np.maximum(a, np.exp(-(((X - px[-1] - t * 14) ** 2 + (Y - py[-1] + 12 + 14 * rng.random()) ** 2) / (2 * s * s)) ** 1.5))
a = np.maximum(a, .7 * np.exp(-((X - n / 2) / (n * .19)) ** 2 - ((Y - n + 9) / 7.) ** 2)); save('splash', a * S(0, 5, n - Y))
# veil of mist, soft at every edge
w, h = 1024, 256
def noise(sx, sy):
    g = rng.random((sy + 3, sx + 3)); return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((int(w * (sx + 3) / sx), int(h * (sy + 3) / sy)), Image.BICUBIC), float)[:h, :w] / 255
m = noise(5, 2) * .5 + noise(11, 4) * .3 + noise(23, 8) * .2; x, y = uv(w, h)
save('mist', S(.3, .8, m) * S(1, .55, abs(x)) * S(0, .5, y) * S(1, .62, y))
