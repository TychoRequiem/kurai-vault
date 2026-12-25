"""High quality kit, first character: the Leaf chunin. Same design as the approved sheet.
Every piece is painted as a height field (cloth.Canvas, unit = 1/64 stud); the smooth part of that relief shapes the mesh, the rest becomes the normal map.
Four shared sets: v vest 2048x1024, c shirt+trousers 2048x2048, g leather+metal 2048x1024, f feet, wraps, headband 2048x1024. Tint mask in alpha.
python hq.py [v c g f] paints, 'geo' reuses -> checks/hq.jpg ; writes models/hq_<set>_color|normal|rough|metal.png + models/hq.glb"""
import os, sys, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/src/v1')
from cloth import *
import cloth, folds
from geo import *
from scipy.ndimage import map_coordinates, gaussian_filter as gf
U = 64.; K6 = 16 / 3; folds.D = R + '/src/sim'
GREY, TRIM = '#c8c8c8', '#767676'; LEA, LEAD, MET, WRAP, DARK, WOOD = '#5f4632', '#3e3026', '#a3a19a', '#cbc7bf', '#2b2a2c', '#b9a585'

class Set:
    def __init__(s, name, w, h): s.name, s.w, s.h = name, w, h; s.C = np.full((h, w, 3), .5); s.T = np.zeros((h, w)); s.N = np.zeros((h, w, 3)); s.N[..., 2] = 1; s.Ro = np.full((h, w), .9); s.M = np.zeros((h, w))
    def put(s, c, x, y, smooth, rough=None, dirt=.16, wear=.5, relief=1.25, weave=.0, grain=.0, sun=.10, shade=None, pad=4):
        """smooth = what the mesh already shows; texture gets the rest. Light is only hinted: hollows, seams, dust, rubbed edges"""
        H = c.H.copy(); lea = (1 - c.T) * (1 - c.M); k = c.k; rn = c.rng
        if weave: tw = np.sin((c.x + c.y * .5) * 2 * np.pi * .62) * .6 + np.sin(c.y * 2 * np.pi * .80) * .6 + .5 * c.noise(.16, .5) + .5 * c.noise(.5, .16); H += weave * tw * np.clip(1 - lea * .9, 0, 1) * (1 - c.M)
        if grain: n = c.noise(.42); H += grain * (np.minimum(np.abs(n), 1.2) + .4 * c.noise(.2)) * np.maximum(lea, .0)
        H += .010 * c.noise(.3) * c.M; D = (H - smooth) * k * relief; gx = (np.roll(D, -1, 1) - np.roll(D, 1, 1)) / 2; gy = np.gradient(D, axis=0)
        if not c.wrap: gx[:, 0] = gx[:, 1]; gx[:, -1] = gx[:, -2]
        N = np.dstack([-gx, gy, np.ones_like(D)]); N /= np.linalg.norm(N, axis=2, keepdims=True)
        F = c.H; ao = np.clip(c.blur(F, 1.0) - F, 0, 3) * .34 + np.clip(c.blur(F, 3.2) - F, 0, 4) * .17 + np.clip(c.blur(F, 8) - F, 0, 5) * .05; ridge = np.clip(F - c.blur(F, .9), 0, 1.2)
        gx, gy = np.gradient(c.blur(F, .5) * k)[::-1]; lit = 1 + sun * np.clip(gy * 1.1 - gx * .3, -1.4, 1.4); v = np.clip(1 - ao, .42, 1) * lerp(1, np.clip(c.D, .35, 1.25), .85) * lit
        if shade is not None: v = v * shade
        a, b = c.noise(1.2, 2.2), c.noise(7, 11); out = c.C * v[..., None] * (1 + (.022 * a + .040 * b)[..., None]) * (1 + .014 * c.noise(5, 9)[..., None] * [1, .2, -1]); sh = np.clip(1 - v, 0, 1)[..., None]; out = out * (1 + sh * (A3(.93, .96, 1.03) - 1))
        w = np.clip(ridge * 2.0, 0, 1) * sstep(-.5, 1.3, c.noise(.8, 1.6)) * wear; rub = np.clip(out * (1.42 - .06 * lea[..., None]) + .035, 0, 1); rub = lerp(rub, rub.mean(-1, keepdims=True) * A3(1.08, 1., .90), .42 * lea[..., None]); out = lerp(out, rub, w[..., None])                    # rubbed ridges
        dd = np.clip(sstep(.35, 1.2, c.y / c.h + .24 * c.noise(3, 5)) * .8 + np.clip(ao, 0, .5) * .9, 0, 1) * dirt; out = lerp(out, out * A3(.70, .61, .49) + .018, dd[..., None])      # dust in the seams and low down
        if c.M.any():
            sc = np.zeros_like(F); P = Image.new('L', (c.W, c.Hh)); d = ImageDraw.Draw(P)
            for _ in range(int(c.W * c.Hh / 1500)): p = rn.uniform(0, 1, 2) * [c.W, c.Hh]; q = rn.normal(0, 1, 2) * [16, 7]; d.line([tuple(p), tuple(p + q)], fill=int(rn.uniform(60, 230)))
            sc = np.asarray(P, float) / 255 * c.M; out = lerp(out, np.clip(out * 1.35 + .05, 0, 1), (.55 * sc)[..., None]); st = sstep(.9, 2.2, c.noise(1.2)) * c.M; out = lerp(out, out * A3(.72, .62, .52), (.5 * st)[..., None])
        else: sc = st = 0
        ro = lerp(lerp(.90, .56, lea), .34, c.M) if rough is None else rough; ro = ro + .035 * a + .05 * dd / max(dirt, .01) * .6 + np.clip(ao, 0, .5) * .16 - w * lerp(.05, .22, lea) + .22 * st - .10 * sc
        s.paste(np.clip(out, 0, 1), c.T, N, np.clip(ro, .2, .97), c.M, x, y, pad, c.wrap)
    def paste(s, o, T, N, ro, M, x, y, p, wrap=False):
        h, w = T.shape; px = max(p, int(14 * SC)) if wrap else p
        for A, B in ((s.C, o), (s.T, T), (s.N, N), (s.Ro, ro), (s.M, M)):
            e = ((0, 0),) * (B.ndim - 2); q = np.pad(np.pad(B, ((0, 0), (px, px)) + e, mode='wrap' if wrap else 'edge'), ((p, p), (0, 0)) + e, mode='edge'); Y0, X0, Y1, X1 = max(0, y - p), max(0, x - px), min(s.h, y + h + p), min(s.w, x + w + px); A[Y0:Y1, X0:X1] = q[Y0 - y + p:Y1 - y + p, X0 - x + px:X1 - x + px]
    def save(s):
        u = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype('u1'); f = f'{R}/models/hq_{s.name}'; Image.fromarray(np.dstack([u(s.C), np.maximum(u(s.T), 1)]), 'RGBA').save(f + '_color.png'); Image.fromarray(np.dstack([u(pre(s.C)), np.maximum(u(s.T), 1)]), 'RGBA').save(f + '_color_game.png')
        Image.fromarray(u(s.N * .5 + .5)).save(f + '_normal.png'); Image.fromarray(u(s.Ro)).save(f + '_rough.png'); Image.fromarray(u(s.M)).save(f + '_metal.png')
    def load(s): f = f'{R}/models/hq_{s.name}'; r = lambda n: np.asarray(Image.open(f + n), float) / 255; a = r('_color.png'); s.C, s.T, s.N = a[..., :3], a[..., 3], r('_normal.png')[..., :3] * 2 - 1; return s
    def view(s, tint):
        t = s.T[..., None]; l = np.clip(1 + .55 * (s.N[..., 1] - .25 * s.N[..., 0]), .5, 1.5)[..., None]; return np.clip(s.C * (1 - t + t * rgb(tint)) * l, 0, 1)
A3 = lambda *a: np.array(a, float)
SC = float(os.environ.get('HQ_SCALE', 1)); SETS = {k: (int(a * SC), int(b * SC)) for k, (a, b) in dict(v=(2048, 1024), c=(2048, 2048), g=(2048, 1024), f=(2048, 1024)).items()}; ST = {}      # HQ_SCALE=.25: quick shape check

