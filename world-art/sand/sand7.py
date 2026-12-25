"""Sand kit round 7: own goods piles (replace the borrowed crates and barrels), straw dummy and straw target in the village's materials.
export: batch.py job ["sand7.py", ["export", "sand_zb", "pile_a,pile_b,pile_c,dummy,target"]]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sand, sand2, sand5, sand6
from sand6 import *
from sand6 import basket

def crate(k, x, y, z, s=2.5, a=0, h=None):
    """slatted wooden box: solid core, corner posts, three slats per side, lid planks"""
    h = h or s * .92; R = Matrix.Rotation(math.radians(a), 3, 'Z'); W = lambda u, v, w: V((x, y, z)) + R @ V((u, v, w)); r = s / 2
    k.box('timber', W(0, 0, h / 2), (s - .3, s - .3, h - .16), R, 0, .5)
    for u in (-1, 1):
        for v in (-1, 1): k.box('timber', W(u * (r - .15), v * (r - .15), h / 2), (.34, .34, h), R, .05, .9)
    for i in range(3):
        c = h * (i + .5) / 3; b = h / 3 - .09
        for q in (-1, 1): k.box('timber', W(0, q * (r - .1), c), (s - .62, .16, b), R, .03, U(.85, 1.08)); k.box('timber', W(q * (r - .1), 0, c), (.16, s - .62, b), R, .03, U(.85, 1.08))
    for i in range(4): k.box('timber', W(-r + s * (i + .5) / 4, 0, h + .07), (s / 4 - .06, s + .06, .16), R, .03, U(.9, 1.1))

def sack(k, x, y, z, s=1.0, m='linen', lean=(0, 0)):
    """filled sack with a tied neck"""
    k.ring(m, [(.0, z - .1), (.95 * s, z - .1), (1.22 * s, z + .45 * s), (1.26 * s, z + 1.0 * s), (1.05 * s, z + 1.6 * s), (.6 * s, z + 2.0 * s), (.3 * s, z + 2.16 * s), (.3 * s, z + 2.26 * s), (.52 * s, z + 2.55 * s), (.3 * s, z + 2.5 * s), (0, z + 2.4 * s)], 14, (x, y), 1, [.4, .6, .85, 1, 1, .95, .7, .7, 1, .7, .6])
    k.ring('rope', [(.3 * s, z + 2.12 * s), (.4 * s, z + 2.15 * s), (.4 * s, z + 2.27 * s), (.3 * s, z + 2.3 * s)], 10, (x, y), 1)

def cask(k, x, y, z, s=1.0):
    P = [(0, 0), (.98, 0), (1.04, .1), (1.2, .7), (1.28, 1.4), (1.2, 2.1), (1.04, 2.7), (.98, 2.8), (.88, 2.8), (.86, 2.62), (0, 2.62)]
    k.ring('timber', [(r * s, z + q * s) for r, q in P], 18, (x, y), 3, [.5, .7, .9, 1, 1, 1, .95, 1, .9, .6, .85])
    for a, r0 in ((.42, 1.135), (.98, 1.245), (1.82, 1.245), (2.38, 1.135)): k.ring('iron', [(r0 * s, z + (a - .11) * s), ((r0 + .055) * s, z + (a - .1) * s), ((r0 + .055) * s, z + (a + .1) * s), (r0 * s, z + (a + .11) * s)], 18, (x, y), 2)

def coil(k, x, y, z, r=.9, n=3):
    for i in range(n): k.tube('rope', [V((x + r * math.cos(a), y + r * math.sin(a), z + .16 + .27 * i)) for a in [2 * pi * j / 14 for j in range(15)]], .16, 6, .85 + .08 * i, False, 2)

def pile_a():
    k = Kit('pile_a'); random.seed(71); crate(k, -1.2, .5, 0, 2.7, 6); crate(k, -1.05, .6, 2.62, 1.9, 24); sack(k, 1.35, .7, 0, 1.0); sack(k, .75, -1.5, 0, .8, 'ochre'); k.cyl = []; k.bx = []; return k
def pile_b():
    k = Kit('pile_b'); random.seed(72); cask(k, -1.3, .5, 0); cask(k, 1.35, .75, 0, .92); basket(k, .2, -1.6, 0, .95, 'ochre'); coil(k, -2.1, -1.7, 0, .75); k.cyl = []; k.bx = []; return k
def pile_c():
    k = Kit('pile_c'); random.seed(73); crate(k, -1.0, .4, 0, 2.6, -8); cask(k, 1.5, .5, 0, .95); bundle(k, -1.05, .4, 2.52, .82, 'cloth', 14); sack(k, .3, -1.75, 0, .78); k.cyl = []; k.bx = []; return k

def dummy():
    """striking post: sacking body stuffed with straw, bound with rope, sack head with a tied neck"""
    k = Kit('dummy'); random.seed(74); k.tube('timber', [V((0, 0, -1)), V((0, 0, 7.1))], .34, 9, 1, True, 1); k.tube('timber', [V((-2.35, 0, 4.95)), V((2.35, 0, 5.0))], .24, 8, .95, True, 1)
    k.ring('linen', [(.36, 2.3), (.82, 2.4), (1.0, 3.0), (.98, 3.7), (1.14, 4.5), (1.12, 5.2), (.8, 5.6), (.4, 5.75)], 16, (0, 0), 2, [.6, .8, 1, .95, 1, 1, .95, .8])
    for z, r in ((2.55, .92), (3.35, 1.02), (3.55, 1.0), (4.35, 1.13), (5.45, .93)): k.ring('rope', [(r - .1, z - .12), (r + .08, z - .08), (r + .08, z + .08), (r - .1, z + .12)], 16, (0, 0), 2)
    k.ring('linen', [(.3, 5.9), (.5, 5.98), (.82, 6.3), (.88, 6.8), (.72, 7.25), (.35, 7.5), (0, 7.55)], 14, (0, 0), 1, [.6, .8, 1, 1, 1, .95, .9]); k.ring('rope', [(.3, 5.78), (.48, 5.8), (.48, 5.96), (.3, 5.98)], 12, (0, 0), 1)
    for s in (-1, 1): k.tube('linen', [V((s * .95, 0, 4.95)), V((s * 1.5, 0, 4.98)), V((s * 1.95, 0, 4.99))], [.62, .48, .34], 10, .95, True, 1); k.tube('rope', [V((s * 1.88, 0, 4.99)), V((s * 2.04, 0, 5.0))], .4, 10, 1, True, 1)
    k.cyl = []; k.bx = []; return k

def target():
    """coiled straw target on a leaning trestle; the face looks to the front (-y)"""
    k = Kit('target'); random.seed(75); t = math.radians(9); n = V((0, -math.cos(t), math.sin(t))); up = V((0, math.sin(t), math.cos(t))); c = V((0, -.75, 4.5)); W = lambda u, w, o=0: c + V((u, 0, 0)) + up * w + n * o
    k.disc('rope', W(0, 0, -.3), n, 2.25, .62, 28, .8)
    for i, (r, m) in enumerate(((2.12, 'rope'), (1.78, 'linen'), (1.44, 'rope'), (1.1, 'cloth'), (.76, 'linen'), (.42, 'cloth'))): k.disc(m, W(0, 0, .34 + .035 * i), n, r, .07, 28)
    for s in (-1, 1): k.tube('timber', [V((s * 1.75, -1.75, -.9)), V((s * .55, -.05, 7.0))], .2, 8, 1, True, 1)
    k.tube('timber', [V((0, 2.5, -.9)), V((0, .05, 6.9))], .2, 8, .95, True, 1); k.box('timber', V((0, -1.2, 2.05)), (3.6, .5, .34), I3, .05); k.tube('rope', [V((-.75, -.05, 6.75)), V((.75, -.05, 6.75))], .27, 8, 1, True, 1)
    k.cyl = []; k.bx = []; return k

S7 = dict(pile_a=pile_a, pile_b=pile_b, pile_c=pile_c, dummy=dummy, target=target)
sand.SAND.clear(); sand.SAND.update(S7)
if __name__ == '__main__': sand.run()
