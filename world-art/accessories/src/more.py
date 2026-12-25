# KuraiAccessories 2026-12-23: the second part of the pieces (sets b to h)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pieces import *
GO = lambda **k: M('metal', GOLD, 0, rust=.15, **k); PA = lambda c='#b7a988', **k: M('paper', c, 0, **k); WR = lambda t=1, **k: M('wrap', '#d2cdc3', t, **k)
def cap(p, lo, mat, off=.035, n=28, thick=.028, bump=None):
    """cloth over the whole skull, lower edge lo(angle)"""
    a = np.linspace(0, 360, n + 1)[:-1]; b = np.where(a > 180, a - 360, a); L = np.array([lo(q) for q in b]); top = .60 + off; rows = []
    for t in (0, .12, .34, .58, .80, .94, 1.): y = L * (1 - t) + top * t; r = headr(y, off) + (0 if bump is None else bump(b, t)) + .006 * np.sin(a * .21 + 6 * t); q = np.radians(a); rows.append(np.stack([np.sin(q) * r, y, -np.cos(q) * r], 1))
    rows.append(np.stack([np.sin(q) * .02, np.full(n, top + .018), -np.cos(q) * .02], 1)); p.sheet(np.array(rows), thick, mat, cc=True, out=(0, 0, 0))
def knot(p, c, out, mat, tails=(), r=.07, wd=.15, t=.022):
    B = basis(out); c = A3(*c); p.rbox(c + B[:, 2] * .03, (r * 1.7, r * 1.9, r * 1.3), mat, B, .03, 2, w=.9)
    for i, (dx, dy, dz) in enumerate(tails): tail(p, c + B[:, 2] * .03, c + B @ A3(dx, dy, dz), wd, mat, z=.03, seed=i + 3, rows=6, cols=4, t=t, side=B[:, 0], out=out, flare=1.2)
def headpatch(a0, a1, lo, hi, off, na=13, ny=5, bump=None):
    a = np.linspace(a0, a1, na); G = []
    for t in np.linspace(0, 1, ny): y = np.array([hi(q) * (1 - t) + lo(q) * t for q in a]); G.append(onhead(a, y, off + (bump(a, y) if bump else 0)))
    return np.array(G)
NOSE = lambda h=.085, s_=13, y0=-.12: (lambda a, y: h * np.exp(-(a / s_) ** 2) * np.exp(-((y - y0) / .13) ** 2))
def plate_(p, a0, y0, off=.06, wa=29, h=.115): G = headpatch(a0 - wa, a0 + wa, lambda q: y0 - h, lambda q: y0 + h, off, 7, 3); p.sheet(G, .035, ME(trim=.028), out=(0, 0, 0)); [p.rivet(onhead(a0 + s * (wa - 4.5), y0, off + .004), headnormal(a0 + s * (wa - 4.5)), .018) for s in (1, -1)]
# ================================================================ b: head and bands
def browguard():
    p = Piece('BrowGuard', 'Head', 1.15); hi = lambda q: .47 - .05 * sm(40, 95, abs(q)); lo = lambda q: .235 + .05 * math.exp(-(q / 8) ** 2) - .50 * sm(50, 68, abs(q)) + .10 * sm(80, 98, abs(q))
    p.sheet(headpatch(-98, 98, lo, hi, .035, 25, 5), .03, CT(stitch=0, fold=.4), out=(0, 0, 0)); p.sheet(headpatch(-92, 92, lambda q: lo(q) + .028, lambda q: hi(q) - .028, .066, 25, 5, lambda a, y: .02 * np.exp(-(a / 5) ** 2)), .03, ME(trim=.03), out=(0, 0, 0))
    for a, y in ((0, .42), (30, .40), (-30, .40), (70, .36), (-70, .36), (72, -.10), (-72, -.10)): p.rivet(onhead(a, y, .07), headnormal(a), .02)
    a = np.linspace(88, 272, 14); p.strap(onhead(a, np.full(14, .36), .03), np.stack([np.sin(np.radians(a)), 0 * a, -np.cos(np.radians(a))], 1), .15, .022, CT(stitch=0, fold=.5), closed=False, ends=False); knot(p, onhead(180, .36, .04), (0, 0, 1), CT(stitch=0, fold=.6), ((-.14, -.55, .10), (.10, -.42, .13))); return p
def hood():
    p = Piece('HoodUp', 'Head', .8); G = []; n = 23; ph = np.linspace(-62, 242, n); c, s = np.cos(np.radians(ph)), np.sin(np.radians(ph)); low = np.clip(-s, 0, 1)
    for i, (z, w, h, up, cl) in enumerate(((-.60, .50, .52, .03, .62), (-.67, .55, .58, .03, .58), (-.60, .64, .66, .03, .50), (-.36, .72, .74, .03, .26), (-.05, .76, .77, .04, .05), (.28, .77, .76, .04, 0), (.56, .68, .69, .03, 0), (.76, .50, .52, .0, 0), (.86, .24, .26, -.05, 0), (.88, .0, .03, -.08, 0))):
        x = np.sign(c) * np.abs(c) ** .85 * w * (1 - cl * low ** 1.5) * (1 + .10 * low * (i in (4, 5, 6))); y = np.where(s > 0, up + np.abs(s) ** .9 * h, up - low * (.66 if i < 7 else .66 * (.70, .40, .06)[i - 7])); wob = .010 * np.sin(ph * .13 + z * 9) * (i > 1)
        G.append(np.stack([x * (1 + wob), y + wob, z + .10 * low * (i < 3) - .06 * np.clip(s, 0, 1) * (i < 3)], 1))
    p.sheet(np.array(G), .035, CT(fold=1.5, dir=(1.1, 3.2), trim=.09), back=M('cloth', '#6f6f6f', 1, stitch=0), out=(0, 0, .05)); return p
def cowl():
    p = Piece('Cowl', 'Head', .95); lo = lambda q: .215 - .62 * sm(48, 78, abs(q)); m = CT(fold=1.2, dir=(1.4, 6)); cap(p, lo, m, .035)
    n = 30; a = np.linspace(0, 360, n + 1)[:-1]; b = np.minimum(a, 360 - a); top = np.interp(b, [0, 14, 45, 75, 180], [-.02, -.05, -.08, .02, .02]); rows = []
    for t in (0, .14, .35, .62, 1.): y = top * (1 - t) - .64 * t; r = np.maximum(headr(np.clip(y, -.59, .59), .055), .52) + .085 * np.exp(-(b / 15) ** 2) * np.exp(-((y + .13) / .12) ** 2); q = np.radians(a); rows.append(np.stack([np.sin(q) * r, y, -np.cos(q) * r], 1))
    p.sheet(np.array(rows), .028, m, cc=True); P, N = ringhead(.30, .062, 28); p.strap(P, N, .10, .022, CT(stitch=0, fold=.6)); knot(p, onhead(180, .30, .075), (0, 0, 1), CT(stitch=0, fold=.6), ((-.12, -.62, .06), (.12, -.50, .10))); return p
def bandcap():
    p = Piece('BandCap', 'Head', .95); cap(p, lambda q: .30 - .30 * sm(60, 150, abs(q)), CT(fold=1.3, dir=(3, 2.4)), .032); P, N = ringhead(0, .045, 28, lambda q: .40 - .20 * sm(50, 170, min(q, 360 - q))); p.strap(P, N, .19, .022, CT(stitch=1, fold=.5)); plate_(p, 0, .42, .085); knot(p, onhead(180, .20, .06), (0, 0, 1), CT(stitch=0, fold=.6), ((-.16, -.60, .08), (.10, -.48, .12))); return p
def bandtilt():
    p = Piece('BandTilt', 'Head', 1.1); y = lambda q: .335 - .085 * cos(rad(-q + 20)); P, N = ringhead(0, .025, 32, y); p.strap(P, N, .19, .022, CT(fold=.5)); plate_(p, -20, y(20), .055); knot(p, onhead(160, y(200), .05), headnormal(160), CT(stitch=0, fold=.6), ((-.12, -.62, .05), (.12, -.50, .10))); return p
def longtails():
    p = Piece('LongTails', 'Head', .9); c = CT(fold=1.0, dir=(4, 1.1)); knot(p, (0, .42, .70), (0, 0, 1), c, r=.08); tail(p, (-.03, .42, .76), (-.24, -1.05, .84), .17, c, seed=5, rows=11, cols=4, t=.022, flare=1.35); tail(p, (.04, .42, .78), (.20, -.80, .92), .17, c, seed=8, rows=10, cols=4, t=.022, flare=1.35); return p
def bandthigh():
    p = Piece('BandThigh', 'Left Leg', 1.0); P, N = ringrect(.645, .645, .13, .44); p.strap(P, N, .19, .024, CT(fold=.5)); p.rbox((-.05, .44, -.68), (.62, .22, .04), ME(trim=.028), basis((0, 0, -1)), .014, 1, skip=('z-',)); [p.rivet((-.05 + s * .27, .44, -.70), (0, 0, -1), .018) for s in (1, -1)]
    knot(p, (-.66, .44, .05), (-1, 0, 0), CT(stitch=0, fold=.6), ((-.12, -.46, .04), (.10, -.36, .06))); return p
def hairsticks():
    p = Piece('HairSticks', 'Head', 1.6); c = A3(0, .40, .74); lac = CT(stitch=0) and M('paint', '#c9c4bd', 1, chip=.25)
    for s in (1, -1):
        d = unit((s * .80, .52, .10)); a, b = c - d * .62, c + d * .70; p.tube([a, a + d * .3, b - d * .05, b], [.016, .026, .030, .024], lac, 6); p.ball(b + d * .03, .050, GO(), 8, 5); p.lathe([(.034, -.03), (.040, 0), (.034, .03)], GO(), b - d * .14, axis(d), 8)
        e = b - d * .14; p.tube([e, e + A3(s * .02, -.13, .02), e + A3(s * .02, -.24, .02)], .007, GO(), 4, caps=False); p.ball(e + A3(s * .02, -.27, .02), .032, lac, 7, 4)
    p.rbox(c + A3(0, 0, -.02), (.34, .20, .09), lac, b=.035, puff=.03); p.rbox(c + A3(0, 0, .035), (.20, .09, .03), GO(), b=.012, seg=1); return p
