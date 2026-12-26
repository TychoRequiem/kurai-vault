"""mist_acc_waist 2026-12-26: waist and back accessories of Mist 13 to 18 (<nr>-hd-accessories.png). One new sheet, mist_acc_waist: painted at 2048, 1024 in the game.
hd.ps1 acc_mist_acc_waist.py -A "paint" -Small mist_acc_waist      tools: acc_sandwaist.py (copied from), acc_4446.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ.
All on the torso, everything above y -.63 (18: -.50), there the moving panels hinge. Distances off the body: python clear_maw.py.
Leather, cloth and paper take the dye; cord, wood, bamboo, linen and gourd skin have their own colour."""
import acc_4446 as C4
from acc_4446 import *
A = C4.A; Q = A.Q = 'mist_acc_waist'; SETS.clear()
A.SPEC = SPEC = dict(nar=(150, 8, 6.4), pch=(33, 26, 12), pfl=(34, 19, 12), peg=(48, 14, 7.4), crd=(96, 8, 6.6), rop=(128, 10, 6.6), flk=(54, 42, 7.2), cap=(54, 14, 6.6), gou=(80, 54, 6.4), bag=(92, 44, 6.8), ppr=(64, 80, 6.2), spi=(64, 12, 6.6),
                     ban=(68, 20, 8), tub=(56, 88, 6.4), umb=(80, 92, 7.6), rib=(80, 13, 7.4), hdl=(26, 60, 6.6), mat=(68, 80, 6.6), med=(60, 24, 8.4), spm=(64, 12, 6.6), lfx=(150, 8, 6.4))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
CRD, ROPE, PEG, CANE, GREEN, LINEN = '#54453c', '#857a68', '#7d6a55', '#94845f', '#6c7250', '#b5b7ba'
def calm(c, a=.8): c.ripple(.20 * a, 9, 10); c.H += .025 * c.noise(1.1, 1.3); c.C = np.clip(c.C * (1 + (.030 * c.noise(9, 10))[..., None]), 0, 1)
def row(c, pts): stitches(c, pts, (0,), 2.4, 1.3, .4)
# ---------------------------------------------------------------- paint
def paint_pouch():
    p, c = new('nar', 6101, False, 1.1, HIDE); calm(c, .7); w, h = c.w, c.h; c.H += .8 * np.sin(np.pi * S01(c.y / h)) ** .5; [row(c, [(-2, y), (w + 2, y)]) for y in (1.5, h - 1.5)]; lea(p, 1.04, .95)
    p, c = new('lfx', 6104, False, 1.1, '#38302e', 0); calm(c, .7); w, h = c.w, c.h; c.H += .8 * np.sin(np.pi * S01(c.y / h)) ** .5; [row(c, [(-2, y), (w + 2, y)]) for y in (1.5, h - 1.5)]; lea(p, 1.04, .95)
    p, c = new('pch', 6102, False, 1.5, HIDE); calm(c, 1.); w, h = c.w, c.h; row(c, [(1.9, -2), (1.9, h - 3.4), (3.6, h - 1.9), (w - 3.6, h - 1.9), (w - 1.9, h - 3.4), (w - 1.9, -2)]); [crease(c, *q) for q in ((5, 21, 12, 18, .6, 1.8), (28, 22, 21, 19, .5, 1.7))]; c.D *= 1 - .28 * sstep(20.5, 16, c.y); lea(p, 1.04, .92)
    p, c = new('pfl', 6103, False, 1.3, HIDE); calm(c, .9); w, h = c.w, c.h; row(c, [(1.8, -2), (1.8, h * .62), (4.4, h - 3.4), (10, h - 2.), (w / 2, h - 1.8), (w - 10, h - 2.), (w - 4.4, h - 3.4), (w - 1.8, h * .62), (w - 1.8, -2)]); [crease(c, *q) for q in ((7, 5, 13, 8, .5, 1.8), (27, 4, 23, 8, .45, 1.7))]; lea(p, 1.08, 1.0)
def fib(n, sd, col, sx=12, sy=.55, g=1., tint=0):
    """wood or bamboo: grain along y"""
    p, c = new(n, sd, True, .8, col, tint); q = c.noise(sx, sy); c.H += .10 * q * g; c.C = np.clip(c.C * (1 + ((.08 * q + .04 * c.noise(sx, sy * 3)) * g)[..., None]), 0, 1); return p, c
