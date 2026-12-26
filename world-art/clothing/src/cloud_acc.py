"""cloud_acc 2026-12-26: accessories of the Cloud outfits 25 to 30 and 66 to 69 (<nr>-hd-accessories.png; 70 and 71 have no drawing yet). One new sheet, cloud_acc: painted at 2048, 1024 in the game.
build_cac.ps1 [-Paint] [-Looks 25,26 ..]      tools: acc_stone_acc_waist.py (straps, pouches, cords), sand_acc_upper.py (plate), stone_acc_upper.py (shapes). Follows CLOTHING-STANDARD.md, not the drawing, where they differ.
Torso parts: + x = wearer's right, + z = behind; nothing hangs below y -.47, moving cloth lies there.
'nar', 'wst', 'cin' (leather), 'sck', 'clb', 'cpk', 'cpf', 'plb' (cloth, plates) and 'dcd' (cord) take the dye; lacquer, wood, iron, brass, paper, skin of the drum, clay and the crimson cord 'rcd' have their own colour."""
from sand_acc_upper import plate
from mist_acc11 import dashes
from cloud_25hd import white
import sys
import acc_stone_acc_waist as SW
from acc_stone_acc_waist import *
A = SW.A; Q = A.Q = 'cloud_acc'; SETS.clear()
A.SPEC = SPEC = dict(nar=(150, 8, 6.4), wst=(150, 11, 6), lfx=(150, 9, 6.4), clb=(150, 9, 6.4), stp=(64, 9, 6.6), dks=(150, 8, 5.4), rop=(128, 10, 6.2), rcd=(96, 8, 6.2), dcd=(96, 8, 6.2), irn=(48, 8, 6.4), rng=(20, 20, 5), peg=(40, 14, 7), stf=(150, 10, 6), crm=(96, 14, 6.4), cnt=(24, 24, 9), cin=(384, 27, 3.8),
                     brd=(128, 13, 6.6), irg=(128, 13, 6.6), drm=(80, 80, 5), drr=(160, 9, 6), tra=(80, 80, 4.4), trr=(160, 9, 6), sck=(92, 54, 4.9), lan=(96, 50, 5.4), lcp=(54, 10, 6.4), ink=(200, 62, 4.3), top=(64, 40, 5.4), cpk=(60, 52, 5.8), cpf=(62, 30, 6.2), wbd=(40, 52, 6.4),
                     cly=(80, 46, 4.6), lqb=(80, 60, 4.6), plb=(64, 58, 6.6), irp=(24, 22, 9))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