# ================================================================ c: small head and face pieces
def flowerpin():
    p = Piece('FlowerPin', 'Head', 1.7); a = 60; n = unit(headnormal(a) + A3(0, .25, 0)); c = onhead(a, .36, .17); B = basis(n); p.tube([c - n * .20, c], .014, GO(), 5); first = None
    def petal(c0, R_, L, w):
        G = []
        for t in np.linspace(0, 1, 5): hw = w * sin(pi * min(1, .16 + t * .80)) ** .7; G.append([c0 + R_ @ A3(x * hw, .035 + t * L, .035 * t + .05 * (t ** 2) - .045 * x * x) for x in (-1, -.4, .4, 1)])
        return np.array(G)
    for ring, (k, L, w, z) in enumerate(((6, .185, .085, 0), (5, .115, .060, .03))):
        for i in range(k):
            Q = B @ rz(360 / k * i + 18 * ring)
            if i == 0: q0 = Q; f = len(p.parts); p.sheet(petal(c + n * z, Q, L, w), .014, M('cloth', '#d9d2cf', 1, stitch=0, fold=.4, dir=(9, 1)), back=True, out=('d', n)); g = len(p.parts)
            else: [p.again(j, Q @ q0.T, c, about=c) for j in range(f, g)]
    p.ball(c + n * .055, .042, GO(), 8, 5)
    for x, L in ((-.05, .30), (.06, .22)):
        e = c + B @ A3(x, -.10, .0); p.tube([e, e + A3(0, -L, 0) + n * .02], .007, GO(), 4, caps=False); p.ball(e + A3(0, -L - .02, 0) + n * .02, .026, M('cloth', '#d9d2cf', 1, stitch=0), 6, 4); p.ball(e + A3(0, -L * .55, 0) + n * .01, .018, GO(), 6, 4)
    return p
def feather(p, a, d, n, L, w, mat):
    d = unit(d); s_ = unit(np.cross(d, n)); n = np.cross(s_, d); G = []
    for t in np.linspace(0, 1, 7): hw = w * (sin(pi * min(1., t * .9 + .06)) ** .6) * (1 - .35 * t); G.append([A3(*a) + d * L * t + s_ * x * hw + n * (.10 * t * t * L - .03 * abs(x)) for x in (-1, -.5, 0, .5, 1)])
    p.sheet(np.array(G).transpose(1, 0, 2), .010, mat, back=True, out=('d', n)); p.tube([A3(*a) - d * .07, A3(*a) + d * L * .3], .010, M('bone', '#a99672'), 4)
def featherpin():
    p = Piece('FeatherPin', 'Head', 1.5); a = -98; n = headnormal(a); c = onhead(a, .30, .15); m = M('feather', '#d3cec6', 1)
    for (dy, dz, L, w, o) in ((.75, .75, .62, .075, 0), (.35, .95, .56, .070, .02), (1.0, .35, .46, .062, .035)): feather(p, c + n * o, (n[0] * .22, dy, dz), n, L, w, m)
    p.ball(c + n * .035, .055, M('paint', '#7a2f25', chip=.3), 8, 5); p.lathe([(.075, -.02), (.080, .01), (.060, .03)], LF(stitch=0), c, axis(n), 10); p.tube([c - n * .16, c], .016, LD(stitch=0), 5)
    for x in (-.03, .03): p.tube([c, c + A3(0, -.16, x), c + A3(0, -.27, x * 2)], .010, LF(stitch=0), 4)
    return p
def circlet():
    p = Piece('CordCirclet', 'Head', 1.2); P, N = ringhead(.40, .045, 32); p.tube(P, .044, M('rope', GREY, 1, p=11, q=9, h=.020), 7, closed=True, up=(0, 1, 0)); P2, _ = ringhead(.325, .035, 28); p.tube(P2, .020, GO() if 0 else M('rope', '#8d6d35', 0, p=20, q=9, h=.008), 5, closed=True, up=(0, 1, 0)); c = onhead(72, .37, .09); n = headnormal(72); p.ball(c, .062, GO(), 8, 5); tassel(p, c + A3(0, -.05, 0), .40, .042); tassel(p, c + n * .03 + A3(0, -.05, .09), .30, .036); return p
def tassel(p, c, L, r, d=(0, -1, 0), cord=.10):
    c = A3(*c); d = A3(*d); m = M('straw', GREY, 1, n=30., p=0.01); p.tube([c, c + d * cord], .010, M('rope', GREY, 1, p=20, h=.004), 4, caps=False); q = c + d * cord; p.lathe([(.006, 0), (r * .8, .015), (r * .9, .05), (r * .55, .075)], m, q, axis(d), 8); p.lathe([(r * .60, .07), (r * .62, .095)], GO(), q, axis(d), 8); p.lathe([(r * .55, .095), (r * .95, .15), (r * 1.15, L - cord), (0, L - cord - .012)], m, q, axis(d), 8)
def tagears():
    p = Piece('TagEarrings', 'Head', 2.0); c = A3(.69, .06, -.10); p.ball(c, .042, GO(), 7, 4); p.tube([c - A3(.06, 0, 0), c, c + A3(.02, -.07, 0)], .012, GO(), 4, caps=False); G = [[c + A3(.03 + .015 * sin(t * 5), -.07 - t * .40, x) for x in (.095, 0, -.095)] for t in np.linspace(0, 1, 5)]; p.sheet(np.array(G), .014, PA('#c2b595', ink=3, iw=.16), back=True, out=('d', (1, 0, 0)))
    p.rbox(c + A3(.030, -.085, 0), (.035, .05, .21), M('cloth', GREY, 1, stitch=0), b=.01, seg=1)
    for k in range(len(p.parts)): p.again(k, mirror=True)
    return p
def ringears():
    p = Piece('RingEarrings', 'Head', 2.0); c = A3(.70, .06, -.10); g = M('paint', '#c9b98c', 1, chip=.1, rough=.25)
    for r, z in ((.125, 0), (.080, .13)): p.tube([c + A3(.02 * cos(a), r * (cos(a) - 1), r * sin(a) + z) for a in np.linspace(0, 2 * pi, 15)[:-1]], .021, g, 6, closed=True); p.ball(c + A3(-.01, .0, z), .032, GO(), 6, 4)
    for k in range(len(p.parts)): p.again(k, mirror=True)
    return p
def dropears():
    p = Piece('DropEarrings', 'Head', 2.0); c = A3(.70, .06, -.10); p.ball(c, .036, GO(), 6, 4); p.tube([c - A3(.06, 0, 0), c, c + A3(0, -.14, 0)], .011, GO(), 4, caps=False); b = c + A3(0, -.12, 0); p.lathe([(0, 0), (.045, -.045), (.075, -.14), (.055, -.22), (0, -.25)], M('paint', '#cfc9c0', 1, chip=.1, rough=.2), b, n=9); p.lathe([(.030, .015), (.042, -.012), (.026, -.045)], GO(), b, n=8)
    for k in range(len(p.parts)): p.again(k, mirror=True)
    return p
def backband(p, y, off, mat, wd=.07, a0=60, tilt=0., n=16): a = np.linspace(a0, 360 - a0, n); p.strap(onhead(a, y + tilt * np.sin(np.radians((a - a0) / (360 - 2 * a0) * 180)), off), np.stack([np.sin(np.radians(a)), 0 * a, -np.cos(np.radians(a))], 1), wd, .018, mat, closed=False, ends=False)
def steelmask():
    p = Piece('SteelMask', 'Head', 1.3); hi = lambda q: .02 - .09 * sm(8, 26, abs(q)) + .06 * sm(45, 85, abs(q)); lo = lambda q: -.56 + .20 * sm(25, 85, abs(q)); nb = lambda a, y: NOSE(.095, 12, -.11)(a, y) + .035 * np.exp(-(a / 26) ** 2) * sm(-.15, -.35, y)
    p.sheet(headpatch(-85, 85, lo, hi, .045, 23, 8, nb), .03, ME(trim=.03, vents=9., vh=.02, vw=.01), out=(0, 0, 0))
    for s in (1, -1):
        for y in (-.27, -.345, -.42): G = headpatch(s * 9, s * 33, lambda q: y - .020, lambda q: y + .020, .088, 5, 2, lambda a, y_: .025 * np.exp(-(a / 20) ** 2)); p.sheet(G, .012, M('metal', '#2a2927', rust=0), out=(0, 0, 0), smooth=30)
        G = headpatch(s * 42, s * 80, lambda q: -.30, lambda q: -.08, .062, 6, 3); p.sheet(G, .022, M('leather', '#d6cec5', 1, at=.022), out=(0, 0, 0)); p.rivet(onhead(s * 74, -.19, .068), headnormal(s * 74), .024); p.rivet(onhead(s * 47, -.19, .068), headnormal(s * 47), .020)
    backband(p, -.19, .03, LT(), .09, 78); return p
def eyepatch():
    p = Piece('Eyepatch', 'Head', 1.6); dk = lambda **k: M('leather', '#5b5654', 1, **k); a0 = 20.; G = []
    for y, w in ((.205, 15.), (.19, 18.), (.10, 19.5), (.02, 18.), (-.06, 13.), (-.115, 5.)): a = np.linspace(-1, 1, 7); G.append(onhead(a0 + a * w, y, .020 + .014 * (1 - np.abs(a) ** 4)))
    p.sheet(np.array(G), .018, dk(at=.024), out=(0, 0, 0)); P, N = ringhead(0, .016, 32, lambda q: .165 + .10 * (1 - cos(rad(-q - a0)))); p.strap(P, N, .055, .014, dk(stitch=0)); return p
