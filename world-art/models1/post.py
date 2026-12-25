"""Training post (Mist terrace): round post on a cross base, rope padding, leather pad, three striking arms. Floor z=0."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
random.seed(23); g = Geo('post')
# cross base: one beam over the other, stones as weight
box(g, 'wood', (0, 0, .24), (4.3, .52, .44), (0, 0, 2), .06, .025, .25); box(g, 'wood', (0, 0, .36), (.52, 4.3, .42), (0, 0, -1), .06, .025, .4)
for i in range(4):
    a = i * pi / 2; u = V((cos(a), sin(a), 0)); beam(g, 'wood', u * 1.62 + V((0, 0, .42)), u * .36 + V((0, 0, 2.05)), .28, .24, .04, .015, (-u.y, u.x, 0), .3 + .1 * i)
    tube(g, 'wood', [u * 1.95 + V((0, 0, .3)), u * 1.95 + V((0, 0, .72))], [.09, .075], 6, tint=.8)
    b = a + pi / 4; stone(g, 'stone', (cos(b) * .98, sin(b) * .98, .24), (.52, .44, .36), 40 + i, 9, 2, i * 1.3, bury=-.2, tint=.25 + .18 * i)
# post
log(g, (.03, 0, .1), (-.05, .04, 7.0), .54, .46, 12, 3, 'wood', 'endgrain', 8, .035, .012)
tube(g, 'iron', [V((-.05, .04, 6.62)), V((-.05, .04, 6.86))], .505, 14, False, .4)
for i in range(5): a = i * 2 * pi / 5 + .3; rivet(g, 'iron', (-.05 + cos(a) * .505, .04 + sin(a) * .505, 6.74), (cos(a), sin(a), 0), .05, .04)
# padding: two rope wraps with the pad between
def wrap(z0, z1, R, r, seed):
    n = int((z1 - z0) / (r * 1.86)); per = 11; P = []
    for j in range(n * per + 1): t = j / per; q = 2 * pi * t; w = R + r * .8 + .012 * sin(q * 1.7 + seed); P.append(V((cos(q) * w - .02, sin(q) * w + .02, z0 + r + t * r * 1.86)))
    ropetube(g, P, r, 5, cuts=5.); e = P[-1]; d = (P[-1] - P[-2]).normalized(); knot(g, e + V((cos(0) * .05, 0, -.03)), .085, (1, 0, 0), 0, 5)
    ropetube(g, [e, e + V((.09, .10, -.16)), e + V((.07, .15, -.44)), e + V((.09, .13, -.62))], .045, 5)
wrap(4.62, 6.05, .49, .075, 0); wrap(2.18, 3.30, .53, .075, 2)
NU = 14; Z = (3.42, 3.50, 3.95, 4.42, 4.50); B = (-.06, .07, .10, .07, -.06)
vs = [((.53 + B[k] + .015 * sin(i * 2.1 + k)) * cos(2 * pi * i / NU) - .01, (.53 + B[k] + .015 * sin(i * 2.1 + k)) * sin(2 * pi * i / NU) + .02, Z[k]) for k in range(5) for i in range(NU)]
g.add(vs, [[k * NU + i, k * NU + (i + 1) % NU, (k + 1) * NU + (i + 1) % NU, (k + 1) * NU + i] for k in range(4) for i in range(NU)], 'leather', .4)
for z in (3.62, 4.30): tube(g, 'rope', [V((cos(2 * pi * i / 14) * .655 - .01, sin(2 * pi * i / 14) * .655 + .02, z)) for i in range(14)], .032, 5, False, .3, closed=True)
# striking arms: worn smooth, wedged in
for z, a, l in ((5.62 + .72, .15, 1.45), (4.02 + .02, pi * .72, 1.35), (1.98 - .02, -pi * .42, 1.55)):
    u = V((cos(a), sin(a), 0)); z = min(z, 6.33); p = V((0, .02, z)); log(g, p + u * .25, p + u * (.5 + l) + V((0, 0, .10)), .155, .095, 8, int(z * 10), 'wood', 'endgrain', 4, .02, .01)
    ring = V((0, .02, z + .02)) + u * (.5 + l * .80); lashing(g, ring, u, .118, .032, 4, 5, 7)
    s = V((-u.y, u.x, 0)); hexa(g, 'wood', [p + u * x + s * y + V((0, 0, zz)) for zz in (.13, .25) for y in (-.07, .07) for x in (.42, .82 - (zz > .2) * .28)], .012, .004, .8)
print('post', g.tris())
if __name__ == '__main__': run('post', [g], {'a': ((7.5, -9.5, 5.4), (0, 0, 3.3), 38), 'left': ((-11, -5, 5.0), (0, 0, 3.3), 38), 'back': ((3, 12, 5.0), (0, 0, 3.3), 38), 'close': ((2.6, -4.2, 5.4), (0, 0, 4.4), 38), 'low': ((3.2, -4.4, 2.6), (0, 0, 1.0), 38)}, ('mist',))