def ringline(c, y, w=.5, a=.5): c.D *= 1 - a * np.exp(-((c.y - y) / w) ** 2)
def fin(p, rough=.7, a=1.05, b=.95): clean(p, a, b, dirt=.06, rough=rough, pad=14, weave=0)
at = lambda prof, i, h: .4 + np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(prof), axis=0).T))][i] / np.hypot(*np.diff(np.array(prof), axis=0).T).sum() * (h - .8)          # where ring i of a lathe lies on its painting
def paint_bits():
    p, c = fib('peg', 6130, PEG, 12, .55); fin(p, .68); C4.rope_('crd', 6131, CRD); C4.rope_('rop', 6132, ROPE, 0, 3.4)
    p, c = fib('cap', 6133, '#5f4b3f'); ringline(c, 5.2, .35, .35); fin(p, .72)
    p, c = fib('rib', 6134, '#2c2d34', g=.6); fin(p, .6)
def paint_cane():
    p, c = fib('flk', 6140, CANE); c.D *= 1 - .20 * sstep(.55, .9, c.noise(30, 1.2)); [ringline(c, at(FLK, i, c.h), .55, .5) for i in (1, 3, 4, 6, 7)]; fin(p, .72)
    p, c = fib('tub', 6141, GREEN); k = sstep(.5, 1.6, c.noise(16, 4)); c.C = np.clip(c.C * (1 - .30 * k[..., None]) + rgb('#8d8560') * (.30 * k[..., None]), 0, 1); [ringline(c, at(TUB, i, c.h), .6, .5) for i in (2, 5)]; c.C = np.clip(c.C * (1 + .10 * np.exp(-((c.y - c.h / 2) / 1.2) ** 2))[..., None], 0, 1); fin(p, .7, 1.06, .96)
    p, c = fib('hdl', 6142, CANE); [ringline(c, at(HDL, i, c.h), .5, .5) for i in (1, 3, 4, 6)]; fin(p, .7)
    p, c = fib('mat', 6143, CANE); n = 17; q = c.x / c.w * n; t = q % 1; r = np.random.default_rng(7).uniform(-.10, .10, n); c.C = np.clip(c.C * (1 + r[np.floor(q).astype(int) % n])[..., None], 0, 1); c.H += 1.3 * np.sin(np.pi * t) ** .6; c.D *= 1 - .50 * np.exp(-(np.minimum(t, 1 - t) / .09) ** 2)
    for y in (9, 11, c.h - 11, c.h - 9): thread(c, np.exp(-((c.y - y) / .45) ** 2) * sstep(.12, .3, np.minimum(t, 1 - t)), '#6b5f4c', .8)          # threads that hold the reeds
    fin(p, .76, 1.05, 1.0)
    for n, sd, col in (('spi', 6144, LINEN), ('spm', 6145, CANE)):          # ends of a roll: y 0 = rim, 12 = middle
        p, c = new(n, sd, True, .8, col, 0); [ink(c, [(-2, y), (66, y + 2.2)], .30, .50) for y in (1.0, 3.2, 5.4, 7.6)]; c.D *= 1 - .3 * sstep(9, 12, c.y); fin(p, .85)
