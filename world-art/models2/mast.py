"""Signal masts for the mission 'mend the signal mast', one design per village. Floor z = 0, mast in the middle, yard along x, about 25 high.
The mission part (2.6 x 2.6 x 1 on the floor) disappears inside the foot. usage: mast.py <log> <size> <samples> [geo] <mist|leaf|sand>"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
VIL = [v for v in ('mist', 'leaf', 'sand') if v in a_][0]; kit.set_flag(62.); random.seed(31); g = Geo('mast')
_lash = lashing
def lashing(g, c, axis, rad, r=.045, turns=4, n=5, per=9, sq=(1, 1), side=None): _lash(g, c, axis, rad, r * 1.12 * (turns / min(turns, 4)) ** .5, min(turns, 4), 4, max(6, round(per * .72)), sq, side)
def rot(a): return V((cos(a), sin(a), 0))
def pennant(x, zt, L, w, y, cols, seed, tail=.45, loops=2, nu=3, ry=.16):
    """hanging signal flag of sewn strips; cols = [(kind, share of the length)] from the top"""
    def F(u, t):   # t 0 top .. 1 bottom
        s = t * L; return V((x + (u - .5) * w * (1 - .06 * t) + .12 * t * t * sin(seed), y - .10 * t - .22 * t * t + .13 * t * sin(u * 3.4 + seed * 1.7 + s * 1.1) + .05 * sin(s * 2.3 + seed), zt - s))
    t0 = 0
    for i, (k, h) in enumerate(cols):
        t1 = t0 + h; last = i == len(cols) - 1; nv = max(1, round(h * L / .85))
        def P(u, v, a=t0, b=t1, l=last):
            q = F(u, lerp(b, a, v))
            if l: q.z += tail * (1 - abs(2 * u - 1)) * (1 - v) ** 2      # swallow tail
            return q
        cloth(g, k, P, nu, nv, .5, True, .03); t0 = t1
    for i in range(loops):
        u = .12 + .76 * i / max(1, loops - 1); p = F(u, 0); tube(g, 'rope', [p + V((0, ry + .02 + cos(2 * pi * j / 6) * (ry + .07), .10 + ry + sin(2 * pi * j / 6) * (ry + .12))) for j in range(6)], .035, 3, False, closed=True)
def line(p, q, sag=.3, r=.045, n=9, m=5): n = min(n, 7); m = 4; p, q = V(p), V(q); ropetube(g, [p.lerp(q, i / (n - 1)) - V((0, 0, sag * 4 * (i / (n - 1)) * (1 - i / (n - 1)))) for i in range(n)], r, m, cuts=7.)
def bell(c, r=.70, mat='brass'):
    k = r / .70; lathe(g, mat, [(0, .95 * k), (.42 * k, .9 * k), (.50 * k, .5 * k), (.56 * k, .05 * k), (.62 * k, 0), (.70 * k, .02 * k), (.70 * k, .15 * k), (.635 * k, .20 * k), (.60 * k, .62 * k), (.615 * k, .66 * k), (.60 * k, .70 * k), (.55 * k, .98 * k), (.40 * k, 1.17 * k), (.16 * k, 1.25 * k), (0, 1.26 * k)], 12, c, .5, 1.1)
    c = V(c); ring3(g, mat, c + V((0, 0, 1.33 * k)), (0, 1, 0), .13 * k, .04 * k, 7, 4)
    for i in range(4): a = i * pi / 2 + pi / 4; rivet(g, mat, c + rot(a) * .60 * k + V((0, 0, .42 * k)), rot(a), .10 * k, .06 * k, 8)
def pegs(z0, z1, n, rad, side=0, l=.62):
    """climbing pegs left and right"""
    for i in range(n): z = lerp(z0, z1, i / (n - 1)); s = 1 if i % 2 else -1; d = rot(side) * s; R = rad(z); tube(g, 'wood', [d * (R - .24) + V((0, 0, z)), d * (R + l) + V((0, 0, z + .07))], [.10, .075], 5, tint=U(.3, .9))
def foot(tint=.3, iron=True):
    """the foot the mission repairs: planked box with iron corners, wedges and a cleat"""
    for s in (-1, 1):
        for z, h in ((.29, .50), (.80, .46)):
            box(g, 'wood', (0, s * 1.22, z), (2.72, .26, h), (0, 0, U(-.5, .5)), .035, .012, tint + U(-.15, .2), k=1.25); box(g, 'wood', (s * 1.22, 0, z), (.26, 2.20, h), (0, 0, U(-.5, .5)), .035, .012, tint + U(-.15, .2), k=1.25)
    for i in range(4): box(g, 'wood', (-.84 + .56 * i, 0, 1.07), (.54, 2.62, .13), (0, U(-.5, .5), 0), .025, .01, tint + U(-.1, .4), k=1.2)
    for a in range(4):
        q = V((1.225 * (1 if a in (0, 3) else -1), 1.225 * (1 if a < 2 else -1), 0)); box(g, 'iron', (q.x, q.y, .56), (.36, .36, .98), (0, 0, 0), .025, .004, skip='z'); [rivet(g, 'iron', (q.x + .18 * (1 if q.x > 0 else -1) * e, q.y + .18 * (1 if q.y > 0 else -1) * (1 - e), z), (e * q.x, (1 - e) * q.y, 0), .055, .04) for e in (0, 1) for z in (.28, .84)]
def wedges(R, z=1.14, n=6):
    for i in range(n): a = 2 * pi * i / n + .3; d = rot(a); t = V((-d.y, d.x, 0)); hexa(g, 'wood', [d * (R - .05 + (0 if s < 0 else .30 - (.22 if zz else 0))) + t * w * .15 + V((0, 0, z + zz * .42)) for zz in (0, 1) for w in (-1, 1) for s in (-1, 1)], .015, .006, .85, k=1.2)
def cleat(x, y, z, d): d = V(d); box(g, 'wood', V((x, y, z)) + d * .10, (.16, .16, .34), (0, 0, 0), .02, .005, .7); tube(g, 'wood', [V((x, y, z)) + d * .22 + V((0, 0, -.36)), V((x, y, z)) + d * .25, V((x, y, z)) + d * .22 + V((0, 0, .36))], [.05, .085, .05], 6, tint=.8)

if VIL == 'mist':       # ship's mast: lower mast and topmast lashed together, fog lantern, bell under a tiled hood
    foot(.2); R = lambda z: lerp(.54, .40, min(1, z / 16.6)); log(g, (0, 0, .15), (.05, .02, 16.6), .54, .40, 12, 3, 'wood', 'endgrain', 9, .03, .004); wedges(.55)
    log(g, (-.03, .68, 13.4), (0, .60, 25.0), .30, .20, 10, 5, 'wood', 'endgrain', 6, .03, .004)
    for z in (14.0, 16.1): lashing(g, (.02, .30, z), (0, 0, 1), .56, .075, 5, 5, 12, (.86, 1.28), (1, 0, 0))
    for z in (1.75, 6.4, 13.0): tube(g, 'iron', [V((.02, 0, z)), V((.02, 0, z + .22))], R(z) + .035, 12, False, .4)
    lathe(g, 'wood', [(.0, 24.86), (.30, 24.90), (.34, 25.02), (.24, 25.16), (.0, 25.22)], 10, (0, .60, 0), .7)
    # raking struts on stones, off the axes so the front stays open
    for i in range(4): a = i * pi / 2 + pi / 4; u = rot(a); beam(g, 'wood', u * 2.72 + V((0, 0, .22)), u * .44 + V((0, 0, 5.4)), .36, .32, .045, .015, (-u.y, u.x, 0), .2 + .12 * i); stone(g, 'stone', u * 2.78 + V((0, 0, .14)), (.62, .52, .36), 40 + i, 9, 2, i * 1.3, bury=-.18, tint=.2 + .2 * i, k=1.2, lim=90)
    lashing(g, (0, 0, 5.15), (0, 0, 1), .74, .065, 4, 5, 12)
    # yards
    Y1, Y2 = 21.3, 16.9
    log(g, (-5.0, .26, Y1 + .32), (0, .24, Y1), .15, .20, 8, 7, 'wood', 'endgrain', 4, .03, .003); log(g, (5.0, .26, Y1 + .32), (-.02, .24, Y1), .15, .20, 8, 8, 'wood', 'endgrain', 4, .03, .003); lashing(g, (0, .43, Y1), (1, 0, 0), .30, .06, 7, 5, 8, (1.3, 1), (0, 1, 0))
    log(g, (-3.3, .10, Y2), (3.3, .12, Y2 + .05), .16, .15, 8, 9, 'wood', 'endgrain', 5, .03, .003); lashing(g, (0, .32, Y2), (1, 0, 0), .32, .06, 6, 5, 8, (1.4, 1), (0, 1, 0))
    for x, L, w, c in ((-4.25, 3.5, 1.05, [('cloth', .40), ('clothw', .24), ('cloth', .36)]), (-2.75, 2.8, 1.05, [('clothw', 1)]), (-1.25, 3.5, 1.05, [('clothw', .5), ('cloth', .5)]), (1.25, 2.8, 1.05, [('cloth', 1)]), (2.75, 3.5, 1.05, [('clothw', .34), ('cloth', .30), ('clothw', .36)]), (4.25, 2.8, 1.05, [('cloth', .5), ('clothw', .5)])): pennant(x, Y1 + .32 * abs(x) / 5 - .32, L, w, .04, c, x * 1.3, .4)
    # fog lantern on the lower yard, left
    lx = -2.75; ropetube(g, [(lx, .10, Y2 + .12), (lx, .10, Y2 - .55)], .04, 5); LZ = Y2 - 2.35
    lathe(g, 'paper', [(.42, LZ), (.60, LZ + .28), (.66, LZ + .72), (.60, LZ + 1.16), (.42, LZ + 1.44)], 10, (lx, .10, 0), .5)
    for z, r in ((.28, .61), (.72, .675), (1.16, .61)): ring3(g, 'iron', (lx, .10, LZ + z), (0, 0, 1), r, .028, 10, 3)
    for i in range(6): a = i * pi / 3; tube(g, 'iron', [V((lx, .10, LZ + z)) + rot(a) * r for z, r in ((0, .45), (.28, .625), (.72, .69), (1.16, .625), (1.44, .45))], .026, 3)
    lathe(g, 'iron', [(0, LZ - .16), (.36, LZ - .16), (.48, LZ - .08), (.48, LZ + .03), (0, LZ + .03)], 12, (lx, .10, 0)); lathe(g, 'iron', [(0, LZ + 1.42), (.62, LZ + 1.42), (.66, LZ + 1.50), (.28, LZ + 1.76), (.10, LZ + 1.86), (0, LZ + 1.88)], 12, (lx, .10, 0)); ring3(g, 'iron', (lx, .10, LZ + 1.95), (0, 1, 0), .11, .03, 8, 4)
    # bell arm with a small tiled roof, reached by a rope at hand height
    bz = 10.6; box(g, 'wood', (1.35, 0, bz), (2.9, .34, .36), (0, 0, 0), .04, .012, .4); beam(g, 'wood', (.40, 0, bz - 1.55), (1.75, 0, bz - .12), .24, .22, .03, .01, (0, 1, 0), .3); box(g, 'wood', (2.55, 0, bz + .55), (.24, .24, .9), (0, 0, 0), .03, .01, .3); box(g, 'wood', (.72, 0, bz + .55), (.24, .24, .9), (0, 0, 0), .03, .01, .3); box(g, 'wood', (1.62, 0, bz + 1.02), (2.75, .20, .22), (0, 0, 0), .03, .01, .3)
    for s in (-1, 1):
        hexa(g, 'tile', [(x, s * y + dy, bz + z + dz) for dy, dz in ((0, 0), (s * .05, .12)) for y, z in ((.02, 1.22), (.98, .72))[::s] for x in (.42, 2.82)], .02, .006, .4)
        for j in range(7): x = .50 + 2.24 * j / 6; tube(g, 'tile', [(x, s * .06, bz + 1.36), (x, s * .55, bz + 1.11), (x, s * 1.04, bz + .85)], .085, 6, tint=U(.1, .9))
    tube(g, 'tile', [(.34, 0, bz + 1.42), (1.62, 0, bz + 1.38), (2.90, 0, bz + 1.42)], .15, 8, tint=.3); bell((1.65, 0, bz - 1.85), .74); tube(g, 'iron', [(1.65, 0, bz - .16), (1.65, 0, bz - .46)], .035, 5)
    tube(g, 'wood', [(1.65, 0, bz - 1.35), (1.65, 0, bz - 2.15)], [.05, .10], 6, tint=.7); line((1.65, 0, bz - 2.1), (1.12, -.72, 3.4), .15, .05, 8); knot(g, (1.12, -.72, 3.35), .13, (0, 0, 1)); ropetube(g, [(1.12, -.72, 3.3), (1.10, -.73, 2.8)], .06, 5)
    # halyards from the yard ends down to cleats
    for s in (-1, 1): line((s * 4.75, .26, Y1 + .2), (s * .62, -.05, 3.1), .5, .04, 11, 4); cleat(s * .50, 0, 2.95, (s, 0, 0)); lashing(g, (s * .72, 0, 2.95), (0, 0, 1), .10, .035, 4, 4, 6)
    pegs(6.8, 15.6, 9, R, pi / 2 + .5)

if VIL == 'leaf':       # fire-watch mast: square post with a ladder, alarm bell under a small hipped roof, green and cream signal flags
    foot(.5); w0, w1 = .92, .66; hexa(g, 'wood', [(x * lerp(w0, w1, zz) / 2, y * lerp(w0, w1, zz) / 2, .15 + zz * 21.9) for zz in (0, 1) for y in (-1, 1) for x in (-1, 1)], .05, .012, .35); W = lambda z: lerp(w0, w1, z / 22) / 2; wedges(.52, n=4)
    for z in (1.9, 8.2, 14.6): box(g, 'iron', (0, 0, z), (2 * W(z) + .07, 2 * W(z) + .07, .24), (0, 0, 0), .02, .004)
    for i in range(4): u = rot(i * pi / 2 + pi / 4); beam(g, 'wood', u * 2.62 + V((0, 0, .28)), u * .55 + V((0, 0, 5.0)), .36, .32, .045, .015, (-u.y, u.x, 0), .3 + .15 * i); stone(g, 'stone', u * 2.66 + V((0, 0, .15)), (.60, .54, .38), 60 + i, 9, 2, i * 1.3, bury=-.18, tint=.2 + .2 * i, k=1.2, lim=90)
    lashing(g, (0, 0, 4.8), (0, 0, 1), .80, .065, 4, 5, 12)
    # ladder on the back
    for s in (-1, 1): beam(g, 'wood', (s * .62, 1.30, 1.15), (s * .50, .72, 19.2), .16, .20, .025, .01, (0, 1, 0), .55)
    for i in range(15): z = 2.0 + i * 1.18; t = (z - 1.15) / 18.05; tube(g, 'wood', [(-lerp(.74, .62, t), lerp(1.30, .72, t), z), (lerp(.74, .62, t), lerp(1.30, .72, t), z + U(-.03, .03))], .065, 5, False, tint=U(.4, .9))
    for z in (4.0, 11.0, 18.3): y = lerp(1.30, .72, (z - 1.15) / 18.05); box(g, 'wood', (0, (y + W(z)) / 2, z), (.22, y - W(z) + .30, .20), (0, 0, 0), .025, .008, .3)
    # roof with bell
    ZR = 22.6; box(g, 'wood', (0, 0, ZR - .75), (3.3, .30, .32), (0, 0, 0), .035, .01, .3); box(g, 'wood', (0, 0, ZR - .50), (.30, 3.1, .30), (0, 0, 0), .035, .01, .3)
    for sx in (-1, 1): beam(g, 'wood', (sx * .30, 0, ZR - 2.0), (sx * 1.35, 0, ZR - .85), .20, .20, .025, .008, (0, 1, 0), .4)
    M = Matrix.Rotation(pi / 4, 3, 'Z'); q = 2 ** .5; hip = [(2.18 * q, -.16), (2.22 * q, .02), (1.55 * q, .34), (.90 * q, .86), (.34 * q, 1.62), (.0, 1.86)]
    lathe(g, 'tile', hip, 4, (0, 0, ZR), .4, 1.0, M); hexa(g, 'wood', [(x * 2.10, y * 2.10, ZR + z) for z in (-.30, -.14) for y in (-1, 1) for x in (-1, 1)], .03, .01, .2)
    for i in range(4):
        u = rot(i * pi / 2); t = V((-u.y, u.x, 0)); e = rot(i * pi / 2 + pi / 4); tube(g, 'tile', [e * r * .995 + V((0, 0, ZR + z + .06)) for r, z in hip[1:-1]] + [V((0, 0, ZR + 1.88))], [.15, .13, .12, .11, .10], 6, tint=.2)
        for j in range(-3, 4):
            x = j * .56; P = [(r / q, z) for r, z in hip[1:-1] if r / q > abs(x) + .02]; r_ = abs(x) + .05
            if len(P) < 4: zc = next(lerp(b[1], a[1], (r_ - b[0] / q) / (a[0] / q - b[0] / q)) for a, b in zip(hip[1:], hip[2:]) if b[0] / q <= r_ <= a[0] / q); P = [p for p in P if p[0] > r_] + [(r_, zc)]
            tube(g, 'tile', [u * r + t * x + V((0, 0, ZR + z + .04)) for r, z in P], .085, 4, tint=U(.1, .9))
    lathe(g, 'tile', [(.0, ZR + 1.70), (.24, ZR + 1.72), (.26, ZR + 1.86), (.13, ZR + 2.0), (.18, ZR + 2.16), (.10, ZR + 2.34), (0, ZR + 2.42)], 8, (0, 0, 0), .5)
    bx = 1.25; bell((bx, 0, ZR - 2.62), .62); ropetube(g, [(bx, 0, ZR - 1.36), (bx, 0, ZR - .90)], .045, 5); tube(g, 'wood', [(bx, 0, ZR - 2.1), (bx, 0, ZR - 2.8)], [.05, .09], 6, tint=.7); line((bx, 0, ZR - 2.75), (.60, -.86, 3.5), .3, .045, 11, 4); knot(g, (.60, -.86, 3.45), .13); ropetube(g, [(.60, -.86, 3.4), (.58, -.87, 2.85)], .055, 5)
    # yard with flags, below it a string of wooden clappers
    Y1 = 18.6; y0 = -W(Y1) - .22; log(g, (-4.9, y0, Y1 + .05), (4.9, y0, Y1), .17, .16, 9, 7, 'wood', 'endgrain', 6, .03, .003); lashing(g, (0, y0 + .30, Y1), (1, 0, 0), .34, .06, 6, 5, 8, (1.7, 1), (0, 1, 0))
    for s in (-1, 1): lathe(g, 'iron', [(0, -.16), (.20, -.16), (.20, .16), (0, .16)], 9, (s * 4.86, y0, Y1 + .02), .5, 1, Matrix.Rotation(pi / 2, 3, 'Y')); beam(g, 'wood', (0, y0 + .02, Y1 - 1.7), (s * 1.6, y0 + .02, Y1 - .10), .16, .16, .02, .008, (0, 1, 0), .4)
    for x, L, c in ((-4.1, 3.9, [('cloth', .5), ('clothw', .5)]), (-2.75, 3.1, [('clothw', 1)]), (2.75, 3.1, [('cloth', 1)]), (4.1, 3.9, [('clothw', .34), ('cloth', .33), ('clothw', .33)])): pennant(x, Y1 - .30, L, 1.10, y0 - .18, c, x * 1.3, .4)
    P0, P1 = V((-3.9, y0, Y1 - .2)), V((-.66, -.30, 9.0)); P0.x = -.46; line((-4.6, y0, Y1 - .1), (-.60, -.10, 7.6), .5, .04, 12, 4); line((4.6, y0, Y1 - .1), (.60, -.10, 7.6), .5, .04, 12, 4)
    for s in (-1, 1):
        cleat(s * .46, 0, 7.5, (s, 0, 0))
        for t in (.42, .56, .70, .84):   # clappers: a board with three sticks
            p = V((s * 4.6, y0, Y1 - .1)).lerp(V((s * .60, -.10, 7.6)), t) - V((0, 0, .5 * 4 * t * (1 - t))); box(g, 'wood', p + V((0, 0, -.42)), (.62, .07, .46), (0, U(-8, 8), 0), .02, .008, U(.5, 1)); ropetube(g, [p, p + V((-.2, 0, -.22))], .025, 3, cap=False); ropetube(g, [p, p + V((.2, 0, -.22))], .025, 3, cap=False)
            for e in (-.18, 0, .18): tube(g, 'wood', [p + V((e, -.09, -.40)), p + V((e, -.10, -.82))], .042, 4, False, tint=U(.4, 1))

if VIL == 'sand':       # three crooked poles lashed together, brass sun mirror on top, red and ochre pennants, chimes
    foot(.4); T = V((0, 0, 21.5)); A = [pi / 2, pi / 2 + 2 * pi / 3, pi / 2 + 4 * pi / 3]
    R = lambda z: lerp(.50, .36, min(1, z / 24)); log(g, (0, 0, .15), (.10, .0, 24.0), .50, .33, 12, 3, 'bark', 'endgrain', 10, .05, .012); wedges(.52)
    for i, a in enumerate(A):
        u = rot(a); log(g, u * 2.70 + V((0, 0, .08)), u * .20 + rot(a + 1.6) * .42 + V((0, 0, 10.8 + i * .5)), .30, .19, 9, 11 + i, 'bark', 'endgrain', 6, .05, .012)
        for k in range(3): stone(g, 'stone', u * (2.72 + (.42 if k == 0 else 0)) + rot(a + pi / 2) * ((k - 1) * .62 if k else 0) + V((0, 0, .16)), (.52, .44, .36), 80 + 3 * i + k, 9, 2, k * 1.3 + i, bury=-.18, tint=.2 + .13 * (k + i), k=1.2, lim=80)
    lashing(g, (.05, 0, 9.7), (0, 0, 1), .74, .085, 7, 5, 12); lashing(g, (.02, 0, 3.4), (0, 0, 1), .55, .07, 5, 5, 12)
    pegs(5.0, 8.6, 4, R, 0); pegs(10.8, 17.4, 7, R, 0)
    # sun mirror in a tilting frame
    MZ = 23.4; mr = 1.35; tilt = Matrix.Rotation(math.radians(78), 3, 'X'); c = V((.10, -.62, MZ)); lathe(g, 'mirror', [(0, .10), (mr * .5, .085), (mr * .86, .03), (mr, .02), (mr, -.06), (mr * .5, -.10), (0, -.12)][::-1], 22, c, .5, 1.6, tilt)
    tube(g, 'brass', [c + tilt @ V((cos(2 * pi * j / 22) * (mr + .03), sin(2 * pi * j / 22) * (mr + .03), -.02)) for j in range(22)], .085, 6, False, .5, closed=True)
    for s in (-1, 1): tube(g, 'iron', [c + V((s * (mr + .05), 0, 0)), c + V((s * (mr + .34), 0, 0))], .06, 6); beam(g, 'wood', c + V((s * (mr + .26), .03, .35)), c + V((s * (mr + .26), .03, -1.9)), .20, .20, .03, .01, (0, 1, 0), .4)
    box(g, 'wood', c + V((0, .06, -1.86)), (3.9, .26, .28), (0, 0, 0), .035, .012, .3); lashing(g, c + V((0, .34, -1.86)), (1, 0, 0), .34, .06, 6, 5, 8, (1.5, 1), (0, 1, 0))
    for i in range(8): a = i * pi / 4 + .2; rivet(g, 'brass', c + tilt @ V((cos(a) * (mr - .12), sin(a) * (mr - .12), .045)), tilt @ V((0, 0, 1)), .06, .04)
    # yard with long pennants
    Y1 = 18.7; y0 = -.60; log(g, (-4.8, y0, Y1 + .35), (0, y0 + .02, Y1), .13, .18, 8, 7, 'bark', 'endgrain', 4, .04, .008); log(g, (4.8, y0, Y1 + .25), (-.02, y0 + .02, Y1), .13, .18, 8, 8, 'bark', 'endgrain', 4, .04, .008); lashing(g, (.08, y0 + .26, Y1), (1, 0, 0), .36, .065, 7, 5, 8, (1.6, 1), (0, 1, 0))
    for x, L, c_ in ((-4.05, 5.2, [('cloth', .55), ('clothw', .45)]), (-2.65, 3.7, [('clothw', 1)]), (-1.30, 4.6, [('cloth', .3), ('clothw', .2), ('cloth', .5)]), (1.35, 4.6, [('clothw', .55), ('cloth', .45)]), (2.70, 3.7, [('cloth', 1)]), (4.05, 5.2, [('clothw', .3), ('cloth', .7)])): pennant(x, Y1 + .3 * abs(x) / 4.8 - .28, L, .92, y0 - .16, c_, x * 1.1, .7)
    # brass chimes on a short arm
    bz = 12.4; log(g, (.15, 0, bz), (3.1, 0, bz + .25), .16, .11, 8, 15, 'bark', 'endgrain', 4, .04, .006); lashing(g, (.10, 0, bz + .02), (0, 0, 1), .50, .06, 5, 5, 10); cx = 2.45; ropetube(g, [(cx, 0, bz + .30), (cx, 0, bz - .55)], .045, 5); lathe(g, 'wood', [(0, -.07), (.52, -.07), (.52, .07), (0, .07)], 12, (cx, 0, bz - .60), .6)
    for j in range(6): a = j * pi / 3; q = V((cx, 0, 0)) + rot(a) * .40; h = 1.15 + .14 * j; tube(g, 'rope', [q + V((0, 0, bz - .62)), q + V((0, 0, bz - .92))], .022, 4); tube(g, 'brass', [q + V((0, 0, bz - .90)), q + V((0, 0, bz - .90 - h))], .085, 7, tint=U(.2, .9))
    ropetube(g, [(cx, 0, bz - .6), (cx, 0, bz - 1.7)], .025, 4); lathe(g, 'wood', [(0, -.06), (.22, -.06), (.22, .06), (0, .06)], 9, (cx, 0, bz - 1.7), .8); line((cx, 0, bz - 1.75), (1.30, -.80, 3.4), .15, .045, 9, 4); knot(g, (1.30, -.80, 3.35), .13); ropetube(g, [(1.30, -.80, 3.3), (1.28, -.81, 2.8)], .055, 5)
    for s in (-1, 1): line((s * 4.6, y0, Y1 + .2), (s * .54, -.10, 4.4), .6, .04, 11, 4); cleat(s * .46, 0, 4.3, (s, 0, 0))

for i, (f0, f1, k) in enumerate(g.parts):    # sharper at eye level, coarser high up
    vs = {j for f in g.f[f0:f1] for j in f[0]}; z = sum(g.v[j].z for j in vs) / len(vs); g.parts[i] = (f0, f1, k * lerp(1.45, .72, min(1, z / 11)))
c_ = {}
for f in g.f: c_[f[1]] = c_.get(f[1], 0) + len(f[0]) - 2
print(c_)
print('mast', VIL, g.tris(), flush=True)
if __name__ == '__main__': run('mast_' + VIL, [g], {'a': ((16, -30, 9), (0, 0, 12.3), 36), 'left': ((-26, -20, 7), (0, 0, 12.3), 36), 'back': ((12, 30, 9), (0, 0, 12.3), 36), 'close': ((3.5, -8.5, 4.6), (0, 0, 2.2), 34), 'mid': ((6, -13, 5.5), (.6, 0, 11), 40), 'top': ((9, -17, 17), (0, 0, 20), 36)}, (VIL,), res=900, ground=(.20, .19, .17))