class Piece:
    """a painted canvas with its place in a set: gives relief (studs) and texture coordinates back"""
    def __init__(p, set_, x, y, w, h, k, seed, wrap=False, smooth=2.6): p.set, p.x, p.y, p.sm = set_, int(x * SC), int(y * SC), smooth; p.c = Canvas(w + 1e-6, h + 1e-6, seed, wrap, k * SC); p.w, p.h = w, h
    def done(p, **kw): p.S = p.c.blur(p.c.H, p.sm); ST[p.set].put(p.c, p.x, p.y, p.S if kw.pop('shape', True) else p.c.blur(p.c.H, 9), **kw) if PAINT.get(p.set) else None; return p
    def rel(p, x, y):
        c = p.c; X, Y = np.broadcast_arrays(np.asarray(x, float) * c.k - .5, np.clip(np.asarray(y, float) * c.k - .5, 0, c.Hh - 1)); X = X % c.W if c.wrap else np.clip(X, 0, c.W - 1); return map_coordinates(p.S, [Y, X], order=1, mode='grid-wrap' if c.wrap else 'nearest') / U
    def uv(p, x, y): return p.x + np.asarray(x, float) * p.c.k, p.y + np.asarray(y, float) * p.c.k
PAINT = {}; P = {}

# ================= paint
def pucker(c, y, amp=.5, m=1.0, sp=2.6):          # little gathers where a stitched seam pulls the cloth in
    n = c.noise(1.6, sp * .42); c.H += amp * n * np.exp(-((c.y - y) / 2.4) ** 2) * m
def leather(c, col, seams=()):
    c.layer(np.ones_like(c.H), col, 0, tint=0); c.H += .28 * c.noise(2.5, 5) + .12 * c.noise(.9, 1.4)
def buckle2d(c, x, y, w=8, h=6.6):
    c.layer(c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 1.3), MET, 1.3, tint=0, metal=1, shadow=.6); c.layer(c.rect(x - w / 2 + 1.5, y - h / 2 + 1.5, x + w / 2 - 1.5, y + h / 2 - 1.5, .6), LEAD, -.6, tint=0, metal=0, shadow=0); c.layer(c.rect(x - .55, y - h / 2 + .4, x + .55, y + h / 2 - .4, .4), MET, .8, tint=0, metal=1)
def rivet2d(c, x, y, r=1.4, col='#b4b1a8'): c.layer(sstep(r + .25, r - .1, np.hypot(c.x - x, c.y - y)), col, .9, tint=0, metal=1); c.H += .5 * np.exp(-((c.x - x) ** 2 + (c.y - y) ** 2) / r ** 2 * 1.2)
def paint_vest():
    V = P['vest'] = Piece('v', 0, 0, 384, 117, K6, 1, True, 2.4); c = V.c; full = np.ones_like(c.H); c.layer(full, GREY, 0); ys = [27, 43.5, 60, 76.5, 93]; back = c.rect(276, 14, 364, 90, 4); body = full * (1 - back)
    y0 = [-4] + ys + [112]
    for a, b in zip(y0[:-1], y0[1:]): f = np.clip((c.y - a) / (b - a), 0, 1); c.H += 3.5 * np.sin(np.pi * f) ** .55 * body * (c.y >= a) * (c.y < b)
    for y in ys: c.D *= 1 - .74 * np.exp(-((c.y - y) / 2.1) ** 2) * body; c.seam([(-2, y), (386, y)], .8, .55, True, 1.7, True); pucker(c, y, .55, body)
    folds.add(c, 'toA', 0, .50, 1 - .7 * back, 40, 116); c.ripple(.45, 2.0, 1.7, body, .5)
    c.layer(back, '#cdcdcd', 1.8, shadow=.55); c.hem(back, 1.8, 1.0); c.seam([(280, 18), (360, 18), (360, 86), (280, 86), (280, 18)], .6, .5, True, 1.3, True); folds.add(c, 'toB', 0, .34, back, 0, 116); c.ripple(.35, 5, 2.4, back)
    for x, s in ((64, 1), (192, -1), (256, 1), (384, -1)): c.seam([(x + 6 * s, 0), (x + 6 * s, 117)], .9, .6, True, 1.5, True)
    over = c.poly([(100, -4), (128, -4), (131, 30), (137, 60), (137, 120), (100, 120)], .2); c.layer(over * c.rect(100, -4, 170, 120), GREY, 1.9, keep=1, shadow=.75, sr=2.2)
    ed = [(128, -2), (131, 30), (137, 60), (137, 118)]; d, _, _ = c.dist(ed); b = sstep(4.6, 3.9, np.abs(d + 1.8)); c.layer(b, TRIM, 1.2); c.hem(b, 1.2, .6); c.seam([(x - 6.0, y) for x, y in ed], .45, .45, True, 1.2); c.ripple(.35, 3, 1.2, b)
    for y0, y1 in ((-3, 4.5), (108, 120)): m = c.rect(-9, y0, 393, y1); c.layer(m, TRIM, 1.5, shadow=.55); c.hem(m, 1.5, .8); c.ripple(.35, 1.2, 3, m)
    c.seam([(-2, 110.2), (386, 110.2)], .4, .4, True, 0)
    for s in (0, 192): m = c.rect(s - 1, 31, s + 65, 40); c.layer(m, TRIM, 1.4); c.hem(m, 1.3, .7); c.seam([(s, 38), (s + 64, 38)], .3, .4, True, 0)
    for s in (0, 192):                                  # side laces between front and back
        for q in range(4): y = 50 + q * 14; c.layer(c.rect(s + 20, y, s + 44, y + 4.6, 1), LEAD, 1.0, tint=0); buckle2d(c, s + 32, y + 2.3, 7.5, 7)
    for x, y, w, h in ((.50, .415, .47, .33), (.56, -.35, .52, .33), (-.56, -.35, .52, .33), (-.47, .42, .52, .40)): u, v = (2 - x) * 64, (1.02 - y) * 64; m = c.blur(c.rect(u - w * 33, v - h * 30, u + w * 33, v + h * 35 + 1.5, 2), 1.5); c.D *= 1 - .42 * m
    V.done(weave=.035, wear=1.0, sun=.20, shade=lerp(1.12, .84, c.y / c.h))
    S = P['strap'] = Piece('v', 1384, 640, 74, 38, 8, 2, smooth=1.8); c = S.c; o = np.ones_like(c.H); c.layer(o, GREY, 0)
    for a, b in ((0, 9.5), (9.5, 19), (19, 28.5), (28.5, 38)): f = np.clip((c.y - a) / (b - a), 0, 1); c.H += 2.4 * np.sin(np.pi * f) ** .6 * (c.y >= a) * (c.y < b)
    for y in (9.5, 19, 28.5): c.seam([(-2, y), (76, y)], .7, .5, True, 1.5, True); pucker(c, y, .5)
    c.ripple(.5, 3, 3); [(c.layer(m, TRIM, 1.2), c.hem(m, 1.1, .6)) for m in (c.rect(-3, -3, 80, 3.6), c.rect(-3, 34.4, 80, 42))]; S.done(weave=.035, dirt=.05)
    L = P['collar'] = Piece('v', 0, 640, 256, 27, K6, 3, smooth=1.8); c = L.c; o = np.ones_like(c.H); c.layer(o, GREY, 0)
    for a, b in ((3, 11), (11, 19), (19, 28)): f = np.clip((c.y - a) / (b - a), 0, 1); c.H += 2.4 * np.sin(np.pi * f) ** .6 * (c.y >= a) * (c.y < b)
    for y in (11, 19): c.seam([(-2, y), (258, y)], .7, .5, True, 1.5, True); pucker(c, y, .55)
    c.ripple(.6, 3, 6); m = c.rect(-3, -3, 260, 4.6); c.layer(m, TRIM, 1.4); c.hem(m, 1.3, .7); c.ripple(.4, 1, 3, m); [c.layer(c.rect(x - 7, -3, x + 7, 34), TRIM, 1.1) for x in (4, 252)]; L.done(weave=.035, dirt=.05)
    I = P['collarin'] = Piece('v', 0, 796, 256, 20, K6, 4, smooth=2); c = I.c; c.layer(np.ones_like(c.H), '#8a8a8a', 0); c.ripple(.9, 3, 5); m = c.rect(-3, -3, 260, 4); c.layer(m, TRIM, 1.0); c.hem(m, 1, .6); c.seam([(0, 12), (256, 12)], .5, .5, True, 1.3, True); I.done(weave=.04, dirt=0, shade=lerp(1., .62, c.y / c.h))
    def pocket(n, x, y, w, h, seed, col=GREY, tint=1, vee=0, strap=True, set_='v', flat=False, k=8):
        """body of a pocket or pouch, and its flap as a second sheet"""
        lea = 1 - tint; B = P[n] = Piece(set_, x, y, w, h, k, seed, smooth=2.2); c = B.c; o = np.ones_like(c.H)
        (leather(c, col) if lea else c.layer(o, '#8f8f8f', 0)); c.ripple(.6, 3, 3.2) if not lea else None; c.H += .7 * np.sin(np.pi * np.clip(c.x / w, 0, 1)) ** .6; c.seam([(2.2, 0), (2.2, h - 2.2), (w - 2.2, h - 2.2), (w - 2.2, 0)], .6, .45, True, 0); [c.fold((q, h - 3), (q + 1.5, h - 10), w=1.6, amp=.9) for q in (4.5, w / 2 - 2, w - 6)]; B.done(weave=.035 * tint, grain=.10 * lea, dirt=.3)
        fh = h * .44 + vee; F = P[n + 'f'] = Piece(set_, x + int(w * k) + 10, y, w + 1, fh, k, seed + 50, smooth=1.8); c = F.c; (leather(c, col) if lea else c.layer(np.ones_like(c.H), '#e6e6e6', 0)); e = np.minimum(np.minimum(c.x, w + 1 - c.x), fh - c.y); rim = sstep(2.6, 2.0, e); c.layer(rim, LEAD if lea else TRIM, .9, tint=tint); c.hem(rim, .9, .5)
        q = 3.4; c.seam([(q, 0), (q, fh - q), (w + 1 - q, fh - q), (w + 1 - q, 0)], .4, .4, True, 0); c.ripple(.35, 3, 3) if not lea else None
        if strap: xm = (w + 1) / 2; c.layer(c.rect(xm - 2.4, fh - 9, xm + 2.4, fh + 2, .6), LEAD, .9, tint=0, shadow=.6); buckle2d(c, xm, fh - 4.4, 7.4, 6)
        F.done(weave=.035 * tint, grain=.10 * lea, dirt=.10)
    P['pocket'] = pocket; pocket('chest', 1384, 850, 30, 21, 7, strap=False); pocket('low', 1384 + 510, 850 - 206, 1, 1, 1) if False else None
    pocket('low', 0, 912 - 6, 32, 14 + 0, 8, vee=2) if False else None
    T = P['tube'] = Piece('v', 1384 + 602, 640, 7, 26, 8, 6, smooth=.8); c = T.c; c.layer(np.ones_like(c.H), '#d3cdbf', 0, tint=0); c.H += .5 * np.sin(c.x * 2.2 + .4 * np.sin(c.y)) * .4 + .15 * c.noise(4, .5); c.D *= 1 - .18 * (np.abs((c.x / 1.7) % 1 - .5) < .12); m = c.rect(-1, 6, 9, 19); c.layer(m, LEAD, 1.1, tint=0); c.hem(m, .8, .5); c.seam([(-1, 8), (9, 8)], .3, .3, True, 0); c.seam([(-1, 17), (9, 17)], .3, .3, True, 0); T.done(rough=.8, dirt=.1, grain=.05)
    W = P['wood'] = Piece('v', 1384 + 602, 860, 7, 18, 8, 9, smooth=.8); c = W.c; c.layer(np.ones_like(c.H), WOOD, 0, tint=0); c.H += .3 * c.noise(4, .5); c.layer(c.rect(-1, 7, 9, 11), LEAD, .6, tint=0); W.done(rough=.62, dirt=.1)
    pocket('lowp', 0, 912, 32, 13.5, 8, vee=3)