LAC, WINE, BRASS, IRONC, WOODL, WOODD = '#242226', '#6b3841', '#7a5f35', '#5d6470', '#7a5c3c', '#3a2b21'
# ---------------------------------------------------------------- paint
def strap(n, sd, col, t): p, c = new(n, sd, False, 1.1, col, t); c.Cl = 1 if t == 0 or n == 'clb' else 0; c.Cl *= n != 'dks'; calm(c, .7); w, h = c.w, c.h; c.H += .8 * S_(c, h); [row(c, [(-2, y), (w + 2, y)]) for y in (1.6, h - 1.6)]; (fine(p, 1.04, .96, celshade=.1, dirt=.01) if c.Cl else lea(p, 1.04, .95))
def rope(n, sd, col, t, m): p, c = new(n, sd, True, 1.0, col, t); c.Cl = 1; q = (c.x * m / c.w + c.y / 9) % 1; c.H += 1.2 * np.sin(np.pi * q) ** .6 + 1. * np.sin(np.pi * S01(c.y / c.h)); c.D *= 1 - .34 * np.exp(-(np.minimum(q, 1 - q) / .11) ** 2); p.done(weave=.03, dirt=.05, wear=.35, rough=.85, pad=14)
def lacq(n, sd, col=LAC, gx=14, gy=.5): p, c = fib(n, sd, col, gx, gy, .5); tone(c, .05, 9, 3); return p, c
def paint_straps():
    for n, sd, col, t in (('nar', 8101, HIDE, 1), ('wst', 8102, HIDE, 1), ('stp', 8103, HIDE, 1), ('lfx', 8104, '#a5a5a3', 0), ('clb', 8105, CLO, 1), ('dks', 8112, '#2f2b2c', 0)): strap(n, sd, col, t)
    for n, sd, col, t, m in (('rop', 8106, '#2d2b2d', 0, 32), ('rcd', 8107, WINE, 0, 21), ('dcd', 8108, CLO, 1, 21)): rope(n, sd, col, t, m)
    for n, sd, col in (('irn', 8109, IRONC), ('rng', 8110, BRASS)): p, c = new(n, sd, False, .8, col, 0); c.M[:] = 1 if n == 'irn' else .45; c.H += .05 * c.noise(3, 3); tone(c, .05, 3, 3); p.done(dirt=.10, wear=.3, pad=14)
    p, c = new('cin', 8111, True, 1.4, HIDE); calm(c, .9); w, h = c.w, c.h; c.H += .5 * S_(c, h); [row(c, [(-2, y), (w + 2, y)]) for y in (1.7, h - 1.7)]          # laced in front (x 128), two quiet seams round
    for y in (h * .36, h * .66): c.D *= 1 - .30 * np.exp(-((c.y - y) / .5) ** 2); c.H -= .5 * np.exp(-((c.y - y) / .6) ** 2)
    g = np.abs(c.x - 128); c.layer(sstep(3.2, 2.7, g), '#2a2729', -.8, tint=0, shadow=.4); [row(c, [(128 + s * 8.6, -2), (128 + s * 8.6, h + 2)]) for s in (1, -1)]; ys = np.linspace(3.6, h - 3.6, 5)
    for a, b in zip(ys[:-1], ys[1:]):
        for s in (1, -1): d, _, _ = c.dist([(128 - s * 5.6, a), (128 + s * 5.6, b)]); m = sstep(1.05, .75, np.abs(d)) * (g < 6.2) * (c.y > a - .6) * (c.y < b + .6); c.layer(m, '#b9b7b2', .9, tint=0, shadow=.7, sr=1.1)
    for y in ys:
        for s in (1, -1): d = np.hypot(c.x - 128 - s * 5.6, c.y - y); c.layer(sstep(1.25, 1.0, d) * sstep(.45, .6, d), '#7d8086', .4, tint=0, metal=1, shadow=.3)
    lea(p, 1.05, .93)
def paint_woods():
    p, c = fib('peg', 8120, WOODL, 12, .55); fin(p, .7); p, c = fib('stf', 8121, WOODD, .7, 14); fin(p, .68)
    p, c = lacq('crm', 8122); [ink(c, [(-2, y), (98, y)], .3, .4) for y in (2.4, 11.6)]; fin(p, .42); p, c = lacq('cnt', 8123, LAC, 2.2, 12); q = np.hypot(c.x - 12, c.y - 12); [c.shade(np.exp(-((q - r) / .35) ** 2), .22) for r in (4, 7.4)]; c.D *= 1 - .3 * sstep(9.2, 11.2, q); fin(p, .42)
    p, c = lacq('lcp', 8124); fin(p, .45)
    p, c = fib('drr', 8125, WOODL, 14, .6)          # rim of the drum with bindings of dark cord
    for i in range(8): m = sstep(2.3, 1.9, np.abs((c.x - 10 - 20 * i))); c.layer(m, '#2d2b2d', .8, tint=0, shadow=.6)
    fin(p, .7); p, c = new('drm', 8126, False, 1.2, '#c9c0ab', 0); c.Cl = 1; q = np.hypot(c.x - 40, c.y - 40); c.C = np.clip(c.C * (1 + (.05 * c.noise(9, 8) + .03 * c.noise(2, 2))[..., None]), 0, 1); c.D *= 1 - .22 * sstep(26, 38, q); c.shade(np.exp(-((q - 34) / .5) ** 2), .16); clean(p, 1.04, .95, dirt=.05, rough=.8, pad=14, weave=0)
    p, c = lacq('trr', 8127, '#30241f', 14, .6); c.layer(sstep(1.5, 1.1, c.y), WINE, .1, tint=0, shadow=0); fin(p, .45); p, c = lacq('tra', 8128, '#2b211e', 16, 1.2); q = np.hypot(c.x - 40, c.y - 40); c.D *= 1 - .34 * sstep(31, 38, q); fin(p, .45)
    p, c = fib('top', 8129, WOODL, 14, .8); [ink(c, [(-2, y), (66, y)], .3, .35) for y in (11, 24, 30)]; fin(p, .62)
    p, c = fib('wbd', 8130, WOODD, .8, 16); [ink(c, [(x, -2), (x, 54)], .3, .45) for x in (10, 20, 30)]; e = np.minimum(np.minimum(c.x, 40 - c.x), np.minimum(c.y, 52 - c.y)); c.D *= 1 - .3 * sstep(1.6, .3, e); fin(p, .66)
    p, c = lacq('lqb', 8131, LAC, .6, 16); [ringline(c, y, .5, .3) for y in (9, 52)]; fin(p, .40); p, c = new('cly', 8132, True, 1.4, '#4a4442', 0); c.C = np.clip(c.C * (1 + (.08 * c.noise(6, 5) + .04 * c.noise(1.3, 1.3))[..., None]), 0, 1); c.H += .06 * c.noise(2, 2); fin(p, .6, 1.08, .9)