def glasses(name, dark):
    p = Piece(name, 'Head', 1.8); m = ME(rust=.05) if dark else GO(); w, h = (.165, .105) if dark else (.150, .150); y0 = .055
    c = A3(.198, y0, -.715); n = unit((.16, 0, -1)); B = basis(n); t = np.linspace(0, 2 * pi, 19)[:-1]; e = 2.6 if dark else 2.
    ring_ = [c + B @ A3(np.sign(cos(a)) * abs(cos(a)) ** (2 / e) * w, np.sign(sin(a)) * abs(sin(a)) ** (2 / e) * h, 0) for a in t]; p.tube(ring_, .013, m, 5, closed=True)
    if dark: p.poly(np.array(ring_) + n * .004, M('glass', '#191a1f'), n); p.poly(np.array(ring_) - n * .004, M('glass', '#191a1f'), -n)
    side = [c + A3(w, .02, .0), (.50, y0 + .03, -.60), (.655, y0 + .04, -.30), (.668, y0 + .03, .05), (.655, y0 - .06, .18)]; p.tube(spline(side, 10), .012, m, 4)
    for k in range(len(p.parts)): p.again(k, mirror=True)
    p.tube(spline([(.05, y0 + .02, -.735), (0, y0 + .055, -.755), (-.05, y0 + .02, -.735)], 6), .012, m, 5); return p
def filtermask():
    p = Piece('FilterMask', 'Head', 1.35); hi = lambda q: .0 - .16 * sm(6, 55, abs(q)); lo = lambda q: -.55 + .14 * sm(10, 55, abs(q)); bp = lambda a, y: NOSE(.08, 13, -.10)(a, y) + .13 * np.exp(-(a / 30) ** 2) * np.exp(-((y + .32) / .17) ** 2); p.sheet(headpatch(-58, 58, lo, hi, .035, 17, 8, bp), .03, LT(at=.03), out=(0, 0, 0))
    n = unit((.78, -.28, -.62)); c = onhead(36, -.36, .11); k0 = len(p.parts); p.lathe([(.125, -.04), (.135, .0), (.135, .10), (.118, .125), (.095, .125), (.095, .108), (0, .108)], ME(), c, axis(n), 14); p.lathe([(.141, .03), (.146, .04), (.146, .06), (.141, .07)], M('rope', GREY, 1, p=30, h=.004), c, axis(n), 14)
    for a in (0, 60, 120): p.tube([c + axis(n) @ A3(.09 * cos(rad(a)), .118, .09 * sin(rad(a))), c + axis(n) @ A3(-.09 * cos(rad(a)), .118, -.09 * sin(rad(a)))], .009, ME(), 4, caps=False)
    for k in range(k0, len(p.parts)): p.again(k, mirror=True)
    p.lathe([(.075, 0), (.078, .035), (.06, .05), (.04, .05), (0, .035)], ME(), (0, -.33, -.80), axis((0, -.1, -1)), 12); backband(p, -.10, .025, LD(), .07, 52, .12); backband(p, -.42, .04, LD(), .07, 52, .10); return p
def jawwrap():
    p = Piece('JawWrap', 'Head', 1.1); n = 30; a = np.linspace(0, 360, n + 1)[:-1]; b = np.minimum(a, 360 - a); top = np.interp(b, [0, 14, 40, 75, 110, 180], [-.02, -.05, -.10, -.02, .08, .10]) + .02 * np.sin(a * .06); rows = []
    for t in (0, .10, .24, .40, .58, .78, 1.): y = top * (1 - t) - .64 * t; r = np.maximum(headr(np.clip(y, -.59, .59), .035), .52) + .08 * np.exp(-(b / 15) ** 2) * np.exp(-((y + .13) / .12) ** 2) + .012 * np.sin(t * 40 + a * .05); q = np.radians(a); rows.append(np.stack([np.sin(q) * r, y, -np.cos(q) * r], 1))
    p.sheet(np.array(rows), .028, WR(p=8.5, seed=3), cc=True); P, N = ringhead(0, .058, 26, lambda q: -.20 + .09 * cos(rad(q + 50))); p.strap(P, N, .13, .016, WR(p=7.7, seed=5)); tail(p, onhead(150, -.22, .07), onhead(150, -.80, .16), .12, WR(p=8., seed=7), z=.02, seed=3, rows=6, cols=3, t=.014, side=np.cross((0, 1, 0), headnormal(150)), out=headnormal(150)); return p
def eyewrap():
    p = Piece('EyeWrap', 'Head', 1.2); m = WR(p=8.0, seed=2)
    for (y0, am, a0, off, wd) in ((.33, .09, -22, .020, .24), (.42, .05, 30, .030, .16), (.30, .05, -45, .040, .13)): P, N = ringhead(0, off, 30, lambda q: y0 - am * cos(rad(-q - a0))); p.strap(P, N, wd, .016, m, crown=.004)
    tail(p, onhead(150, .33, .06), onhead(150, -.22, .14), .13, m, z=.02, seed=2, rows=6, cols=3, t=.014, side=np.cross((0, 1, 0), headnormal(150)), out=headnormal(150)); return p
def plaster():
    p = Piece('NosePlaster', 'Head', 2.0); G = headpatch(-19, 19, lambda q: -.135, lambda q: -.045, .010, 9, 3); p.sheet(G, .010, M('canvas', '#cbbba0', 1, at=.012, fold=.15), out=(0, 0, 0)); G = headpatch(-6, 6, lambda q: -.128, lambda q: -.052, .018, 4, 3); p.sheet(G, .008, M('canvas', '#ded3bd', 1, stitch=0, fold=.1), out=(0, 0, 0)); G = headpatch(33, 52, lambda q: -.20 - .002 * (q - 42), lambda q: -.13 - .002 * (q - 42), .010, 5, 3); p.sheet(G, .010, M('canvas', '#cbbba0', 1, at=.012, fold=.15), out=(0, 0, 0)); return p
def needle():
    p = Piece('GrassStalk', 'Head', 2.0); g = M('straw', '#9a8a4c', 0, n=40.); P = spline([(.05, -.262, -.56), (.16, -.25, -.76), (.34, -.20, -.95), (.52, -.22, -1.06)], 8); p.tube(P, np.linspace(.013, .008, 8), g, 5); d = unit(P[-1] - P[-3])
    for i in range(7): q = P[-1] - d * .035 * i; s_ = (-1) ** i; p.tube([q, q + d * .05 + A3(-d[2], .5, d[0]) * .035 * s_, q + d * .11 + A3(-d[2], .5, d[0]) * .040 * s_], [.006, .017, .003], g, 5, caps=False)
    return p
# ================================================================ d: masks, hat, cloth at the neck
def strawhat():
    p = Piece('StrawHat', 'Head', .75); n = 28; st = M('straw', '#a78a52', 0); p.lathe([(.02, 1.02), (.30, .92), (.72, .70), (1.12, .47), (1.17, .445)], st, n=n); p.lathe([(1.17, .445), (1.165, .415), (.70, .635), (.60, .60)], M('straw', '#7f683f', 0), n=n, flip=None) if 0 else p.grid(np.array([[(r * cos(a), y, r * sin(a)) for a in np.linspace(0, 2 * pi, n + 1)[:-1]] for r, y in ((1.17, .445), (1.16, .415), (.72, .64), (.58, .66))]), M('straw', '#7f683f', 0), cc=True, out=(0, 3, 0))
    p.lathe([(.315, .935), (.325, .905), (.40, .865), (.41, .88)], CT(stitch=0, fold=.5), n=n); cap(p, lambda q: .27 - .62 * sm(55, 95, abs(q)), CT(fold=1.3, dir=(3, 2.4)), .03)
    P = spline([onhead(82, .40, .05), onhead(75, -.1, .06), onhead(55, -.42, .05), (0, -.63, -.36), onhead(-55, -.42, .05), onhead(-75, -.1, .06), onhead(-82, .40, .05)], 20); p.tube(P, .018, M('rope', '#8a5a3c', 0, p=18, h=.006), 5); return p
def slats():
    p = Piece('WoodMask', 'Head', 1.1); W_ = lambda s_: M('wood', '#a5814f', 0, seed=s_)
    b = NOSE(.05, 14, -.12); K = [(.53, .30, 84), (.295, .135, 88), (.005, -.17, 88), (-.175, -.36, 82), (-.365, -.53, 66)]
    for i, (h, l, w) in enumerate(K): p.sheet(headpatch(-w, w, lambda q: l, lambda q: h, .045 + .012 * (i % 2), 19, 3, b), .035, W_(i * 3 + 1), out=(0, 0, 0))
    G = headpatch(-8, 8, lambda q: -.02, lambda q: .16, .05, 4, 3, b); p.sheet(G, .035, W_(20), out=(0, 0, 0))
    for s in (1, -1):
        G = headpatch(s * 40, s * 84, lambda q: -.02, lambda q: .16, .043, 6, 2); p.sheet(G, .03, W_(22), out=(0, 0, 0)); a = s * 62
        for yy in (.42, .215, .07, -.08, -.27): p.lathe([(.026, 0), (.026, .02), (0, .026)], M('rope', '#4b2f22', 0, p=30, h=.004), onhead(a, yy, .056), axis(headnormal(a)), 6)
        p.strap(np.array([onhead(a, y, .064) for y in (.47, .30, .15, 0, -.16, -.34)]), np.tile(headnormal(a), (6, 1)), .045, .014, M('rope', GREY, 1, p=14, h=.010), closed=False)
    G = headpatch(-20, 20, lambda q: .345 + .0015 * abs(q), lambda q: .40 + .0015 * abs(q), .066, 7, 2); p.sheet(G, .012, M('paint', '#cfc9c0', 1, chip=.7, under='#6e532f'), out=(0, 0, 0)); 
    for s in (1, -1): G = headpatch(s * 14, s * 40, lambda q: -.215 - .002 * abs(q), lambda q: -.170 - .001 * abs(q), .068, 5, 2); p.sheet(G, .012, M('paint', '#cfc9c0', 1, chip=.7, under='#6e532f'), out=(0, 0, 0))
    backband(p, .22, .03, LD(), .08, 86); return p