def paint_cloth():
    T = P['shirt'] = Piece('c', 0, 0, 384, 128, K6, 11, True, 3.0); c = T.c; o = np.ones_like(c.H); c.layer(o, GREY, 0); folds.add(c, 'toB', 0, 1.25, None, 0, 128); c.ripple(.8, 7, 3.0); over = c.poly([(60, -4), (131, -4), (138, 14), (160, 52), (171, 100), (171, 132), (60, 132)], .2); c.layer(over * c.rect(64, -4, 200, 132), GREY, 1.4, keep=.95, shadow=.6)
    ed = [(131, 0), (139, 16), (161, 53), (172, 100), (172, 126)]; d, _, _ = c.dist(ed); b = sstep(5.6, 5.0, np.abs(d + 2.4)) * c.rect(64, -4, 200, 130); c.layer(b, '#dcdcdc', 1.1); c.hem(b, 1.1, .6); c.seam([(x - 7, y) for x, y in ed], .4, .4, True, 1.2)
    c.seam([(66, 25), (126, 22)], .6, .5, True, 1.4, True); c.seam([(258, 23), (320, 27), (382, 23)], .7, .5, True, 1.4, True); [c.seam([(x, 6), (x, 128)], .6, .5, True, 1.4) for x in (32, 224)]; m = c.rect(-9, 119, 393, 131); c.layer(m, GREY, 1.0); c.hem(m, 1.4, .8); c.seam([(-2, 121), (386, 121)], .4, .4, True, 0); T.done(weave=.045, dirt=.2)
    S = P['sleeve'] = Piece('c', 0, 690, 256, 76, 8, 21, True, 2.6); c = S.c; c.layer(np.ones_like(c.H), GREY, 0); folds.add(c, 'slA', 0, 1.7, None, 0, 76); r = np.random.default_rng(4)
    for i in range(9): x = i * 28.4 + r.uniform(-8, 8); y = r.uniform(34, 58); c.fold((x, y), (x + r.uniform(22, 44), y + r.uniform(-9, 9)), bend=r.uniform(-.25, .25), w=3.4, amp=1.5)            # elbow
    for i in range(12): x = i * 21.3 + r.uniform(-5, 5); c.fold((x, 76), (x + r.uniform(-6, 6), r.uniform(54, 64)), bend=.1, w=2.6, amp=1.5, taper=(.4, .1))                                       # gathers above the guard
    for i in range(6): x = 118 + i * 15 + r.uniform(-3, 3); c.fold((x, 6), (x + r.uniform(-9, 9), 26), w=2.4, amp=1.0, taper=(.4, .1))                                                              # armpit
    c.ripple(.45, 4, 2.4); c.seam([(-2, 7), (258, 7)], .9, .55, True, 1.6, True); pucker(c, 7, .6); c.seam([(160, 7), (160, 76)], .7, .5, True, 1.4); S.done(weave=.045, dirt=.16, wear=.8, sun=.18, shade=lerp(1.12, .80, c.y / c.h))
    L = P['leg'] = Piece('c', 0, 1306, 256, 84, 8, 41, True, 2.8); c = L.c; c.layer(np.ones_like(c.H), GREY, 0); folds.add(c, 'lgA', 0, 1.6, None, 0, 84)
    for i in range(8): x = 60 + i * 9 + r.uniform(-3, 3); y = 40 + r.uniform(-7, 7); c.fold((x, y), (x + r.uniform(16, 26), y + r.uniform(-7, 7)), bend=r.uniform(-.3, .3), w=3.0, amp=1.25)            # knee
    for i in range(6): x = 188 + i * 10 + r.uniform(-3, 3); y = 46 + r.uniform(-9, 9); c.fold((x, y), (x + 24, y + r.uniform(-8, 8)), bend=.2, w=2.8, amp=1.2)                                       # back of the knee
    for i in range(14): x = i * 18.3 + r.uniform(-5, 5); c.fold((x, 84), (x + r.uniform(-7, 7), r.uniform(60, 70)), bend=.1, w=2.8, amp=1.7, taper=(.45, .1))                                       # blouses over the wraps
    c.ripple(.45, 5, 2.6); c.seam([(32, 0), (32, 84)], .8, .5, True, 1.5, True); c.seam([(160, 0), (160, 84)], .7, .5, True, 1.4); L.done(weave=.045, dirt=.22, sun=.18, shade=lerp(1.12, .80, c.y / c.h))