def paint_rest():
    p, c = new('brd', 8140, True, 1.0, WINE, 0); c.Cl = 1; h = c.h; u = c.x / 8; s = c.y / h; a = (u + .9 * np.abs(s - .5)) % 1; j = np.floor(u + .9 * np.abs(s - .5)) % 2; c.C = np.where((j > .5)[..., None], rgb('#2b2a2d'), c.C); c.H += 1.6 * np.sin(np.pi * a) ** .6 + 1.3 * np.sin(np.pi * S01(s)); c.D *= 1 - .40 * np.exp(-(np.minimum(a, 1 - a) / .10) ** 2); c.D *= 1 - .22 * np.exp(-((s - .5) / .06) ** 2); p.done(weave=.03, dirt=.05, wear=.35, rough=.85, pad=14)
    p, c = new('irg', 8141, True, .8, IRONC, 0); c.M[:] = 1; h = c.h; tone(c, .07, 6, 4); c.H += .10 * c.noise(4, 4); e = np.minimum(c.y, h - c.y); c.D *= 1 - .34 * np.exp(-((e - 2.2) / .4) ** 2); c.D *= 1 + .10 * np.exp(-((e - 1.2) / .5) ** 2)
    for i in range(8): d = np.hypot(c.x - 8 - 16 * i, c.y - h / 2); c.D *= 1 - .4 * np.exp(-((d - 1.2) / .35) ** 2)
    p.done(weave=0, dirt=.10, wear=.4, sun=.1, rough=.60, pad=14)
    p, c = new('irp', 8142, False, .9, IRONC, 0); c.M[:] = 1; tone(c, .06, 5, 4); c.H += .08 * c.noise(4, 4); e = np.minimum(np.minimum(c.x, 24 - c.x), np.minimum(c.y, 22 - c.y)); c.D *= 1 - .3 * np.exp(-((e - 1.4) / .4) ** 2); c.D *= 1 + .10 * np.exp(-((e - .6) / .5) ** 2); p.done(weave=0, dirt=.1, wear=.4, rough=.58, pad=14)
    # rounded shoulder plate, lacquered, takes the dye; edge line and one seam
    p, c = new('plb', 8143, False, 1.5, CLO); c.Cl = 0; w, h = c.w, c.h; c.H += .10 * c.noise(6, 6); c.D *= .97 + .10 * np.exp(-((c.x - 20) / 13) ** 2) * sstep(4, 22, c.y); e = np.minimum(w - c.x, h - c.y); c.H += .7 * sstep(.3, 2.0, e); c.D *= 1 - .32 * np.exp(-((e - 2.4) / .45) ** 2); c.D *= 1 + .07 * np.exp(-((e - 1.) / .6) ** 2); c.D *= 1 + .16 * np.exp(-((c.x - 17 - .10 * c.y) / 4.5) ** 2) * sstep(6, 16, c.y) * sstep(50, 36, c.y); c.D *= 1 - .16 * sstep(30, 56, c.y); clean(p, 1.05, .96, dirt=.02, rough=.40, pad=14, weave=0)
    p, c = new('sck', 8144, True, 1.8); c.Cl = 1; y = c.h * .20; q = c.x / c.w * 2 * np.pi; e = np.where(c.y < y, np.exp(-((c.y - y) / 5) ** 2), np.exp(-(c.y - y) / (11 + 3 * np.sin(3 * q + 1)))); g = np.sin(13 * q + .9 * np.sin(4 * q)); c.H += 1.7 * e * g; c.D *= 1 - .30 * e * sstep(.1, -.8, g); [crease(c, *k) for k in ((14, y + 30, 28, y + 22, .45, 3.), (62, y + 31, 48, y + 23, .45, 3.))]; fine(p, 1.06, .93)
    p, c = new('lan', 8145, True, 1.0, '#cfc7b2', 0); c.Cl = 1; f = c.y / c.h * 11 % 1; d = np.minimum(f, 1 - f); c.H += 1.0 * np.sin(np.pi * f) ** .5; c.D *= 1 - .26 * np.exp(-(d / .07) ** 2); tone(c, .035, 12, 2); c.D *= 1 - .20 * sstep(.30, .5, np.abs(c.y / c.h - .5)); clean(p, 1.05, .95, dirt=.03, rough=.85, pad=14, weave=0)
    p, c = fib('ink', 8146, '#2b2a2c', .55, 16); w, h = c.w, c.h; f = c.x / 200 * 60 % 1; c.H += .6 * np.sin(np.pi * f) ** .6; c.D *= 1 - .20 * np.exp(-(np.minimum(f, 1 - f) / .12) ** 2); [ink(c, [(-2, y), (w + 2, y)], .4, .4) for y in (12, 26, 40, 53)]; c.D *= 1 + .16 * sstep(54, 58, c.y); fin(p, .72)
    p, c = new('cpk', 8147, False, 1.7); c.Cl = 1; w, h = c.w, c.h; seamline(c, [(2.2, -2), (2.2, h - 5), (5, h - 2.2), (w - 5, h - 2.2), (w - 2.2, h - 5), (w - 2.2, -2)], (1.5,), .5, .5, .35); [crease(c, *k) for k in ((8, 44, 22, 38, .5, 3.), (52, 45, 38, 38, .5, 3.), (18, 24, 24, 38, .4, 3.), (44, 24, 38, 38, .4, 3.))]; c.D *= 1 - .24 * sstep(28, 22, c.y); fine(p, 1.05, .94)
    p, c = new('cpf', 8148, False, 1.5); c.Cl = 1; w, h = c.w, c.h; row(c, [(1.8, -2), (1.8, h * .62), (6, h - 4.4), (16, h - 2.4), (w / 2, h - 2.), (w - 16, h - 2.4), (w - 6, h - 4.4), (w - 1.8, h * .62), (w - 1.8, -2)]); [crease(c, *k) for k in ((12, 8, 26, 14, .5, 2.6), (50, 7, 38, 14, .45, 2.6))]; fine(p, 1.08, 1.0)