def sidemask():
    p = Piece('SideMask', 'Head', 1.15); a = 78; n = unit(headnormal(a) + A3(0, .30, 0)); c = onhead(a, .26, .06); B = basis(n) @ rz(-16); at = lambda x, y, z: c + B @ A3(x, y, z); W_, H, D = .40, .47, .20
    dome = lambda x, y: D * math.sqrt(max(0., 1 - (x / W_) ** 2 - (y / H) ** 2)) ** 1.2 + .02; G = []; w = M('paint', '#d8d2c6', 0, chip=.35, under='#8f8675')
    for r in (0.02, .35, .62, .82, .95, 1.0): G.append([at(W_ * r * cos(t), H * r * sin(t) - .02 * r * abs(cos(t)), dome(W_ * r * cos(t) * .999, H * r * sin(t) * .999)) for t in np.linspace(0, 2 * pi, 25)[:-1]])
    G = np.array(G)[::-1]; G = np.concatenate([[(q - n * .06) for q in G[:1]][0][None], G]); p.grid(G, w, cc=True, out=c - n * .4)
    ink, red = M('paint', '#26211f', 0, chip=.2), M('paint', '#cfc9c0', 1, chip=.3, under='#d8d2c6')
    def line(pts, r, m): P = np.array([at(x, y, dome(x, y) + .004) for x, y in pts]); p.tube(spline(P, 9), np.interp(np.linspace(0, 1, 9), [0, .5, 1], [r * .3, r, r * .3]), m, 5)
    for s in (1, -1):
        line([(s * .07, .03), (s * .15, .085), (s * .25, .03)], .020, ink); line([(s * .06, .19), (s * .14, .235), (s * .22, .20)], .018, red); p.lathe([(.058, 0), (.045, .012), (0, .016)], red, at(s * .235, -.10, dome(.235, -.10) - .004), axis(unit(n + B[:, 0] * s * .8)), 10)
        E = np.array([[at(s * (.13 + .22 * u_ * (1 - v_) + .10 * v_), .36 + .23 * v_ - .06 * u_, .06 + .05 * sin(pi * u_) * (1 - v_)) for u_ in np.linspace(0, 1, 5)] for v_ in (0, .4, .8, 1.)]); p.sheet(E, .03, w, back=red, out=('d', n))
    line([(-.09, -.205), (0, -.24), (.09, -.205)], .016, red); p.ball(at(0, -.05, dome(0, .05) + .002), .028, red, 7, 4)
    P, N = ringhead(0, .025, 28, lambda q: .30 + .06 * cos(rad(-q - 78))); p.strap(P, N, .05, .016, CT(stitch=0)); return p
def onijaw():
    p = Piece('OniJaw', 'Head', 1.25); red = M('paint', '#cfc6bf', 1, chip=.6, under='#4a3524', trim=.022, tcol='#8d6d35'); hi = lambda q: -.02 - .16 * math.exp(-(q / 24) ** 2) + .05 * sm(50, 88, abs(q)); lo = lambda q: -.57 + .22 * sm(28, 88, abs(q)); bp = lambda a, y: .09 * np.exp(-(a / 34) ** 2) * sm(-.10, -.40, y) + .025 * np.cos(np.radians(a * 9)) * np.exp(-(a / 45) ** 2)
    p.sheet(headpatch(-88, 88, lo, hi, .045, 25, 8, bp), .032, red, out=(0, 0, 0)); bone_ = M('bone', '#c9b88f')
    G = headpatch(-33, 33, lambda q: -.33 + .0006 * abs(q), lambda q: -.235, .115, 9, 2, lambda a, y: -.02 * (np.abs(a) / 33) ** 2); p.sheet(G, .012, M('paint', '#1f1715', 0, chip=0), out=(0, 0, 0))
    for a, L, r in ((-30, .17, .034), (30, .17, .034), (-19, .07, .026), (19, .07, .026), (-9, .06, .026), (9, .06, .026), (0, .055, .024)): n = headnormal(a); c = onhead(a, -.335, .135 - .02 * (a / 33) ** 2); p.tube([c, c + A3(0, L * .6, 0) + n * .012, c + A3(0, L, 0) - n * .004], [r, r * .72, .004], bone_, 6, caps=False)
    backband(p, -.10, .03, LD(), .08, 84); tassel(p, onhead(0, -.55, .10), .30, .05, cord=.03); return p
def muffler():
    p = Piece('Muffler', 'Torso', .85); m = M('knit', GREY, 1, dir=(1.2, 3), fold=1.2, stitch=0, rib='u'); wound(p, 1.13, .92, .86, .175, 1.25, m, 11, m=10, tilt=.05); wound(p, 1.27, .82, .80, .10, 1.1, m, 4, tilt=-.04); tail(p, (-.42, 1.16, -.90), (-.46, .42, -.95), .36, M('knit', GREY, 1, dir=(4, 1.2), fold=1.0, rib='v', at=.02), z=.03, seed=6, rows=7, cols=5, t=.05, out=(0, 0, -1), flare=1.05); return p
def kerchief():
    p = Piece('Kerchief', 'Torso', .95); m = CT(fold=1.4, dir=(2.2, 5), stitch=0); wound(p, 1.17, .90, .84, .085, 1.5, m, 8, tilt=.05); G = []
    for t in np.linspace(0, 1, 8): hw = .80 * (1 - t) ** .85 + .02; G.append([(x * hw, 1.17 - .10 * (x * x) * (1 - t) * -1 - t * .72, -.83 - .06 * sin(pi * min(1, t * 1.2)) + .28 * (x * hw) ** 2 + .018 * sin(x * 9 + t * 4)) for x in np.linspace(-1, 1, 9)])
    p.sheet(np.array(G), .028, CT(fold=1.5, dir=(1.5, 3), trim=.06), back=True, out=('d', (0, 0, -1))); knot(p, (0, 1.16, .90), (0, 0, 1), m, ((-.20, -.34, .08), (.18, -.28, .10)), r=.09, wd=.17); return p
def ropecollar():
    p = Piece('RopeCollar', 'Torso', .95); t = np.linspace(0, 2 * pi, 31)[:-1]; P = np.stack([np.sin(t) * .92, 1.17 - .14 * np.cos(t), -np.cos(t) * .88], 1); p.tube(P, .085, M('rope', GREY, 1, p=5.5, q=5, h=.034), 8, closed=True, up=(0, 1, 0)); c = A3(0, 1.02, -.90); p.tube(spline([c + A3(-.14, .02, -.02), c + A3(0, .09, -.09), c + A3(.14, .0, -.03), c + A3(.02, -.09, -.08), c + A3(-.13, .0, -.04)], 14), .055, M('rope', GREY, 1, p=7, q=5, h=.026), 6); tassel(p, c + A3(-.09, -.06, -.04), .50, .075, cord=.12); tassel(p, c + A3(.09, -.06, -.04), .42, .075, cord=.10); return p
# ================================================================ e: necklaces, hands, charms
def neckline(drop, n, r=(.84, .84), y0=1.24, front=.985):
    t = np.linspace(0, 2 * pi, n, endpoint=False); f = (1 + np.cos(t)) / 2; P = np.stack([np.sin(t) * r[0] * (1 - .12 * f ** 3), y0 - drop * f ** 1.5, np.where(np.cos(t) > 0, -front, r[1]) * np.abs(np.cos(t)) ** np.where(np.cos(t) > 0, .55, .9)], 1); return spline(P, n, True)
def beads(name='BeadNecklace'):
    p = Piece(name, 'Torso', 1.0); P = neckline(.66, 22); p.tube(P, .020, LD(stitch=0), 3, closed=True, w=.4); w = M('wood', '#d5c7b8', 1, seed=2); k = None
    for i, q in enumerate(P):
        if i == 0: continue
        if k is None: k = p.ball(q, .122, w, 7, 5); q0 = q
        else: p.again(k, ry(i * 47), q, about=q0)
    c = P[0]; p.ball(c, .165, M('paint', '#8d6d35', rough=.3, chip=.2), 10, 6); tassel(p, c + A3(0, -.14, 0), .48, .085, cord=.06); return p
def cordneck(p, drop, m=None, r=.030): P = neckline(drop, 28); p.tube(P, r, m or M('rope', '#5a4a3c', 0, p=16, h=.008), 6, closed=True, w=.8); return P[0]
def fangs():
    p = Piece('FangNecklace', 'Torso', 1.2); c = cordneck(p, .62); b = M('bone', '#c9b88f'); P = neckline(.62, 28)
    for i, L in ((0, .46), (2, .34), (-2, .34), (4, .25), (-4, .25)): q = P[i] + A3(0, -.01, -.02); s = np.sign(i); p.tube([q, q + A3(.02 * s, -L * .55, -.04), q + A3(.06 * s + (.07 if i == 0 else 0), -L, -.005)], [.062 + .06 * (L - .25), .050, .005], b, 7); p.lathe([(.055, -.030), (.074, 0), (.055, .030)], GO(), q, n=8)
    for i in (1, -1, 3, -3): p.ball(P[i], .056, M('paint', '#cfc9c0', 1, chip=.2), 7, 4)
    return p
def dogtags():
    p = Piece('TagNecklace', 'Torso', 1.2); c = cordneck(p, .60, M('rope', '#5c5b58', 0, p=20, q=0, h=.014), .028)
    for x, r_, z in ((-.08, 9, -.02), (.10, -13, -.055)): B = basis((0, 0, -1)) @ rz(r_); q = c + A3(x, -.26, z); p.rbox(q, (.24, .40, .030), ME(trim=.026), B, .05, 2); p.tube([c, q + B @ A3(0, .17, 0)], .014, ME(), 4, caps=False)
    G = M('cloth', GREY, 1, stitch=0); p.rbox(c + A3(-.08, -.27, -.040), (.250, .09, .012), G, basis((0, 0, -1)) @ rz(9), .005, 1); return p
def stone():
    p = Piece('StoneNecklace', 'Torso', 1.2); c = cordneck(p, .60); m = M('paint', '#d0cbc3', 1, chip=.05, rough=.18); P = neckline(.60, 28); K = A3(1.55, 1.55, 1.2); p.tube(spline([c + A3(*q) * K for q in ((.0, -.05, -.03), (-.075, -.14, -.04), (-.03, -.25, -.04), (.07, -.27, -.035))], 10), np.interp(np.linspace(0, 1, 10), np.linspace(0, 1, 9), [.046, .115, .136, .134, .112, .085, .059, .031, .006]), m, 9); p.lathe([(.034, -.03), (.048, 0), (.034, .03)], GO(), c + A3(0, -.06, -.03), axis((1, 0, 0)), 8)
    for i in (1, -1, 2, -2): p.ball(P[i], .070 if abs(i) == 1 else .050, m if abs(i) == 1 else GO(), 8, 5)
    return p