def paint_gear():
    B = P['belt'] = Piece('g', 0, 0, 384, 15, K6, 13, True, 1.6); c = B.c; leather(c, LEA); c.H += 1.0 * np.sin(np.pi * np.clip(c.y / 15, 0, 1)) ** .5; [c.seam([(-2, y), (386, y)], .55, .5, True, 0) for y in (2.4, 12.6)]
    for x in np.arange(136, 178, 7.5): c.H -= 1.1 * np.exp(-(((c.x - x) ** 2 + (c.y - 7.5) ** 2) / 1.1) ** 2); c.D *= 1 - .6 * np.exp(-(((c.x - x) ** 2 + (c.y - 7.5) ** 2) / 1.2) ** 2)
    for x in (88, 170, 214, 300, 342): m = c.rect(x - 3.4, -2, x + 3.4, 17, .8); c.layer(m, LEAD, 1.5, tint=0, shadow=.6); c.hem(m, 1, .6); c.seam([(x - 2.2, 0), (x - 2.2, 15)], .3, .3, True, 0); c.seam([(x + 2.2, 0), (x + 2.2, 15)], .3, .3, True, 0)
    B.done(grain=.12, dirt=.14, wear=1.0, sun=.18)
    G = P['guard'] = Piece('g', 0, 92, 256, 45, K6, 20, True, 1.9); c = G.c; leather(c, LEAD); c.H += 1.2 * np.sin(np.pi * np.clip(c.y / 45, 0, 1)) ** .4; c.ripple(.4, 2, 5)
    for a, b in ((-2, 5), (40, 48)): m = c.rect(-9, a, 265, b); c.layer(m, LEA, 1.6, tint=0, shadow=.55); c.hem(m, 1.5, .9); c.seam([(-2, (a + b) / 2 + (1.4 if a < 0 else -1.2)), (258, (a + b) / 2 + (1.4 if a < 0 else -1.2))], .4, .4, True, 0)
    for y in (12, 28): m = c.rect(-9, y, 265, y + 5.6); c.layer(m, LEA, 1.4, tint=0, shadow=.6); c.hem(m, 1, .5); c.seam([(-2, y + 1.2), (258, y + 1.2)], .25, .3, True, 0); c.seam([(-2, y + 4.4), (258, y + 4.4)], .25, .3, True, 0); buckle2d(c, 96, y + 2.8, 10, 8.6); buckle2d(c, 224, y + 2.8, 10, 8.6)
    zx = np.abs((c.y / 3.1) % 1 - .5) * 2; m = c.rect(156, 5, 164, 40); c.layer(m, '#2c221b', -.4, tint=0); c.layer(m * c.rect(158, 5, 162, 40) * sstep(.45, .6, zx), WRAP, .7, tint=0)                         # lacing on the inside
    G.done(grain=.12, dirt=.16, wear=1.0, sun=.18)
    Q = P['plate'] = Piece('g', 1384, 92, 38, 32, 10, 21, smooth=1.3); c = Q.c; c.layer(np.ones_like(c.H), GREY, 0)
    for i in range(4): a = i * 8; m = c.rect(-2, a - .6, 40, a + 8.4, .5); c.layer(m, '#cbcbcb', .9, shadow=.65, keep=.2); f = np.clip((c.y - a) / 8, 0, 1); c.H += 1.6 * np.sin(np.pi * f) ** .5 * (c.y >= a) * (c.y < a + 8)
    [rivet2d(c, x, 4 + 8 * i, 1.35) for x in (4, 34) for i in range(4)]; c.H += .05 * c.noise(.5, 3); Q.done(rough=.50, dirt=.16, wear=1.0)
    H = P['plate2'] = Piece('g', 1384, 420, 42, 17, 12, 12, smooth=1.2); c = H.c; c.layer(np.ones_like(c.H), '#a6a8a8', 0, tint=0, metal=1); m = c.rect(1.6, 1.6, 40.4, 15.4, 2.4); c.layer(m, '#b4b6b5', .7, tint=0, metal=1); c.hem(1 - m, 1, .6); [rivet2d(c, x, y, 1.1, '#cbcac4') for x in (4, 38) for y in (4, 13)]; H.done(dirt=.12, wear=.8)
    pocket = P['pocket']; pocket('pouch', 1384 + 392, 92 + 0, 14, 21, 9, LEA, 0, 1, True, 'g'); pocket('pack', 0, 400, 35, 21, 10, LEA, 0, 2, True, 'g'); pocket('thigh', 640, 400, 26, 32, 11, LEAD, 0, 2, True, 'g')
    S = P['tstrap'] = Piece('g', 0, 344, 256, 8, K6, 14, True, 1.0); c = S.c; leather(c, LEA); c.H += .8 * np.sin(np.pi * np.clip(c.y / 8, 0, 1)) ** .5; [c.seam([(-2, y), (258, y)], .4, .4, True, 0) for y in (1.6, 6.4)]; buckle2d(c, 98, 4, 9, 7.6); S.done(grain=.12, wear=.8)
    M_ = P['metal'] = Piece('g', 1384, 660, 20, 20, 8, 15, smooth=1); c = M_.c; c.layer(np.ones_like(c.H), MET, 0, tint=0, metal=1); c.H += .06 * c.noise(.6, 1.5); M_.done(dirt=.1)