GCOL, UN = '#7d6448', 9
def paint_round():
    p, c = new('gou', 6150, True, 1.6, GCOL, 0); m = c.noise(5, 5); c.C = np.clip(c.C * (1 + (.15 * m + .08 * c.noise(1.4, 1.4))[..., None]), 0, 1); c.H += .05 * c.noise(2, 2); ringline(c, at(GOU, 5, c.h), 1.8, .40); fin(p, .62, 1.08, .88)
    p, c = new('bag', 6151, True, 1.7); y = at(BAG, 4, c.h); q = c.x / c.w * 2 * np.pi; e = np.where(c.y < y, np.exp(-((c.y - y) / 5) ** 2), np.exp(-(c.y - y) / (7 + 3 * np.sin(3 * q + 1)))); g = np.sin(15 * q + .9 * np.sin(4 * q)); c.H += 1.5 * e * g; c.D *= 1 - .30 * e * sstep(.1, -.8, g); ringline(c, y, 1.6, .35); [crease(c, *k) for k in ((14, y + 24, 26, y + 19, .45, 2.6), (60, y + 25, 48, y + 20, .45, 2.6))]; ringline(c, at(BAG, 2, c.h) + 1.4, .3, .3); fine(p, 1.08, .88)
    p, c = new('ppr', 6152, True, 1.4, LINEN, 0); w, h = c.w, c.h; c.C = np.clip(c.C * (1 + (.025 * c.noise(7, 7))[..., None]), 0, 1); m = c.rect(20, -9, w - 1, h + 9); c.layer(m, LINEN, .8, tint=0, shadow=.45); ink(c, [(20, -2), (20, h + 2)], .35, .35); [ink(c, [(-2, y), (w + 2, y)], .25, .16) for y in (3, h - 3)]
    b = c.rect(-9, 23, w + 9, h - 23); c.layer(b, CLO, 1.1, tint=1, shadow=.6); c.hem(b, 1., .6); [row(c, [(-2, y), (w + 2, y)]) for y in (25, h - 25)]; clean(p, 1.05, .98, dirt=.05, rough=.85, pad=14)
    p, c = new('ban', 6153, True, 1.3, LINEN, 0); [(c.layer(c.rect(-9, y, c.w + 9, 60), LINEN, .5, tint=0, shadow=.35), ink(c, [(-2, y + d), (c.w + 2, y + e)], .25, .34)) for y, d, e in ((5.5, 0, 0), (10.5, 0, 0), (15.2, 0, 0))]; ink(c, [(34, -2), (31, 9), (35, 22)], .4, .40); clean(p, 1.05, .93, dirt=.05, rough=.88, pad=14)
def paint_umbrella():
    p, c = new('umb', 6160, True, .9, HIDE); w, h = c.w, c.h; t = np.abs((c.x / w * UN) % 1 - .5) * 2          # 1 = ridge (a rib under the paper), 0 = valley
    c.C = np.clip(c.C * (1 + (.030 * c.noise(6, 9) + .030 * c.noise(.8, 14))[..., None]), 0, 1); c.D *= 1 - .42 * sstep(.45, .0, t); c.H += .7 * np.exp(-((1 - t) / .14) ** 2); c.D *= 1 + .10 * np.exp(-((1 - t) / .10) ** 2)
    for y0, y1 in ((h - 12.5, h - 7.), (h - 15.6, h - 14.3)): c.layer(c.rect(-9, y0, w + 9, y1, .25), LINEN, .3, tint=0, keep=1, shadow=.2)          # pale ring round the paper
    ringline(c, h - 1.2, .7, .5); ringline(c, 2, 1.2, .35); clean(p, 1.0, 1.04, dirt=.05, rough=.80, pad=14, weave=0)
def paint_case():
    p, c = fib('med', 6170, '#e9e4de', 12, .5, 1.1, 1); [ringline(c, at(MED, i, c.h), 1.0, .55) for i in (5, 9)]; [ink(c, [(-2, at(MED, i, c.h)), (c.w + 2, at(MED, i, c.h))], .3, .25) for i in (3, 6, 7, 10)]; fin(p, .80, 1.10, .92)
PAINTERS = [paint_pouch, paint_bits, paint_cane, paint_round, paint_umbrella, paint_case]
# ---------------------------------------------------------------- mesh
TS = [.03, .97, 1.03, 1.5, 2., 2.5, 2.97, 3.03, 3.97, 4.03, 5., 5.97, 6.03]
# profiles of the turned bodies: (height, radius) from the top down
FLK = [(.200, .080), (.180, .118), (.166, .133), (.150, .122), (-.035, .122), (-.050, .134), (-.066, .122), (-.240, .122), (-.256, .132), (-.268, .116), (-.270, .004)]
TUB = [(.600, .108), (.592, .115), (.030, .113), (.013, .125), (-.013, .125), (-.030, .113), (-.592, .115), (-.600, .108)]
HDL = [(.74, .040), (.50, .040), (.488, .050), (.472, .040), (.26, .040), (.248, .050), (.232, .040), (.03, .042), (.0, .047), (-.003, .004)]
GOU = [(.245, .030), (.228, .058), (.180, .096), (.128, .107), (.078, .090), (.042, .070), (.006, .098), (-.042, .148), (-.098, .168), (-.158, .156), (-.206, .110), (-.232, .05), (-.235, .004)]
BAG = [(.205, .004), (.245, .085), (.262, .108), (.225, .092), (.185, .054), (.150, .088), (.08, .146), (-.03, .186), (-.12, .188), (-.195, .148), (-.236, .07), (-.240, .004)]
MED = [(.158, .004), (.158, .112), (.146, .138), (.070, .145), (.066, .130), (.059, .130), (.055, .145), (-.032, .145), (-.036, .130), (-.043, .130), (-.047, .145), (-.140, .141), (-.155, .116), (-.156, .004)]
def girdle(M, pc, y, h, of, ob, os, slope=0., mid=1):
    """closed strap round the waist: of, ob, os = distance off the body in front, behind and at the side; slope = higher on the wearer's right"""
    p = P[pc]; w = 64; e = h * .09; uf = lambda t: np.abs((np.asarray(t, float) * 64 / w + 1) % 2 - 1) * w + 1; ys = [y + h / 2, y + h / 2 - e] + [y] * mid + [y - h / 2 + e, y - h / 2]
    def off(t, yy): t = np.asarray(t, float) % 6; return np.where((t < 1) | ((t > 3) & (t < 4)), os, np.where(t < 3, of, ob)) - .018 * (abs(np.mean(yy) - y) > h * .45)
    sheet(M, p, 1, .5, TS, ys, off, y + h / 2, gain=.3, tuck=(1, 1), kv=(p.h - 1) / (h * 64), uf=uf, mod=(lambda g, yy, t: g + np.stack([0 * g[:, 0], slope * g[:, 0], 0 * g[:, 0]], 1)) if slope else None)
