"""Cloud small things and trees. blender -b --python cprops.py -- prev|check|export <out> <names|all>. Front = -Y."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round2 import *
import nature as NA, infra as IF, round2 as R2
from challs import light, rfr as _r
def lampc():
    """red lacquer post with a round paper lamp, the street light of the village"""
    k = N('lampc'); k.ring('stone', [(1.5, -.8), (1.4, .5), (1.0, .8), (0, .95)], 12, (0, 0), 1, [.6, .9, 1, .9]); k.beam('red', (0, 0, .6), (0, 0, 13.4), .7, .7, .08); k.beam('red', (0, .5, 12.6), (0, -3.2, 13.0), .5, .5, .05); k.beam('red', (0, -.2, 10.6), (0, -2.2, 12.8), .34, .36, .03); k.ring('gold', [(.6, 13.3), (.7, 13.7), (0, 14.5)], 8, (0, 0), 1); roundlamp(k, 0, -2.8, 12.8, 1.25, .5); k.at['light'] = [[0, -2.8, 10.8]]; k.col += [['b', 0, 0, 6.5, .9, .9, 13, 0], ['c', 0, 0, 1.4, 0, .8]]; return k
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
T_ = {n: NA.guarded(n, NA.TREES[n]) for n in ('pine_a', 'pine_b', 'pine_c', 'umb_a', 'umb_b', 'cyp_a', 'cyp_b', 'shrub')}
KIT = dict(lampc=lampc, banner=banner, flowerbox=flowerbox, oretools=oretools, fence=fence, stall_a=R2.stall_a, stall_b=R2.stall_b, stall_c=R2.stall_c, sacks=R2.sacks, pots=R2.pots, tableout=R2.tableout, notice=R2.notice, woodpile=R2.woodpile, lampline=R2.lampline, crates=IF.crates, barrels=IF.barrels, well=IF.well, bench_=IF.bench_, cart=IF.cart, planter=planter, sign_=IF.sign_, shrine=IF.shrine, lstone=IF.lstone, rowboat=IF.rowboat, pier=IF.pier, spout=spout, craftb=craftb, barberset=barberset, target=target, dummies=dummies)
TREE = dict(**T_, cedar_a=NA.guarded('cedar_a', R2.cedar_a), cedar_b=NA.guarded('cedar_b', R2.cedar_b), under_a=R2.under_a, under_b=R2.under_b, under_c=R2.under_c, reeds=NA.reeds)
if __name__ == '__main__': run(TREE if 'trees' in ' '.join(sys.argv) else KIT)