def paint_feet():
    B = P['boot'] = Piece('f', 0, 0, 256, 70, 8, 18, True, 1.7); c = B.c; c.layer(np.ones_like(c.H), DARK, 0, tint=0); r = np.random.default_rng(8); st = 7.4; ph = c.x / 256 * 2 * np.pi; Hh = c.H.copy(); sh = np.ones_like(c.H); tone = np.ones_like(c.H); m = c.rect(-9, -3, 265, 45)
    for i in range(-1, 6):                                   # overlapping bandage: each turn lies on the one above
        top = i * st + 2.1 * np.sin(ph + r.uniform(0, 6)) + .6 * np.sin(2 * ph + r.uniform(0, 6)); q = sstep(-.14, .14, c.y - top); f = np.clip((c.y - top) / (st * 1.6), 0, 1); h = 2.0 * np.sin(np.clip(f * 1.05 + .13, 0, 1) * np.pi) ** .55 + .18 * i; e = np.exp(-((c.y - top + 1.2) / 1.5) ** 2) * (c.y < top); sh *= 1 - .68 * e; Hh = lerp(Hh, h, q); sh = lerp(sh, 1, q); tone = lerp(tone, r.uniform(.88, 1.05), q); hd = np.abs(c.y - top - 1.0); Hh -= .35 * np.exp(-(hd / .3) ** 2) * q; Hh += .25 * q * np.exp(-((c.y - top - .4) / .5) ** 2)
    fr = c.noise(5, .22) * .10; c.layer(m, WRAP, .8, tint=1); c.H = lerp(c.H, c.H + Hh * 1.1 + .35 * c.noise(1.0, 4) + fr, m); c.D *= lerp(1, sh, m); c.C = lerp(c.C, c.C * tone[..., None], m[..., None])
    for i in range(7): x = r.uniform(0, 256); y = r.uniform(2, 38); c.fold((x, y), (x + r.uniform(10, 26), y + r.uniform(-3, 3)), w=1.2, amp=.7, mask=m)
    s = c.rect(-9, 42, 265, 74); c.layer(s, '#312f31', 2.2, tint=0, shadow=.6); c.hem(c.rect(-9, 42, 265, 47), 1.4, 1.0); c.H += .22 * c.noise(2, 4) * s; c.seam([(-2, 48.6), (258, 48.6)], .5, .5, True, 1.4, True); c.seam([(224, 43), (224, 72)], .8, .55, True, 1.5, True)
    k = c.poly([(-9, 51.5), (265, 51.5), (265, 58), (-9, 58)]); c.layer(k, '#242225', 1.5, tint=0, shadow=.6); c.hem(k, 1, .6); c.seam([(-2, 52.9), (258, 52.9)], .3, .35, True, 0); c.seam([(-2, 56.6), (258, 56.6)], .3, .35, True, 0); buckle2d(c, 30, 54.8, 10, 9); toe = c.rect(71, 58.5, 121, 72, 4); c.hem(1 - toe, 1.8, 1.2); c.D *= lerp(1, .5, toe); B.done(weave=.04, grain=.10, dirt=.42)
    S = P['sole'] = Piece('f', 0, 566, 256, 8, 8, 19, True, .9); c = S.c; c.layer(np.ones_like(c.H), '#3b3431', 0, tint=0); c.H += .4 * c.noise(.5, 3); c.seam([(-2, 2.2), (258, 2.2)], .6, .5, True, 0); c.seam([(-2, 4), (258, 4)], .9, .4, False); c.H -= 1.4 * (np.abs((c.x / 4.6) % 1 - .5) < .17) * (c.y > 5.2); S.done(rough=.82, dirt=.5)
    H = P['band'] = Piece('f', 0, 644, 250, 14, 8, 15, True, 1.4); c = H.c; c.layer(np.ones_like(c.H), GREY, 0); c.H += 1.3 * np.sin(np.pi * np.clip(c.y / 14, 0, 1)) ** .6; c.ripple(1.0, 1.2, 12); r2 = np.random.default_rng(2); [c.fold((x := r2.uniform(0, 250), r2.uniform(3, 11)), (x + r2.uniform(18, 40), r2.uniform(3, 11)), w=1.3, amp=.8) for _ in range(12)]; [c.seam([(-2, y), (252, y)], .45, .4, True, 0) for y in (1.8, 12.2)]; H.done(weave=.05, dirt=.1)
    T = P['tail'] = Piece('f', 0, 768, 11, 46, 5.4, 16, smooth=1.4); c = T.c; c.layer(np.ones_like(c.H), GREY, 0); c.ripple(1.3, 12, 1.7); c.ripple(.4, 3, 1); c.seam([(1.3, 0), (1.3, 46)], .4, .35, True, 0); c.seam([(9.7, 0), (9.7, 46)], .4, .35, True, 0); T.done(weave=.05, dirt=.35)
    N = P['knot'] = Piece('f', 80, 768, 12, 11, 8, 17, smooth=1.2); c = N.c; c.layer(np.ones_like(c.H), GREY, 0); c.ripple(1.6, 1.2, 4); N.done(weave=.05, dirt=.1)

# ================= mesh
rot_x = lambda d: (lambda a: np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]))(np.radians(d)); rot_y = lambda d: (lambda a: np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]))(np.radians(d)); rot_z = lambda d: (lambda a: np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]))(np.radians(d))
def skin(M, p, a, b, ts, ys, top, base, gain=1., lo=.015, tuck=(0, 0), skip=None, mod=None, flip=False, arc=0, mid=0):
    """sleeve-like sheet round a box limb: ts studs along the outline, ys heights; base(t, y) + painted relief; tuck: extra rows that fold back to the body at top / bottom"""
    G, V = [], []; ts = np.asarray(ts, float); tu = ts - ts[0]; rows = [(y, 1.) for y in ys]
    if arc: f = np.linspace(ts[0], ts[-1], 2000); X, Z = outline(f, a, b, np.full(2000, arc)); L = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(Z)))]; tu = np.interp(ts, f, L) / L[-1] * (ts[-1] - ts[0])
    if tuck[0]: rows = [(ys[0] - .004, tuck[0])] + rows
    if tuck[1]: rows = rows + [(ys[-1] + .006, tuck[1])]
    for j, (y, f) in enumerate(rows):
        o = np.maximum(base(ts, y) + gain * (p.rel(tu * U, (top - y) * U) - mid), lo); o = o if f == 1 else np.full_like(o, .004); x, z = outline(ts, a, b, o); q = np.stack([x, 0 * x + y, z], 1); G.append(mod(q, y, ts) if mod else q); V.append(p.uv(0, (top - y) * U)[1])
    M.grid(G, p.uv(tu * U, 0)[0], V, skip=skip, flip=flip); return np.array(G)
def pillow(M, p, c, size, rot=np.eye(3), n=(5, 4), gain=1., edge=.72, bend=0., back=False):
    """soft pad: rounded rim, full middle; front looks along its local -z"""
    w, h, d = size; f = lambda k: np.r_[0, .025, np.linspace(.14, .86, max(1, k - 2)), .975, 1.]; g = lambda u: np.interp(u, [0, .025, .14, .5, .86, .975, 1], [0, edge, .95, 1, .95, edge, 0]); u, v = f(n[0]), f(n[1]); A, B = np.meshgrid(u, v); D = d * np.minimum(g(A), g(B)) * (.9 + .1 * np.sin(np.pi * A) * np.sin(np.pi * B)); D = D + gain * p.rel(A * p.w, B * p.h) * (D > .5 * d) * .8
    Q = np.stack([(.5 - A) * w, (.5 - B) * h, -D + bend * ((A - .5) * 2) ** 2], -1) @ np.asarray(rot).T + c; eu, ev = min(.36, .9 * d / w), min(.36, .9 * d / h); m_ = lambda q, e: np.where(q <= 0, .025 + e, np.where(q >= 1, .975 - e, q)); X, Y = p.uv(m_(A, eu) * p.w, m_(B, ev) * p.h); M.grid(Q, X, Y)
def rod(M, p, a, b, r, n=8, half=None, bulge=0., rows=2):
    a, b = A3(*a), A3(*b); ax = (b - a) / np.linalg.norm(b - a); up = A3(0, 0, -1) if half is None else A3(*half); up = up - ax * (up @ ax); up /= np.linalg.norm(up); sd = np.cross(ax, up); an = np.linspace(-np.pi * .56, np.pi * .56, n + 1) if half is not None else np.linspace(0, 2 * np.pi, n + 1); O = np.cos(an)[:, None] * up + np.sin(an)[:, None] * sd; s = np.linspace(0, 1, rows + 1); G = [a + (b - a) * q + O * r * (1 + bulge * np.sin(np.pi * q)) for q in s]; G = [a + ax * .012 + O * r * .72] + G[:1] + G[1:-1] + G[-1:] + [b - ax * .012 + O * r * .72]; G[0] = a - ax * .010 + O * r * .72; G[-1] = b + ax * .010 + O * r * .72; q = np.r_[0, .04, s[1:-1], .96, 1]; X, _ = p.uv(np.linspace(0, p.w, n + 1), 0); M.grid(G, X, p.uv(0, q * p.h)[1], flip=True)
    for g, e, fl in ((G[0], a - ax * .010, False), (G[-1], b + ax * .010, True)): m = len(g); W = np.vstack([g, e[None]]); X, Y = p.uv(p.w * .5 + np.r_[np.cos(an), 0] * p.w * .3, (p.h * .08 if not fl else p.h * .92) + np.r_[np.sin(an), 0] * p.h * .05); M.add(W, np.stack([X, Y], 1), [((i, i + 1, m) if not fl else (i + 1, i, m)) for i in range(m - 1)])
def frame(M, p, c, w, h, t, d, rot=np.eye(3)):
    """buckle: a rounded metal rectangle with an open middle"""
    s = lambda a, b, z: np.array([(a, b, z), (-a, b, z), (-a, -b, z), (a, -b, z), (a, b, z)]); L = [s(w / 2, h / 2, 0), s(w / 2, h / 2, -d * .7), s(w / 2 - t * .3, h / 2 - t * .3, -d), s(w / 2 - t * .7, h / 2 - t * .7, -d), s(w / 2 - t, h / 2 - t, -d * .6), s(w / 2 - t, h / 2 - t, 0)]; X, Y = p.uv(np.linspace(1, p.w - 1, 5), 0); M.grid([l @ np.asarray(rot).T + c for l in L], X, p.uv(0, np.linspace(1, 14, 6))[1])