def st_(M, pc, pts, nr, wd, th=.016, ends=False, rep=None): A.st(M, pc, pts, nr, wd, th, ends=ends, rep=rep)
R180 = rot_y(180); ZB = .5 + .168          # back of the things that hang over the waist wrap (.15) or over the rope belt of 16
def loop(M, x, y0, w=.075, top=-.045, zb=ZB, pc='nar'):
    """leather loop from the back of a pouch up over the wrap or belt and in behind it"""
    st_(M, pc, [(x, y0, zb + .030), (x, top - .055, zb + .010), (x, top - .008, zb - .004), (x, top, zb - .040), (x, top - .030, zb - .095)], [(0, 0, 1), (0, .1, 1), (0, .7, .7), (0, 1, .1), (0, .8, -.6)], w, .014)
def togglepouch():
    """13, 16, 17: leather belt pouch, curved flap, wooden toggle through a leather tab; two loops over the wrap"""
    M = Mesh('TogglePouch', 'Torso'); x = .50; W, H, D = .52, .405, .150; c = A3(x, -.390, ZB); pillow(M, P['pch'], c, (W, H, D), R180, (5, 5), .5, edge=.88); [loop(M, x + s * .145, c[1] + H / 2 - .02) for s in (1, -1)]
    fu = np.array([0, .06, .22, .5, .78, .94, 1.]); ed = np.array([.60, .82, .97, 1., .97, .82, .60]); fh = .270; top = c + A3(0, H / 2 + .012, 0); v = [(0, .015), (.07, D + .004), (.35, D + .026), (.75, D + .028), (1., D + .022)]
    G = np.array([[top + A3((a - .5) * (W + .026), -max(0, k - .05) * e * fh, d - .018 * (abs(a - .5) == .5)) for a, e in zip(fu, ed)] for k, d in v]); n = np.broadcast_to(A3(0, .15, 1.), G.shape); A.shell(M, 'pfl', G, np.repeat((fu * 33.4 + .3)[None], len(v), 0), np.array([k for k, _ in v])[:, None] * ed[None] * 18.2 + .4, n, .020)
    t = c + A3(0, -.045, D + .052); lathe(M, 'peg', t, [(.098, .010), (.090, .024), (.0, .028), (-.090, .023), (-.098, .009)], axis=(1, .10, 0), n=7)
    st_(M, 'nar', [t + A3(0, .078, -.036), t + A3(0, .040, .004), t + A3(0, 0, .033), t + A3(0, -.040, .004), t + A3(0, -.085, -.050)], [(0, .2, 1), (0, .7, .8), (0, 0, 1), (0, -.7, .8), (0, -.2, 1)], .058, .012, ends=True); return M.finish(52)
def wind(M, c, ax, s, r, wd=.040, th=.020, n=9, sq=1.):
    """one turn of cord round a roll that lies in the plane of the back; s = place along the axis, sq = depth"""
    a = vg.un(ax); w = A3(0, 0, 1); u = np.cross(w, a); q = np.linspace(0, 2 * np.pi, n + 1) + .3; cord(M, 'crd', [c + a * s + (u * np.cos(t) + w * np.sin(t) * sq) * r for t in q], [u * np.cos(t) + w * np.sin(t) for t in q], wd, th)
