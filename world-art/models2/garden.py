"""Plants of the vegetable bed in Leaf (bed 11 x 6, soil top 0.92): cabbages, leeks, radishes, tomatoes on canes. Same places as leaf/life.py garden().
usage: garden.py <log> <size> <samples> [geo]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
S0 = .84
def leaf(g, mat, b, d, L, Wd, seg=2, droop=.4, cup=.15, up=(0, 0, 1), tip=.0, shape=None, tint=None):
    """folded leaf: midrib plus two edges; d = direction, droop bends it down"""
    b, d = V(b), V(d).normalized(); u = V(up); sd = d.cross(u); sd = (sd if sd.length > .1 else d.cross(V((1, 0, 0)))).normalized(); n = sd.cross(d).normalized(); vs = []; lc = []; shape = shape or (lambda t: sin(pi * (.12 + .88 * t) ** .8)); fs = []
    for i in range(seg + 1):
        t = i / seg; c = b + d * L * t + n * (droop * L * (.35 * t - 1.0 * t * t)); w = Wd / 2 * (shape(t) if i < seg else tip)
        if w < .004: vs.append(c); lc.append((t, 0, 0)); continue
        for s_ in (-1, 0, 1): vs.append(c + sd * s_ * w + n * abs(s_) * cup * w * 2); lc.append((t, s_, 0))
    for i in range(seg):
        a = 3 * i
        if i == 0 and shape(0) == 0: fs += [[0, 1, 2], [0, 2, 3]]
        elif i and shape(0) == 0: fs += [[1, 4, 2], [2, 4, 3]]
        elif len(vs) - a - 3 == 1: fs += [[a, a + 1, a + 3], [a + 1, a + 2, a + 3]]
        else: fs += [[a, a + 1, a + 4, a + 3], [a + 1, a + 2, a + 5, a + 4]]
    uv = [[(lc[i][1] * Wd / 2, lc[i][0] * L) for i in f] for f in fs]; g.add(vs, fs, mat, tint, lc, uv)
def ball(g, mat, c, r, n=7, sq=.86, tint=None, M=None, prof=((.0, -1), (.72, -.70), (1, .02), (.70, .72), (0, .82))):
    M = M or Matrix.Identity(3); c = V(c); vs = []; lc = []; z0, z1 = prof[0][1], prof[-1][1]; ix = []
    for rr, z in prof:
        k_ = 1 if rr < .01 else n; ix.append((len(vs), k_))
        for j in range(k_): a = 2 * pi * j / n; vs.append(c + M @ V((cos(a) * rr * r, sin(a) * rr * r, z * r * sq))); lc.append(((z - z0) / (z1 - z0), cos(a) * rr, sin(a) * rr))
    fs = []
    for (a, ka), (b, kb) in zip(ix, ix[1:]):
        for j in range(n):
            q = [a + j % ka, a + (j + 1) % ka, b + (j + 1) % kb, b + j % kb]; q = [x for i, x in enumerate(q) if x not in q[:i]]; fs.append(q)
    g.add(vs, fs, mat, tint, lc)
def D(a, e): return V((cos(a) * cos(e), sin(a) * cos(e), sin(e)))
def cabbage(g, x, y, r):
    a0 = U(0, 6); wv = lambda t: (.55, 1.0, .86, .5)[min(3, int(t * 3 + .01))]
    for ring, (n, e, L, w, dr) in enumerate(((6, .30, 1.0, .95, .10), (5, .85, .92, .92, -.28))):
        for j in range(n): a = a0 + ring * .5 + 2 * pi * j / n + U(-.12, .12); leaf(g, 'leaf_cab', (x + cos(a) * .10 * r, y + sin(a) * .10 * r, S0 + .06), D(a, e + U(-.08, .08)), L * r * U(.92, 1.06), w * r, 3, dr, .20, tip=.45, shape=wv, tint=(.15 if ring == 0 else .5) + U(-.1, .1))
    c = V((x, y, S0 + .50 * r)); ball(g, 'leaf_cab', c, .50 * r, 8, 1.0, .9)
    for j in range(3):                                      # leaves wrapped over the head
        a = a0 + 2.1 * j; leaf(g, 'leaf_cab', c + D(a, .1) * .50 * r, D(a + pi, 1.12), .86 * r, .78 * r, 3, .55, -.16, up=D(a, .3), tip=.4, shape=wv, tint=U(.7, 1))
def leek(g, x, y):
    lean = V((U(-.08, .08), U(-.08, .08), 1)).normalized(); b = V((x, y, S0 - .02)); L = U(.50, .62); vs = []; lc = []; p = [(.0, .085), (1, .075)]
    for t, r in p:
        for j in range(5): a = 2 * pi * j / 5; vs.append(b + lean * L * t + V((cos(a), sin(a), 0)) * r); lc.append((t * .8, cos(a), sin(a)))
    g.add(vs, [[j, (j + 1) % 5, 5 + (j + 1) % 5, 5 + j] for j in range(5)], 'fru_leek', U(0, 1), lc); a0 = U(0, 6); sh = lambda t: 1. - .25 * t
    for j in range(4): a = a0 + pi * (j % 2) + U(-.35, .35); leaf(g, 'leaf_leek', b + lean * L * (.80 + .04 * j), D(a, U(.95, 1.35)), U(1.05, 1.5), .17, 3, U(.25, .65), .35, shape=sh, tint=U(.1, .9))
def radish(g, x, y):
    ball(g, 'fru_rad', (x, y, S0 + .10), .21, 7, .95, U(0, 1), prof=((0, -1), (.9, -.45), (.95, .35), (0, .9))); a0 = U(0, 6); sh = lambda t: (.22, .75, 1., .9)[min(3, int(t * 3 + .01))]
    for j in range(5): a = a0 + 1.257 * j + U(-.2, .2); leaf(g, 'leaf_rad', (x + cos(a) * .03, y + sin(a) * .03, S0 + .25), D(a, U(.75, 1.15)), U(.80, 1.05), U(.30, .38), 3, U(.35, .7), .18, shape=sh, tint=U(.1, .9))
dia = lambda t: 0 if t < .01 else 1
def compound(g, b, a, e, L, tn):
    """tomato leaf: a stalk with five or seven leaflets that hang a little"""
    d = D(a, e); sd = d.cross(V((0, 0, 1))).normalized(); P = lambda t: V(b) + d * L * t - V((0, 0, .34 * L * t * t)); T = lambda t: (d - V((0, 0, .68 * t))).normalized()
    tube(g, 'fru_stem', [P(0), P(.8)], [.022, .012], 3, False, .3, .5)
    for t, s_ in ((.42, 1), (.46, -1), (.74, 1), (.78, -1)): leaf(g, 'leaf_tom', P(t), T(t) * .55 + sd * s_ * .95 - V((0, 0, .16)), L * (.54 if t < .6 else .48), L * .40, 2, .35, .14, tint=tn + U(-.18, .18), shape=dia)
    leaf(g, 'leaf_tom', P(.78), T(.9), L * .60, L * .46, 2, .35, .14, tint=tn + U(-.1, .2), shape=dia)
def tomato(g, x, y, H):
    st = [V((x + .07 * sin(1.7 * z + x + y), y + .07 * cos(1.4 * z + y), z)) for z in (S0 - .05, 1.8, 2.8, 3.7, H)]; tube(g, 'fru_stem', st, [.055, .05, .042, .034, .02], 4, False, .4, .6)
    at = lambda z: V((x + .07 * sin(1.7 * z + x + y), y + .07 * cos(1.4 * z + y), z)); a = U(0, 6); n = 13
    for i in range(n): z = lerp(1.15, H, i / (n - 1)); a += 2.4 + U(-.25, .25); k_ = lerp(1., .62, max(0, (i / (n - 1) - .45) / .55)); compound(g, at(z), a, U(.10, .45) if i < n - 2 else U(.8, 1.1), U(.92, 1.12) * k_, U(.2, .75))
    for z, m in ((1.55, 3), (2.45, 3), (3.25, 2)):           # trusses
        a = U(0, 6); b = at(z); q = b + D(a, -.15) * .34; tube(g, 'fru_stem', [b, q, q - V((0, 0, .30))], [.018, .016, .012], 3, False, .5, .5)
        for j in range(m):
            r = U(.125, .165); c = q + V((cos(a + 2 * pi * j / m) * .13, sin(a + 2 * pi * j / m) * .13, -.08 - .15 * j)); ball(g, 'fru_tom', c, r, 7, .86, U(0, 1), prof=((0, -1), (.86, -.52), (.97, .30), (.45, .80), (0, .78))[:3] + ((0, .84),))
            g.add([c + V((0, 0, r * .74))] + [c + V((cos(1.2566 * i + a) * r * .85, sin(1.2566 * i + a) * r * .85, r * (.66 if i % 1 == 0 else .7))) for i in range(5)] + [c + V((cos(1.2566 * i + .3 + a) * r * .2, sin(1.2566 * i + .3 + a) * r * .2, r * .80)) for i in range(5)], [[0, 6 + (i - 1) % 5, 1 + i] for i in range(5)] + [[0, 1 + i, 6 + i] for i in range(5)], 'fru_stem', .6, k=.7)
def cane(g, p, q, r=.05):
    p, q = V(p), V(q); tube(g, 'fru_cane', [p, q], [r, r * .85], 5, True, U(0, 1), .8)
def bed():
    random.seed(11); g = Geo('garden_plants')
    for y, r in ((-2.1, .72), (-.7, .66), (.7, .74), (2.1, .69)): cabbage(g, -4.2 + U(-.08, .08), y, r)
    for i in range(11): leek(g, -2.1 + U(-.10, .10), -2.4 + .48 * i)
    for i in range(7): radish(g, U(-.08, .08), -2.4 + .8 * i)
    for x in (2.1, 4.2):
        for y in (-2, 0, 2):
            tomato(g, x, y, U(4.25, 4.75)); top = V((x, y, 5.72))
            for q in (-.55, .55): cane(g, (x + q, y + U(-.05, .05), .6), (x - q * .16, y + U(-.04, .04), 6.0 + U(-.12, .15)))
            ring3(g, 'rope', (x, y - .06, 5.62), (0, 1, .1), .12, .034, 7, 3); ring3(g, 'rope', (x, y + .06, 5.62), (0, 1, -.1), .12, .034, 7, 3)
        cane(g, (x, -2.6, 5.66), (x, 2.6, 5.70), .055)
    print('tris', g.tris(), flush=True); return g
G = [bed()]
if __name__ == '__main__':
    SHARP[0] = 80
    run('garden', G, {'a': ((-7.5, -11.5, 6.8), (0, 0, 2.1), 40), 'close': ((6.2, -7.0, 4.2), (3.1, -.6, 2.8), 40), 'left': ((-7.0, -5.0, 3.6), (-2.6, -.4, 1.1), 40)}, ('leaf',), res=900, ground=(.07, .045, .03), floor=.84)