def handwraps():
    p = Piece('HandWrap', 'Right Arm', 1.0); rows = [];
    for y, h in ((-.50, .555), (-.56, .572), (-.68, .562), (-.80, .566), (-.90, .556)): P, N = ringrect(h, h, .11, lambda x, z: y + .025 * np.sin(x * 4 + z * 3), 3, 1); rows.append(P)
    p.sheet(np.array(rows), .02, WR(p=11, seed=4), cc=True); P, N = ringrect(.575, .575, .12, lambda x, z: -.70 + .10 * x / .57 + .05 * z); p.strap(P, N, .10, .014, WR(p=9, seed=6)); tail(p, (.59, -.58, .20), (.66, -.98, .30), .10, WR(p=8, seed=9), z=.015, seed=2, rows=6, cols=3, t=.012, side=(0, 0, 1), out=(1, 0, 0)); return p
def beadwrist():
    p = Piece('BeadBracelet', 'Right Arm', 1.1); P, N = ringrect(.585, .585, .22, -.845, 4, 2); P = spline(P, 24, True); w = M('wood', '#d5c7b8', 1, seed=5); k = p.ball(P[0], .072, w, 7, 4); [p.again(k, ry(i * 31), q, about=P[0]) for i, q in enumerate(P) if i and i != 7]; p.ball(P[7], .090, M('paint', '#8d6d35', rough=.3, chip=.2), 9, 5); tassel(p, P[7] + A3(0, -.06, 0), .24, .036, cord=.03); return p
def cordwrist():
    p = Piece('CordBracelet', 'Right Arm', 1.1)
    for y, r, m, s in ((-.80, .028, M('rope', GREY, 1, p=14, q=8, h=.012), 0), (-.86, .024, M('rope', '#5a4a3c', 0, p=16, q=8, h=.010), 1), (-.915, .028, M('rope', GREY, 1, p=14, q=8, h=.012), 2)): P, N = ringrect(.555, .555, .15, lambda x, z: y + .012 * np.sin(x * 5 + s * 2 + z * 4), 4, 2); p.tube(P, r, m, 6, closed=True, up=(0, 1, 0))
    c = A3(.60, -.86, -.12); p.ball(c, .055, GO(), 8, 5); p.rbox((.60, -.855, .10), (.13, .17, .035), M('bone', '#c9b88f'), basis((1, 0, 0)), .012, 1); return p
def knuckles():
    p = Piece('KnuckleGuard', 'Right Arm', 1.1); P, N = ringrect(.552, .552, .11, -.80, 3, 2); p.strap(P, N, .20, .024, LT(at=.028)); q = ME(trim=.026); p.rbox((.578, -.80, 0), (.80, .175, .05), q, basis((1, 0, 0)), .016, 1, skip=('z-',)); k = None
    for z in (-.29, -.097, .097, .29):
        if k is None: k = p.lathe([(.085, 0), (.080, .030), (.050, .060), (0, .105)], ME(rust=.1), (.60, -.80, z), axis((1, 0, 0)), 8); z0 = z
        else: p.again(k, np.eye(3), (.60, -.80, z), about=(.60, -.80, z0))
    for s in (1, -1): p.rbox((.10, -.80, s * .578), (.62, .15, .04), q, basis((0, 0, s)), .014, 1, skip=('z-',))
    return p
def tasselcharm():
    p = Piece('TasselCharm', 'Torso', 1.5); c = A3(-.62, -.80, -.90); p.tube([c + A3(.06 * sin(a), .07 * cos(a), 0) for a in np.linspace(0, 2 * pi, 11)[:-1]], .012, GO(), 5, closed=True, up=(0, 0, 1)); p.tube([c + A3(0, -.06, 0), c + A3(0, -.16, 0)], .010, M('rope', GREY, 1, p=20, h=.004), 4); p.rbox(c + A3(0, -.27, 0), (.20, .25, .07), M('cloth', GREY, 1, trim=.028, at=.045), basis((0, 0, -1)), .025, 2, puff=.012); p.rbox(c + A3(0, -.27, -.048), (.07, .15, .012), PA('#c2b595', ink=5, iw=.06), basis((0, 0, -1)), .004, 1); tassel(p, c + A3(0, -.38, 0), .30, .045, cord=.04); return p
def bells():
    p = Piece('BellCharm', 'Torso', 1.5); c = A3(.66, -.90, -.90); p.rbox(c + A3(0, .02, 0), (.10, .15, .05), LD(), basis((0, 0, -1)), .012, 1); bell = lambda q, r: (p.ball(q, r, GO(), 10, 7), p.lathe([(r * 1.03, -.012), (r * 1.08, 0), (r * 1.03, .012)], GO(), q, n=10), p.rbox(q + A3(0, -r * .62, -r * .70), (r * .22, r * .75, .012), M('metal', '#191714', rust=0), basis(unit((0, -.6, -.75))), .004, 1))
    for x, L, r in ((-.09, .20, .078), (.08, .27, .078), (0, .12, .062)): q = c + A3(x, -L, -.045); p.tube([c, c + A3(x * .6, -L * .5, -.045), q + A3(0, r, 0)], .012, M('rope', GREY, 1, p=20, h=.004), 4, caps=False); bell(q, r)
    return p
def coins():
    p = Piece('CoinString', 'Torso', 1.4); c = A3(-.66, -.88, -.90); p.rbox(c + A3(0, .03, .0), (.09, .13, .05), LD(), basis((0, 0, -1)), .012, 1); k = None; P = spline([c, c + A3(-.03, -.14, -.05), c + A3(.02, -.30, -.05), c + A3(-.01, -.44, -.04)], 14); p.tube(P, .012, M('rope', GREY, 1, p=20, h=.004), 4)
    for i in range(2, 13): 
        n = unit((.35 * sin(i * 2.1), -1, .25 * cos(i * 1.7)))
        if k is None: k = p.lathe([(.030, -.010), (.088, -.012), (.092, 0), (.088, .012), (.030, .010), (.030, -.010)], GO(), P[i], axis(n), 10); n0, c0 = n, P[i]
        else: p.again(k, axis(n) @ axis(n0).T, P[i], about=c0)
    tassel(p, P[-1], .20, .036, cord=.02); return p
# ================================================================ f: shoulders and legs
def pauldron():
    p = Piece('LeatherPauldron', 'Right Arm', 1.0); m = LT(at=.04); lame(p, [(.50, .99), (.42, 1.01), (.20, 1.07)], m, .725); lame(p, [(1.18, .28), (1.17, .68), (1.11, .92), (.98, 1.0), (.72, 1.04), (.47, 1.10)], m, .735)
    G = lame(p, [(1.215, .22), (1.205, .50), (1.165, .74), (1.12, .86)], LD(at=.03), .74)
    for ph in (-72, -36, 0, 36, 72): x, z = squ(np.array([ph]), .81, .81 * .93); p.rivet((x[0] + .02, .53 - .05 * (abs(ph) / 90) ** 2, z[0]), unit(A3(cos(rad(ph)), .1, sin(rad(ph)))), .028)
    p.lathe([(.13, 0), (.125, .025), (.085, .045), (.075, .03), (.03, .05), (0, .055)], ME(rust=.15), (.775, .84, 0), axis(unit((1, .12, 0))), 14); armstrap(p, .36, .13, LF()); return p
def shouldercape():
    p = Piece('ShoulderCape', 'Right Arm', .8); ph = np.linspace(-104, 104, 21); G = []
    for y, k in ((1.20, .22), (1.19, .60), (1.13, .92), (.98, 1.01), (.68, 1.05), (.34, 1.09), (.0, 1.14), (-.30, 1.19)): fold = .028 * np.sin(ph * .16) * np.clip((1.0 - y) * 1.1, 0, 1); x, z = squ(ph, .74 * k, .72 * k, 2.8); q = 1 + fold; G.append(np.stack([.0 + x * q, y - .04 * np.sin(ph * .05) * (y < .3) - .10 * (np.abs(ph) / 104) ** 2 * (y < 0), z * q], 1))
    p.sheet(np.array(G), .032, CT(fold=1.5, dir=(4.5, 1.0), trim=.09), back=True, out=(0, .3, 0)); p.lathe([(.10, 0), (.095, .02), (.06, .035), (0, .045)], GO(), (.10, 1.21, -.40), axis(unit((0, .8, -.6))), 12); return p
def rolls():
    p = Piece('RollPad', 'Right Arm', .95); m = CT(fold=.9, dir=(7, 2), stitch=0)
    for y, r, k in ((.98, .125, .64), (.76, .125, .70), (.54, .115, .685)): ph = np.linspace(-88, 88, 15); x, z = squ(ph, k, k * .97, 3.0); p.tube(np.stack([x + .02, np.full(15, y), z], 1), r * np.interp(np.abs(ph), [0, 70, 88], [1, 1, .72]), m, 8, up=(0, 1, 0), flat=1.05)
    p.sheet(np.array([[(x * s_, y, z * .60) for z in np.linspace(-1, 1, 5)] for x, s_, y in ((.0, 1, 1.13), (.35, 1, 1.13), (.62, 1, 1.08))]), .03, CT(fold=.6), out=(0, 0, 0))
    for ph in (-52, 0, 52):
        x, z = squ(np.array([ph]), 1., .97, 3.0); n = unit(A3(cos(rad(ph)), 0, sin(rad(ph)))); P = np.array([A3(x[0] * R_ + .02, y, z[0] * R_) for y, R_ in ((1.10, .70), (.98, .785), (.87, .765), (.76, .845), (.65, .82), (.54, .82), (.43, .74))]); p.strap(P, np.tile(n, (7, 1)), .085, .018, LF(at=.02), closed=False); p.rivet(P[3] + n * .02, n, .026)
    armstrap(p, .40, .12, LF()); return p