def knot(M, k, tails, r=.034, ax=(1, 0, 0), pc='crd'):
    """small knot with hanging ends: tails = lists of points from the knot"""
    lathe(M, pc, k, [(.036, .012), (.018, r), (-.018, r), (-.036, .012)], axis=ax, n=6); [hs(M, pc, [k + A3(*q) for q in t], .014) for t in tails]
def hang(M, x, p0, z, top=-.045, zin=.10):
    """cord from p0 up over the edge of a wrap or sash and in behind it; z = just outside it"""
    hs(M, 'crd', [p0, (x, top - .07, z + .012), (x, top, z - .012), (x, top - .012, z - zin)], .015)
def caneflask():
    """13: bamboo flask with wooden stopper, cord round the neck"""
    M = Mesh('CaneFlask', 'Torso'); x = -.50; c = A3(x, -.325, ZB + .137); ax = (.05, 1, 0); lathe(M, 'flk', c, FLK, axis=ax, n=11); lathe(M, 'cap', c, [(.283, .004), (.283, .066), (.272, .076), (.222, .073), (.196, .066)], axis=ax, n=9)
    for y in (.196, .222): A.ring3(M, 'crd', c + A3(.05 * y, y, 0), (1, 0, 0), (0, 0, 1), .086, .086, .015, 8, 4)
    for s in (1, -1): hang(M, x + s * .105, c + A3(s * .085, .205, -.01), ZB)
    hs(M, 'crd', [c + A3(.085, .205, .03), c + A3(.150, .150, .055), c + A3(.172, .02, .05), c + A3(.165, -.090, .045), c + A3(.145, -.115, .05), c + A3(.138, -.05, .075), c + A3(.128, .10, .075), c + A3(.070, .200, .065)], .014); return M.finish(52)
def hipgourd():
    """17: gourd, cork, cord round the middle"""
    M = Mesh('HipGourd', 'Torso'); x = -.50; c = A3(x, -.365, ZB + .160); ax = (-.05, 1, 0); lathe(M, 'gou', c, GOU, axis=ax, sq=(1, .93), n=12); lathe(M, 'cap', c, [(.312, .004), (.310, .034), (.238, .030)], axis=ax, n=7)
    for y in (.030, .056): A.ring3(M, 'crd', c + A3(-.05 * y, y, 0), (1, 0, 0), (0, 0, 1), .082, .078, .015, 8, 4)
    for s in (1, -1): hs(M, 'crd', [c + A3(s * .078, .045, -.01), c + A3(s * .118, .15, -.05), (x + s * .115, -.115, ZB + .012), (x + s * .105, -.045, ZB - .012), (x + s * .105, -.057, ZB - .10)], .015)
    knot(M, c + A3(.02, .043, .088), [[(.01, 0, .01), (.040, -.060, .055), (.055, -.150, .070)], [(-.01, 0, .01), (-.020, -.070, .062), (-.010, -.175, .078)]]); return M.finish(56)
def drawbag():
    """14: drawstring bag of cloth, hangs over the waist band"""
    M = Mesh('DrawBag', 'Torso'); x = .62; c = A3(x, -.365, .5 + .170 + .150); lathe(M, 'bag', c, BAG, sq=(1, .80), n=14)
    for y in (.176, .200): A.ring3(M, 'crd', c + A3(0, y, 0), (1, 0, 0), (0, 0, 1), .066, .056, .015, 8, 4)
    for s in (1, -1): hang(M, x + s * .05, c + A3(s * .045, .19, -.03), .5 + .160, .045, .08)
    k = c + A3(.02, .186, .070); knot(M, k, [[(.01, 0, .01), (.030, -.07, .065), (.040, -.185, .092)], [(-.01, 0, .01), (-.028, -.08, .068), (-.030, -.235, .096)]])
    for e in (k + A3(.041, -.20, .092), k + A3(-.030, -.25, .096)): lathe(M, 'crd', e, [(.022, .010), (.008, .024), (-.026, .017), (-.028, .003)], n=5)
    return M.finish(56)