PAINTERS = [paint_straps, paint_woods, paint_rest]
# ---------------------------------------------------------------- mesh
def named(M, n): M.name = n; return M
def hang(M, pc, a, x, wd=.05, z=.155): st_(M, pc, [a, (x, -.045, .5 + z), (x, -.028, .5 + z - .03), (x, -.055, .5 + .06)], [(0, .2, 1), (0, .4, 1), (0, 1, 0), (0, .8, -.6)], wd, .012)
def tails(M, w, pc, s=1.): knot(M, w, [[(0, -.01, 0), (.030 * s, -.060 * s, .006), (.040 * s, -.150 * s, 0)], [(0, -.01, 0), (-.026 * s, -.055 * s, .006), (-.030 * s, -.125 * s, 0)]], .034 * s, pc=pc)
def lacquerflask(): return named(SW.woodcanteen(), 'LacquerFlask')          # 25: round black flask in pale cloth straps
T12 = [.02, .5, .97, 1.03, 1.5, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02]
def braidcuff(M):
    """25: plaited cord round the wrist, over a long glove"""
    y0, H = -.60, .15; o = [(y0, .055), (y0 - .025, .098), (y0 - H / 2, .118), (y0 - H + .025, .098), (y0 - H, .055)]; sheet(M, P['brd'], .5, .5, T12, [y for y, _ in o], limb_off(o, .9), y0, gain=.4, kv=12.4 / (H * 64), v0=.3, uf=lambda t: np.asarray(t, float) * 32)