def armscroll():
    p = Piece('ArmScroll', 'Right Arm', 1.1); p.rbox((.665, .42, 0), (.42, .62, .05), LT(), basis((1, 0, 0)), .02, 2, skip=('z-',)); ks = scroll(p, (.80, .42, -.095), (0, 1, 0), .66, .092, (.0,), up=(0, 0, 1)); [p.again(k, ry(150), (.80, .46, .095), about=(.80, .42, -.095)) for k in ks]
    for y in (.60, .24): armstrap(p, y, .11, LD()); Q = spline([(.68, y, -.225), (.80, y, -.215), (.905, y, -.10), (.885, y, 0), (.905, y, .10), (.80, y, .215), (.68, y, .225)], 14); g = np.gradient(Q, axis=0); p.strap(Q, np.stack([g[:, 2], 0 * g[:, 0], -g[:, 0]], 1), .075, .016, LD(), closed=False, ends=False)
    return p
def fullgloves():
    p = Piece('LeatherGlove', 'Right Arm', 1.0); m = LT(at=.034); rows = []
    for y, h in ((-.42, .62), (-.50, .605), (-.60, .572), (-.72, .556), (-.96, .556), (-1.03, .50)): P, N = ringrect(h, h, .12, y, 3, 1); rows.append(P)
    p.sheet(np.array(rows), .028, m, cc=True); p.poly(np.array(rows)[-1][::-1], m, (0, -1, 0)); P, N = ringrect(.570, .570, .12, -.64); p.strap(P, N, .075, .020, LD()); p.buckle((.592, -.64, .14), np.stack([A3(0, 0, 1), A3(0, 1, 0), A3(1, 0, 0)], 1), .10, .09)
    for z in (-.27, 0., .27): p.rbox((.566, -.88, z), (.035, .24, .03), LD(stitch=0), basis((1, 0, 0)), .01, 1, skip=('z-',)); p.rbox((z, -.88, -.566), (.035, .24, .03), LD(stitch=0), basis((0, 0, -1)), .01, 1, skip=('z-',))
    p.rbox((.566, -.755, 0), (.62, .055, .035), LD(stitch=0), basis((1, 0, 0)), .012, 1, skip=('z-',)); return p
def legface(ys, r, span, cols, ridge=0., bump=None):
    ph = np.linspace(-span, span, cols); G = []
    for i, y in enumerate(ys): x, z = squ(ph, r, r, 3.0); b = bump(ph, i / (len(ys) - 1)) if bump else 0; G.append(np.stack([z * (1 + b * .3), np.full(cols, float(y)), -x - ridge * np.exp(-(ph / 9.) ** 2) - b], 1))
    return np.array(G)
def kneepads():
    p = Piece('KneePad', 'Right Leg', 1.05); oval = lambda u, k: .07 * (1 - 2 * k) * -np.abs(u) ** 2.2; dome = lambda h: (lambda u, k: h * np.clip(1 - np.abs(u) ** 2.4, 0, 1) * sin(pi * min(max(k, .0), 1.)) ** .55)
    p.sheet(legplate(np.linspace(.40, -.16, 8), .640, 66, 13, .030, oval, dome(.05)), .035, LT(at=.035)); p.sheet(legplate(np.linspace(.33, -.05, 7), .640, 40, 11, .045, oval, dome(.14)), .03, ME(trim=.03)); [p.sheet(legplate(np.linspace(y + .055, y - .055, 3), .640, 36, 9, .060, None, dome(.075)), .03, ME(trim=.02)) for y in (-.12,)]
    for y in (.27, -.04): a = np.linspace(58, 302, 19); p.strap(*squring(a, np.full(19, .650), y, 5.0), .095, .02, LD(), closed=False, ends=False)
    return p
def holster():
    p = Piece('KunaiHolster', 'Left Leg', 1.15); o = (-1, 0, 0); B = basis(o); at = lambda x, y, z: A3(-.655, .42, 0) + B @ A3(x, y, z); p.rbox(at(0, 0, .02), (.50, .62, .05), LF(), B, .02, 2, skip=('z-',)); p.rbox(at(0, -.06, .11), (.44, .46, .13), LT(), B, .035, 2, puff=.02, taper=-.0, skip=('z-',)); p.rbox(at(0, .10, .185), (.46, .10, .03), LD(), B, .012, 1, skip=('z-',)); p.rivet(at(0, .10, .20), o, .026); k0 = len(p.parts)
    p.tube([at(-.13, .14, .11), at(-.13, .36, .11)], .030, M('wrap', '#8c8577', 0, p=24., dirt=.1), 7); p.tube([at(-.13 + .052 * sin(a), .415 + .052 * cos(a), .11) for a in np.linspace(0, 2 * pi, 11)[:-1]], .015, ME(), 5, closed=True, up=(1, 0, 0))
    ks = range(k0, len(p.parts))
    for x, y in ((0, .035), (.13, -.01)): [p.again(k, np.eye(3), at(x, y, 0), about=at(-.13, 0, 0)) for k in ks]
    for y in (.60, .26): P, N = ringrect(.645, .645, .13, y); p.strap(P, N, .085, .022, LD()); p.buckle((-.10, y, -.67), np.stack([A3(1, 0, 0), A3(0, 1, 0), A3(0, 0, -1)], 1), .11, .10)
    return p
def thighwrap():
    p = Piece('ThighWrap', 'Left Leg', 1.0); rows = []; K = ((.80, .600), (.775, .640), (.68, .652), (.56, .646), (.44, .654), (.32, .646), (.20, .650), (.135, .636), (.11, .598))
    for i, (y, h) in enumerate(K): P, N = ringrect(h, h, .15, lambda x, z: y + .022 * np.sin(x * 3 + z * 4 + i * .8), 3, 1); rows.append(P)
    p.sheet(np.array(rows), .02, WR(p=9, seed=12), cc=True)
    for a, sd in ((.19, 5), (-.17, 9)): P, N = ringrect(.656, .656, .15, lambda x, z: .46 + a * x / .65 + .05 * z); p.strap(P, N, .12, .014, WR(p=8.5, seed=sd), crown=.004)
    p.rbox((-.672, .40, .16), (.12, .13, .05), WR(p=9, seed=4), basis((-1, 0, 0)), .02, 2); tail(p, (-.675, .40, .20), (-.70, -.02, .27), .12, WR(p=8, seed=13), z=.015, seed=4, rows=6, cols=3, t=.014, side=(0, 0, 1), out=(-1, 0, 0)); tail(p, (-.675, .40, .12), (-.71, .10, .05), .12, WR(p=8, seed=14), z=.015, seed=7, rows=5, cols=3, t=.014, side=(0, 0, 1), out=(-1, 0, 0)); return p
def anklecords():
    p = Piece('AnkleCord', 'Right Leg', 1.05)
    for y, m in ((-.22, M('rope', GREY, 1, p=9, q=7, h=.018)), (-.31, M('rope', '#5a4a3c', 0, p=12, q=7, h=.014)), (-.40, M('rope', GREY, 1, p=9, q=7, h=.018))): P, N = ringrect(.640, .640, .17, lambda x, z: y + .015 * np.sin(x * 4 + z * 5 + y * 30), 4, 2); p.tube(P, .036, m, 6, closed=True, up=(0, 1, 0))
    for z, r in ((-.16, .062), (.02, .070), (.20, .062)): c = A3(.71, -.40, z); p.ball(c, r, GO(), 8, 6); p.rbox(c + A3(r * .7, -r * .62, 0), (r * .22, r * .7, .012), M('metal', '#191714', rust=0), basis(unit((.75, -.6, 0))), .004, 1)
    return p
# ================================================================ g: back
def sling():
    p = Piece('SlingStrap', 'Torso', .85); K = [(.54, 1.37, .02), (.52, 1.28, -.48), (.44, 1.0, -.78), (.20, .50, -.90), (-.20, .02, -.94), (-.62, -.32, -.90), (-.98, -.50, -.74), (-1.17, -.58, -.38), (-1.18, -.58, .10), (-1.12, -.50, .52), (-.80, -.26, .72), (-.30, .16, .735), (.16, .62, .735), (.46, 1.04, .72), (.55, 1.28, .46)]
    P = spline(K, 44, True); p.strap(P, CORE(P), .17, .028, LT(), crown=.004); q = P[11]; n = CORE(P[11:12])[0]; t = unit(P[12] - P[10]); p.buckle(q + n * .03, np.stack([t, np.cross(n, t), n], 1), .15, .19); return p
def bigscroll():
    p = Piece('BigScroll', 'Torso', .85); d = unit((.86, .50, 0)); c = A3(0, .20, 1.01); scroll(p, c, d, 1.75, .235, (.45, -.45), up=(0, 0, 1), n_=16); B = axis(d, (0, 0, 1)); p.lathe([(.236, -.20), (.252, -.19), (.252, .19), (.236, .20)], PA('#a3946f', ink=2, iw=.4) if 0 else M('cloth', GREY, 1, trim=.05, fold=.4), c, B, 14)
    for s in (.62, -.62): p.tube([c + d * s + B @ A3(.262 * cos(a), 0, .262 * sin(a)) for a in np.linspace(0, 2 * pi, 15)[:-1]], .026, M('rope', '#8a7049', 0, p=12, q=8, h=.012), 6, closed=True, up=d)
    P = c + A3(0, 0, .262); knot(p, P + d * .0, (0, 0, 1), M('rope', '#8a7049', 0, p=10, h=.010), ((-.10, -.34, .03), (.09, -.26, .05)), r=.07, wd=.05, t=.03); return p
