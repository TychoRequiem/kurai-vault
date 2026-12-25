"""Rack with practice weapons (Mist terrace): staffs and wooden swords stand upright in a notched rail. Floor z=0, front -Y."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
random.seed(31); g = Geo('rack'); W = 3.15
for s in (-1, 1):
    x = s * W; box(g, 'wood', (x, 0, .20), (.46, 2.5, .40), (0, 0, s * 2), .06, .025, .25); box(g, 'wood', (x, .16, 2.45), (.38, .40, 4.7), (0, 0, s), .05, .02, .35)
    for e, y0 in ((-1, -1.0), (1, 1.05)): beam(g, 'wood', (x, y0, .36), (x, .16 + e * .16, 1.62), .22, .22, .035, .012, (1, 0, 0), .5)
    for e in (-1, 1): hexa(g, 'stone', [(x + a * .34, e * 1.02 + b * .32, z) for z in (-.12, .10) for b in (-1, 1) for a in (-1, 1)], .06, .03, skip='z')
    lashing(g, (x, .16, 1.62), (0, 0, 1), .245, .042, 4, 5, 8, (1.05, 1.1), (1, 1, 0))
# little roof of two boards, held by brackets
for e in (-1, 1):
    hexa(g, 'paint', [(sx * 3.95, .16 + e * y, z) for z, ys_ in ((0, (.02, .92)), (1, (.02, .92))) for y in (ys_ if e > 0 else ys_[::-1]) for sx in (-1, 1)] if False else [V((sx * 3.95, .16 + e * y, 5.28 - y * .46 + t)) for t in (0, .13) for y in ((.0, .95) if e > 0 else (.95, .0)) for sx in (-1, 1)], .025, .012, .4 + .2 * e)
    for s in (-1, 1): beam(g, 'wood', (s * W, .16 + e * .10, 4.55), (s * W, .16 + e * .72, 4.92), .17, .17, .025, .01, (1, 0, 0), .5)
tube(g, 'wood', [V((-4.08, .16, 5.42)), V((0, .16, 5.45)), V((4.08, .16, 5.42))], .13, 8, True, .2)
box(g, 'wood', (0, .16, 4.70), (7.2, .26, .30), (0, 0, 0), .04, .015, .3)
# rails: the upper one has notches made of short blocks, the lower one is a trough
box(g, 'wood', (0, .02, 3.42), (6.7, .30, .24), (0, 0, 0), .035, .012, .45); XS = [-2.45, -1.65, -.85, -.05, .80, 1.62, 2.42]
ed = [-2.95] + [(a + b) / 2 for a, b in zip(XS, XS[1:])] + [2.95]
for x in ed: box(g, 'wood', (x, -.24, 3.42), (.26 if abs(x) < 2.9 else .3, .30, .22), (0, 0, U(-3, 3)), .035, .012, .6)
for y in (-.62, .06): box(g, 'wood', (0, y, .66), (6.5, .13, .42), (0, 0, 0), .03, .012, .4)
box(g, 'wood', (0, -.28, .50), (6.4, .60, .10), (0, 0, 0), .02, .01, .2)
for s in (-1, 1): box(g, 'wood', (s * 2.98, -.28, .66), (.12, .62, .44), (0, 0, 0), .03, .01, .55)
def staff(x, h, dx, sd, r=.085):
    p = V((x + dx, -.30, .55)); q = V((x, -.245, 3.42)); d = (q - p).normalized(); top = p + d * h; log(g, p, top, r * 1.05, r * .92, 7, sd, 'wood', 'endgrain', 5, .015, .006); return p, d
p, d = staff(XS[0], 4.18, .06, 1); lashing(g, p + d * 2.05, d, .095, .024, 7, 4, 6)
p, d = staff(XS[1], 4.0, -.09, 2, .09); tube(g, 'iron', [p + d * 3.74, p + d * 3.96], .108, 8, False, .4)
p, d = staff(XS[3], 4.12, .10, 3); lashing(g, p + d * 1.9, d, .092, .024, 6, 4, 6)
p, d = staff(XS[6], 3.92, -.05, 4, .09); lashing(g, p + d * 3.5, d, .10, .03, 3, 4, 6)
def sword(x, sd, k):   # wooden sword, point down, curved, leather grip above the rail
    P = [V((x + .02 * sd, -.30 + .10 * (1 - t) * t * 4 - .02, .56 + t * 3.0)) for t in [i / 6 for i in range(7)]]; vs = []
    for i, c in enumerate(P):
        w = .125 - .02 * (i == 0) * 2; h = .055; vs += [c + V((0, -w, 0)), c + V((h, -.02, 0)), c + V((h * .8, w, 0)), c + V((-h * .8, w, 0)), c + V((-h, -.02, 0))]
    fs = [[i * 5 + j, i * 5 + (j + 1) % 5, i * 5 + 5 + (j + 1) % 5, i * 5 + 5 + j] for i in range(6) for j in range(5)]; g.add(vs, fs + [[4, 3, 2, 1, 0]], 'wood', k)
    e = P[-1]; disc_ = [e + V((0, 0, .0)), e + V((0, 0, .08))]; tube(g, 'leather', disc_, .21, 10, True, .3); tube(g, 'wood', [e + V((0, .0, .06)), e + V((0, .03, .55)), e + V((0, .08, 1.12))], [.085, .078, .088], 8, True, k)
    ropetube(g, [e + V((cos(q) * .092, sin(q) * .092 + .01 + .055 * (q / (2 * pi * 9)), .13 + .78 * q / (2 * pi * 9))) for q in [2 * pi * i / 6 for i in range(55)]], .026, 4)
sword(XS[2], 1, .75); sword(XS[4], -1, .55); sword(XS[5], .5, .9)
# spare rope over the end
lashing(g, (3.52, .16, 4.70), (1, 0, 0), .24, .05, 3, 5, 8, (1.0, .95)); ropetube(g, [V((3.5, -.12, 4.66)), V((3.53, -.16, 4.3)), V((3.50, -.13, 3.95)), V((3.54, -.15, 3.7))], .05, 5)
print('rack', g.tris())
if __name__ == '__main__': run('rack', [g], {'a': ((5.5, -9.5, 4.6), (0, 0, 2.6), 40), 'left': ((-10, -5, 4.0), (0, 0, 2.6), 40), 'back': ((-4, 10, 4.4), (0, 0, 2.6), 40), 'close': ((1.8, -4.6, 4.3), (-.2, 0, 3.4), 40), 'low': ((-2.4, -4.4, 2.4), (-1, 0, .9), 40)}, ('mist',))