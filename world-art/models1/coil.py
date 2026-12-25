"""Rope coil: one real spiral of three-strand rope, four layers, tied in three places, loose end with whipping. Floor z=0."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
random.seed(6); g = Geo('coil'); r = .135; pts = []; LAY = 4; T = 2.0; PER = 18; a = 0; ph = V((3, 1, 4))
for k in range(LAY):
    n = int(T * PER)
    for i in range(n):
        t = i / n; tt = t if k % 2 else 1 - t; R = .84 + .56 * tt - .035 * k; e = ss(.86, 1, t) * r * 1.62 if k < LAY - 1 else 0; an = a + 2 * pi * T * t
        w = .035 * mn.noise(V((cos(an) * 1.6, sin(an) * 1.6, k * 2.)) + ph); pts.append(V((cos(an) * (R + w) * 1.06, sin(an) * (R + w) * .97, r * .96 + k * r * 1.62 + e + .03 * mn.noise(V((cos(an) * 2, sin(an) * 2, k * 3. + 9)))))); 
    a += 2 * pi * T
# loose end: over the side, down and in a bend over the floor
p = pts[-1]; an = a; x = lambda q, rr, z: V((cos(q) * rr, sin(q) * rr, z)); top = p.z
pts += [x(an + .30, 1.50, top + .02), x(an + .52, 1.66, top - .13), x(an + .66, 1.76, top - .34), x(an + .79, 1.86, r + .24), x(an + .90, 1.95, r + .05), x(an + 1.00, 2.04, r), x(an + 1.12, 2.20, r), x(an + 1.21, 2.38, r), x(an + 1.27, 2.57, r), x(an + 1.30, 2.77, r), x(an + 1.31, 2.97, r), x(an + 1.30, 3.16, r)]
Q = [pts[0]]                                            # smooth curve
for i in range(1, len(pts) - 1): Q.append(pts[i - 1] * .18 + pts[i] * .64 + pts[i + 1] * .18)
Q.append(pts[-1]); ropetube(g, Q, r, 7, tint=.5, cuts=5.)
d = (Q[-1] - Q[-2]).normalized()
lashing(g, Q[-1] - d * .16, d, r * 1.02, .030, 6, 5, 7); e0 = Q[-1]
for i in range(7): s = V((U(-1, 1), U(-1, 1), U(-.4, .7))) * .10; tube(g, 'rope', [e0 + s * .55, e0 + d * .13 + s * 1.0, e0 + d * U(.22, .32) + s * 1.7 - V((0, 0, .02))], [.034, .026, .008], 4, tint=U(.3, .8))
H = r * 1.62 * (LAY - 1) + 2 * r
for q in (.6, 2.75, 4.7):                               # ties around the bundle
    c = V((cos(q) * 1.10, sin(q) * 1.03, H / 2 - .02)); o = V((cos(q), sin(q), 0))
    for s in (-.045, .045):
        P = []
        for k in range(20): u = 2 * pi * k / 20; cu, su = cos(u), sin(u); P.append(c + V((-sin(q), cos(q), 0)) * s + o * math.copysign(abs(cu) ** .55, cu) * .455 + V((0, 0, 1)) * math.copysign(abs(su) ** .55, su) * (H / 2 + .03))
        tube(g, 'rope', P, .036, 5, False, .2, closed=True)
    knot(g, c + o * .50 + V((0, 0, .12)), .062, o, 0, 5)
print('coil', g.tris())
if __name__ == '__main__': run('coil', [g], {'a': ((3.4, -4.6, 3.4), (0, 0, .3), 38), 'left': ((-5.4, -2.2, 1.9), (0, 0, .4), 38), 'back': ((2.6, 5.2, 2.4), (.1, .5, .3), 38), 'close': ((1.6, -2.6, 1.5), (.3, -.5, .45), 34)}, ('mist',))