def ironring(M):
    """28: heavy ring round the bare upper arm"""
    y0, H = .640, .23; o = [(y0, .040), (y0 - .016, .088), (y0 - H + .016, .088), (y0 - H, .040)]; sheet(M, P['irg'], .5, .5, T12, [y for y, _ in o], limb_off(o, .9), y0, gain=.25, kv=12.4 / (H * 64), v0=.3, uf=lambda t: np.asarray(t, float) * 32)
def lacecincher():
    """28: broad leather belt, laced in front, over the wound wrap"""
    M = Mesh('LaceCincher', 'Torso'); T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]; t0, b0 = -.085, -.500; WP = [(t0, .160), (t0 - .018, .186), (-.20, .180), (-.36, .180), (b0 + .018, .190), (b0, .164)]
    off = lambda t, y: pk_(WP, y) - .030 * side6(np.asarray(t, float) % 6); sheet(M, P['cin'], 1, .5, T, [y for y, _ in WP], off, t0, gain=.5, tuck=(1, 1)); tails(M, A3(0, b0 + .045, -(.5 + .200)) , 'lfx', .9); return M.finish(56)
def pk_(q, y): return np.interp(-np.asarray(y, float), [-a for a, _ in q], [b for _, b in q])
def disc(n, face_, rim, R, y, st, wd=.115):
    """flat round thing on the back, on one strap over the left shoulder (roundshield of Stone 60)"""
    M = Mesh(n, 'Torso'); c = A3(0, y, .5 + .160); k = 20; t = np.linspace(0, 2 * np.pi, k + 1); p = P[face_]; ring = lambda r, z: c + np.stack([np.cos(t) * r, np.sin(t) * r, 0 * t + z], 1); rs = np.array([.002, .24, R - .03]); X = np.array([40 - np.cos(t) * r / R * 40 for r in rs]); Y = np.array([40 - np.sin(t) * r / R * 40 for r in rs]); z = .110 if face_ == 'drm' else .040
    face(M, [ring(r, z) for r in rs], *p.uv(X, Y), (0, 0, 1)); face(M, [ring(r, .008) for r in (R - .03, .002)], *p.uv(X[[2, 0]], Y[[2, 0]]), (0, 0, -1)); lathe(M, rim, c, [(z - .004, R - .045), (.124, R - .036), (.124, R - .008), (.110, R), (.012, R), (.004, R - .04)], axis=(0, 0, 1), n=k); pack(M, st, wd, (.36, y - .20, .5 + .150), (.36, y + .26, .5 + .152), .165, .152, (-1,)); return M.finish(48)
def ringpendant():
    """29: brass ring on a dark cord, inside collars (.65), on a close top"""
    M = Mesh('RingPendant', 'Torso'); h = [(.30, 1.105, .555), (.52, 1.135, .355), (.625, 1.130, .02), (.555, 1.105, -.32), (.405, 1.055, -.525), (.285, .955, -.640), (.130, .700, -.665), (.040, .590, -.668)]
    for s in (1, -1): hs(M, 'rop', [(0, 1.09, .630)] + [(s * x, y, z) for x, y, z in h], .020, 4)
    A.ring3(M, 'rng', A3(0, .480, -.670), (1, 0, 0), (0, 1, 0), .112, .112, .024, 14, 5); return M.finish(60)
def bundlebag():
    """29: cloth bundle on the back, knotted at the top, on one broad cloth band"""
    M = Mesh('BundleBag', 'Torso'); c = A3(.02, .13, .5 + .150 + .285); lathe(M, 'sck', c, [(.420, .004), (.400, .060), (.345, .048), (.300, .110), (.200, .250), (.040, .330), (-.120, .310), (-.240, .210), (-.285, .080), (-.288, .004)], sq=(1.12, .86), n=14)
    A.ring3(M, 'clb', c + A3(0, .335, 0), (1, 0, 0), (0, 0, 1), .056, .056, .028, 9, 4); knot(M, c + A3(0, .34, .06), [[(0, 0, 0), (.10, .07, .03), (.20, .05, .02)], [(0, 0, 0), (-.09, .08, .03), (-.17, .09, .02)]], .055, pc='clb'); pack(M, 'clb', .140, (.40, .06, .5 + .150), (.30, .44, .5 + .185), .205, .196, (-1,), top=1.150); return M.finish(56)
