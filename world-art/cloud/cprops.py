"""Cloud small things and trees. blender -b --python cprops.py -- prev|check|export <out> <names|all>. Front = -Y."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round2 import *
import nature as NA, infra as IF, round2 as R2
from challs import light, rfr as _r
def lampc():
    """red lacquer post with a round paper lamp, the street light of the village"""
    k = N('lampc'); k.ring('stone', [(1.5, -.8), (1.4, .5), (1.0, .8), (0, .95)], 12, (0, 0), 1, [.6, .9, 1, .9]); k.beam('red', (0, 0, .6), (0, 0, 13.4), .7, .7, .08); k.beam('red', (0, .5, 12.6), (0, -3.2, 13.0), .5, .5, .05); k.beam('red', (0, -.2, 10.6), (0, -2.2, 12.8), .34, .36, .03); k.ring('gold', [(.6, 13.3), (.7, 13.7), (0, 14.5)], 8, (0, 0), 1); roundlamp(k, 0, -2.8, 12.8, 1.25, .5, 11); k.at['light'] = [[0, -2.8, 10.8]]; k.col += [['b', 0, 0, 6.5, .9, .9, 13, 0], ['c', 0, 0, 1.4, 0, .8]]; return k
def banner():
    """tall narrow cloth tied to a yard at the top and a rod at the foot"""
    k = N('banner'); k.ring('stone', [(1.6, -.8), (1.5, .6), (0, .95)], 10, (0, 0), 1, [.6, .9, 1]); k.beam('timber', (0, 0, .4), (0, 0, 25), .6, .6, .07); k.ring('gold', [(.5, 24.9), (.6, 25.4), (0, 26.4)], 8, (0, 0), 1)
    for z in (24, 10.2): k.beam('timber', (-.5, 0, z), (4.9, 0, z), .3, .3, .03)
    for s, n in ((-1, (0, -1, 0)), (1, (0, 1, 0))):
        for i in range(4): z0, z1 = 10.3 + 3.4 * i, 10.3 + 3.4 * (i + 1); o = [.03 * s + .35 * math.sin(pi * t / 13.6) for t in (3.4 * i, 3.4 * (i + 1))]; fq(k, 'cloth', [(.8, o[0], z0), (4.5, o[0], z0), (4.5, o[1], z1), (.8, o[1], z1)], n, .95); [fq(k, 'sail', [(a, o[0] + .03 * s, z0), (b, o[0] + .03 * s, z0), (b, o[1] + .03 * s, z1), (a, o[1] + .03 * s, z1)], n, .95) for a, b in ((.8, 1.15), (4.15, 4.5))]
    k.box('sail', (2.65, .30, 17.2), (1.8, .12, 1.8), (0, 45, 0), 0); [k.tube('rope', [(x, 0, z), (x, .0, z + .5 * d)], .05, 4, 1, True, 1) for x in (.95, 2.65, 4.35) for z, d in ((23.6, 1), (10.4, -1))]; k.col += [['b', 0, 0, 12, .8, .8, 24, 0]]; return k
def flowerbox():
    """low stone bed with bushes, breaks up bare ground"""
    k = NA.tree('flowerbox'); slab(k, 'stone', 12, 5, -.8, 1.9, batter=.2); k.box('moss', (0, 0, 1.95), (10.8, 3.8, .5), None, .1); [clump(k, (x, y, 2.6 + .1 * i), 1.5, 1.2, 'bush', 14, 5 + i) for i, (x, y) in enumerate(((-3.8, .2), (-1.0, -.3), (1.8, .3), (4.1, -.1)))]; k.ground = 2.6; k.col += [['b', 0, 0, .9, 12, 5, 2.2, 0]]; return k
def oretools():
    """ore bench: sorting table, sieve, two baskets of stone and a leaning pick"""
    k = N('oretools'); table(k, 0, 0, 0, 7, 3.4, 3.0); [lump(k, 'coal' if i % 3 else 'bronze', (-2.4 + .9 * i, .3 * (-1) ** i, 2.95), .5, .55, 6, i, .1) for i in range(6)]; basket(k, -5.2, .2, 0, 1.3, 'coal', 2); basket(k, 5.2, -.4, 0, 1.2, 'coal', 4); k.tube('timber', [(2.6, 2.6, -.1), (2.2, 1.5, 4.4)], .14, 6, 1, True, 1); k.tube('iron', [(1.0, 1.7, 4.1), (2.2, 1.5, 4.5), (3.4, 1.5, 4.0)], [.05, .22, .05], 6, 1, True, 1); B(k, 0, 0, 1.6, 12.6, 3.6, 3.2); return k
def fence():
    """timber fence, one length of twelve studs"""
    k = N('fence'); [k.beam('red', (x, 0, -.6), (x, 0, 4.0), .55, .55, .06) for x in (-6, 0, 6)]; [k.beam('timber', (-6.2, 0, z), (6.2, 0, z), .3, .42, .03) for z in (1.4, 3.1)]; B(k, 0, 0, 2.4, 12.6, .7, 5); return k
def spout():
    """stone mouth that lets a stream out of a rock wall; water runs over the lip at y = -6"""
    k = N('spout'); [k.box('stone', (s * 6.2, -1.0, .2), (2.6, 8.5, 6.4), None, .3, .95) for s in (-1, 1)]; k.box('stone', (0, -1.0, -2.6), (13, 9.6, 1.8), None, .25, .85); k.box('stone', (0, -.6, 4.4), (17, 9.0, 2.4), None, .3); k.box('moss', (0, -.6, 5.7), (14, 7.6, .7), None, .2); k.box('coal', (0, 2.6, 1), (10, .6, 6), None, 0); [lump(k, 'moss', (x, -4.6, 3.2), 1.2, .9, 8, i, .2) for i, x in enumerate((-6, 5.4))]; k.ground = -2; return k
def planter():
    q = IF.planter(); k = NA.tree('planter'); [k.m.setdefault(m, []).extend(v) for m, v in q.m.items()]; k.col = q.col; [clump(k, (x, y, z), a, b, 'bush', 12, i) for i, (x, y, z, a, b) in enumerate(((0, .2, 4.2, 1.9, 1.7), (-1.5, -.8, 3.4, 1.2, 1.0), (1.5, -.7, 3.5, 1.3, 1.0), (.2, 1.6, 3.4, 1.1, .9)))]; k.ground = 3.2; return k
def craftb():
    """work bench: thick top on trestles, back board with hanging tools, vice and coal bowl; the plates lie on the front half"""
    k = N('craftb'); k.box('trim', (0, 0, 2.95), (9.4, 3.4, .3), None, .06); [k.beam('timber', (x, y, -.1), (x, y * .9, 2.9), .5, .5, .05) for x in (-4.1, 4.1) for y in (-1.3, 1.3)]; [k.beam('timber', (x, -1.2, .9), (x, 1.2, .9), .3, .34, .03) for x in (-4.1, 4.1)]; k.beam('timber', (-4.1, 0, .9), (4.1, 0, .9), .3, .34, .03)
    [k.beam('timber', (x, 1.55, 2.9), (x, 1.55, 6.6), .34, .34, .04) for x in (-4.3, 4.3)]; k.box('board', (0, 1.6, 5.2), (8.6, .2, 2.5), None, .03, 1, (1, 0, 0)); k.beam('timber', (-4.6, 1.55, 6.55), (4.6, 1.55, 6.55), .36, .4, .04)
    for i, x in enumerate((-3.4, -2.3, -1.2, .1, 1.3, 2.5, 3.5)): k.tube('timber', [(x, 1.4, 5.9), (x, 1.4, 4.6)], .1, 6, 1, True, 1); k.box('iron', (x, 1.4, 5.95 if i % 2 else 4.5), ((.7, .24, .3) if i % 2 else (.3, .16, .8)), None, .03)
    k.box('iron', (4.0, .6, 3.4), (.7, 1.0, .7), None, .06); k.tube('iron', [(4.0, -.3, 3.4), (4.0, .1, 3.4)], .12, 6, 1, True, 1); bowl(k, -4.0, .8, 3.1, .5, 'stone'); B(k, 0, .1, 1.6, 9.4, 3.2, 3.2); B(k, 0, 1.6, 4.8, 9, .4, 3.8); return k
def barberset():
    """barber: high chair on a round foot, mirror on a post, towel rail and a basin table"""
    k = N('barberset'); k.ring('iron', [(1.5, 0), (1.4, .3), (.35, .5), (.3, 1.6), (0, 1.6)], 14, (0, 0), 1); k.box('timber', (0, 0, 1.8), (2.8, 2.7, .4), None, .08); k.box('rust', (0, -.05, 2.1), (2.5, 2.4, .36), None, .12); k.box('timber', (0, 1.3, 3.6), (2.8, .36, 3.6), (-6, 0, 0), .1); k.box('rust', (0, 1.08, 3.6), (2.2, .24, 2.8), (-6, 0, 0), .1); [(k.box('timber', (s * 1.45, 0, 3.0), (.34, 2.4, .3), None, .06), k.beam('timber', (s * 1.45, -.9, 1.8), (s * 1.45, -.9, 2.9), .3, .3, .03)) for s in (-1, 1)]
    k.box('trim', (0, -4.4, 2.8), (5.4, 1.9, .26), None, .05); [k.beam('timber', (x, y, 0), (x, y, 2.75), .36, .36, .04) for x in (-2.4, 2.4) for y in (-5.1, -3.7)]; k.box('timber', (0, -4.9, 5.2), (3.6, .3, 4.4), None, .08); k.box('pane', (0, -4.72, 5.25), (3.0, .1, 3.8), None, 0, 1.2); [bowl(k, x, -4.0, 2.93, .42, m) for x, m in ((-2.0, 'stone'), (2.0, 'verdi'))]; [pot(k, x, -4.7, 2.93, .3, m) for x, m in ((-2.2, 'bronze'), (2.3, 'stone'))]
    [k.beam('timber', (x, 3.6, 0), (x, 3.6, 4.6), .3, .3, .03) for x in (-1.8, 1.8)]; k.beam('timber', (-2.1, 3.6, 4.5), (2.1, 3.6, 4.5), .24, .24, .02); [k.box('sail', (x, 3.6, 3.7), (1.1, .4, 1.7), None, .06) for x in (-.9, .7)]; B(k, 0, 0, 1.1, 2.6, 2.6, 2.2); B(k, 0, 1.4, 3.4, 2.8, .5, 3.8); B(k, 0, -4.4, 3.4, 5.4, 1.9, 6.8); B(k, 0, 3.6, 2.4, 4, .5, 4.8); return k
def target():
    """throwing target: thick straw round on two crossed posts"""
    k = N('target'); [k.beam('timber', (s * 1.5, .5, -.4), (s * .5, .2, 6.6), .34, .34, .04) for s in (-1, 1)]; k.beam('timber', (0, 2.2, -.3), (0, .3, 5.6), .34, .34, .04); k.disc('rope', (0, 0, 4.6), (0, -1, 0), 2.0, .8, 24); [k.disc(m, (0, -.42 - .02 * i, 4.6), (0, -1, 0), r, .06, 24) for i, (m, r) in enumerate((('sail', 1.7), ('cloth', 1.25), ('sail', .8), ('rust', .38)))]; B(k, 0, .3, 3.3, 3.6, 1, 6.6); return k
def dummies():
    k = N('dummies'); [dummy(k, x, y, 0, a) for x, y, a in ((-4.5, 0, 180), (0, .8, 172), (4.5, 0, 190))]; return k
def rackframe(k, L, h, d=1.5):
    for q in (-1, 1): k.beam('timber', (q * L / 2, d, -.4), (q * L / 2, .1, h), .34, .34, .04); k.beam('timber', (q * L / 2, -d, -.4), (q * L / 2, -.1, h - .2), .34, .34, .04); k.beam('timber', (q * L / 2, -d * .75, 1.2), (q * L / 2, d * .75, 1.2), .26, .3, 0)
    k.beam('timber', (-L / 2 - .5, 0, h), (L / 2 + .5, 0, h), .36, .4, .05)
def bowrack():
    """long bows leaning on a rail, two quivers of arrows, a bundle of spare shafts on the foot board"""
    k = N('bowrack'); L, h = 7.0, 4.6; rackframe(k, L, h); k.box('trim', (0, 0, 1.45), (L + .3, 2.0, .2), None, .03)
    for x, lean, b in ((-2.6, .10, 1.0), (-1.5, -.06, .94), (-.4, .12, 1.03), (.7, -.04, .97)):
        P_ = [(x + lean * t, -.42 + .75 * t - .85 * b * (1 - (2 * t - 1) ** 2) - (.22 if t in (0, 1) else 0), 1.55 + 6.3 * b * t) for t in (0, .12, .3, .5, .7, .88, 1)]; k.tube('rust' if b > .98 else 'timber', P_, [.06, .10, .13, .15, .13, .10, .06], 6); k.tube('rope', [P_[3], tuple(P_[3][i_] + (0, .02, .7)[i_] for i_ in range(3))], .19, 7); k.tube('sail', [P_[0], P_[-1]], .035, 4, .9, False)
    for x, m, sd in ((1.9, 'cloth', 1), (2.9, 'rust', 2)):
        k.tube(m, [(x, -.62, 1.7), (x, -.42, 4.3)], [.34, .42], 10); k.tube('timber', [(x, -.42, 4.15), (x, -.40, 4.4)], .47, 10); r = random.Random(sd)
        for i in range(6): a = 1.05 * i; ex, ey = .2 * math.cos(a), .2 * math.sin(a); hh = 5.3 + r.uniform(-.2, .3); k.beam('trim', (x + ex, -.42 + ey, 4.0), (x + ex * 1.5, -.36 + ey * 1.4, hh), .07, None, 0); k.box('sail', (x + ex * 1.45, -.37 + ey * 1.35, hh - .25), (.24, .05, .5), (0, 0, 60 * i), 0); 
    B(k, 0, -.1, 2.6, L + .8, 2.4, 5.4); return k
def staffrack():
    """practice staffs and wooden swords standing in two notched rails"""
    k = N('staffrack'); L, h = 6.4, 4.4; rackframe(k, L, h); k.box('trim', (0, -.75, .55), (L + .2, 1.0, .3), None, .03); k.beam('timber', (-L / 2, -.35, 2.6), (L / 2, -.35, 2.6), .26, .3, 0)
    for i, x in enumerate((-2.7, -2.0, -1.25, -.5)): k.tube('trim' if i % 2 else 'timber', [(x, -.95, .7), (x + .06 * (-1) ** i, -.18, 7.2 - .35 * (i % 3))], [.13, .12], 7); k.tube('rope', [(x + .02, -.66, 3.1), (x + .02, -.58, 3.8)], .17, 7)
    for i, x in enumerate((.4, 1.15, 1.9, 2.65)): k.tube('trim', [(x, -.95, .7), (x, -.80, 2.2), (x, -.52, 4.0), (x, -.16, 5.3)], [.10, .13, .14, .13], 7); k.disc('timber', (x, -.45, 4.25), (0, .22, 1), .3, .12, 10); k.tube('cloth' if i % 2 else 'rust', [(x, -.40, 4.4), (x, -.16, 5.32)], .16, 7)
    B(k, 0, -.2, 2.4, L + .8, 2.4, 5.0); return k
def bedframe(k, w, d):
    """earth bed: split logs round it, raked soil with ridges"""
    for s in (-1, 1): k.tube('logb', [(-w / 2 - .3, s * d / 2, .22), (0, s * (d / 2 + .08), .30), (w / 2 + .3, s * d / 2, .24)], .34, 7, .9, True, 1); k.tube('logb', [(s * w / 2, -d / 2, .26), (s * w / 2, d / 2, .24)], .30, 7, .8, True, 1)
    n = max(2, round(d / 2.4)); ys = [-d / 2 + .2 + (d - .4) * i / (2 * n) for i in range(2 * n + 1)]
    for i in range(2 * n): z0, z1 = (.10, .52) if i % 2 == 0 else (.52, .10); fq(k, 'soil', [(-w / 2 + .2, ys[i], z0), (w / 2 - .2, ys[i], z0), (w / 2 - .2, ys[i + 1], z1), (-w / 2 + .2, ys[i + 1], z1)], (0, 0, 1), 1.0 if i % 2 == 0 else .8)
    k.col += [['b', 0, 0, .1, w + .6, d + .6, .9, 0]]; k.ground = .5; return [ys[2 * i + 1] for i in range(n)]
def rosette(k, x, y, z, s, mat, sd):
    """cabbage: two rings of cupped leaves round a head"""
    for r, h, m, o in ((1.0, .55, 6, 0), (.66, .72, 5, .5)):
        for i in range(m):
            a = 2 * math.pi * (i + o) / m + sd; d = V((math.cos(a), math.sin(a), 0)); t = V((-d.y, d.x, 0)); p = V((x, y, z)); A, B1, C1, E = p, p + d * r * s * .62 + t * .40 * s + UPZ * h * .45 * s, p + d * r * s + UPZ * h * s, p + d * r * s * .62 - t * .40 * s + UPZ * h * .45 * s
            for q in ((A, B1, C1, E), (E, C1, B1, A)): k.poly(mat, list(q), [(v.x / 3, v.y / 3) for v in q], [.45, .9, 1.15, .9])
    k.ring(mat, [(.34 * s, z), (.40 * s, z + .4 * s), (0, z + .74 * s)], 7, (x, y), 1, [.5, 1.1, 1.25])
def gplot_a():
    """vegetable bed: cabbages, onions and squash in rows"""
    k = NA.tree('gplot_a'); Y = bedframe(k, 13, 7.2)
    for j, y in enumerate(Y):
        for i in range(6 if j < 2 else 5):
            x = -5.3 + 2.1 * i + .5 * (j % 2)
            if j == 0: rosette(k, x, y, .42, .82, 'greenl', i)
            elif j == 1:
                for q in range(4): a = q * 1.6 + i; k.tube('greenl', [(x, y, .4), (x + .18 * math.cos(a), y + .18 * math.sin(a), 1.1), (x + .5 * math.cos(a), y + .5 * math.sin(a), 1.65)], [.07, .06, .01], 4, [.7, 1, 1.2], False, 1)
            else: clump(k, (x, y, .75), .85, .55, 'bush', 4, i); lump(k, 'veg', (x + .7, y - .55, .35), .34, .5, 7, i, .1)
    return k
def gplot_b():
    """bean rows on pole frames, a water tub and a hoe"""
    k = NA.tree('gplot_b'); bedframe(k, 13, 5.0)
    for i in range(5):
        x = -5.2 + 2.6 * i; [k.tube('cane', [(x, s * 1.5, .2), (x, -s * .22, 6.2)], .09, 5, 1, True, 1) for s in (-1, 1)]
        for s in (-1, 1): [clump(k, (x + .12 * s, s * (1.5 - 1.5 * t), .4 + 5.4 * t), .72 - .2 * t, .85, 'bush', 3, i * 3 + int(9 * t)) for t in ((.22, .62) if (i + (s > 0)) % 2 else (.40, .78))]
    k.tube('cane', [(-5.9, 0, 5.75), (5.9, 0, 5.75)], .10, 5, 1, True, 1); k.ring('trim', [(0, .0), (1.0, .0), (1.15, 1.5), (1.0, 1.5), (.95, .3), (0, .3)], 14, (8.4, .4), 1, [.6, .8, 1, .9, .5, .5]); k.ring('pane', [(.97, 1.2), (0, 1.21)], 14, (8.4, .4), 1); [k.ring('iron', [(1.06 + d_, z - .08), (1.10 + d_, z), (1.06 + d_, z + .08)], 14, (8.4, .4), 1) for z, d_ in ((.4, .0), (1.1, .06))]
    k.tube('timber', [(7.6, -2.0, -.1), (7.9, -.5, 5.0)], .10, 5, 1, True, 1); k.box('iron', (7.62, -1.9, .3), (.8, .1, .5), (10, 0, 0), .02); k.col += [['b', 0, 0, 3, 11.4, 1.4, 5.4, 0], ['c', 8.4, .4, 1.15, 0, 1.5]]; return k
def washline():
    """two lacquer posts with cross arms, a sagging line, cloths that hang in the wind and a basket"""
    k = N('washline'); L = 8.0
    for s in (-1, 1): k.ring('stone', [(.9, -.5), (.8, .4), (0, .5)], 9, (s * L, 0), 1, [.6, 1, 1]); k.beam('timber', (s * L, 0, .2), (s * L, 0, 8.6), .5, .5, .06); k.beam('timber', (s * L, -1.7, 8.1), (s * L, 1.7, 8.1), .34, .36, .04); k.col += [['b', s * L, 0, 4.2, .8, .8, 8.8, 0]]
    sag = lambda x: 8.05 - .75 * (1 - (x / L) ** 2)
    for y in (-1.4, 1.4): rope(k, (-L, y, 8.05), (L, y, 8.05), .75, .05, 8)
    for i, (x0, w, h, y, m) in enumerate(((-6.6, 2.6, 4.2, -1.4, 'sail'), (-3.4, 1.9, 2.6, -1.4, 'cloth'), (-.8, 3.2, 4.4, -1.4, 'rust'), (3.4, 2.2, 3.0, -1.4, 'sail'), (-5.2, 3.0, 3.6, 1.4, 'cloth'), (-1.4, 1.6, 2.2, 1.4, 'golds'), (1.2, 2.8, 4.6, 1.4, 'sail'), (4.8, 1.8, 3.2, 1.4, 'rust'))):
        n, mz = 4, 4; P = lambda a, b: V((x0 + w * a, y + (b ** 1.5) * (.55 * math.sin(a * 5 + i) + .5) + .02, sag(x0 + w * a) + .05 - h * b))
        for a in range(n):
            for b in range(mz):
                q = [P(a / n, b / mz), P((a + 1) / n, b / mz), P((a + 1) / n, (b + 1) / mz), P(a / n, (b + 1) / mz)]; uv = [(p.x / 4, p.z / 4) for p in q]; cc = [.86 + .14 * math.sin((a + d) * 1.7 + i) for d in (0, 1, 1, 0)]; k.poly(m, q[::-1], uv[::-1], cc[::-1]); k.poly(m, q, uv, [.8 * c for c in cc])
        [k.box('trim', (x0 + w * t, y, sag(x0 + w * t) + .02), (.10, .16, .34), None, 0) for t in (.12, .88)]
    basket(k, 5.6, 0, 0, 1.1, None, 1); lump(k, 'sail', (5.6, 0, .55), .8, .7, 8, 3, .1); return k
def toolshed():
    """open lean-to: firewood on one side, hoes, buckets and straw on the other"""
    k = N('toolshed'); slab(k, 'stone', 11.4, 6.8, -1, .45, batter=.2); [k.beam('timber', (x, y, .3), (x, y, z), .5, .5, .06) for x in (-5, 0, 5) for y, z in ((-2.7, 7.0), (2.7, 5.6))]; k.box('board', (0, 2.8, 3.0), (10.2, .24, 5.2), None, .02, 1, (0, 0, 1)); [k.box('board', (s * 5.05, 0, 2.6), (.24, 5.4, 4.3), None, .02, .9, (0, 0, 1)) for s in (-1, 1)]
    [k.beam('timber', (-5.6, y, z), (5.6, y, z), .42, .46, .04) for y, z in ((-2.7, 7.1), (2.7, 5.75))]; p0, p1 = V((0, -4.3, 7.75)), V((0, 4.0, 5.55)); up = (p1 - p0)
    for s_, m, c in ((.16, 'tileb', 1), (-.12, 'timber', .7)): q = [p0 + V((-6.7, 0, s_)), p0 + V((6.7, 0, s_)), p1 + V((6.7, 0, s_)), p1 + V((-6.7, 0, s_))]; fq(k, m, q, (0, 0, 1 if s_ > 0 else -1), c)
    [k.beam('timber', p + V((-6.8, 0, 0)), p + V((6.8, 0, 0)), .34, .44, .04) for p in (p0, p1)]; [k.beam('timber', p0 + V((s * 6.7, 0, 0)), p1 + V((s * 6.7, 0, 0)), .30, .46, .04) for s in (-1, 1)]; [k.tube('tileb', [p0 + V((x, 0, .2)), p1 + V((x, 0, .2))], .2, 6, 1, True, 1) for x in (-6.4, -4.8, -3.2, -1.6, 0, 1.6, 3.2, 4.8, 6.4)]
    [k.tube('logb', [(-4.6 + .78 * j + .39 * (i % 2), -1.6, .85 + .66 * i), (-4.6 + .78 * j + .39 * (i % 2), 2.4, .85 + .66 * i)], .37, 7, .8 + .05 * ((i * 3 + j) % 5), True, 1) for i in range(5) for j in range(6 - i % 2)]
    [(k.tube('timber', [(x, 1.6, .5), (x + .3, 2.55, 5.0)], .10, 5, 1, True, 1), k.box('iron', (x - .02, 1.5, .75), (w, .1, .6), (12, 0, 0), .02)) for x, w in ((1.2, .9), (2.4, 1.3))]; basket(k, 3.9, .9, .45, 1.1, 'veg', 3); k.ring('trim', [(0, .5), (.7, .5), (.85, 1.7), (.75, 1.7), (.65, .7), (0, .7)], 12, (1.6, -1.2), 1, [.6, .8, 1, .9, .5, .5]); lump(k, 'straw', (3.6, -1.4, .45), 1.3, 1.1, 9, 5, .05); B(k, 0, 0, 3.4, 11, 6.4, 7.4); k.col += [['b', 0, 0, .1, 11.8, 7.2, .8, 0]]; return k
def steps5():
    """five flat stepping stones, ten studs long, for a garden path"""
    k = N('steps5'); rr = random.Random(4)
    for i in range(5):
        c = (rr.uniform(-.7, .7), -4 + 2.05 * i); n = 8; rs = [(1.0 + .22 * math.sin(a * 2.3 + i) + rr.uniform(-.08, .08)) for a in range(n)]; P = lambda j, s_, z: V((c[0] + 1.12 * s_ * rs[j % n] * math.cos(2 * math.pi * j / n), c[1] + .82 * s_ * rs[j % n] * math.sin(2 * math.pi * j / n), z)); top = [P(j, .92, .16) for j in range(n)]
        k.poly('stone', top, [(v.x / 14, v.y / 14) for v in top], [.92 + .02 * i] * n)
        for j in range(n): q = [P(j, 1, -.5), P(j + 1, 1, -.5), P(j + 1, .92, .16), P(j, .92, .16)]; k.poly('stone', q, [((v.x + v.y) / 14, v.z / 14) for v in q], [.5, .5, .85, .85])
    k.ground = .2; return k
def stonelamp():
    """garden lantern of stone with a paper window, five studs high"""
    k = N('stonelamp'); k.ring('stone', [(1.3, -.5), (1.25, .35), (.75, .6), (.46, 1.0), (.42, 2.5), (.8, 2.8), (1.05, 3.05), (1.0, 3.2), (.72, 3.2)], 12, (0, 0), 2, [.6, .9, .8, .9, 1, 1, 1, 1, .9]); k.ring('paper', [(.56, 3.2), (.56, 4.2)], 12, (0, 0), 1); [k.box('stone', (.66 * math.cos(a), .66 * math.sin(a), 3.7), (.26, .26, 1.05), (0, 0, math.degrees(a)), .03) for a in (math.pi / 4 + i * math.pi / 2 for i in range(4))]; k.ring('stone', [(.6, 4.15), (1.5, 4.1), (1.45, 4.3), (.7, 4.85), (.26, 5.0), (.36, 5.25), (.2, 5.5), (0, 5.7)], 12, (0, 0), 2, [.5, .7, 1, 1, .9, 1, 1, 1]); k.at['light'] = [[0, 0, 3.7]]; k.col += [['c', 0, 0, .9, -.4, 5.2]]; return k
def kitchen():
    """open village kitchen, 18 x 4: food chest, clay hearth with two rice pots, work table under a tool rail, stone sink with a bamboo spout"""
    k = N('kitchen'); rnd = random.Random(4)
    drawers(k, Fr((-7.6, 1.7, 0), (0, -1, 0)), 2.7, 5.2, 2.9, 2, 4, .1); pot(k, -8.2, .2, 5.5, .38, 'stone'); basket(k, -7.0, .1, 5.5, .62, 'veg', 3)
    X = -2.9; slab(k, 'stone', 6.5, 4.1, -.4, .5, c=(X, 0), batter=.08); k.box('plaster', (X, .05, 1.62), (6.1, 3.6, 2.4), None, .38); k.box('stone', (X, .05, 2.92), (6.4, 3.9, .34), None, .1)
    for x in (X - 1.55, X + 1.55):
        k.box('coal', (x, -1.62, 1.12), (1.3, .5, 1.1), None, 0); k.disc('coal', (x, -1.62, 1.66), (0, -1, 0), .65, .5, 14)
        for i in range(5): t = pi * (i + .5) / 5; k.box('stone', (x + .84 * math.cos(t), -1.78, 1.66 + .84 * math.sin(t)), (.40, .36, .50), Matrix.Rotation(-t, 3, 'Y'), .05, .86 + .14 * (i % 2))
        for q in (-1, 1): [k.box('stone', (x + q * .84, -1.78, z), (.40, .36, .52), None, .05, c) for z, c in ((.80, .9), (1.34, 1.0))]
        for i in range(4): lump(k, 'ember' if i % 2 else 'coal', (x - .42 + .28 * i, -1.86, .60), .2, .34, 6, i, .1)
        k.tube('logb', [(x - .15, -2.35, .62), (x + .1, -1.6, .82)], .12, 7, 1, True, 1)
        k.ring('iron', [(.86, 3.02), (.98, 3.30), (1.24, 3.36), (1.24, 3.48), (.98, 3.54), (.92, 4.0), (.84, 4.0)], 18, (x, .05), 1, [.6, .9, 1, 1, .9, 1, .8]); k.disc('trim', (x, .05, 4.05), (0, 0, 1), 1.0, .16, 18); [k.box('timber', (x + q * .4, .05, 4.18), (.16, 1.5, .16), None, .03) for q in (-1, 1)]
    teapot(k, X, .75, 3.08, .46, 'iron', 200); k.ring('stone', [(.50, 3.0), (.46, 5.9), (.62, 6.0), (.62, 6.25), (.36, 6.25), (.34, 5.7), (0, 5.7)], 12, (X, 1.45), 1, [.7, 1, 1, .9, .5, .3, .2]); [k.tube('logb', [(X - .75 + .3 * i, -.9, .5 + 0), (X - .75 + .3 * i, -2.05, .52)], .13, 6, .9 + .1 * (i % 2), True, 1) for i in ()]
    T = 2.75; table(k, T, 0, 0, 4.7, 3.7, 3.05, 0, False); k.box('trim', (T, 0, .75), (4.2, 3.1, .18), None, .03, .85); pot(k, T - 1.4, .1, .84, .62, 'stone'); basket(k, T + .2, -.3, .84, .85, 'veg', 7); sack(k, T + 1.55, .2, .84, .55)
    k.box('sail', (T - .9, -.55, 3.12), (1.9, 1.3, .16), None, .04, .9); fishb(k, (T - .9, -.55, 3.34), 12, .62); k.box('iron', (T + .42, -.7, 3.09), (.2, 1.0, .06), None, 0, 1.6); k.box('timber', (T + .42, -1.42, 3.10), (.16, .5, .12), None, .03); [bowl(k, T + 1.35 + .02 * i, -.8, 3.05 + .13 * i, .36, 'stone' if i % 2 else 'verdi') for i in range(3)]; pot(k, T + 1.75, .5, 3.05, .34, 'bronze'); pot(k, T + .95, .75, 3.05, .28, 'stone')
    for x in (.42, 5.08): k.beam('timber', (x, 1.65, -.1), (x, 1.65, 6.3), .34, .34, .04)
    k.beam('timber', (.1, 1.65, 6.2), (5.4, 1.65, 6.2), .32, .36, .04); k.beam('timber', (.42, 1.5, 5.5), (5.08, 1.5, 5.5), .16, .2, .02); k.box('board', (T, 1.72, 4.0), (4.4, .16, 1.6), None, .02, 1, (1, 0, 0))
    for i, x in enumerate((1.0, 1.65, 2.3)): k.tube('trim', [(x, 1.32, 5.5), (x, 1.32, 4.1)], .07, 6, 1, True, 1); k.ring('iron' if i % 2 else 'trim', [(0, 3.72), (.22, 3.78), (.32, 4.08), (.26, 4.08), (0, 3.86)], 9, (x, 1.24), 1)
    k.disc('iron', (3.25, 1.36, 4.7), (0, -1, 0), .55, .14, 16); k.beam('timber', (3.25, 1.36, 5.1), (3.25, 1.36, 5.65), .12, .1, 0); k.box('sail', (4.35, 1.36, 4.85), (.8, .12, 1.5), None, .03); k.box('cloth', (4.35, 1.34, 4.35), (.82, .13, .2), None, 0)
    S = 7.0; k.box('stone', (S, .1, 1.0), (2.5, 2.4, 2.2), None, .15, .85); k.box('stone', (S, .1, 2.12), (3.5, 3.5, .34), None, .08); [k.box('stone', (S + q * 1.58, .1, 2.66), (.36, 3.5, .92), None, .08) for q in (-1, 1)]; [k.box('stone', (S, .1 + q * 1.58, 2.66), (2.84, .36, .92), None, .08) for q in (-1, 1)]; k.quad('pane', [(S - 1.42, -1.32, 2.82), (S + 1.42, -1.32, 2.82), (S + 1.42, 1.52, 2.82), (S - 1.42, 1.52, 2.82)], 1.3)
    k.beam('timber', (S, 1.72, -.1), (S, 1.72, 4.5), .4, .4, .04); k.tube('green', [(S, 1.95, 4.15), (S, .2, 3.85)], .16, 8, 1, True, 1); k.tube('rope', [(S, 1.42, 3.9), (S, 1.42, 4.25)], .27, 8); k.ring('trim', [(.42, 2.9), (.55, 3.62), (.46, 3.62), (.38, 3.1), (0, 3.1)], 11, (S - .75, -.7), 1, [.8, 1, .9, .6, .5]); bowl(k, S + .8, .6, 2.80, .4, 'verdi')
    B(k, 0, 0, 3, 18, 4, 6); return k
def wbin():
    """waste tub behind the houses: staved barrel, loose lid with a handle, a tied sack against it"""
    k = N('wbin'); barrel(k, 0, 0, 0, 1.22, False); k.disc('board', (0, 0, 3.62), (0, 0, 1), 1.34, .22, 14); [k.box('timber', (q * .55, 0, 3.80), (.3, 2.2, .16), None, .03) for q in (-1, 1)]; k.tube('rope', [(-.5, 0, 3.86), (-.3, 0, 4.25), (.3, 0, 4.25), (.5, 0, 3.86)], .09, 6, 1, True, 1); sack(k, 1.15, -1.25, 0, .78); B(k, 0, 0, 1.9, 2.6, 2.6, 3.8); return k
T_ = {n: NA.guarded(n, NA.TREES[n]) for n in ('pine_a', 'pine_b', 'pine_c', 'umb_a', 'umb_b', 'cyp_a', 'cyp_b', 'shrub')}
KIT = dict(lampc=lampc, kitchen=kitchen, wbin=wbin, bowrack=bowrack, staffrack=staffrack, banner=banner, flowerbox=flowerbox, oretools=oretools, fence=fence, stall_a=R2.stall_a, stall_b=R2.stall_b, stall_c=R2.stall_c, sacks=R2.sacks, pots=R2.pots, tableout=R2.tableout, notice=R2.notice, woodpile=R2.woodpile, lampline=R2.lampline, crates=IF.crates, barrels=IF.barrels, well=IF.well, bench_=IF.bench_, cart=IF.cart, planter=planter, sign_=IF.sign_, shrine=IF.shrine, lstone=IF.lstone, rowboat=IF.rowboat, pier=IF.pier, spout=spout, craftb=craftb, barberset=barberset, target=target, dummies=dummies, gplot_a=gplot_a, gplot_b=gplot_b, washline=washline, toolshed=toolshed, steps5=steps5, stonelamp=stonelamp)
TREE = dict(**T_, cedar_a=NA.guarded('cedar_a', R2.cedar_a), cedar_b=NA.guarded('cedar_b', R2.cedar_b), under_a=R2.under_a, under_b=R2.under_b, under_c=R2.under_c, reeds=NA.reeds)
if __name__ == '__main__': run(TREE if 'trees' in ' '.join(sys.argv) else KIT)