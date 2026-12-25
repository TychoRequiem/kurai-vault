"""acc42 2026-12-25: the separate accessories of Leaf 42 (42-hd-accessories.png). Sheet a42, painted at 2048, 1024 in the game. The lower half (from y = 1024) is FREE for Leaf 43 and 45: give them a file of their own that paints there (AT with y + 1024) and run this file's painters too.
hd.ps1 acc_42.py -A "paint" -Small a42      tools: acc_46.py"""
import acc_46 as A
from acc_46 import *
Q = A.Q = 'a42'; SETS.clear()
A.SPEC = SPEC = dict(wal=(54, 42, 7), wfl=(58, 34, 7), str=(150, 9, 7), pad=(40, 14, 7), kne=(128, 46, 7), cap=(36, 42, 8), kno=(24, 24, 6), tail=(14, 30, 7), pat=(40, 34, 9), crd=(96, 6, 7), rop=(96, 10, 7), whi=(32, 44, 7), brs=(20, 20, 5))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
LTH, LTD, TIE = '#5e3a2a', '#4d2f24', '#676e60'
# ---------------------------------------------------------------- paint
def bind(c, pts, w=3.0, side=1):
    """leather binding along an edge (pts), sewn"""
    d, _, _ = c.dist(pts); m = sstep(w + .25, w - .15, np.abs(d)); c.layer(m, LTH, 1.2, tint=0, keep=.4, shadow=.75, sr=1.6); c.hem(m, 1., .7); c.C = lerp(c.C, np.clip(c.C * (1 + (.10 * c.noise(3, 4))[..., None]), 0, 1), m[..., None]); q = [(x, y) for x, y in pts]; stitches(c, q, (w - .9,), 2.0, 1.1, .4, col='#b09a7c'); stitches(c, q, (-w + .9,), 2.0, 1.1, .4, col='#b09a7c'); ink(c, q, .3, .0)
FE = [(0, .86), (.62, .56), (1., .10)]          # lower edge of the flap: (across, down)
def paint_wallet():
    p, c = new('wal', 4701, False, 1.8); c.ripple(.4, 8, 7); w, h = c.w, c.h; [crease(c, *q) for q in ((8, 34, 22, 29, 1.1, 2.2), (48, 34, 36, 27, 1.1, 2.2), (30, 38, 46, 22, .9, 2.), (12, 12, 26, 20, .9, 2.))]; seamline(c, [(30, 20), (w, 19)], (1.4,), .5, .6, .4)
    bind(c, [(0, 0), (0, h), (w, h), (w, 0), (0, 0)], 3.2); c.D *= 1 - .22 * np.exp(-((c.x - w / 2) / 5) ** 2); fine(p, 1.03, .90, celshade=.18)
    p, c = new('wfl', 4702, False, 1.7); c.ripple(.35, 8, 7); w, h = c.w, c.h; [crease(c, *q) for q in ((27, 14, 10, 6, 1.1, 2.), (31, 12, 46, 4, 1.1, 2.), (26, 17, 8, 19, 1.0, 2.))]; e = [(x * w, y * h) for x, y in FE]; bind(c, [(0, -4), e[0], e[1], e[2], (w, -4)], 3.2); c.D *= 1 - .20 * np.exp(-((c.x - w / 2) / 5) ** 2); fine(p, 1.08, 1.0, celshade=.18)