def paperlantern():
    """30: small paper lantern at the back of the belt, unlit"""
    M = Mesh('PaperLantern', 'Torso'); x = .50; c = A3(x, -.255, .5 + .165 + .165); lathe(M, 'lan', c, [(.140, .080), (.128, .112), (.075, .152), (0, .168), (-.075, .152), (-.128, .112), (-.140, .080)], n=14)
    for s in (1, -1): lathe(M, 'lcp', c, [(.172, .004), (.170, .078), (.134, .088)], axis=(0, s, 0), n=12)
    hs(M, 'stf', [c + A3(*q) for q in ((.066, .165, 0), (.060, .225, 0), (0, .262, 0), (-.060, .225, 0), (-.066, .165, 0))], .012, 5); hang(M, 'nar', c + A3(0, .250, .004), x); return M.finish(50)
def inkhat():
    """30: wide pointed straw hat, black, dyed cord with a knot under the chin"""
    M = Mesh('InkHat', 'Head'); lathe(M, 'ink', A3(0, 0, 0), [(1.02, .004), (1.00, .060), (.86, .330), (.66, .690), (.47, 1.030), (.33, 1.290), (.305, 1.300)], n=20); q = P['lcp']; a = np.linspace(0, 2 * np.pi, 21); ln = lambda y, r: np.stack([np.sin(a) * r, 0 * a + y, np.cos(a) * r], 1); face(M, [ln(.305, 1.300), ln(.42, 1.02), ln(.60, .66), ln(.56, .60)], q.uv(np.linspace(1, 53, 21), 0)[0], q.uv(0, np.array([1., 4, 7, 9]))[1], (0, -1, 0))
    for s in (1, -1): hs(M, 'dcd', [(s * .640, .56, .02), (s * .640, .05, -.06), (s * .612, -.30, -.16), (s * .50, -.545, -.36), (s * .26, -.640, -.55), (0, -.665, -.62)], .022, 4)
    tails(M, A3(0, -.665, -.640), 'dcd', 1.1); return M.finish(44)
def spintop():
    """66: wooden top with its cord wound round, hangs from the back of the waist"""
    M = Mesh('SpinTop', 'Torso'); x = .46; c = A3(x, -.260, .5 + .150 + .130); lathe(M, 'top', c, [(.150, .004), (.148, .027), (.092, .025), (.086, .090), (.045, .128), (-.030, .126), (-.105, .072), (-.150, .026), (-.195, .012), (-.205, .003)], n=12); [wind(M, c, (0, 1, 0), y, .126, .030, .016, 10) if False else A.ring3(M, 'rcd', c + A3(0, y, 0), (1, 0, 0), (0, 0, 1), .130, .130, .015, 12, 4) for y in (.030, .004, -.022)]
    hs(M, 'rcd', [c + A3(.02, .035, .125), c + A3(.05, .12, .07), c + A3(0, .165, 0), (x, -.040, .5 + .155), (x, -.050, .5 + .07)], .014, 4); return M.finish(50)
def creampack():
    """66: soft cloth rucksack under the hood, two leather straps, wooden toggle"""
    M = Mesh('CreamPack', 'Torso'); D = .30; at_, Rz = pouch(M, (0, -.215, .5 + .150), (.90, .80, D), 1, .44, 'cpk', 'cpf'); peg(M, at_, Rz, .045, D, True, 1.5); pack(M, 'dks', .125, (.40, -.44, .5 + .165), (.27, .175, .5 + .165), .160, .152); return M.finish(50)
