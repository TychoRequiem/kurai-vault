"""Textures for the Sand photo round (2026-12-23), own designs, numpy only.
awn: four cloth panels side by side (sewn hems left and right, repeats upwards)   kit: iron | burlap / straw | ember, with glow mask   rug: runner | medallion / parchment map   water: round quiet well water
heavy.ps1 python tex_photo.py [awn kit rug water]"""
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)) + '/tex/'
R = np.random.default_rng(7)
def noise(h, w, f, sd=0, ax=1.0):
    """periodic smooth noise about -1..1; f = waves over the picture, ax > 1 stretches along the height"""
    r = np.random.default_rng(sd); fy = np.fft.fftfreq(h)[:, None] * h * ax; fx = np.fft.rfftfreq(w)[None] * w; k = np.sqrt(fy ** 2 + (fx * (h / w if h > w else 1)) ** 2)
    s = np.exp(-((k - f) / (f * .55)) ** 2) * np.exp(2j * np.pi * r.random((h, w // 2 + 1))); a = np.fft.irfft2(s, (h, w)); return (a / (a.std() * 2 + 1e-9)).astype(np.float32)
def fbm(h, w, f, o=4, sd=0, ax=1.0): return sum(noise(h, w, f * 2 ** i, sd + i, ax) * .55 ** i for i in range(o)) / 1.7
def normal(H, s):
    gx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * s; gy = (np.roll(H, 1, 0) - np.roll(H, -1, 0)) * s; n = np.stack([-gx, -gy, np.ones_like(H)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); return n * .5 + .5
def save(a, n, size=None):
    im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)); im = im.resize((size, size), Image.LANCZOS) if size else im; im.save(D + n + '.png'); print(n, im.size)
C = lambda *c: np.array(c, np.float32) / 255
def mix(a, b, t): t = np.clip(t, 0, 1); return a * (1 - t[..., None]) + b * t[..., None]
def band(x, a, b, s=.004): return np.clip((x - a) / s + .5, 0, 1) * np.clip((b - x) / s + .5, 0, 1)

def awn():
    N = 2048; W = 512; X = np.linspace(0, 1, W, endpoint=False, dtype=np.float32)[None].repeat(N, 0); Y = np.linspace(0, 1, N, endpoint=False, dtype=np.float32)[:, None].repeat(W, 1); red, ecru, och, ter, dk = C(132, 42, 32), C(216, 182, 132), C(188, 116, 54), C(150, 78, 48), C(84, 26, 24); col = []; hei = []
    for s in range(4):
        wob = .004 * noise(N, W, 5, 50 + s); x = X + wob; e = np.minimum(x, 1 - x)
        if s == 0: c = mix(np.broadcast_to(red, (N, W, 3)), ecru, band(e, .135, .165) * .9); c = mix(c, och, band(e, .19, .205) * .85)
        if s == 1: c = mix(np.broadcast_to(ecru, (N, W, 3)), red, band(e, .13, .19) * .9); c = mix(c, ter, band(e, .215, .23) * .8); c = mix(c, ter, band(x, .485, .515) * .55)
        if s == 2:
            c = np.broadcast_to(och, (N, W, 3)); t = (Y * 24) % 1; tri = band(e, .12, .12 + .10 * (1 - np.abs(2 * t - 1)) + 1e-3, .008); c = mix(c, dk, tri * .85); c = mix(c, dk, band(e, .105, .118)); c = mix(c, ecru, band(x, .46, .54) * .55)
        if s == 3: c = mix(np.broadcast_to(ter, (N, W, 3)), ecru, band((x * 9) % 1, .40, .60, .03) * band(e, .12, .6) * .5); c = mix(c, dk, band(e, .11, .13) * .7)
        yy = np.arange(N)[:, None]; xx = np.arange(W)[None]; weave = (.5 + .5 * np.sin(xx * np.pi / 2 + (yy // 4 % 2) * np.pi)) * .5 + .5 * (.5 + .5 * np.sin(yy * np.pi / 2 + (xx // 4 % 2) * np.pi)); th = noise(N, W, 300, 60 + s, .05) * .5 + noise(N, W, 300, 70 + s, 12) * .5
        fold = fbm(N, W, 3, 3, 80 + s, 5) * .7 + noise(N, W, 9, 90 + s, 7) * .4; fold *= np.clip(e / .12, 0, 1); hem = band(e, -.1, .062, .012); lip = np.exp(-((e - .066) / .008) ** 2); dash = ((Y * 110) % 1 < .62) * np.exp(-((e - .046) / .0045) ** 2)
        dust = np.clip(fbm(N, W, 2, 4, 20 + s) * .9, 0, 1); lum = 1 + .10 * th + .10 * (weave - .5) + .12 * fold + .06 * fbm(N, W, 6, 4, 30 + s) - .30 * lip + .05 * hem; c = c * lum[..., None]; c = mix(c, C(206, 172, 124), .22 * dust + .10 * hem); c = mix(c, C(232, 208, 164), dash * .8); c = c * (1 - .45 * np.exp(-(e / .006) ** 2))[..., None]
        col.append(c); hei.append(1.4 * fold + .5 * hem + .20 * weave + .15 * th - .5 * lip + .35 * dash - 1.0 * np.exp(-(e / .008) ** 2))
    c = np.concatenate(col, 1); H = np.concatenate(hei, 1); save(c, 'awn_color'); save(normal(H, 2.6), 'awn_normal', 1024); save(np.clip(.9 + .05 * H, .78, 1), 'awn_roughness', 1024)

def quad(q, fn, out):
    x, y = q; h = out[0].shape[0] // 2; r = slice(h, 2 * h) if y == 0 else slice(0, h); r2 = slice(x * h, (x + 1) * h)
    for o, a in zip(out, fn(h)): o[r, r2] = a
def kit():
    N = 1024; col, H, ro, me, em = np.zeros((N, N, 3), np.float32), np.zeros((N, N), np.float32), np.ones((N, N), np.float32) * .8, np.zeros((N, N), np.float32), np.zeros((N, N, 3), np.float32)
    def iron(h):
        n = fbm(h, h, 5, 5, 1); r = np.clip(fbm(h, h, 4, 4, 2) * 1.6 - .1, 0, 1); sc = noise(h, h, 60, 3, .1); y = np.linspace(1, 0, h)[:, None]; edge = np.exp(-y / .07) + .4 * np.exp(-(1 - y) / .1); c = C(92, 88, 84) * (1 + .22 * n + .10 * sc)[..., None]; c = mix(c, C(128, 74, 42) * (1 + .3 * n)[..., None], r * .75); c = mix(c, np.broadcast_to(C(176, 170, 160), c.shape), np.clip(edge * (.7 + .5 * sc), 0, .85)); return c, .5 * n + .15 * sc, np.clip(.5 + .35 * r + .08 * n, .3, 1), np.clip(.75 - r, 0, 1), np.zeros((h, h, 3))
    def burlap(h):
        yy = np.arange(h)[:, None]; xx = np.arange(h)[None]; w = np.sin(xx * np.pi / 4) * np.where(yy // 4 % 2, 1, -1) * .5 + np.sin(yy * np.pi / 4) * np.where(xx // 4 % 2, 1, -1) * .5; t = noise(h, h, 90, 5, .06) + noise(h, h, 90, 6, 10); f = fbm(h, h, 3, 4, 7); X = np.linspace(0, 1, h)[None]; seam = np.exp(-((X - .5) / .006) ** 2); st = np.exp(-((np.abs(X - .5) - .018) / .012) ** 2) * ((np.linspace(0, 1, h)[:, None] * 26) % 1 < .3)
        c = C(196, 158, 104) * (1 + .13 * w + .10 * t + .16 * f)[..., None]; c = mix(c, C(118, 82, 48), np.clip(f * -.8 - .2, 0, .3)); c = c * (1 - .5 * seam)[..., None]; c = mix(c, C(74, 48, 32), st * .9); return c, .5 * w + .3 * t + 1.6 * f - 2 * seam + .8 * st, np.full((h, h), .95), np.zeros((h, h)), np.zeros((h, h, 3))
    def straw(h):
        im = Image.new('RGB', (h, h), (112, 76, 36)); hh = Image.new('F', (h, h), 0); d, dh = ImageDraw.Draw(im), ImageDraw.Draw(hh); r = np.random.default_rng(8)
        for i in range(1500):
            x, y, l, a, z = r.uniform(-10, h + 10), r.uniform(-60, h), r.uniform(90, 260), r.normal(0, .07), i / 1500; q = .55 + .45 * z + r.normal(0, .07); p = (x, y, x + l * a, y + l); d.line(p, fill=tuple(int(min(255, v * q)) for v in (226, 182, 98)), width=int(r.integers(3, 6))); dh.line(p, fill=float(q), width=4)
        return np.asarray(im, np.float32) / 255, np.asarray(hh.filter(ImageFilter.GaussianBlur(.7)) if False else hh, np.float32) * 1.6, np.full((h, h), .85), np.zeros((h, h)), np.zeros((h, h, 3))
    def ember(h):
        cr = np.minimum(np.abs(fbm(h, h, 5, 3, 11)), np.abs(fbm(h, h, 9, 3, 12))); hot = np.clip(1 - cr / .13, 0, 1); br = np.clip(.65 + .7 * fbm(h, h, 2, 3, 13), 0, 1); g = hot * br; ash = np.clip(fbm(h, h, 7, 4, 14) * 1.3 - .15, 0, 1); c = C(34, 26, 24) * (1 + .4 * fbm(h, h, 14, 3, 15))[..., None]; c = mix(c, C(150, 138, 126), ash * .55 * (1 - g)); fire = mix(np.broadcast_to(C(196, 40, 10), (h, h, 3)), C(255, 176, 60), np.clip(g * 1.5 - .55, 0, 1)); c = mix(c, fire, np.clip(g * 1.6, 0, 1)); glow = fire * np.clip(g * 1.3, 0, 1)[..., None]; return c, -1.2 * hot + .5 * ash, np.full((h, h), .9), np.zeros((h, h)), glow
    out = [col, H, ro, me, em]; quad((0, 0), iron, out); quad((1, 0), burlap, out); quad((0, 1), straw, out); quad((1, 1), ember, out)
    save(col, 'kit_color'); save(normal(H, 1.5), 'kit_normal'); save(ro, 'kit_roughness'); save(me, 'kit_metal'); save(em, 'kit_glow')

def rug():
    N = 2048; h = N // 2; S = 2; red, dk, ecru, och, blu, brn = (126, 40, 32), (74, 26, 26), (214, 180, 128), (190, 122, 58), (62, 84, 92), (92, 56, 38)
    def zig(d, x0, x1, y, n, a, c, w):
        P = [(x0 + (x1 - x0) * i / (2 * n), y + (a if i % 2 else 0)) for i in range(2 * n + 1)]; d.line(P, fill=c, width=w)
    def dia(d, x, y, r, c, q=1.0): d.polygon([(x - r * q, y), (x, y - r), (x + r * q, y), (x, y + r)], fill=c)
    A = Image.new('RGB', (h, N), red); d = ImageDraw.Draw(A)      # runner, repeats upwards
    for x0, x1, c in ((0, 26, dk), (26, 40, ecru), (40, 150, och), (150, 164, ecru), (164, 176, dk)): d.rectangle((x0, 0, x1, N), fill=c); d.rectangle((h - 1 - x1, 0, h - 1 - x0, N), fill=c)
    for i in range(16):
        y = N * (i + .5) / 16
        for x in (95, h - 95): dia(d, x, y, 50, dk, .85); dia(d, x, y, 30, ecru, .85); dia(d, x, y, 13, red, .85)
    for i in range(4):
        y = N * (i + .5) / 4
        for r, c in ((236, dk), (214, och), (186, red), (150, ecru), (128, blu), (92, och), (62, dk), (30, ecru)): dia(d, h / 2, y, r, c, 1.18)
        for sx in (-1, 1): dia(d, h / 2 + sx * 250, y - N / 8, 52, ecru); dia(d, h / 2 + sx * 250, y - N / 8, 32, dk); dia(d, h / 2 + sx * 250, y - N / 8, 12, och)
    M = Image.new('RGB', (h, h), red); d = ImageDraw.Draw(M)      # square mat
    for i, c in ((0, dk), (24, ecru), (38, och), (132, ecru), (146, dk), (160, red)): d.rectangle((i, i, h - 1 - i, h - 1 - i), fill=c)
    for i in range(9):
        t = 85 + (h - 170) * i / 8
        for p in ((t, 85), (t, h - 85), (85, t), (h - 85, t)): dia(d, *p, 38, dk); dia(d, *p, 20, ecru)
    for r, c in ((330, dk), (306, och), (262, blu), (236, ecru), (206, red), (150, och), (118, dk), (76, ecru), (40, red)): d.polygon([(h / 2 + r * (1 if k % 2 == 0 else .80) * np.cos(k * np.pi / 8), h / 2 + r * (1 if k % 2 == 0 else .80) * np.sin(k * np.pi / 8)) for k in range(16)], fill=c)
    for sx in (-1, 1):
        for sy in (-1, 1): dia(d, h / 2 + sx * 270, h / 2 + sy * 270, 46, ecru); dia(d, h / 2 + sx * 270, h / 2 + sy * 270, 26, dk)
    P = Image.new('RGB', (h, h), (212, 178, 122)); d = ImageDraw.Draw(P); ink = (86, 52, 34); r_ = np.random.default_rng(3)      # parchment map of the desert
    for i in range(3): d.rectangle((30 + 9 * i, 30 + 9 * i, h - 31 - 9 * i, h - 31 - 9 * i), outline=ink if i != 1 else (142, 58, 40), width=3 if i != 1 else 5)
    for _ in range(46):
        x, y = r_.uniform(90, h - 190), r_.uniform(110, h - 110); w = r_.uniform(50, 110)
        if (x + w / 2 - 520) ** 2 + (y - 500) ** 2 < 190 ** 2: continue
        d.arc((x, y, x + w, y + w * .5), 190, 350, fill=(150, 104, 62), width=3); d.arc((x + w * .5, y + 8, x + w * 1.4, y + 8 + w * .4), 200, 345, fill=(150, 104, 62), width=2)
    rim = [(520 + (150 + 16 * np.sin(a * 5) + 9 * np.sin(a * 11)) * np.cos(a), 500 + (140 + 14 * np.sin(a * 4 + 1)) * np.sin(a)) for a in np.linspace(.35, 2 * np.pi - .15, 90)]; d.line(rim, fill=ink, width=10); d.line([(520 + (x - 520) * 1.13, 500 + (y - 500) * 1.13) for x, y in rim], fill=ink, width=3)
    for i in range(0, 90, 3): x, y = rim[i]; d.line((x, y, 520 + (x - 520) * 1.11, 500 + (y - 500) * 1.11), fill=ink, width=3)
    for x, y, r in ((520, 500, 34), (450, 455, 15), (590, 455, 17), (455, 560, 17), (585, 560, 14), (520, 420, 13), (520, 590, 13), (410, 505, 12)): d.ellipse((x - r, y - r, x + r, y + r), fill=(170, 80, 48), outline=ink, width=4)
    for pts in ([(665, 500), (760, 470), (850, 520), (980, 480)], [(760, 470), (800, 340), (770, 200), (840, 60)], [(850, 520), (880, 680), (800, 820), (830, 970)]):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for t in np.arange(0, 1, .12): d.line((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, x0 + (x1 - x0) * (t + .07), y0 + (y1 - y0) * (t + .07)), fill=(142, 48, 36), width=6)
    for x, y in ((800, 340), (880, 680)): d.polygon([(x - 26, y + 20), (x, y - 24), (x + 26, y + 20)], outline=ink, fill=(196, 150, 92))
    for k in range(8): a = k * np.pi / 4; r = 78 if k % 2 == 0 else 44; d.polygon([(190, 830), (190 + 15 * np.cos(a + .7), 830 + 15 * np.sin(a + .7)), (190 + r * np.cos(a), 830 + r * np.sin(a)), (190 + 15 * np.cos(a - .7), 830 + 15 * np.sin(a - .7))], fill=ink if k % 2 == 0 else (142, 58, 40))
    c = np.zeros((N, N, 3), np.float32); c[:, :h] = np.asarray(A, np.float32) / 255; c[h:, h:] = np.asarray(M, np.float32) / 255; c[:h, h:] = np.asarray(P.filter(ImageFilter.GaussianBlur(.8)), np.float32) / 255
    yy = np.arange(N)[:, None]; xx = np.arange(N)[None]; w = np.sin(xx * np.pi / 3 + (yy // 5 % 2) * np.pi) * .6 + np.sin(yy * np.pi / 2.5) * .5; th = noise(N, N, 420, 21, 8) + noise(N, N, 420, 22, .08); wear = fbm(N, N, 3, 5, 23); pm = np.zeros((N, N), bool); pm[:h, h:] = True
    lum = np.where(pm, 1 + .10 * wear, 1 + .09 * w + .10 * th + .10 * wear); c = c * lum[..., None]; c = mix(c, C(196, 158, 108), np.where(pm, 0, np.clip(wear * .5, 0, .28))); ed = np.zeros((N, N), np.float32); g = np.linspace(0, 1, h); q = np.minimum.outer(np.minimum(g, 1 - g), np.ones(h)); q = np.minimum(q, np.minimum(g, 1 - g)[None]); ed[:h, h:] = np.exp(-q / .05); c = mix(c, C(120, 78, 42), ed * .6 + np.where(pm, np.clip(wear * .5 - .1, 0, .3), 0))
    H = np.where(pm, .5 * wear, .45 * w + .35 * th + .5 * wear); save(c, 'rug_color'); save(normal(H, .9), 'rug_normal', 1024); save(np.where(pm, .8, .95) + 0 * H, 'rug_roughness', 1024)

def water():
    N = 512; g = (np.arange(N) + .5) / N * 2 - 1; X, Y = np.meshgrid(g, g); r = np.sqrt(X ** 2 + Y ** 2); w = .03 * noise(N, N, 3, 31); n = noise(N, N, 9, 32) + .6 * noise(N, N, 18, 33)
    H = .8 * np.sin((r + w) * 2 * np.pi * 6.5) * np.exp(-r * 1.6) * np.clip(r * 6, 0, 1) + .45 * n; deep = np.clip(1.05 - r, 0, 1) ** .7; c = mix(np.broadcast_to(C(66, 110, 104), (N, N, 3)), C(14, 48, 56), deep); c = c * (1 + .13 * H + .05 * n)[..., None]; hl = np.clip(H - .55, 0, 1) * .55; c = mix(c, C(168, 200, 188), hl); foam = np.exp(-((r - .975) / .02) ** 2) * (.6 + .4 * noise(N, N, 14, 34)); c = mix(c, C(150, 176, 160), np.clip(foam, 0, 1) * .45)
    save(c, 'water_color'); save(normal(H, 2.2), 'water_normal'); save(np.clip(.10 + .05 * n, .05, .3), 'water_roughness')
for f in (sys.argv[1:] or ['awn', 'kit', 'rug', 'water']): globals()[f]()
if True:   # one look at everything
    im = Image.new('RGB', (1800, 900)); F = [('awn_color', 0, 0, 900), ('rug_color', 900, 0, 450), ('kit_color', 1350, 0, 450), ('water_color', 900, 450, 450), ('awn_normal', 1350, 450, 450)]
    for n, x, y, s in F:
        if os.path.exists(D + n + '.png'): im.paste(Image.open(D + n + '.png').convert('RGB').resize((s, s)), (x, y))
    im.save(D + '../check/tex_photo.jpg', quality=88)