def paint_leather42():
    A.band_('str', 4703, LTH, 0, (), 1.4)
    p, c = new('pad', 4704, False, 1.2, LTD, 0); A.hide(c, 1.2); w, h = c.w, c.h; c.H += .9 * np.sin(np.pi * S01(c.y / h)) ** .5; stitches(c, [(1.8, 1.8), (w - 1.8, 1.8), (w - 1.8, h - 1.8), (1.8, h - 1.8), (1.8, 1.8)], (0,), 2.2, 1.2, .4, col='#b09a7c'); fine(p, 1.08, .98, **GO)
    # round knee cap: rim, ten rivets, worn middle
    p, c = new('cap', 4705, False, 1.5, LTH, 0); A.hide(c, 1.5); w, h = c.w, c.h; q = np.hypot((c.x - w / 2) / (w / 2), (c.y - h / 2) / (h / 2)); m = sstep(.86, .90, q); c.layer(m, LTD, .9, tint=0, keep=.5, shadow=.6); c.D *= 1 - .3 * np.exp(-((q - .87) / .02) ** 2); c.D *= 1 + .14 * np.exp(-(((c.x - w * .42) / 7) ** 2 + ((c.y - h * .36) / 9) ** 2))
    for i in range(10): a = (i + .5) / 10 * 2 * np.pi; x, y = w / 2 * (1 + .74 * np.sin(a)), h / 2 * (1 - .74 * np.cos(a)); d = np.hypot(c.x - x, c.y - y); c.D *= 1 - .5 * np.exp(-((d - 1.75) / .4) ** 2); g = sstep(1.6, 1.35, d); c.layer(g, '#75797f', .4, tint=0, metal=1, shadow=.5); c.H += 1.2 * np.clip(1 - (d / 1.6) ** 2, 0, 1) ** .5
    r = np.random.default_rng(5); [ink(c, [(x, y), (x + r.uniform(-5, 5), y + r.uniform(1, 5))], .16, .25) for x, y in zip(r.uniform(7, w - 7, 16), r.uniform(7, h - 7, 16))]; fine(p, 1.12, .92, **GO)
    p, c = new('pat', 4706, False, 1.4, A.HIDE); A.hide(c, 1.3); o = [((.5 + s * .5 * k * .88) * 40, lerp(2.6, 31.2, v)) for s, L in ((1, PV), (-1, PV[::-1])) for v, k in L]; o += [o[0]]; stitches(c, o, (0,), 2.2, 1.2, .45, col='#a08a70'); ink(c, o, .8, .22); c.D *= 1 + .12 * np.exp(-(((c.x - 16) / 8) ** 2 + ((c.y - 11) / 7) ** 2)); r = np.random.default_rng(6); [ink(c, [(x, y), (x + r.uniform(-4, 4), y + r.uniform(1, 4))], .15, .2) for x, y in zip(r.uniform(8, 32, 10), r.uniform(6, 24, 10))]; fine(p, 1.10, .90, **GO)
    p, c = new('crd', 4707, True, .8, LTD, 0); c.H += 1.2 * np.sin(np.pi * S01(c.y / 6)); A.hide(c, .4); fine(p, 1.05, .95, **GO)
PV = [(0, .74), (.12, .97), (.34, 1.), (.62, .84), (.86, .52), (1., .24)]          # eye patch: (down, half width)
def paint_knee():
    p, c = new('kne', 4710, False, 2.0); c.ripple(.4, 6, 6); r = np.random.default_rng(21); w, h = c.w, c.h          # 128 = middle of the outside, 64 = front and back, 0 = inside
    for y0, s in ((10, 1), (36, -1)): [c.fold((x, y0 + s * 2.5), (x + r.uniform(-4, 4), y0 + s * r.uniform(7, 13)), w=1.4, amp=1.3, taper=(.45, .05)) for x in np.arange(4, 128, 7.) + r.uniform(-1.5, 1.5, 18)]          # gathers under and over the ties
    for x, y, x1, y1 in ((2, 20, 30, 25), (30, 27, 8, 30), (98, 20, 126, 24), (124, 29, 100, 27), (36, 15, 50, 19), (92, 32, 78, 29)): crease(c, x, y, x1, y1, 1.3, 2.1, .1)
    [seamline(c, [(x, -1), (x, h)], (1.4, -1.4), .5, .6, .32) for x in (22, 64, 106)]; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (1.6, h - 1.6)]
    for a in (5., 34.8): m = c.rect(-9, a, 140, a + 6.2); c.layer(m, TIE, 1.7, tint=0, keep=.15, shadow=.8, sr=1.7); c.hem(m, 1.2, .8); [c.fold((x, a + r.uniform(1, 5)), (x + r.uniform(12, 26), a + r.uniform(1, 5)), w=.8, amp=.6, mask=m) for x in np.arange(0, 120, 13)]
    fine(p, 1.05, .93, celshade=.18, rough=.9)
    p, c = new('kno', 4711, False, 1.3, TIE, 0); c.H += 1.8 * np.sin(np.pi * S01(c.x / 24)) + 1. * np.sin(np.pi * S01(c.y / 24)); [(c.fold((q, 0), (12 + (q - 12) * .5, 24), w=1.2, amp=.9, taper=(.2, .2)), ink(c, [(q + 1.4, 2), (13 + (q - 12) * .5, 22)], .45, .3)) for q in (3, 9, 15, 21)]; fine(p, 1.1, .92, celshade=.12)
    p, c = new('tail', 4712, False, 1.3, TIE, 0); [c.fold((7 + q * .3, 0), (7 + q, 28), w=1.5, amp=1.2, taper=(.4, .1)) for q in (-4, 0, 4)]; stitches(c, [(1.3, 2), (1.3, 28.6), (12.7, 28.6), (12.7, 2)], (0,)); fine(p, .95, 1.06)