def gourd():
    p = Piece('Gourd', 'Torso', .95); B = axis(unit((.26, .96, 0)), (0, 0, 1)); c = A3(.02, .02, 1.10); p.lathe([(0, -.62), (.20, -.60), (.36, -.47), (.415, -.27), (.38, -.06), (.27, .10), (.205, .19), (.225, .28), (.275, .40), (.262, .53), (.18, .63), (.095, .69), (.085, .74), (.105, .765)], M('clay', '#a2794a', 0, vert=1), c, B, 20, smooth=60); p.lathe([(.082, .74), (.075, .80), (.095, .84), (.085, .90), (0, .915)], M('wood', '#6d4d2f', 0), c, B, 10)
    for y, r in ((.17, .222), (.205, .226)): p.tube([c + B @ A3(r * cos(a), y, r * sin(a)) for a in np.linspace(0, 2 * pi, 17)[:-1]], .026, M('rope', GREY, 1, p=12, q=8, h=.012), 6, closed=True, up=(0, 1, 0))
    q = c + B @ A3(0, .18, .24) if (B @ A3(0, 0, 1))[2] > 0 else c + B @ A3(0, .18, -.24); p.ball(q + A3(0, 0, .02), .055, M('rope', GREY, 1, p=12, h=.01), 7, 5); tassel(p, q + A3(.02, -.03, .04), .42, .055, unit((.08, -1, .30)), cord=.16); tassel(p, q + A3(-.03, -.03, .04), .32, .050, unit((-.16, -1, .32)), cord=.12)
    P = [c + B @ A3(.42 * cos(a), -.27 + .02 * sin(3 * a), .42 * sin(a)) for a in np.linspace(0, 2 * pi, 21)[:-1]]; N = np.array(P) - c; N = N - np.outer(N @ B[:, 1], B[:, 1]); p.strap(np.array(P), N, .11, .018, CT(trim=.022, stitch=0, fold=.4)); return p
def travelpack():
    p = Piece('TravelPack', 'Torso', .72); m = CV(fold=1.2, dir=(2, 3)); p.rbox((0, .02, .96), (1.16, 1.02, .46), m, b=.09, seg=2, skip=('z-',)); p.rbox((0, .44, 1.02), (1.20, .22, .46), m, b=.06, seg=2, puff=.02); p.rbox((0, .28, 1.235), (1.16, .40, .05), m, b=.02, puff=.04, skip=('z-',)); z = (0, 0, 1)
    pouch(p, (-.29, -.24, 1.20), (.46, .40, .14), z, LF(), LF(), 1, sg=1); pouch(p, (.29, -.24, 1.20), (.46, .40, .14), z, LF(), LF(), 1, sg=1)
    for x in (-.30, .30): p.rbox((x, .22, 1.285), (.08, .50, .025), LD(), b=.008, seg=1); p.buckle((x, .08, 1.30), np.eye(3), .12, .10)
    c = A3(0, .72, .98); p.lathe([(0, -.66), (.09, -.665), (.10, -.65), (.17, -.655), (.185, -.63), (.19, 0), (.185, .63), (.17, .655), (.10, .65), (.09, .665), (0, .66)], M('knit', '#8f8a7c', 0, stitch=0, fold=1.4, dir=(3, 1)), c, axis((1, 0, 0), (0, 0, 1)), 14, smooth=50)
    for x in (-.36, .36): p.strap([c + A3(x, .20 * cos(a), .20 * sin(a)) for a in np.linspace(0, 2 * pi, 15)[:-1]], [(0, cos(a), sin(a)) for a in np.linspace(0, 2 * pi, 15)[:-1]], .075, .016, LD())
    return p
def shortcape():
    p = Piece('ShortCape', 'Torso', .62); G = []; n = 21
    for t in np.linspace(0, 1, 9): y = 1.22 - 1.86 * t; hw = .74 + .46 * sm(0, .30, t) + .10 * t; x = np.linspace(-1, 1, n); f = np.sin(x * 11 + 1.5 * t) * .045 * sm(.05, .6, t) + np.sin(x * 23 + t) * .014 * t; G.append(np.stack([x * hw, y - .06 * np.cos(x * 5) * t - .10 * (x * x) * (1 - t) * (t < .2), .80 + .16 * t - .32 * np.abs(x) ** 3 * (1 - t * .75) + f], 1))
    p.sheet(np.array(G), .034, CT(fold=1.6, dir=(5, .9), trim=.10), back=True, out=('d', (0, 0, 1))); m = CT(fold=1.3, dir=(1.2, 5), stitch=0); wound(p, 1.17, .90, .86, .115, 1.35, m, 21, tilt=.06); p.lathe([(.12, 0), (.115, .025), (.075, .045), (.06, .03), (0, .05)], GO(), (0, 1.08, -.985), axis((0, .1, -1)), 14); return p
def umbrella():
    p = Piece('Umbrella', 'Torso', .9); d = unit((-.62, .78, 0)); c = A3(0, .22, .95); B = axis(d, (0, 0, 1)); G = []
    for h, r in ((-.62, .060), (-.58, .125), (-.30, .150), (.10, .135), (.50, .095), (.74, .050)): G.append([c + B @ A3(r * (1 + .16 * (-1) ** i) * cos(a), h, r * (1 + .16 * (-1) ** i) * sin(a)) for i, a in enumerate(np.linspace(0, 2 * pi, 21)[:-1])])
    p.grid(np.array(G), M('paper', '#cdc4b2', 1, edge=0), cc=True, out=c, smooth=20); w = M('wood', '#6d4d2f', 0); p.tube([c + d * -1.02, c + d * -.60], .034, w, 8); p.tube([c + d * .70, c + d * .93], [.030, .022], w, 8); p.lathe([(.048, .72), (.056, .74), (.040, .80)], GO(), c, B, 10); p.lathe([(.040, -1.05), (.052, -1.03), (.040, -.99)], GO(), c, B, 10)
    p.lathe([(.040, -.98), (.044, -.97), (.044, -.78), (.040, -.77)], M('wrap', GREY, 1, p=18.), c, B, 9)
    for h, r in ((-.34, .178), (.12, .163)): p.tube([c + B @ A3(r * cos(a), h, r * sin(a)) for a in np.linspace(0, 2 * pi, 13)[:-1]], .018, M('rope', '#5a4a3c', 0, p=16, h=.008), 5, closed=True, up=d)
    return p
def toolroll():
    p = Piece('ToolRoll', 'Torso', 1.0); c = A3(0, -.36, .92); X_ = axis((1, 0, 0), (0, 0, 1)); p.lathe([(0, -.60), (.10, -.61), (.12, -.60), (.185, -.60), (.195, -.58), (.195, .58), (.185, .60), (.12, .60), (.10, .59), (0, .60)], LT(stitch=1, at=.05), c, X_, 14, smooth=50); p.rbox(c + A3(0, .02, .19), (1.12, .16, .03), LT(), b=.012, seg=1)
    for x in (-.36, .36): p.strap([c + A3(x, .205 * cos(a), .205 * sin(a)) for a in np.linspace(0, 2 * pi, 15)[:-1]], [(0, cos(a), sin(a)) for a in np.linspace(0, 2 * pi, 15)[:-1]], .10, .02, LD()); p.buckle(c + A3(x, -.02, .235), np.stack([A3(0, 1, 0), A3(1, 0, 0), A3(0, 0, 1)], 1), .12, .12); p.rbox((x, -.62, .775), (.10, .52, .04), LD(), b=.01, seg=1)
    for i, (y, z, L, m) in enumerate(((.07, .05, .26, ME()), (-.05, .07, .20, M('wood', WOOD)), (.02, -.07, .30, M('wrap', '#8c8577', 0, p=24.)), (-.08, -.05, .17, ME()))): p.tube([c + A3(.58, y, z), c + A3(.60 + L, y, z)], [.032, .026], m, 6)
    q = c + A3(.94, .02, -.07); p.tube([q + A3(.05 * cos(a), .05 * sin(a), 0) for a in np.linspace(0, 2 * pi, 11)[:-1]], .014, ME(), 5, closed=True, up=(0, 0, 1)); return p
def chest():
    p = Piece('MedicineChest', 'Torso', .78); w = lambda s_, c='#8a6238', **k: M('wood', c, 0, seed=s_, **k); p.rbox((0, .12, .98), (1.02, 1.26, .50), w(1, dir='v'), b=.02, seg=1, skip=('z-',)); p.rbox((0, .775, .99), (1.12, .07, .60), w(2), b=.015, seg=1); p.rbox((0, -.53, .99), (1.08, .06, .56), w(3), b=.015, seg=1); k = None
    for j, y in enumerate((.50, .13, -.25)):
        for x in ((-.245, .245) if j else (0,)):
            W_ = .46 if j else .94; p.rbox((x, y, 1.235), (W_, .33, .035), w(5 + j * 2 + (x > 0), '#a27a49'), b=.012, seg=1, skip=('z-',)); p.tube([(x + .055 * cos(a), y - .03 + .055 * sin(a), 1.272) for a in np.linspace(0, 2 * pi, 11)[:-1]], .013, GO(), 5, closed=True, up=(0, 0, 1)); p.rivet((x, y + .03, 1.25), (0, 0, 1), .022, GO())
    for x in (-.49, .49):
        for y in (.68, -.45): p.rbox((x, y, 1.225), (.12, .13, .05), GO(), b=.01, seg=1)
    p.strap([(x, y, z) for x, y, z in ((.0, .82, .72), (0, .825, 1.0), (0, .82, 1.29), (0, .74, 1.305))], [(0, 1, 0), (0, 1, 0), (0, .7, .7), (0, 0, 1)], .24, .016, CT(trim=.03, fold=.4), closed=False); G = [[(x, .74 - t * .34, 1.30 + .012 * sin(t * 6 + x * 9)) for x in (-.12, 0, .12)] for t in np.linspace(0, 1, 5)]; p.sheet(np.array(G), .014, CT(trim=.03, fold=.4), out=('d', (0, 0, 1))); return p
# ================================================================ h: waist
def twin():
    p = Piece('TwinPouches', 'Torso', 1.15); ks = pouch(p, (.70, -.90, -.80), (.46, .42, .18), (0, 0, -1)); p.rbox((.70, -.80, -.80), (.10, .30, .05), LD(), b=.012, seg=1); [p.again(k, mirror=True) for k in range(len(p.parts))]; return p
