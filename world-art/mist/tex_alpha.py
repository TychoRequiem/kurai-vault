"""Cut-out textures for Mist plants (needle, spray, reed, fern) and the waterfall streaks. 1024, RGBA, colour bled under the cut-out."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)) + '/tex/'; S = 2048
def col(a, b, t): return tuple(int(x + (y - x) * t) for x, y in zip(a, b))
def finish(name, im, rough):
    im = im.resize((1024, 1024), Image.LANCZOS); a = np.asarray(im).astype(np.float32); al = a[..., 3:] / 255; rgb = a[..., :3] * al; w = al.copy(); acc, wt = rgb.copy(), w.copy()
    for r in (3, 8, 24, 80):        # bleed colour outwards so edges never turn white or black
        f = lambda x: np.asarray(Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
        b = f(rgb); bw = f(w[..., 0] * 255)[..., None] / 255; m = np.clip(1 - wt, 0, 1); acc += b / np.maximum(bw, 1e-3) * m * (bw > .004); wt += m * (bw > .004)
    mean = (rgb.sum((0, 1)) / max(1, w.sum())); acc = np.where(wt > .5, acc / np.maximum(wt, 1e-3), mean); al = np.clip((al - .12) * 1.5, 0, 1)
    out = np.concatenate([np.clip(acc, 0, 255), al * 255], 2).astype(np.uint8); Image.fromarray(out, 'RGBA').save(D + name + '_color.png')
    Image.new('L', (256, 256), rough).save(D + name + '_roughness.png'); Image.new('RGB', (256, 256), (128, 128, 255)).save(D + name + '_normal.png'); print(name, 'cover', round(float(al.mean()), 2))
def needle():
    """pine tuft seen from the side: twigs from the bottom middle with long needles"""
    r = random.Random(1); im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im); tw = []
    for i in range(15): a = math.radians(90 + (i - 7) * 11.5 + r.uniform(-4, 4)); tw.append((a, r.uniform(.66, .9) * S * (1 - .10 * abs(i - 7) / 7)))
    for a, L in tw:
        L = min(L, .40 * S / max(.05, abs(math.cos(a)))); x0, y0 = S / 2, S * .97; n = 26; P = [(x0 + math.cos(a) * L * t + math.sin(t * 3) * 20, y0 - math.sin(a) * L * t + 60 * t * t * abs(math.cos(a))) for t in [i / n for i in range(n + 1)]]; d.line(P, fill=(58, 46, 38, 255), width=13)
        for i in range(5, n + 1):
            for s in (-1, 1):
                for _ in range(3): q = a + s * r.uniform(.35, .95); l = r.uniform(120, 215) * (1.1 - .35 * i / n); c = col((22, 40, 32), (74, 104, 78), r.random() ** 1.4); x, y = P[i]; d.line([(x, y), (x + math.cos(q) * l, y - math.sin(q) * l)], fill=(*c, 255), width=r.choice((7, 8, 10)))
    finish('needle', im, 215)
def spray():
    """dense little leaves on a branching twig (cypress, shrub, ivy)"""
    r = random.Random(2); im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im); L = []
    def tw(x, y, a, l, w, k):
        n = 12
        for i in range(n):
            x2, y2 = x + math.cos(a) * l / n, y - math.sin(a) * l / n; d.line([(x, y), (x2, y2)], fill=(56, 46, 38, 255), width=int(w)); x, y = x2, y2; a += r.uniform(-.09, .09)
            if k and i > 1: tw(x, y, a + r.choice((-1, 1)) * r.uniform(.5, 1.0), l * r.uniform(.34, .52), w * .6, k - 1)
            for _ in range(3 if k < 2 else 1): L.append((x + r.uniform(-34, 34), y + r.uniform(-34, 34), a + r.uniform(-1.3, 1.3)))
    for q in (-.62, -.3, 0, .3, .62): tw(S / 2, S * .97, math.pi / 2 + q, S * .66, 15, 2)
    r.shuffle(L)
    for x, y, a in L[:5600]:
        if not (90 < x < S - 90 and y > 90) or (x - S / 2) ** 2 / (S * .46) ** 2 + (y - S * .5) ** 2 / (S * .47) ** 2 > 1: continue
        l, w = r.uniform(42, 74), r.uniform(15, 25); c = col((24, 44, 36), (88, 116, 84), r.random() ** 1.5); ux, uy = math.cos(a), -math.sin(a); d.polygon([(x, y), (x + ux * l * .45 - uy * w, y + uy * l * .45 + ux * w), (x + ux * l, y + uy * l), (x + ux * l * .45 + uy * w, y + uy * l * .45 - ux * w)], fill=(*c, 255)); d.line([(x, y), (x + ux * l * .8, y + uy * l * .8)], fill=(*col(c, (150, 170, 130), .28), 255), width=3)
    finish('spray', im, 205)
def reed():
    r = random.Random(3); im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im)
    for i in range(46):
        x = S * r.uniform(.12, .88); h = S * r.uniform(.5, .95); lean = r.uniform(-230, 230); w = r.uniform(12, 24); c = col((58, 72, 48), (134, 138, 92), r.random()); n = 16; P = [(x + lean * (t / n) ** 2.2, S - h * t / n) for t in range(n + 1)]
        for t in range(n): ww = w * (1 - t / n) ** .6 + 2; a, b = P[t], P[t + 1]; w2 = w * (1 - (t + 1) / n) ** .6 + 2; d.polygon([(a[0] - ww, a[1]), (a[0] + ww, a[1]), (b[0] + w2, b[1]), (b[0] - w2, b[1])], fill=(*col(c, (40, 52, 40), .55 * (1 - t / n)), 255))
        if r.random() < .3: a = P[-2]; d.rounded_rectangle([a[0] - 17, a[1] - 60, a[0] + 17, a[1] + 120], 17, fill=(84, 62, 44, 255))
    finish('reed', im, 210)
def fern():
    r = random.Random(4); im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im)
    for i in range(9):
        a = math.radians(90 + (i - 4) * 18 + r.uniform(-4, 4)); L = min(S * r.uniform(.68, .9), .42 * S / max(.05, abs(math.cos(a)))); n = 30; P = [(S / 2 + math.cos(a) * L * t, S * .97 - math.sin(a) * L * t + 330 * t * t * abs(math.cos(a))) for t in [j / n for j in range(n + 1)]]; d.line(P, fill=(70, 78, 48, 255), width=9); c0 = col((40, 66, 44), (92, 122, 78), r.random())
        for j in range(3, n):
            x, y = P[j]; dx, dy = P[j + 1][0] - x, P[j + 1][1] - y; q = math.atan2(-dy, dx); l = 215 * math.sin(math.pi * (j / n) ** .7) + 26
            for s in (-1, 1): b = q + s * 1.12; e = (x + math.cos(b) * l, y - math.sin(b) * l); w = 21; m = ((x + e[0]) / 2, (y + e[1]) / 2); d.polygon([(x, y), (m[0] + math.sin(b) * w, m[1] + math.cos(b) * w), e, (m[0] - math.sin(b) * w, m[1] - math.cos(b) * w)], fill=(*col(c0, (26, 44, 34), .35 * (s > 0)), 255))
    finish('fern', im, 210)
def fall():
    """falling water, tiles in height"""
    r = np.random.default_rng(5); a = np.zeros((1024, 1024), np.float32)
    for n, (sx, sy, w) in enumerate(((3, 260, .5), (7, 420, .8), (20, 500, .7))):
        z = r.random((1024, 1024)); f = np.fft.fft2(z); u, v = np.meshgrid(np.fft.fftfreq(1024), np.fft.fftfreq(1024)); z = np.real(np.fft.ifft2(f * np.exp(-2 * (math.pi ** 2) * ((u * sx) ** 2 + (v * sy) ** 2)))); a += w * (z - z.mean()) / z.std()
    a = np.clip(.5 + a * .30, 0, 1); x = np.linspace(0, 1, 1024); edge = np.clip(np.minimum(x, 1 - x) * 7, 0, 1) ** .8; al = np.clip((.30 + .75 * a) * edge[None], 0, 1); c = (np.array([150, 176, 184])[None, None] * (1 - a[..., None]) + np.array([236, 244, 246])[None, None] * a[..., None]); Image.fromarray(np.concatenate([c, al[..., None] * 255], 2).astype(np.uint8), 'RGBA').save(D + 'fall_color.png'); print('fall', al.mean())
if __name__ == '__main__':
    for n in sys.argv[1:] or ('needle', 'spray', 'reed', 'fern', 'fall'): globals()[n]()
    G = Image.new('RGB', (5 * 512, 512), (120, 134, 142))
    for i, n in enumerate(('needle', 'spray', 'reed', 'fern', 'fall')): t = Image.open(D + n + '_color.png').resize((512, 512)); G.paste(t, (i * 512, 0), t)
    G.save(D + '_alpha.jpg', quality=88)