def paint_whistle():
    p, c = new('rop', 4720, True, 1.0, '#6d4a34', 0); q = (c.x / 5.33 + c.y / 10) % 1; c.H += 1.9 * np.sin(np.pi * q) ** .6 + .25 * np.sin(q * 2 * np.pi * 4 + c.y); c.D *= 1 - .50 * np.exp(-(np.minimum(q, 1 - q) / .10) ** 2); c.H += .2 * c.noise(.4, .8); p.done(weave=.05, dirt=.18, wear=.9, pad=14)
    p, c = new('whi', 4721, True, .8, '#ad7f4c', 0); g = c.noise(14, .55); c.C = np.clip(c.C * (1 + (.13 * g + .05 * c.noise(20, 1.6))[..., None]), 0, 1); c.H += .16 * g; w, h = c.w, c.h; [ink(c, [(-2, y), (34, y)], .4, .5) for y in (4.0, h - 4.0)]; c.D *= 1 - .4 * sstep(1.6, .2, np.minimum(c.y, h - c.y))
    s = c.rect(20.6, 28.5, 27.4, 35.2, .6); c.layer(s, '#1c1410', -1.6, tint=0, shadow=0); c.hem(1 - s, .8, .5); k = c.poly([(20.6, 24.2), (27.4, 24.2), (27.0, 28.6), (21.0, 28.6)], .3); c.D *= 1 - .22 * k; c.H -= .7 * k * S01((c.y - 24.2) / 4.4); clean(p, 1.05, .93, dirt=.10, rough=.55, pad=14, weave=0)
    p, c = new('brs', 4722, False, 1., '#8a7347', 0); c.M[:] = 1; c.H += .05 * c.noise(.8, 2.4); p.done(dirt=.10, wear=.4, pad=12)