def dome(M, p, c, r, h, nrm):
    n = A3(*nrm); n = n / np.linalg.norm(n); u = np.cross(n, [0, 1, 0]); u /= np.linalg.norm(u); w = np.cross(n, u); an = np.linspace(0, 2 * np.pi, 7)[:-1]; O = np.cos(an)[:, None] * u + np.sin(an)[:, None] * w; V = np.vstack([c + O * r, c + O * r * .62 + n * h * .8, (c + n * h)[None]]); X, Y = p.uv(10 + np.r_[np.cos(an) * 4, np.cos(an) * 2.5, 0], 10 + np.r_[np.sin(an) * 4, np.sin(an) * 2.5, 0]); F = []
    for i in range(6): j = (i + 1) % 6; F += [(i, j, 6 + j), (i, 6 + j, 6 + i), (6 + i, 6 + j, 12)]
    F = np.array(F); g = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); F = F if (g @ n).sum() > 0 else F[:, ::-1]; M.add(V, np.stack([X, Y], 1), F)
side6 = lambda t: (t % 6 < 1) | ((t % 6 > 3) & (t % 6 < 4))
def pocketed(M, n, c, size, rot, bend=0., nb=(5, 4)):
    w, h, d = size; r = np.asarray(rot); f = P[n + 'f']; fh = h * f.h / P[n].h; pillow(M, P[n], c, size, r, nb, bend=bend); pillow(M, f, c + r @ A3(0, h / 2 - fh / 2 + .02, -d * .62), (w * 1.06, fh, d * .60), r @ rot_x(-4), (nb[0], 3), edge=.6, bend=bend)
def vest():
    M = Mesh('Vest', 'Torso'); p = P['vest']; T = np.array([.02, .5, .97, 1.03, 1.14, 1.36, 1.62, 1.88, 2.06, 2.16, 2.42, 2.68, 2.88, 2.97, 3.03, 3.5, 3.97, 4.03, 4.14, 4.30, 4.36, 4.75, 5.25, 5.64, 5.70, 5.86, 5.97, 6.02]); vt = 1.02
    def base(t, y):
        q = t % 6; fr = np.sin(np.pi * np.clip(q - 1, 0, 2) / 2); bk = np.sin(np.pi * np.clip(q - 4, 0, 2) / 2); b = np.where(side6(t), .062, np.where(q < 3.5, .066 + .046 * fr ** .5, .064 + .034 * bk ** .5)); v = (1.02 - np.mean(y)) * 64; e = np.array([-4, 27, 43.5, 60, 76.5, 93, 110.]); k = int(np.clip(np.searchsorted(e, v, 'right') - 1, 0, 5)); u = np.clip((v - e[k]) / (e[k + 1] - e[k]), 0, 1); roll = .074 * np.sin(np.pi * u) ** .6; pan = (t > 4.30) & (t < 5.70) & (v > 13) & (v < 91); o = b + np.where(pan, .050, roll)
        return np.where(v < 4, b, o) if v < 108 else np.full_like(o, .070)
    ys = [vt - y / U for y in (0, 4.6, 6, 13, 21, 27, 31, 35, 40, 43.5, 47.5, 52, 56, 60, 64, 68, 72.5, 76.5, 80.5, 84.5, 89, 93, 97, 103, 108, 110, 114, 117)]
    def mod(Q, y, t):
        f = Q[:, 2] < 0; lim = np.where(f, .985, .985); n = np.abs(Q[:, 0]) < .42; Q[n, 1] = np.minimum(Q[n, 1], lim[n]); return Q
    skin(M, p, 1, .5, T, ys, vt, base, .28, .03, (1, 1), mid=float(np.median(p.S)) / U, skip=lambda j, i: ([9] + ys)[j] > vt - 31 / U + .001 and side6(T[i]) and side6(T[i + 1]), mod=mod)
    s = P['strap']
    for q in (1, -1):
        X = np.array([.385, .40, .47, .60, .72, 0.87, 1.06, 1.15, 1.165]) * q; Z = np.array([-.615, -.56, -.44, -.2, .05, .28, .44, .555, .60]); E = np.interp(np.abs(X), [.385, .40, .47, 1.06, 1.15, 1.165], [0, .070, .128, .132, .095, .012]); B = np.interp(Z, [-.615, -.56, -.44, .44, .555, .60], [.985, 1.008, 1.018, 1.018, 1.008, .985]); u = (np.abs(X) - .385) / .780 * 38; v = (Z + .615) / 1.215 * 74
        G = np.zeros((9, 9, 3)); G[..., 0] = X[:, None]; G[..., 2] = Z[None]; G[..., 1] = B[None] + E[:, None] + .8 * s.rel(v[None] * np.ones((9, 1)), u[:, None] * np.ones((1, 9))) * (E[:, None] > .01); G[:, 0, 1] = G[:, -1, 1] = .965; G[:, 0, 2], G[:, -1, 2] = -.600, .578; a, b = s.uv(v, u); M.grid(G, a, b, flip=q > 0)
    n = 25; ph = np.radians(np.linspace(-163, 163, n)); f = lambda a: (1 - np.cos(a)) / 2; top = lambda a: 1.42 - .235 * f(a) ** 1.6; el = lambda a, rx, rz, y: np.stack([np.sin(a) * rx, y + 0 * a, np.cos(a) * rz], 1); c, ci = P['collar'], P['collarin']; cu = np.linspace(2, 254, n); G, vv = [], [0, 4.6, 7, 11, 15, 19, 23, 27]
    for y in vv: q = y / 27; r = c.rel(cu, np.full(n, y)); G.append(el(ph, .722 - .155 * q ** .9 + r * .8, .682 - .165 * q ** .9 + r * .8, lerp(top(ph), .985, q)))
    M.grid(G, c.uv(cu, 0)[0], c.uv(0, np.array(vv))[1]); lip = el(ph, .700, .660, top(ph) + .016); inn = [el(ph, .676, .636, top(ph) - .004), el(ph, .625, .585, (top(ph) + .985) / 2), el(ph, .52, .47, .985)]; M.grid([G[0], lip, inn[0]], c.uv(cu, 0)[0], c.uv(0, np.array([0, 1.8, 3.6]))[1], flip=True); M.grid(inn, ci.uv(cu, 0)[0], ci.uv(0, np.array([1, 10, 19]))[1], flip=True)
    for a in (0, -1): e = [G[j][a] for j in (0, 3, 5, 7)]; i = [lip[a], inn[1][a], inn[1][a] * [.98, .97, .98], inn[2][a]]; M.grid([np.stack([x, y]) for x, y in zip(e, i)], c.uv(np.array([2., 6.]) if a == 0 else np.array([254., 250.]), 0)[0], c.uv(0, np.array([2, 10, 18, 26]))[1], flip=a == 0)
    for i, x in enumerate((-.30, -.47, -.64)): z = -.5 - .205 + .014 * i; rod(M, P['tube'], (x, .60, z), (x, .235, z - .004), .086, 6, (0, 0, -1), rows=1)
    pocketed(M, 'chest', A3(.50, .415, -.625), (.55, .39, .180), rot_y(-4))
    for q in (1, -1): pocketed(M, 'lowp', A3(q * .56, -.35, -.625), (.65, .43, .225), rot_z(q * 4) @ rot_y(-4 * q))
    for y in (.65, .21, -.23): x = -np.interp((vt - y) * U, [30, 60], [3, 9]) / U; rod(M, P['wood'], (x + .125, y, -.735), (x - .125, y + .01, -.735), .042, 6, None, .25, 2); rod(M, P['wood'], (x + .20, y - .004, -.705), (x - .02, y, -.725), .014, 4, None, 0, 1)
    return M.finish(52)