def rollends(M, pc, c, ax, L, r, n=10):
    for s in (1, -1): lathe(M, pc, c + vg.un(ax) * s * L, [(-.012, r * .99), (.004, r * .80), (-.004, .004)], axis=vg.un(ax) * s, n=n)
def bandscroll():
    """14: paper scroll in a dark cloth band, lies at the back on the waist band, two cords over it"""
    M = Mesh('BandScroll', 'Torso'); ax = vg.un(A3(1, -.07, 0)); r, L = .112, .56; c = A3(-.24, -.285, .5 + .197 + r); lathe(M, 'ppr', c, [(L - .008, r * .80), (L, r * .97), (L * .52, r), (L * .50, r * 1.07), (-L * .50, r * 1.07), (-L * .52, r), (-L, r * .97), (-L + .008, r * .80)], axis=ax, n=12); rollends(M, 'spi', c, ax, L - .006, r * .84)
    for s in (1, -1): x = s * .20; wind(M, c, ax, x, r * 1.07); hang(M, c[0] + x, c + ax * x + A3(0, r * 1.07, -.01), .5 + .200, .045, .12)
    for d in (-.024, .024): wind(M, c, ax, d, r * 1.07)
    k = c + A3(0, .02, r * 1.07 + .026); knot(M, k, [[(.01, 0, .0), (.050, -.05, .012), (.075, -.135, -.018)], [(-.01, 0, .0), (-.030, -.06, .012), (-.035, -.165, -.030)]]); return M.finish(54)
def waproll():
    """15: roll of bandage in a cord round the waist"""
    M = Mesh('WrapRoll', 'Torso'); y = -.330; girdle(M, 'crd', y, .052, .110, .106, .066, 0., 0); r, H = .148, .140; x = .52; c = A3(x, -.462, .5 + .128 + r); lathe(M, 'ban', c, [(H - .010, r * .84), (H, r * .95), (H - .010, r), (-H + .010, r), (-H, r * .95), (-H + .010, r * .84)], n=12); rollends(M, 'spi', c, (0, 1, 0), H - .008, r * .86)
    for d in (.018, -.018): A.ring3(M, 'crd', c + A3(0, d - .01, 0), (1, 0, 0), (0, 0, 1), r + .008, r + .008, .015, 11, 4)
    for s in (1, -1): hs(M, 'crd', [c + A3(s * .09, .0, -r * .80), c + A3(s * .085, .10, -r * .98), (x + s * .06, y + .034, .5 + .118), (x + s * .05, y + .034, .5 + .075)], .014)
    knot(M, c + A3(0, -.008, r + .022), [[(.01, 0, 0), (.045, -.045, .010), (.055, -.115, .002)], [(-.01, 0, 0), (-.040, -.045, .010), (-.062, -.105, .002)]]); return M.finish(54)
def shoulder(M, pc, pts, r=.022, n=4): hs(M, pc, pts, r, n)
def canetube():
    """15: bamboo scroll tube with wooden ends, across the back; cord over the right shoulder and under the left arm"""
    M = Mesh('CaneTube', 'Torso'); ax = vg.un(A3(.62, .78, 0)); c = A3(.02, .27, .5 + .150 + .118); lathe(M, 'tub', c, TUB, axis=ax, n=12)
    for s in (1, -1): lathe(M, 'cap', c, [(.750, .004), (.750, .104), (.734, .124), (.596, .126), (.584, .112)], axis=ax * s, n=12); wind(M, c, ax, s * .555, .117, .042, .022)
    a, b = c + ax * .555, c - ax * .555; hs(M, 'crd', [a + A3(0, 0, -.05), (.48, .93, .665), (.50, 1.055, .625), (.50, 1.092, .46), (.50, 1.092, -.48), (.47, 1.02, -.665), (.36, .80, -.695), (.05, .46, -.715), (-.45, .16, -.680), (-.90, -.02, -.630), (-1.045, -.07, -.47), (-1.045, -.08, .47), (-.90, -.08, .60), (-.60, -.10, .625), b + A3(0, 0, -.06)], .024); return M.finish(54)