# ---------------------------------------------------------------- mesh
def mapwallet():
    """flat map wallet behind the right hip, over the belt; hangs on the right shoulder, so it never touches a half cape on the left"""
    M = Mesh('MapWallet', 'Torso'); R = rot_y(180) @ rot_z(4); W, H, D = .84, .64, .135; c = A3(.47, -.15, BZ + .005); pillow(M, P['wal'], c, (W, H, D), R, (3, 3), .4, edge=.86)
    p = P['wfl']; u = np.array([0, .2, .42, .62, .82, 1.]); ed = np.interp(u, *zip(*FE)); v = np.array([0, .5, 1.]); fh = 34 / 64; X = np.repeat((.5 + (u - .5) * .985)[None] * 58, 3, 0); Y = v[:, None] * ed[None] * 34 + .3; top = c + R @ A3(0, H / 2 + .012, 0)
    G = np.array([[top + R @ A3((.5 - a) * (W + .03), -k * e * fh - .012 * (k == 0), -(D + (.026 if k else .004) - .012 * (abs(a - .5) == .5))) for a, e in zip(u, ed)] for k in v]); n = np.broadcast_to(R @ A3(0, 0, -1), G.shape); A.shell(M, 'wfl', G, X, Y, n, .03)
    for x in (.016, -.016): hose(M, 'crd', [c + R @ A3(x, y, z) for y, z in ((H / 2 + .010, .0), (H / 2 + .022, -.10), (H / 2 - .05, -D - .034), (0, -D - .046), (-H / 2 + .04, -D - .022), (-H / 2 - .016, -.08), (-H / 2 - .008, .0))], .015, 4, sub=0)
    t = c + R @ A3(-.005, .015, -D - .075); d = R @ rot_z(10) @ A3(1, 0, 0); lathe(M, 'whi', t, [(.10, .004), (.098, .024), (.05, .030), (-.05, .030), (-.098, .024), (-.10, .004)], axis=d, n=6, v0=6, v1=22); hose(M, 'crd', [t + R @ A3(0, .0, -.034), t + R @ A3(.012, -.08, -.022), t + R @ A3(.034, -.185, .012)], .012, 4, sub=0)
    r1, r2 = c + R @ A3(W / 2 - .03, H / 2 + .03, -.05), c + R @ A3(-W / 2 + .03, H / 2 + .03, -.05); [A.ring3(M, 'brs', q, R @ A3(1, 0, 0), (0, 1, 0), .052, .052, .013, 8, 4) for q in (r1, r2)]          # r1 = towards the spine
    r1, r2 = sorted((r1, r2), key=lambda q: q[0]); return M.finish(50), r1, r2
def mapstrap():
    M = Mesh('MapStrap', 'Torso'); _, a, b = mapwallet(); up = .045; pt = np.array([a + [0, .02, -.005], a + [.05, .16, -.045], (.28, .55, BZ + up), (.45, .88, BZ + up), (.525, 1.10, .62), (.54, TY + up, .28), (.54, TY + up, -.30), (.525, 1.10, -.66), (.51, .90, -FZ - .03), (.55, .60, -FZ - up), (.70, .33, -FZ - up), (.94, .19, -FZ + .04), (SX - .01, .15, -.48), (SX, .14, 0), (SX - .01, .15, .44), (.98, .17, BZ - .03), b + [.02, .02, -.012]])
    nr = [(0, 0, 1)] * 3 + [(0, .2, 1), (0, .75, .65), (0, 1, .1), (0, 1, -.1), (0, .75, -.65), (0, .2, -1), (0, 0, -1), (0, 0, -1), (.35, 0, -.9), (.9, 0, -.4), (1, 0, 0), (.9, 0, .4), (.35, 0, .9), (0, 0, 1)]; A.st(M, 'str', pt, nr, .125, .026, ends=False)
    q = [(.53, 1.125, .61), (.54, TY + .050, .36), (.542, TY + .054, 0), (.54, TY + .050, -.38), (.53, 1.125, -.655)]; A.st(M, 'pad', np.array(q) + [0, .022, 0], [(0, .7, .7), (0, 1, .15), (0, 1, 0), (0, 1, -.15), (0, .7, -.7)], [.15, .21, .22, .21, .15], .03, ends=False, rep=80); return M.finish(50)
def quiltknee(M):
    """quilted sleeve that fits over leggings and wide trousers, leather cap, two ties"""
    o = [(.355, .135), (.34, .172), (.195, .180), (.04, .205), (-.14, .190), (-.235, .168), (-.285, .158), (-.30, .125)]; q = Half(P['kne']); f = limb_off(o, .55); T = [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.97, 3.03, 3.97, 4.02]; sheet(M, q, .5, .5, T, [y for y, _ in o], lambda t, y: f(t, y) + .034 * (np.asarray(t) % 4 > 3), .355, gain=.65, tuck=(1, 1), kv=46 / (.655 * 64))
    p = P['cap']; n = 12; a = np.linspace(0, 2 * np.pi, n + 1); c = A3(.02, .03, -.5 - .208); f = [(1., .0), (.95, .034), (.60, .060), (.02, .072)]; G = [c + np.stack([np.sin(a) * .295 * k, np.cos(a) * .315 * k, 0 * a - h], 1) for k, h in f]; k = np.array([k for k, _ in f])[:, None]; face(M, G, *p.uv(18 * (1 - .985 * k * np.sin(a)), 21 * (1 - .985 * k * np.cos(a))), (0, 0, -1))
    for y, s, z in ((.238, 1, .180), (-.188, 1, .175)):
        x = .275 * s; pillow(M, P['kno'], A3(x, y, -.5 - z + .01), (.145, .125, .075), E3, (2, 2), .5)
        for d, L in ((.10, .17), (-.045, .20)): A.st(M, 'tail', [(x + d * .2, y - .02, -.5 - z - .045), (x + d * 1.1, y - L, -.5 - z - .040)], [(0, 0, -1), (0, 0, -1)], [.055, .095], .014, ends=False)