def writeboard():
    """67: writing board with brush and ink stone, tied with a crimson cord, at the back of the sash"""
    M = Mesh('WriteBoard', 'Torso'); x = -.48; c = A3(x, -.225, .5 + .160 + .028); cube(M, 'wbd', c, (.36, .44, .045)); f = .026
    hs(M, 'peg', [c + A3(.105, .205, f + .016), c + A3(.105, .02, f + .018), c + A3(.105, -.10, f + .016)], .016, 6); lathe(M, 'lcp', c + A3(.105, -.10, f + .016), [(.075, .003), (.040, .017), (.0, .018)], axis=(0, -1, 0), n=6); lathe(M, 'crm', c + A3(-.075, -.095, f - .006), [(.034, .004), (.032, .058), (.0, .066)], axis=(0, 0, 1), n=10)
    cord(M, 'rcd', [c + A3(*q) for q in ((-.188, .045, -.02), (-.184, .045, f), (-.05, .045, f + .006), (.08, .045, f + .030), (.105, .045, f + .040), (.130, .045, f + .030), (.184, .045, f), (.188, .045, -.02))], [(-1, 0, 0), (-.5, 0, 1), (0, 0, 1), (-.3, 0, 1), (0, 0, 1), (.3, 0, 1), (.5, 0, 1), (1, 0, 0)], .034, .014); tails(M, c + A3(-.075, .040, f + .020), 'rcd', .75)
    A.ring3(M, 'rng', c + A3(0, .235, 0), (1, 0, 0), (0, 1, 0), .036, .036, .010, 8, 4); st_(M, 'nar', [c + A3(0, .225, .012), (x, .050, .5 + .180), (x, .060, .5 + .140), (x, .020, .5 + .06)], [(0, 0, 1), (0, .4, 1), (0, 1, 0), (0, .8, -.6)], .070, .012); return M.finish(50)
def cordpin():
    """68: dark wooden pin through the hair at the back of the head, crimson cord tied to its knob"""
    ax = vg.un((.80, .60, .03)); o = A3(.02, .290, .715); M = Mesh('CordPin', 'Head'); lathe(M, 'stf', o, [(.690, .006), (.670, .046), (.610, .058), (.545, .036), (.480, .028), (.0, .024), (-.46, .015), (-.69, .003)], axis=ax, n=8)
    w = o + ax * .50 + A3(0, 0, .034); knot(M, w, [[(.01, 0, 0), (.065, .050, .010), (.105, .005, .004), (.055, -.020, .010), (.01, -.01, 0)], [(-.01, 0, 0), (-.065, .050, .010), (-.105, .005, .004), (-.055, -.020, .010), (-.01, -.01, 0)], [(.01, -.02, 0), (.030, -.10, .012), (.040, -.21, 0)], [(-.01, -.02, 0), (-.018, -.09, .012), (-.022, -.175, 0)]], .036, pc='rcd'); return M.finish(50)
def teapot():
    """68: clay teapot with a corded handle, hangs from the back of the sash"""
    M = Mesh('ClayTeapot', 'Torso'); x = -.46; c = A3(x, -.305, .5 + .160 + .155); lathe(M, 'cly', c, [(.150, .004), (.146, .024), (.120, .020), (.108, .078), (.082, .118), (.020, .152), (-.050, .148), (-.110, .108), (-.128, .070), (-.130, .004)], n=13)
    hs(M, 'cly', [c + A3(-.115, -.030, .03), c + A3(-.185, .005, .04), c + A3(-.215, .075, .045)], .028, 6); hs(M, 'rop', [c + A3(*q) for q in ((.112, .070, 0), (.120, .155, 0), (.068, .232, 0), (0, .255, 0), (-.068, .232, 0), (-.120, .155, 0), (-.112, .070, 0))], .018, 5); hang(M, 'nar', c + A3(0, .240, .010), x, .055); return M.finish(50)
def shellplate(M):
    """69: big rounded plate over the shoulder, belongs to the arm"""
    plate(M, 'plb', [(1.315, .040, .40, .16, 0, .4), (1.285, .095, .70, .52, 0, 8), (1.185, .175, .93, .86, 0, 18), (1.000, .245, 1, 1, .01, 29), (.740, .285, 1, 1, .05, 43), (.480, .255, 1, 1, .13, 57.6)], 1.40, cols=13, th=.045)
def shellstrap():
    """69: the band between the plates over chest and back, dark cords with loose ends"""
    M = Mesh('ShellStrap', 'Torso')
    for s, z in ((-1, .130), (1, .124)):
        Z = s * (.5 + z); st_(M, 'nar', [(k * .1 * 9.8, .640, Z - s * .012 * (abs(k) == 1)) for k in (-1, -.5, 0, .5, 1)], [(0, 0, s)] * 5, .085, .016)
        for x in (.80, -.80): hs(M, 'rop', [(x - .02, .70, Z - s * .02), (x, .665, Z + s * .032), (x, .612, Z + s * .032), (x - .02, .575, Z - s * .02)], .022, 5); knot(M, A3(x, .600, Z + s * .034), [[(0, 0, 0), (.040, -.10, .004 * s), (.050, -.235, 0)], [(0, 0, 0), (-.036, -.09, .004 * s), (-.040, -.190, 0)]], .040, pc='rop')
    return M.finish(50)