def belt():
    M = Mesh('Belt', 'Torso'); p = P['belt']; T = np.array([.02, .5, .96, 1.03, 1.25, 1.45, 1.75, 2.0, 2.25, 2.55, 2.85, 2.95, 3.01, 3.5, 3.97, 4.03, 4.25, 4.6, 5.0, 5.4, 5.75, 5.96, 6.02]); q = lambda t, y: np.where(side6(t), .050, .138 + .044 * np.sin(np.pi * ((t % 6) - np.where(t % 6 < 3, 1, 4)) / 2).clip(0) ** .5); vt = -.735
    skin(M, p, 1, .5, T, [vt - y / U for y in (0.2, 2.4, 7.5, 12.6, 14.8)], vt, q, 1., .03, (1, 1)); m = P['metal']; frame(M, m, A3(0, -.862, -.735), .33, .28, .052, .055); rod(M, m, (.015, -.735, -.768), (.015, -.985, -.768), .014, 4, None, 0, 1)
    pocketed(M, 'pack', A3(.44, -.86, .622), (.56, .35, .19), rot_y(180)); pocketed(M, 'pouch', A3(.70, -.875, -.622), (.29, .30, .135), rot_y(-3), nb=(4, 4)); return M.finish(55)
LT = np.array([.02, .16, .38, .62, .84, .97, 1.03, 1.16, 1.38, 1.62, 1.84, 1.97, 2.03, 2.25, 2.5, 2.75, 2.97, 3.03, 3.16, 3.38, 3.62, 3.84, 3.97, 4.02])
def rnd(t, o, inner=None):
    """rounder than the box: fuller in the middle of each side, less at the edges"""
    e = np.abs((t % 1) - .5) * 2; r = o * (1.06 - .34 * e ** 3); return r if inner is None else np.where((t % 4 > 2) & (t % 4 < 3), r * inner, r)
def sleeve():
    M = Mesh('Sleeve', 'Arm'); p = P['sleeve']; t0 = 1.0; b = lambda t, y: rnd(t, np.interp(y, [-.19, -.10, .05, .35, .75, .93, 1.0], [.030, .082, .078, .046, .036, .032, .018]), .45); ys = [t0 - y / U for y in (.6, 5, 9, 17, 25, 33, 40, 47, 54, 62, 69, 75.5)]; G = skin(M, p, .5, .5, LT, ys, t0, b, .60, .014, (0, 1), arc=.04, mid=float(np.median(p.S)) / U)
    ring = G[0]; cap = [ring, ring * [.93, 1, .93] + [0, .022, 0], ring * [.62, 1, .62] + [0, .034, 0], ring * [0.02, 1, 0.02] + [0, .036, 0]]; M.grid(cap[::-1], p.uv(LT * U, 0)[0], p.uv(0, np.array([24, 14, 5, .6]))[1]); return M.finish(70)
def legs():
    M = Mesh('Trouser', 'Leg'); g_ = P['leg']; K_ = .81; p = type('q', (), dict(w=g_.w, h=g_.h, S=g_.S, rel=lambda s, x, y: g_.rel(x, y / K_), uv=lambda s, x, y: g_.uv(x, y / K_)))(); t0 = 1.0; b = lambda t, y: rnd(t, np.interp(y, [-.061, .010, .100, .200, .433, .757, 1.0], [.088, .104, .088, .044, .034, .032, .018]), .5); ys = [t0 - y * K_ / U for y in (.6, 10, 21, 30, 37, 44, 51, 59, 66, 73, 79, 83.5)]; skin(M, p, .5, .5, LT, ys, t0, b, .60, .012, (1, 1), arc=.045, mid=float(np.median(p.S)) / U); return M.finish(70)
def torso():
    M = Mesh('ShirtBody', 'Torso'); p = P['shirt']; T = np.array([.02, .5, .97, 1.03, 1.3, 1.6, 1.9, 2.1, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.7, 5.0, 5.3, 5.65, 5.97, 6.02]); skin(M, p, 1, .5, T, [1 - y / U for y in (.5, 12, 30, 50, 72, 95, 112, 119, 127.4)], 1.0, lambda t, y: 0 * t + .010, .45, .010, (1, 1)); return M.finish(70)
def boots():
    M = Mesh('Boots', 'Leg'); p = P['boot']; t0 = .085; b = lambda t, y: rnd(t, .012, .6); py = [0, 4.5, 8.5, 13.5, 17, 22, 26, 31, 36, 42, 43.2, 51, 52.6, 57, 58.6, 64, 69.5]; ys = [t0 - y / U for y in py]; toe = lambda j, i: py[j] >= 58.5 and 1.12 < (LT[i] + LT[i + 1]) / 2 < 1.9; skin(M, p, .5, .5, LT, ys, t0, lambda t, y: b(t, y) - .020 * float(np.mean(y) > -.02), 1.45, .008, (1, 0), skip=toe)
    S_ = LT[[0, 2, 3, 5, 6, 8, 10, 11, 12, 14, 16, 17, 19, 21, 22, 23]]
    for y0, y1, o in ((42.2, 47.2, .085), (50.6, 57.4, .098)): skin(M, p, .5, .5, S_, [t0 - y / U for y in (y0, y0 + .8, y1 - .8, y1)], t0, lambda t, y, o=o: rnd(t, o, .7), .5, .03, (1, 1))
    frame(M, P['metal'], A3(.605, t0 - 54.8 / U, .02), .19, .15, .034, .035, rot_y(-90))
    s = P['sole']; so = lambda t, o: rnd(t, o, .55) + np.where((t % 4 > 1) & (t % 4 < 2), .135 * np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)) ** .4, 0) * (o > .02); G = []
    for y, o in ((-.884, .008), (-.890, .100), (-.904, .116), (-.950, .108), (-.957, .090), (-.992, .094), (-.997, .070)): x, z = outline(LT, .5, .5, so(LT, o)); G.append(np.stack([x, 0 * x + y, z], 1))
    M.grid(G, s.uv(LT * U, 0)[0], s.uv(0, np.array([0, .8, 2.2, 3.9, 4.4, 6.8, 7.8]))[1]); e = G[-1][:-1]; n = len(e); X, Y = s.uv(np.r_[LT[:-1] * U, 100], np.r_[np.full(n, 7.4), 7.9]); M.add(np.vstack([e, [[0, -.997, 0]]]), np.stack([X, Y], 1), [((i + 1) % n, i, n) for i in range(n)]); m = P['metal']; return M.finish(52)
def guard():
    M = Mesh('ArmGuard', 'Arm'); p = P['guard']; t0 = -.085; b = lambda t, y: rnd(t, .034, .55); ys = [t0 - y / U for y in (.3, 2.4, 5.6, 11.6, 12.8, 17.4, 22, 27.6, 28.8, 33.4, 39.4, 41, 44.7)]; skin(M, p, .5, .5, LT[[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 21, 22, 23]], ys, t0, b, 1., .02, (1, 1), arc=.05)
    pl = P['plate']; r = rot_y(-90)
    for i in range(4): q = type('q', (), dict(w=38, h=8, rel=lambda s, x, y, i=i: pl.rel(x, y + 8 * i) * .2, uv=lambda s, x, y, i=i: pl.uv(x, y + 8 * i)))(); pillow(M, q, A3(.578, -.245 - i * .128, 0), (.66 - .012 * i, .150, .100), r @ rot_x(-4), (4, 3), .4, .7, bend=.016)
    m = P['metal']; [dome(M, m, A3(.632, -.245 - i * .128, z), .024, .018, (1, 0, 0)) for i in (0, 3) for z in (-.245, .245)]; return M.finish(52)