def leatherpatch():
    """patch over the wearer's left eye on a leather cord that runs under the headband"""
    M = Mesh('LeatherPatch', 'Head'); a0, r = .345, .650; u = np.linspace(-1, 1, 6); V_ = np.array([q[0] for q in PV]); K = np.array([q[1] for q in PV]); y = lerp(.205, -.185, V_); an = a0 + u[None] * K[:, None] * .375; b = r + .052 * (1 - np.abs(u[None]) ** 2.5) * np.sin(np.pi * np.clip(V_ * .9 + .05, 0, 1))[:, None] ** .7
    G = np.stack([-np.sin(an) * b, np.repeat(y[:, None], 6, 1) - .03 * u[None] * (1 - V_[:, None]), -np.cos(an) * b], 2); n = np.stack([-np.sin(an), 0 * an, -np.cos(an)], 2); X = 20 + u[None] * K[:, None] * 19.6; A.shell(M, 'pat', G, X, np.repeat(V_[:, None] * 33 + .5, 6, 1), n, .03)
    t = np.linspace(.010, -2 * np.pi + .705, 21); h = np.interp(-t, [-.010, .33, 1.25, 3.14, 4.7, 5.578], [.185, .245, .325, .265, .185, .150]); hose(M, 'crd', np.stack([-np.sin(t) * .664, h, -np.cos(t) * .664], 1), .017, 4, sub=0)
    for i, k in ((0, 1), (-1, -1)): q = [A3(-np.sin(t[i] - k * e) * .668, h[i] + (h[i + k] - h[i]) * e / .3, -np.cos(t[i] - k * e) * .668) for e in (-.03, .10)]; d = q[1] - q[0]; L = np.linalg.norm(d); lathe(M, 'crd', (q[0] + q[1]) / 2, [(L / 2, .016), (L * .42, .031), (L * .15, .026), (0, .032), (-L * .15, .026), (-L * .42, .031), (-L / 2, .016)], axis=d, n=6)
    return M.finish(56)
def woodwhistle():
    M = Mesh('WoodWhistle', 'Torso'); h = [(.28, 1.14, .62), (.46, 1.19, .36), (.52, 1.20, 0), (.50, 1.18, -.36), (.45, 1.06, -.64), (.35, .88, -.752), (.19, .68, -.765), (.035, .53, -.772)]; pt = np.array([(0, 1.12, .66)] + h + [(-x, y, z) for x, y, z in h[::-1]] + [(0, 1.12, .66)]); hose(M, 'rop', pt, .027, 5, closed=True, sub=0)
    e = A3(0, .485, -FZ - .036); lathe(M, 'rop', e, [(.062, .02), (.045, .046), (.0, .040), (-.045, .048), (-.062, .02)], n=7); lathe(M, 'whi', e - [0, .275, .004], [(.215, .004), (.213, .052), (.198, .064), (-.198, .064), (-.213, .052), (-.215, .004)], n=12); return M.finish(56)
B42 = dict(MapWallet=(lambda: mapwallet()[0], Q), MapStrap=(mapstrap, Q), **two(Q, 'QuiltKnee', 'Leg', quiltknee, cr=52), LeatherPatch=(leatherpatch, Q), WoodWhistle=(woodwhistle, Q))
if __name__ == '__main__': run('acc42', {Q: (2048, 2048)}, [paint_wallet, paint_leather42, paint_knee, paint_whistle], B42, [])