def togglecoil():
    """16: rope coil in a leather loop with a wooden toggle, on its own leather belt"""
    M = Mesh('ToggleCoil', 'Torso'); y = -.130; girdle(M, 'nar', y, .110, .172, .165, .145, 0., 0); c = A3(-.50, -.372, ZB + .105); R = rot_y(186)
    for k, (dx, dy, dz, ra, rb) in enumerate(((0, 0, .055, .125, .165), (.010, -.004, -.015, .152, .188), (-.008, .004, -.075, .128, .170), (.004, -.012, .030, .168, .196))): t = np.linspace(0, 2 * np.pi, 12); hose(M, 'rop', [c + R @ A3(dx + np.cos(q) * ra * (1 + .03 * np.sin(3 * q + k)), dy + np.sin(q) * rb, dz + .012 * np.sin(2 * q + k)) for q in t], .036, 5 if k != 2 else 4, closed=True, sub=0)
    x = c[0]; z = c[2]; st_(M, 'nar', [(x, -.110, ZB - .035), (x, -.060, ZB - .012), (x, -.075, ZB + .024), (x, -.140, z + .055), (x, -.215, z + .140), (x, -.300, z + .125), (x, -.330, z + .060)], [(0, .6, -.8), (0, 1, .3), (0, .7, .7), (0, .7, .8), (0, .1, 1), (0, -.5, 1), (0, -1, .3)], .105, .018)
    t = A3(x, -.232, z + .172); lathe(M, 'peg', t, [(.098, .010), (.090, .024), (.0, .028), (-.090, .023), (-.098, .009)], axis=(1, -.08, 0), n=7); cord(M, 'crd', [t + A3(0, .034, -.030), t + A3(0, .022, .020), t + A3(0, -.022, .020), t + A3(0, -.034, -.030)], [(0, 1, .2), (0, .5, 1), (0, -.5, 1), (0, -1, .2)], .036, .012); return M.finish(54)
def star(M, pc, B, ax, rows, n, twist=0., v=None):
    """folded paper round an axis: rows = (place, radius of the ridges, radius of the valleys) from the top down"""
    p = P[pc]; a = vg.un(ax); w = A3(0, 0, 1); u = np.cross(w, a); q = np.arange(2 * n + 1); t = q * np.pi / n; S = [r[0] for r in rows]; v = np.interp(S, [S[-1], S[0]], [p.h - .4, .4]) if v is None else np.asarray(v); G = []
    for s, ro, ri in rows: f = t + twist * (S[0] - s); r = np.where(q % 2, ri, ro); G.append(B + a * s + (np.cos(f) * r)[:, None] * u + (np.sin(f) * r)[:, None] * w)
    G = np.array(G); X = np.clip(q / (2 * n) * p.w, .1, p.w - .1); k = len(G) // 2; vg.flat(M, G, p.uv(X, 0)[0], p.uv(0, v)[1], G[k, n] - G[k].mean(0)); return G
def paperumbrella():
    """18, the eye-catcher: folded umbrella of oiled paper across the back, bamboo handle down; leather strap over the right shoulder and under the left arm"""
    M = Mesh('PaperUmbrella', 'Torso'); ax = vg.un(A3(.578, .816, 0)); B = A3(-.62, -.450, .5 + .160 + .165); f = lambda s: B + ax * s
    lathe(M, 'hdl', B, HDL, axis=ax, n=6); G = star(M, 'umb', B, ax, [(1.86, .048, .040), (1.74, .092, .060), (1.36, .132, .086), (.96, .158, .108), (.72, .168, .122)], UN, .35)
    e = G[-1]; m = f(.76); vg.flat(M, np.array([e, m + (e - e.mean(0)) * .25]), P['rib'].uv(np.linspace(.5, 79.5, 2 * UN + 1), 0)[0], P['rib'].uv(0, np.array([1., 12.]))[1], -ax)          # closed underneath
    for q in e[0:-1:2]: d = q - f(.72); hs(M, 'peg', [q - d * .10 + ax * .03, q - d * .16 - ax * .055], .015, 3)          # ends of the ribs
    lathe(M, 'rib', B, [(1.985, .004), (1.980, .030), (1.955, .046), (1.865, .052), (1.835, .066)], axis=ax, n=7)
    for s in (1.12, 1.16): wind(M, B, ax, s, .151, .042, .022, 9)
    k = f(1.14) + A3(-.03, .02, .172); knot(M, k, [[(.01, 0, 0), (.055, -.06, .012), (.085, -.17, .008)], [(-.01, 0, 0), (-.015, -.08, .014), (-.005, -.21, .012)]], .036, ax)
    st_(M, 'lfx', [(.30, .87, .66), (.42, 1.03, .645), (.48, 1.095, .54), (.50, 1.105, .10), (.50, 1.100, -.50), (.47, 1.03, -.672), (.34, .82, -.690), (-.05, .48, -.700), (-.55, .17, -.675), (-.96, .10, -.668), (-1.09, .09, -.53), (-1.09, .085, .52), (-.96, .085, .640), (-.50, .08, .655), (-.18, .14, .68)],
        [(0, 0, 1), (0, .6, 1), (0, 1, .5), (0, 1, 0), (0, 1, -.4), (0, .5, -1), (0, 0, -1), (0, 0, -1), (0, 0, -1), (-.3, 0, -1), (-1, 0, -.3), (-1, 0, .3), (-.3, 0, 1), (0, 0, 1), (0, 0, 1)], .075, .014)
    h = f(.30); wind(M, B, ax, .30, .044, .036, .016, 7); hang(M, h[0], h + A3(0, .03, -.02), .5 + .160, .072, .09); return M.finish(48)