def headband(r=.622):
    M = Mesh('Headband', 'Head'); p = P['band']; n = 27; a = np.linspace(0, 2 * np.pi, n); x = a / 2 / np.pi * 250; C = lambda rr, y: np.stack([np.sin(a) * rr, 0 * a + y, np.cos(a) * (rr + .15 * np.clip(np.cos(a), 0, 1) ** 1.2)], 1); G = [C(r - .03, .108)]; vv = [0, 1.8, 5, 9, 12.2, 14]; ys = [.112, .092, .035, -.035, -.092, -.112]
    for y, v in zip(ys, vv): G.append(C(r + .010 + (0 if v in (0, 14) else p.rel(x, np.full(n, v)) * .9), y))
    G.append(C(r - .03, -.108)); M.grid(G, p.uv(x, 0)[0], p.uv(0, np.array([0] + vv + [14]))[1]); h = P['plate2']; q = np.radians(np.array([-30, -29.2, -24, -12, 0, 12, 24, 29.2, 30])); d = np.array([.010, .052, .064, .066, .066, .066, .064, .052, .010]); W = []; yy = [.132, .126, .108, 0, -.108, -.126, -.132]; e = [-.05, -.012, 0, .003, 0, -.012, -.05]
    for y, k in zip(yy, e): W.append(np.stack([-np.sin(q) * -1 * (r + d + k), 0 * q + y, -np.cos(q) * (r + d + k)], 1))
    X, _ = h.uv(np.linspace(0, 42, 9), 0); M.grid(W, X[::-1], h.uv(0, np.array([0, .7, 2, 8.5, 15, 16.3, 17]))[1], flip=True); m = P['metal']; [dome(M, m, A3(np.sin(s) * (r + .064), y, -np.cos(s) * (r + .064)), .022, .016, (np.sin(s), 0, -np.cos(s))) for s in np.radians([-24.5, 24.5]) for y in (.075, -.075)]
    pillow(M, P['knot'], A3(0, 0, r + .15), (.21, .20, .13), rot_y(180), (4, 4), 1.); t = P['tail']
    for s, L, w in ((1, 1.04, .20), (-1, .84, .19)):          # two soft cloth strips: over the hair, then straight down with a slow wave
        k = 11; q = np.linspace(0, 1, k); y = -.02 - L * q; x = s * (.03 + .115 * np.sin(np.pi / 2 * np.clip(q * 1.8, 0, 1)) + .018 * np.sin(q * 6 + s)); z = r + .215 + .02 * sstep(0, .42, q) + .022 * np.sin(q * 7.5 + s) - .03 * q; W_ = w * np.interp(q, [0, .12, .3, 1], [.50, .82, 1., 1.04]); G = []
        for u in (-.5, -.25, 0, .25, .5): G.append(np.stack([x + u * W_, y - .035 * s * u * (q > .95), z + .024 * np.cos(u * np.pi) * (1 - .4 * q) + .020 * u * s * np.sin(q * 5)], 1))
        G = np.stack(G, 1); X, Y = t.uv(np.array([.2, 2.8, 5.5, 8.2, 10.8]), 0)[0], t.uv(0, .5 + q * 45)[1]; M.grid(G, X, Y, flip=True); M.grid(G - [0, 0, .022], X, Y)
        for a, fl in ((0, True), (4, False)): e = G[:, a]; M.grid(np.stack([e, e - [0, 0, .022]], 1), X[[a, a]], Y, flip=not fl)
        M.grid(np.stack([G[-1], G[-1] - [0, 0, .022]]), X, Y[[-1, -1]])
    return M.finish(60)
def thigh():
    M = Mesh('ThighPouch', 'Right Leg'); p = P['tstrap']; T = LT[[0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 16, 17, 19, 20, 22, 23]]
    for y0 in (.625, .335): skin(M, p, .5, .5, T, [y0 - y / U for y in (.3, 1.6, 6.4, 7.7)], y0, lambda t, y: rnd(t, .104 if y > .45 else .136, .30), .8, .05, (1, 1), arc=.10)
    pocketed(M, 'thigh', A3(.585, .40, 0), (.47, .59, .175), rot_y(-90)); return M.finish(55)
BUILD = dict(Vest=(vest, 'v'), Belt=(belt, 'g'), Sleeve=(sleeve, 'c'), Trouser=(legs, 'c'), ShirtBody=(torso, 'c'), Boots=(boots, 'f'), ArmGuard=(guard, 'g'), Headband=(headband, 'f'), ThighPouch=(thigh, 'g')); TWICE = ('Sleeve', 'Trouser', 'Boots', 'ArmGuard')
# plate2 (headband metal) sits in g: the headband gets its own small copy in f, see paint_all
TINT = dict(Vest='#7c8a63', Belt='#ffffff', Sleeve='#60645f', Trouser='#646a68', ShirtBody='#60645f', Boots='#d9cdb0', ArmGuard='#66724f', Headband='#4d5a4a', ThighPouch='#ffffff')
def paint_all(which):
    for k, (w, h) in SETS.items(): PAINT[k] = k in which; ST[k] = Set(k, w, h); None if PAINT[k] else ST[k].load()
    paint_vest(); paint_cloth(); paint_gear(); paint_feet(); PAINT_F = PAINT['f']
    H = P['plate2'] = Piece('f', 210, 768, 42, 17, 11, 12, smooth=1.2); c = H.c; c.layer(np.ones_like(c.H), '#a6a8a8', 0, tint=0, metal=1); m = c.rect(1.6, 1.6, 40.4, 15.4, 2.4); c.layer(m, '#b4b6b5', .7, tint=0, metal=1); c.hem(1 - m, 1, .6); H.done(dirt=.12, wear=.8)
    Q = Piece('f', 690, 768, 20, 20, 8, 15, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), MET, 0, tint=0, metal=1); Q.done(dirt=.1); P['metal_f'] = Q
    for k in which: ST[k].save() if SC == 1 else None
def build():
    out = {}
    for n, (f, s) in BUILD.items():
        if n in ('Headband', 'Boots'): g = P['metal']; P['metal'] = P['metal_f']; out[n] = f(); P['metal'] = g
        else: out[n] = f()
    return out
def dress(ms, names=None):
    out = []
    for n in names or BUILD:
        m = ms[n]; tx = np.dstack([ST[BUILD[n][1]].view(TINT[n]), np.ones(ST[BUILD[n][1]].T.shape)]); v, N, uv, f, _, l = m.preview(tx); T = lambda d: (v @ rot_y(d).T, N @ rot_y(d).T)
        if l == 'Leg': out += [(v, N, uv, f, tx, 'Right Leg'), (*T(180 if n == 'Trouser' else 0), uv, f, tx, 'Left Leg')]
        elif l == 'Arm': out += [(v, N, uv, f, tx, 'Right Arm'), (*T(180), uv, f, tx, 'Left Arm')]
        else: out.append((v + ([0, .16, 0] if l == 'Head' else 0), N, uv, f, tx, l))
    return out
if __name__ == '__main__':
    which = [a for a in sys.argv[1:] if a in SETS] or ([] if 'geo' in sys.argv else list(SETS)); paint_all(which); ms = build(); n = {k: len(m.F) for k, m in ms.items()}; print(n, 'total', sum(v * (2 if k in TWICE else 1) for k, v in n.items()), flush=True)
    from preview import render, body, head_mesh; S, PT = (np.asarray(Image.open(f'{R}/templates/fighter_leaf_{q}.png').convert('RGBA')) for q in ('shirt', 'pants')); sk = A3(.80, .62, .49); q = body(S, PT, sk) + head_mesh(sk); t = dress(ms); im = Image.new('RGB', (4 * 520, 760 + 520))
    for i, a in enumerate((0, 35, 90, 180)): im.paste(render(q, yaw=a, pitch=5, size=(520, 760), tris=t), (i * 520, 0))
    for i, (a, pt, c, s) in enumerate(((20, 5, (0, .4, 0), 2.6), (-60, 0, (-1.4, -.2, 0), 2.0), (200, 5, (0, -.6, 0), 2.6), (25, 10, (0, -2.4, 0), 2.2))): im.paste(render(q, yaw=a, pitch=pt, size=(520, 520), center=c, span=s, tris=t), (i * 520, 760))
    im.save(R + ('/checks/hq.jpg' if SC == 1 else '/checks/hq_low.jpg'), quality=93)
    if 'glb' in sys.argv:
        for k in SETS:
            L = [m for x, m in ms.items() if BUILD[x][1] == k]; glb(L, f'{R}/models/hq_{k}.glb', atlas=np.array(SETS[k], float))
        import json; json.dump({x: dict(center=m.center.tolist(), size=(m.hi - m.lo).tolist(), limb=m.limb, set=BUILD[x][1], tris=len(m.F)) for x, m in ms.items()}, open(R + '/models/hq_parts.json', 'w'))