def toolbelt():
    p = Piece('ToolBelt', 'Torso', 1.0); y = lambda x, z: -.96 - .07 * x; P, N = ringrect(1.12, .85, .22, y, 3, 6); p.strap(P, N, .15, .026, LT(), crown=.003); at = lambda x, z_: A3(x, -.96 - .07 * x, z_); p.buckle(at(.12, -.875), np.stack([A3(1, 0, 0), A3(0, 1, 0), A3(0, 0, -1)], 1), .17, .20)
    for i, x in enumerate((-.86, -.70, -.54, -.38)): c = at(x, -.91); p.lathe([(.055, -.13), (.062, -.12), (.062, .06), (.055, .07)], LF(stitch=0), c, n=9); p.lathe([(0, .19), (.030, .185), (.036, .16), (.036, .05)], M('metal', '#5c5b58') if i % 2 else M('paint', '#7a2f25', chip=.4), c, n=8)
    pouch(p, at(.70, -.87), (.42, .36, .17), (0, 0, -1), LF(), LF(), sg=1); pouch(p, at(.50, .87), (.50, .36, .18), (0, 0, 1), LF(), LF(), sg=1); pouch(p, at(-.50, .87), (.50, .36, .18), (0, 0, 1), LF(), LF(), sg=1); return p
def hipscrolls():
    p = Piece('HipScrolls', 'Torso', 1.15); p.rbox((0, -.86, .84), (.62, .52, .06), LF(), b=.02, skip=('z-',)); ks = scroll(p, (0, -.735, .985), (1, 0, 0), .98, .115, (0,), up=(0, 0, 1)); [p.again(k, rx(120), (.05, -.975, .985), about=(0, -.735, .985)) for k in ks]
    for x in (-.24, .24): Q = spline([(x, -.58, .87), (x, -.62, 1.02), (x, -.735, 1.112), (x, -.855, 1.075), (x, -.975, 1.112), (x, -1.09, 1.02), (x, -1.12, .87)], 16); g = np.gradient(Q, axis=0); p.strap(Q, np.stack([0 * g[:, 0], g[:, 2], -g[:, 1]], 1), .085, .018, LD(), closed=False, ends=False)
    return p
def flask():
    p = Piece('BambooFlask', 'Torso', 1.2); c = A3(-.62, -1.00, .93); B = axis(unit((.10, 1, .04)), (0, 0, 1)); g = M('wood', '#d3cbb6', 1, dir='v', seed=4); p.lathe([(0, -.36), (.125, -.36), (.142, -.345), (.142, -.32), (.132, -.30), (.132, -.05), (.146, -.035), (.146, .0), (.132, .015), (.132, .27), (.142, .285), (.142, .32), (.120, .335), (.05, .34)], g, c, B, 14, smooth=50); p.lathe([(.048, .33), (.048, .40), (.066, .41), (.066, .46), (0, .47)], M('wood', '#6d4d2f'), c, B, 9)
    for h in (.21, -.17): p.tube([c + B @ A3(.146 * cos(a), h, .146 * sin(a)) for a in np.linspace(0, 2 * pi, 13)[:-1]], .017, M('rope', '#5a4a3c', 0, p=16, h=.008), 5, closed=True, up=(0, 1, 0))
    p.tube(spline([c + A3(-.12, .21, .05), c + A3(-.05, .36, -.06), (-.62, -.74, .80), c + A3(.10, .36, -.06), c + A3(.14, .21, .05)], 14), .016, M('rope', '#5a4a3c', 0, p=16, h=.008), 5); tassel(p, c + A3(.13, .19, .07), .30, .036, cord=.05); return p
def papertags():
    p = Piece('PaperTags', 'Torso', 1.25); c = A3(-.68, -.84, -.92); p.rbox(c + A3(0, .0, .04), (.12, .18, .06), LD(), basis((0, 0, -1)), .012, 1); p.tube([c + A3(.075 * cos(a), -.10 + .075 * sin(a), -.01) for a in np.linspace(0, 2 * pi, 13)[:-1]], .012, ME(), 5, closed=True, up=(0, 0, 1))
    for i, (an, z, L) in enumerate(((-16, -.012, .46), (12, -.030, .50), (-2, -.050, .44))):
        R_ = rz(an); q = c + A3(0, -.15, z); G = np.array([[q + R_ @ A3(x, -t * L, 0) + A3(0, 0, -.03 * t * t * L - .012 * sin(t * 5 + i) + .02 * x * i) for x in (.095, 0, -.095)] for t in np.linspace(0, 1, 6)]); p.sheet(G, .008, M('paper', '#cbbd9b', 0, ink=i + 1, iw=.16, icol='#7a2a20' if i == 2 else '#201c1b'), back=True, out=('d', (0, 0, -1)))
    p.tube([c + A3(0, -.12, -.03), c + A3(.02, -.22, -.075), c + A3(.06, -.34, -.08)], .012, M('rope', GREY, 1, p=20, h=.004), 4); return p
def hipcloth():
    p = Piece('HipCloth', 'Right Leg', .85); c = CT(fold=1.4, dir=(3.5, 1), trim=.08); tail(p, (.70, 1.02, .0), (.76, -.12, .02), .86, c, z=.045, seed=12, rows=10, cols=9, t=.03, side=(0, 0, 1), out=(1, 0, 0), flare=1.08); p.rbox((.70, 1.03, 0), (.74, .12, .06), LF(), basis((1, 0, 0)), .02, 2); [p.rivet((.735, 1.03, z), (1, 0, 0), .024) for z in (-.28, 0, .28)]; return p
def rearcloth():
    p = Piece('RearCloth', 'Torso', .85); return p

H1 = lambda n, l, t=0: {n: [(n, l, t)]}
two = lambda n, a, b, t=1: {n: [(n, a, 0), (n, b, t)]}
SETS.update({
    'acc_b': (lambda: [browguard(), hood(), cowl(), bandcap(), bandtilt(), longtails(), bandthigh(), hairsticks()], {**H1('BrowGuard', H_), **H1('HoodUp', H_), **H1('Cowl', H_), **H1('BandCap', H_), **H1('BandTilt', H_), **H1('LongTails', H_), **H1('BandThigh', LL), **H1('HairSticks', H_)}),
    'acc_c': (lambda: [flowerpin(), featherpin(), circlet(), tagears(), ringears(), dropears(), steelmask(), eyepatch(), glasses('RoundGlasses', 0), glasses('DarkGlasses', 1), filtermask(), jawwrap(), eyewrap(), plaster(), needle()], {n: [(n, H_, 0)] for n in ('FlowerPin', 'FeatherPin', 'CordCirclet', 'TagEarrings', 'RingEarrings', 'DropEarrings', 'SteelMask', 'Eyepatch', 'RoundGlasses', 'DarkGlasses', 'FilterMask', 'JawWrap', 'EyeWrap', 'NosePlaster', 'GrassStalk')}),
    'acc_d': (lambda: [strawhat(), slats(), sidemask(), onijaw(), muffler(), kerchief(), ropecollar()], {**{n: [(n, H_, 0)] for n in ('StrawHat', 'WoodMask', 'SideMask', 'OniJaw')}, **{n: [(n, T, 0)] for n in ('Muffler', 'Kerchief', 'RopeCollar')}}),
    'acc_e': (lambda: [beads(), fangs(), dogtags(), stone(), handwraps(), beadwrist(), cordwrist(), knuckles(), tasselcharm(), bells(), coins()], {**{n: [(n, T, 0)] for n in ('BeadNecklace', 'FangNecklace', 'TagNecklace', 'StoneNecklace', 'TasselCharm', 'BellCharm', 'CoinString')}, **two('HandWrap', RA, LA), **H1('BeadBracelet', RA), **H1('CordBracelet', RA), **two('KnuckleGuard', RA, LA)}),
    'acc_f': (lambda: [pauldron(), shouldercape(), rolls(), armscroll(), fullgloves(), kneepads(), holster(), thighwrap(), anklecords()], {**H1('LeatherPauldron', LA, 1), **H1('ShoulderCape', LA, 1), **two('RollPad', RA, LA), **H1('ArmScroll', RA), **two('LeatherGlove', RA, LA), **two('KneePad', RL, LL, 0), **H1('KunaiHolster', LL), **H1('ThighWrap', LL), **H1('AnkleCord', RL)}),
    'acc_g': (lambda: [sling(), bigscroll(), gourd(), travelpack(), shortcape(), umbrella(), toolroll(), chest()], {'BigScroll': [('BigScroll', T, 0), ('SlingStrap', T, 0)], 'Gourd': [('Gourd', T, 0), ('SlingStrap', T, 0)], **H1('TravelPack', T), **H1('ShortCape', T), 'Umbrella': [('Umbrella', T, 0), ('SlingStrap', T, 0)], **H1('ToolRoll', T), **H1('MedicineChest', T)}),
    'acc_h': (lambda: [twin(), toolbelt(), hipscrolls(), flask(), papertags(), hipcloth()], {**{n: [(n, T, 0)] for n in ('TwinPouches', 'ToolBelt', 'HipScrolls', 'BambooFlask', 'PaperTags')}, **H1('HipCloth', RL)}),
})
def run():
    arg = sys.argv[sys.argv.index('--') + 1:]
    if arg[0] == 'dry':
        import traceback
        for tag in arg[1:] or SETS:
            try:
                for pc in SETS[tag][0](): V = np.vstack([p['V'] for p in pc.parts]); print('DRY', tag, pc.name, 'tris', sum(len(f) - 2 for p in pc.parts for f in p['F']), 'lo', V.min(0).round(2), 'hi', V.max(0).round(2), 'nan' if np.isnan(V).any() else '', flush=True)
            except Exception: print('Error', tag, traceback.format_exc()[-900:], flush=True)
        return
    tag = arg[0]; make, wear = SETS[tag]
    if 'nobuild' in arg: info = json.load(open(f'{R}/models/{tag}.json')); bpy.ops.wm.read_factory_settings(use_empty=True)
    else: info = build(tag, make())
    if 'nopic' not in arg:
        only = [a[5:].split(',') for a in arg if a.startswith('only=')]; preview(tag, info, wear, only=only[0] if only else None, vest='both' if 'both' in arg else 'bare' not in arg, out=f'{R}/checks/{tag}_only.png' if only else None, views=((25, 6), (205, 6)) if 'side' not in arg else ((8, 4), (80, 4)))
if __name__ == '__main__': run()