def platebelt():
    """69: broad leather belt with a plain iron plate, ring behind"""
    M = Mesh('IronPlateBelt', 'Torso'); y, h, o = -.285, .200, .172; girdle(M, 'wst', y, h, o, o, .150, 0., 1); z = .5 + o; cube(M, 'irp', (0, y, -(z + .012)), (.36, .30, .050)); A.ring3(M, 'irn', (0, y, z + .024), (1, 0, 0), (0, 1, 0), .095, .095, .017, 14, 5)
    for s in (1, -1): st_(M, 'nar', [(s * .165, y, z - .02), (s * .155, y, z + .012), (s * .095, y, z + .046), (s * .060, y, z + .010)], [(s, 0, .4), (s * .2, 0, 1), (0, 0, 1), (-s, 0, .3)], .100, .012)
    return M.finish(52)
def lacquerbottle():
    """69: big black lacquered bottle with a cork, crimson cord round its neck, at the back of the belt"""
    M = Mesh('LacquerBottle', 'Torso'); x = .50; c = A3(x, -.250, .5 + .178 + .145); lathe(M, 'lqb', c, [(.225, .048), (.205, .064), (.168, .056), (.105, .104), (.010, .148), (-.085, .138), (-.170, .092), (-.186, .100), (-.212, .098), (-.214, .004)], n=14); lathe(M, 'peg', c, [(.300, .004), (.298, .044), (.215, .038)], n=8)
    A.ring3(M, 'rcd', c + A3(0, .170, 0), (1, 0, 0), (0, 0, 1), .066, .066, .016, 10, 4); hs(M, 'rcd', [c + A3(0, .170, -.05), (x, -.030, .5 + .186), (x, -.045, .5 + .10)], .018, 4); tails(M, c + A3(.02, .165, .078), 'rcd', .9); return M.finish(50)
def cordbow():
    """26: bow of thick cord with a brass ring, in the hair at the back of the head"""
    M = Mesh('CordBow', 'Head'); c = A3(0, .26, .725)
    for s in (1, -1): hs(M, 'dcd', [c + A3(s * x, y, z) for x, y, z in ((.02, .02, 0), (.13, .115, .03), (.27, .110, .01), (.315, .025, -.02), (.24, -.055, 0), (.12, -.045, .02), (.02, -.01, 0))], .036, 5); hs(M, 'dcd', [c + A3(s * x, y, z) for x, y, z in ((.02, -.02, 0), (.10, -.12, .03), (.17, -.27, .02))], .034, 5)
    lathe(M, 'rng', c, [(.050, .052), (.046, .066), (-.046, .066), (-.050, .052)], axis=(1, 0, 0), n=9); return M.finish(56)
L_ = lambda n, f, cr=52: {n + 'L': two(Q, n, 'Arm', f, cr=cr)[n + 'L']}
BB = dict({k: (f, Q) for k, f in dict(LacquerFlask=lacquerflask, LaceCincher=lacecincher, HandDrum=lambda: disc('HandDrum', 'drm', 'drr', .46, .27, 'nar'), RingPendant=ringpendant, BundleBag=bundlebag, PaperLantern=paperlantern, InkHat=inkhat, SpinTop=spintop, CreamPack=creampack, WriteBoard=writeboard, CordPin=cordpin, ClayTeapot=teapot, TeaTray=lambda: disc('TeaTray', 'tra', 'trr', .52, .27, 'nar'), ShellStrap=shellstrap, IronPlateBelt=platebelt, LacquerBottle=lacquerbottle, CordBow=cordbow).items()}, **L_('BraidCuff', braidcuff), **two(Q, 'IronRing', 'Arm', ironring, cr=52), **two(Q, 'ShellPlate', 'Arm', shellplate, cr=55))
if __name__ == '__main__': run('cloud_acc', {Q: (2048, 2048)}, PAINTERS, BB, []); 'paint' in sys.argv and white(Q)
