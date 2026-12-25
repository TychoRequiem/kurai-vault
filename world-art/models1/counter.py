"""Counter where ore is weighed and sold (Mist). Origin on the floor under the click plate (Sell Ore.Head, 4 x 2, middle at z = 2.2); the plate lies in a frame. Buyer side = -Y."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
random.seed(12); g = Geo('counter'); X0, X1, Y0, Y1 = -4.25, 3.05, -1.42, 1.42; ZT = 2.08
# legs, rails, lower shelf
for x in (X0 + .28, X1 - .28):
    for y in (Y0 + .28, Y1 - .28): box(g, 'wood', (x, y, .92), (.40, .40, 1.98), (0, 0, U(-2, 2)), .05, .02, .15); hexa(g, 'stone', [(x - .36, y - .34, -.15), (x + .35, y - .36, -.15), (x - .35, y + .35, -.15), (x + .36, y + .34, -.15), (x - .30, y - .28, .17), (x + .29, y - .30, .15), (x - .29, y + .29, .16), (x + .30, y + .28, .18)], .07, .03, skip='z')
    box(g, 'wood', (x, 0, 1.72), (.24, Y1 - Y0 + .24, .34), (0, 0, 0), .04, .012, .3); box(g, 'wood', (x, 0, .46), (.22, Y1 - Y0 - .1, .24), (0, 0, 0), .04, .012, .3)
for y in (Y0 + .22, Y1 - .22): box(g, 'wood', ((X0 + X1) / 2, y, 1.74), (X1 - X0 + .5, .20, .26), (0, 0, 0), .04, .012, .25)
for i in range(3): box(g, 'wood', ((X0 + X1) / 2, -.88 + .88 * i, .63), (X1 - X0 + .1, .86, .10), (0, U(-.2, .2), 0), .025, .01, k=.8)
# top: long planks, then the raised frame that holds the plate
ys = [Y0 - .12, -.78, -.16, .52, Y1 + .12]
for a, b in zip(ys, ys[1:]): box(g, 'wood', ((X0 + X1) / 2 + U(-.05, .05), (a + b) / 2, ZT - .075), (X1 - X0 + .40, b - a - .02, .15), (0, U(-.12, .12), 0), .03, .012)
for s in (-1, 1): box(g, 'paint', (0, s * 1.14, 2.20), (4.60, .24, .26), (0, 0, 0), .03, .008, .5); box(g, 'paint', (s * 2.15, 0, 2.20), (.24, 2.06, .26), (0, 0, 0), .03, .008, .8)
for sx in (-1, 1):
    for sy in (-1, 1): box(g, 'iron', (sx * 2.15, sy * 1.14, 2.335), (.36, .36, .035), (0, 0, 0), .012, .004); rivet(g, 'iron', (sx * 2.15, sy * 1.14, 2.35), (0, 0, 1), .05, .035)
# lumps just handed in, on the left end of the plate
for k, (x, y, q) in enumerate(((-1.42, .42, .27), (-1.62, -.12, .22), (-1.08, .02, .20), (-1.30, -.50, .15), (-.78, .55, .13))): stone(g, 'ore' if k % 2 == 0 else 'copper', (x, y, 2.31 + q * .55), (q * 1.15, q, q * .85), 700 + k, 9, 2, k, bury=-q * .5, tint=.3 + .15 * k, k=1.3)
# posts behind, bar, cloth with a coin
PX = (X0 + .28, X1 - .28); PY = Y1 + .04
for x in PX: box(g, 'wood', (x, PY, 2.55), (.30, .30, 5.3), (0, 0, U(-2, 2)), .045, .015, .2); lashing(g, (x, PY, 4.72), (0, 0, 1), .19, .055, 3, 4, 6, (1.12, 1.12), (1, 1, 0)); box(g, 'iron', (x, PY, 5.18), (.36, .36, .10), (0, 0, 0), .02, .005)
log(g, (X0 - .45, PY - .02, 4.95), (X1 + .45, PY + .02, 4.98), .13, .12, 9, 5, 'bark', 'endgrain', 6, .03, .004)
mx = (X0 + X1) / 2; cw = 4.4
for n_ in range(3):                                     # three strips
    x0 = mx - cw / 2 + n_ * cw / 3 + .03; w = cw / 3 - .06; sd = n_ * 1.7
    cloth(g, 'cloth', lambda u, v: (x0 + u * w, PY - .15 + .07 * sin(u * 5 + sd) * (1 - v) + .02 * sin(u * 11), 3.78 + v * 1.08 - (.05 * sin(u * 4 + sd) if v == 0 else 0)), 6, 4, .5, True, .03)
    for i in range(2): p = V((x0 + w * (.16 + .68 * i), PY, 4.96)); tube(g, 'rope', [p + V((0, cos(2 * pi * j / 8) * .165, sin(2 * pi * j / 8) * .175 - .02)) for j in range(8)], .032, 4, False, closed=True)
def coin(y, s):
    n = 16; vs = []; q = [(max(-1, min(1, 1.35 * cos(2 * pi * (j + .5) / n))) * .13, max(-1, min(1, 1.35 * sin(2 * pi * (j + .5) / n))) * .13) for j in range(n)]
    for R, sc_ in ((.40, 1), (0, 1)): vs += [(mx + (cos(2 * pi * (j + .5) / n) * R if R else q[j][0]), y + s * (0), 4.30 + (sin(2 * pi * (j + .5) / n) * R if R else q[j][1])) for j in range(n)]
    f = [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)]; p = [V(vs[i]) for i in f[0]]; f = f if (p[1] - p[0]).cross(p[2] - p[0]).y * s > 0 else [e[::-1] for e in f]; g.add(vs, f, 'paper', .1, k=1.4)
coin(PY - .265, -1); coin(PY - .02, 1)
# balance on the left end of the table
bx, by = -3.25, .10; lathe(g, 'brass', [(0, 0), (.42, 0), (.44, .06), (.34, .12), (.12, .17), (.07, .30), (.06, .9), (.09, .95), (.06, 1.0), (.055, 1.72), (.09, 1.77), (.05, 1.88), (0, 1.92)], 12, (bx, by, ZT), .5)
tl = .11; A = V((sin(.35), cos(.35), 0)); hz = ZT + 1.66
beam(g, 'brass', V((bx, by, hz)) - A * .92 + V((0, 0, tl)), V((bx, by, hz)) + A * .92 - V((0, 0, tl)), .07, .11, .015, .003, (0, 0, 1), .6); lathe(g, 'brass', [(0, -.08), (.09, -.08), (.09, .08), (0, .08)], 9, (bx, by, hz), .8, 1, Matrix.Rotation(pi / 2, 3, 'Y'))
for s in (-1, 1):
    e = V((bx, by, hz)) + A * .90 * s - V((0, 0, tl * s)); pz = e.z - .98; c = V((e.x, e.y, pz)); lathe(g, 'brass', [(0, -.10), (.20, -.075), (.33, .0), (.35, .015), (.31, .01), (.18, -.055), (0, -.075)], 14, c, .4)
    for j in range(3): t = 2 * pi * j / 3 + .4; tube(g, 'iron', [e - V((0, 0, .06)), c + V((cos(t) * .33, sin(t) * .33, .01))], .014, 4, tint=.6)
    ring3(g, 'iron', e - V((0, 0, .03)), (0, 1, 0), .045, .016, 7, 4)
    if s > 0:
        for k, (x, y, r) in enumerate(((-.06, .05, .16), (.11, -.05, .13), (-.02, -.13, .11))): stone(g, 'ore', c + V((x, y, .03)), (r * 1.1, r, r * .85), 300 + k, 8, 2, tint=.5)
    else:
        for x, y, r, h in ((-.08, .02, .11, .20), (.13, .05, .08, .15), (.05, -.13, .06, .11)): lathe(g, 'brass', [(r, -.06), (r, h - .07), (r * .5, h - .05), (r * .45, h), (r * .62, h + .05), (0, h + .07)], 7, c + V((x, y, 0)), .8)
# right end: cash box and two bars
box(g, 'wood', (2.72, .42, ZT + .20), (.52, .86, .40), (0, 0, -8), .03, .008, .1); box(g, 'wood', (2.72, .42, ZT + .44), (.58, .92, .09), (0, 0, -8), .025, .006, .6); box(g, 'brass', (2.45, .38, ZT + .36), (.04, .16, .20), (0, 0, -8), .01, .003)
for x, y, z, r in ((2.70, -.62, .08, 12), (2.72, -.92, .08, -4), (2.71, -.77, .23, 5)): w, l, h = .24, .58, .15; c, s = cos(math.radians(r)), sin(math.radians(r)); q = [(sx * l / 2 * k_, sy * w / 2 * k_, zz) for zz, k_ in ((-h / 2, 1), (h / 2, .78)) for sy in (-1, 1) for sx in (-1, 1)]; hexa(g, 'iron', [(x + a * c - b * s, y + a * s + b * c, ZT + z + e) for a, b, e in q], .02, .006, .9)
# crates with ore on the shelf, one sack
def crate(cx, cy, w, d, h, rot, mat, seed):
    R = Matrix.Rotation(math.radians(rot), 3, 'Z'); C = V((cx, cy, .68))
    for s in (-1, 1):
        for i in range(2 if s < 0 else 1): box(g, 'wood', C + R @ V((0, s * (d / 2 - .04), h * ((.25 + .5 * i) if s < 0 else .5))), (w, .08, (h / 2 if s < 0 else h) - .03), R, .02, .008, k=.9)
        box(g, 'wood', C + R @ V((s * (w / 2 - .04), 0, h * .5)), (.08, d - .16, h - .03), R, .02, .008, k=.9)
        for e in (-1, 1): box(g, 'wood', C + R @ V((s * (w / 2 - .10), e * (d / 2 + .02), h / 2)), (.14, .05, h + .04), R, .015, .005, .1)
    rnd = random.Random(seed); f = [R @ V((sx * (w / 2 - .08), sy * (d / 2 - .08), h * .66)) + C for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; g.add(f, [[0, 1, 2, 3]], 'coal', .2, k=.4)
    for i in range(6): u, v = ((i % 3) + .5) / 3 - .5, ((i // 3) + .5) / 2 - .5; r = rnd.uniform(.25, .32); stone(g, mat, C + R @ V((u * (w - .3) + rnd.uniform(-.05, .05), v * (d - .3) + rnd.uniform(-.05, .05), h * .86 + rnd.uniform(-.03, .06))), (r * 1.15, r, r * .85), seed + i, 8, 2, rnd.uniform(0, 6), bury=-r * .35, tint=rnd.random(), k=.9)
crate(-2.55, -.45, 1.75, 1.35, .62, 3, 'ore', 500); crate(-.35, -.50, 1.75, 1.30, .62, -4, 'copper', 520)
vs = []; n = 14; prof = [(.50, 0), (.60, .14), (.60, .38), (.50, .62), (.26, .78), (.14, .84), (.22, .96), (.26, 1.02), (.10, .98)]
for i, (r, z) in enumerate(prof): vs += [V((1.75 + cos(2 * pi * j / n) * r * (1.08 + .05 * sin(3 * j + i)), -.42 + sin(2 * pi * j / n) * r * (.9 + .05 * sin(2 * j + 2 * i)), .68 + z)) for j in range(n)]
fs = [[i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j] for i in range(len(prof) - 1) for j in range(n)]; g.add(vs, fs, 'leather', .1); ring3(g, 'rope', (1.75, -.42, 1.52), (0, 0, 1), .165, .032, 12, 5)
print('counter', g.tris())
if __name__ == '__main__': run('counter', [g], {'a': ((4.5, -11, 5.2), (-.5, 0, 2.2), 38), 'left': ((-10.5, -6, 5.0), (-.6, 0, 2.2), 38), 'back': ((5, 10.5, 5), (-.5, 0, 2.2), 38), 'close': ((-2.6, -5.0, 3.9), (-2.0, 0, 2.2), 32), 'top': ((1.6, -4.6, 5.0), (.4, 0, 2.2), 32)}, ('mist',))