def reedmat():
    """18: rolled reed mat, lies on the sash under the umbrella, on the wearer's right"""
    M = Mesh('ReedMat', 'Torso'); r, L = .140, .54; ax = A3(1, 0, 0); c = A3(.33, -.310, .5 + .158 + r); lathe(M, 'mat', c, [(L - .008, r * .84), (L, r * .96), (-L, r * .96), (-L + .008, r * .84)], axis=ax, n=17); rollends(M, 'spm', c, ax, L - .006, r * .88, 11)
    q = [c + A3(x, r * .55, r * .80) for x in (-L + .004, L - .004)]; p = P['mat']; e = A3(0, .82, .57); G = np.array([[a + e * -.004 + A3(0, .030, -.030) for a in q], [a + e * .020 for a in q], [a + e * .016 + A3(0, -.030, .018) for a in q], [a + A3(0, -.036, -.012) for a in q]]); vg.flat(M, G, p.uv(np.array([.6, 3.4]), 0)[0] * 0 + p.uv(np.array([2., 2.]), 0)[0] if False else np.repeat(p.uv(np.array([.4, 2., 3.6, 4.]), 0)[0][:, None], 2, 1), np.repeat(p.uv(0, np.array([1., p.h - 1.]))[1][None], 4, 0), e)          # loose edge of the mat
    for s in (-.050, 0, .050): wind(M, c, ax, -.06 + s, r + .004, .044, .022, 11)
    knot(M, c + A3(-.06, .02, r + .030), [[(.01, 0, 0), (.060, -.055, .010), (.085, -.150, -.016)], [(-.01, 0, 0), (-.040, -.065, .010), (-.050, -.170, -.026)]])
    for x in (-.36, .30): wind(M, c, ax, x, r + .002, .038, .020); hang(M, c[0] + x, c + A3(x, r + .004, -.01), .5 + .160, .072, .09)
    return M.finish(40)
def medicase():
    """18: small medicine case in layers, dark matt wood, cord with a wooden bead, over the sash in front"""
    M = Mesh('MediCase', 'Torso'); x = .70; z = -(.5 + .162 + .078); c = A3(x, -.330, z); lathe(M, 'med', c, MED, sq=(1, .52), n=14); b = A3(x, -.075, z + .035)
    for s in (1, -1): hs(M, 'crd', [c + A3(s * .148, -.13, 0), c + A3(s * .154, .05, 0), c + A3(s * .110, .172, .005), b + A3(s * .016, -.03, 0)], .013); hs(M, 'crd', [b + A3(s * .014, .03, 0), (x + s * .016, .050, -(.5 + .172)), (x + s * .016, .080, -(.5 + .150)), (x + s * .016, .070, -(.5 + .07))], .013)
    lathe(M, 'cap', b, [(.046, .014), (.030, .040), (0, .050), (-.030, .040), (-.046, .014)], n=8); return M.finish(50)
BB = {k: (f, Q) for k, f in dict(TogglePouch=togglepouch, CaneFlask=caneflask, HipGourd=hipgourd, DrawBag=drawbag, BandScroll=bandscroll, WrapRoll=waproll, CaneTube=canetube, ToggleCoil=togglecoil, PaperUmbrella=paperumbrella, ReedMat=reedmat, MediCase=medicase).items()}
if __name__ == '__main__': run('mist_acc_waist', {Q: (2048, 2048)}, PAINTERS, BB, [])