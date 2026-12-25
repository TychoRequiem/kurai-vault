"""Craft bench and ore buyer's stand for Sand and Leaf (2026-12-23). Floor z = 0, buyer side = -Y. Under 3,500 triangles each.
heavy.ps1 blender world-art\\models2\\stands.py <log> <size> <samples> [geo] <sand|leaf> <bench|ore>
Bench: top at 3.30, craft plates (4 x 2) at x -4.25 / 0 / 4.25, y -1.10 (front, three) and 1.10 (back, two); the sixth place holds the tools.
Ore stand: Sell Ore.Head (4 x 2) lies in the frame, middle at (0, 0, 2.95)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
VIL = 'sand' if 'sand' in a_ else 'leaf'; WHAT = 'bench' if 'bench' in a_ else 'ore'; SAND = VIL == 'sand'; random.seed(41 if SAND else 57); g = Geo(WHAT)
if SAND: PAL['sand'].update(paint=((.52, .085, .055), (.72, .16, .09)), raw=((.78, .64, .42), (.92, .82, .62)), wood=((.29, .18, .115), (.50, .335, .21)), m=.35)
else: PAL['leaf'].update(tile=((.36, .10, .075), (.58, .19, .12)))      # red tiles, as on the shops of that street
# extra kinds, painted by the stone shader with their own colours
EXTRA = {'adobe': dict(stone=((.70, .53, .31), (.88, .72, .46), (.80, .62, .38), (.62, .46, .27)), band=0, m=0), 'sulfur': dict(stone=((.62, .50, .10), (.90, .78, .22), (.80, .70, .30), (.52, .40, .10)), band=0, m=0), 'clay': dict(stone=((.50, .22, .13), (.70, .35, .21), (.60, .28, .16), (.40, .17, .11)), band=0, m=0)}
_shader = kit.shader
def shader(kind, img, pal='mist', big=1.0):
    if kind not in EXTRA: return _shader(kind, img, pal, big)
    old = PAL[pal]; PAL[pal] = {**old, **EXTRA[kind]}
    try: return _shader('stone', img, pal, big)
    finally: PAL[pal] = old
kit.shader = shader
W3 = 'wood'
def pbox(mat, c, d, R=None, tint=None, k=1.0):
    """plain board, 12 triangles: for sides and hidden beams"""
    R = R or Matrix.Identity(3); p = [V(c) + R @ V((x * d[0] / 2, y * d[1] / 2, z * d[2] / 2)) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]; ax = max(range(3), key=lambda i: d[i]); o = [ax, (ax + 1) % 3, (ax + 2) % 3]; loc = [tuple((x * d[0] / 2, y * d[1] / 2, z * d[2] / 2)[i] for i in o) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]
    g.add(p, [[0, 2, 3, 1], [4, 5, 7, 6], [0, 1, 5, 4], [2, 6, 7, 3], [0, 4, 6, 2], [1, 3, 7, 5]], mat, tint, loc, k=k)
def post(x, y, z0, z1, r, seed):
    """Sand: crooked round pole; Leaf: square post"""
    if SAND: log(g, (x, y, z0), (x + U(-.06, .06), y, z1), r * 1.12, r * .92, 7, seed, 'bark', 'endgrain', 3, .04, .008)
    else: box(g, W3, (x, y, (z0 + z1) / 2), (r * 1.8, r * 1.8, z1 - z0), (0, 0, 0), .035, .008, .25)
def foot(x, y, r=.42):
    if SAND: lathe(g, 'adobe', [(r * 1.12, -.12), (r * 1.16, .20), (r * .86, .46), (.10, .52)], 7, (x, y, 0), .4 + U(-.2, .3))
    else: hexa(g, 'stone', [(x + sx * r * k, y + sy * r * k, z) for z, k in ((-.15, 1), (.20, .86)) for sy in (-1, 1) for sx in (-1, 1)], .06, .02, U(.2, .8), skip='z')
def lumps(kind, c, spots, seed, lim=44):
    for i, (x, y, z, r) in enumerate(spots): stone(g, kind, V(c) + V((x, y, z)), (r * 1.18, r, r * .88), seed + i, 8, 1 if lim >= 60 else 2, i * 1.7, bury=-r * .5, tint=((i * .37) % 1), k=1.1, lim=lim)
def crate(cx, cy, z, w, d, h, rot, kind, seed, n=5):
    R = Matrix.Rotation(math.radians(rot), 3, 'Z'); C = V((cx, cy, z))
    for i in (0, 1): box(g, W3, C + R @ V((0, -(d / 2 - .04), h * (.25 + .5 * i))), (w, .08, h / 2 - .03), R, .02, .006, k=.95)
    pbox(W3, C + R @ V((0, d / 2 - .04, h * .5)), (w, .08, h - .03), R, k=.6)
    for s in (-1, 1): pbox(W3, C + R @ V((s * (w / 2 - .04), 0, h * .5)), (.08, d - .16, h - .03), R, k=.8); pbox(W3, C + R @ V((s * (w / 2 - .12), -(d / 2 + .02), h / 2)), (.16, .05, h + .04), R, .1)
    f = [R @ V((sx * (w / 2 - .08), sy * (d / 2 - .08), h * .62)) + C for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; g.add(f, [[0, 1, 2, 3]], 'coal', .2, k=.4)
    rnd = random.Random(seed); cols = (n + 1) // 2
    for i in range(n):
        row = i % 2; u = ((i // 2) + .5 + (.25 if row else 0)) / (cols + .25) - .5; r = min(w / cols, d / 2) * rnd.uniform(.46, .54); p = C + R @ V((u * (w - .25), (-.22 + .46 * row) * d, h * .84 + rnd.uniform(-.02, .07)))
        stone(g, kind, p, (r * 1.15, r, r * .85), seed + i, 8, 2, rnd.uniform(0, 6), bury=-r * .4, tint=rnd.random(), k=1.0, lim=38)
def bar(x, y, z, rot, kind='iron', l=.80):
    c, s = cos(math.radians(rot)), sin(math.radians(rot)); q = [(sx * l / 2 * k_, sy * .16 * k_, zz) for zz, k_ in ((-.09, 1), (.09, .76)) for sy in (-1, 1) for sx in (-1, 1)]; hexa(g, kind, [(x + a * c - b * s, y + a * s + b * c, z + e) for a, b, e in q], .02, .005, .8)
def back(xa, xb, y, zt, strips, drop):
    """two posts behind with a bar and the cloth of the village"""
    for i, x in enumerate((xa, xb)):
        foot(x, y, .36); post(x, y, .1, zt + (.35 if SAND else .15), .16, 21 + i)
        if SAND: lashing(g, (x, y - .02, zt), (0, 0, 1), .21, .075, 2, 3, 6)
    if SAND: log(g, (xa - .55, y - .10, zt), (xb + .55, y - .06, zt + .05), .12, .11, 7, 9, 'bark', 'endgrain', 4, .04, .006)
    else:   # small tiled ridge roof over the bar
        box(g, W3, ((xa + xb) / 2, y - .02, zt - .05), (xb - xa + .9, .22, .26), (0, 0, 0), .03, .008, .3); L = (xb - xa) / 2 + .75; m = (xa + xb) / 2; NR = 7 if WHAT == 'bench' else 6
        for x in (xa, xb): pbox(W3, (x, y, zt + .20), (.20, 1.25, .18), None, .2)
        for s in (-1, 1):
            hexa(g, 'tile', [(m + sx * L, y + s * dy, zt + z) for z0 in (0, 1) for dy, z in ((((.0, .60 + .10 * z0), (.80, .24 + .10 * z0))) if s > 0 else ((.80, .24 + .10 * z0), (.0, .60 + .10 * z0))) for sx in (-1, 1)], .02, .004, .4)
            for j in range(NR): x = m - L + .12 + (2 * L - .24) * j / (NR - 1); tube(g, 'tile', [(x, y + s * .06, zt + .73), (x, y + s * .84, zt + .37)], .075, 5, tint=U(.1, .9))
        tube(g, 'tile', [(m - L - .08, y, zt + .78), (m + L + .08, y, zt + .78)], .13, 6, tint=.25)
    x0, x1, n = strips; w = (x1 - x0) / n; zc = zt - .10
    for i in range(n):
        a = x0 + i * w + (.02 if SAND else .05); b = w - (.04 if SAND else .10); sd = i * 1.7; mat = ('cloth' if i % 2 == 0 else 'clothw') if SAND else 'cloth'
        cloth(g, mat, lambda u, v: (a + u * b, y - .19 + .05 * sin(u * 5 + sd) * (1 - v), zc - drop * (1 - v) - ((.16 * sin(u * pi)) if SAND and v == 0 else 0)), 4, 2, .5, True, .03)
def jar(x, y, z, k, mat): lathe(g, mat, [(.26 * k, 0), (.46 * k, .22 * k), (.52 * k, .52 * k), (.40 * k, .84 * k), (.24 * k, .98 * k), (.30 * k, 1.10 * k), (.22 * k, 1.09 * k), (.18 * k, .92 * k)], 10, (x, y, z), .5); disc(g, 'coal', (x, y, z + .94 * k), .20 * k, 8, .1)
def bucket(x, y, z, k):
    lathe(g, W3, [(.40 * k, 0), (.50 * k, .80 * k), (.43 * k, .80 * k), (.40 * k, .62 * k)], 10, (x, y, z), .7); disc(g, 'coal', (x, y, z + .64 * k), .42 * k, 10, .5)
    for h, r in ((.16, .435), (.60, .485)): ring3(g, 'iron', (x, y, z + h * k), (0, 0, 1), r * k, .028, 10, 3)

if WHAT == 'bench':
    TX, TY, ZT = 6.62, 2.28, 3.30
    if SAND:    # two piers of stacked sandstone and a pole in the middle
        for s in (-1, 1):
            z = -.15
            for i, (h, w, d) in enumerate(((1.05, 1.40, 3.9), (.95, 1.22, 3.66), (.98, 1.30, 3.76))): box(g, 'adobe' if i != 1 else 'stone', (s * 5.55 + U(-.04, .04), U(-.05, .05), z + h / 2), (w, d, h), (0, 0, U(-1.5, 1.5)), .12, .045, U(.2, .9), k=1.1); z += h - .01
        for y in (-1.5, 1.5): post(0, y, -.1, 2.9, .19, int(5 + y))
    else:       # square legs on stone feet
        for x in (-5.9, 0, 5.9):
            for y in (-1.72, 1.72): foot(x, y, .34); box(g, W3, (x, y, 1.50), (.42, .42, 2.75), (0, 0, 0), .045, .012, .2)
            box(g, W3, (x, 0, 2.66), (.26, 3.9, .32), (0, 0, 0), .035, .01, .3)
        for s in (-1, 1): box(g, W3, (0, s * 1.72, .72), (12.2, .20, .26), (0, 0, 0), .035, .01, .3)
    for s in (-1, 1): box(g, W3, (0, s * 1.80, 2.96), (12.6, .26, .34), (0, 0, 0), .04, .012, .25)
    ys = [-TY, -1.18, -.04, 1.12, TY]
    for a, b in zip(ys, ys[1:]): box(g, W3, (U(-.05, .05), (a + b) / 2, ZT - .10), (2 * TX, b - a - .02, .20), (0, 0, 0), .035, .008, U(.2, .9))
    # shelf with raw iron, coal and bars
    zs = .92
    for i in (0, 1): box(g, W3, (0, -.72 + 1.44 * i, zs - .06), (9.9 if SAND else 12.0, 1.36, .12), (0, 0, 0), .025, .008, k=.8)
    if SAND:
        for y in (-1.0, 1.0): box(g, W3, (0, y, zs - .22), (.40, .5, .22), (0, 0, 0), .03, .01, .3, k=.6)
    crate(-3.1, -.55, zs, 2.0, 1.45, .72, 4, 'ironore', 500, 5); crate(2.2, -.55, zs, 1.7, 1.35, .62, -5, 'coalore', 520, 5)
    for x, y, z, r in ((-.95, -.75, .09, 6), (-.95, -.35, .09, -4), (-.93, -.55, .27, 3)): bar(x, y, zs + z, r)
    # tools on the sixth place: anvil on a block, hammer, whetstone, tongs on the bar behind, two pieces of raw iron
    ax, ay = 3.45, 1.12; log(g, (ax, ay, ZT), (ax, ay, ZT + .42), .62, .60, 10, 3, 'bark', 'endgrain', 1, .03, 0); z = ZT + .42
    hexa(g, 'iron', [(ax + sx * .52 * k, ay + sy * .34 * k, z + h) for h, k in ((0, 1), (.20, .74)) for sy in (-1, 1) for sx in (-1, 1)], .03, .005, .5, skip='z'); box(g, 'iron', (ax, ay, z + .30), (.50, .30, .26), (0, 0, 0), .03, .005, .4, skip='zZ')
    hexa(g, 'iron', [(ax + x, ay + sy * w, z + h) for h, xs, w in ((.40, (-.52, .46), .20), (.74, (-.76, .58), .25)) for sy in (-1, 1) for x in xs], .03, .004, .7, k=1.4); tube(g, 'iron', [(ax + .54, ay, z + .60), (ax + .84, ay, z + .62), (ax + 1.16, ay, z + .69)], [.20, .135, .03], 7, tint=.7, k=1.3)
    box(g, 'iron', (ax - .22, ay - .02, z + .87), (.30, .52, .24), (0, 0, 18), .03, .005, .9, k=1.3); tube(g, W3, [(ax - .24, ay + .02, z + .87), (ax + .70, ay + .34, z + .84)], [.05, .06], 5, tint=.8)
    wx, wy = 5.55, .98; box(g, W3, (wx, wy, ZT + .10), (.66, 1.75, .20), (0, 0, -4), .025, .008, .3); box(g, 'stone', (wx, wy, ZT + .29), (.46, 1.42, .20), (0, 0, -4), .03, .01, .9, k=1.4)
    lumps('ironore', (4.85, .52, ZT), ((-.30, -.10, .13, .24), (-.02, .08, .11, .20)), 610, 60)
    back(-6.15, 6.15, 2.66, 6.15, (-5.4, 1.2, 5) if SAND else (-5.3, 1.3, 4), 1.05)
    for k, x in enumerate((2.6, 3.9)):      # tongs: two bent arms with a rivet, on a peg
        y = 2.40; zt = 5.95; box(g, W3, (x, 2.50, zt + .02), (.12, .36, .12), (0, 0, 0), .015, .004, .8)
        for s in (-1, 1): tube(g, 'iron', [(x + s * .10, y, zt + .10), (x + s * .13, y, zt - .55), (x - s * .02, y - .02 * s, zt - 1.05), (x - s * .15, y, zt - 1.24), (x - s * .03, y, zt - 1.55)], .042, 4, tint=.5 + .2 * s)
        rivet(g, 'iron', (x, y - .06, zt - 1.0), (0, -1, 0), .075, .05)
    box(g, W3, (5.15, 2.50, 5.97), (.12, .36, .12), (0, 0, 0), .015, .004, .8); tube(g, W3, [(5.15, 2.40, 6.0), (5.15, 2.40, 4.75)], [.055, .065], 5, tint=.8); box(g, 'iron', (5.15, 2.40, 4.70), (.62, .26, .30), (0, 0, 0), .03, .005, .7)
    if SAND: jar(-7.35, -.9, -.03, 1.25, 'clay'); jar(-7.15, .35, -.03, .95, 'adobe')
    else: bucket(4.55, -.55, zs, 1.15)
else:
    X0, X1, Y0, Y1, ZT = -3.62, 3.05, -1.42, 1.42, 2.80
    for x in (X0 + .28, X1 - .28):
        for y in (Y0 + .28, Y1 - .28): foot(x, y, .36); post(x, y, .1, 2.6, .20, int(30 + x * 3 + y * 7))
        pbox(W3, (x, 0, 2.46), (.24, Y1 - Y0 + .24, .30), None, .3)
    for y in (Y0 + .22, Y1 - .22): box(g, W3, ((X0 + X1) / 2, y, 2.50), (X1 - X0 + .5, .20, .26), (0, 0, 0), .035, .01, .25)
    zs = .86; [pbox(W3, (x, 0, zs - .22), (.22, Y1 - Y0 - .2, .22), None, .3, .6) for x in (X0 + .28, X1 - .28)]
    for i in (0, 1): box(g, W3, ((X0 + X1) / 2, -.68 + 1.36 * i, zs - .06), (X1 - X0 + .1, 1.32, .12), (0, 0, 0), .025, .01, k=.8)
    ys = [Y0 - .12, -.50, .52, Y1 + .12]
    for a, b in zip(ys, ys[1:]): box(g, W3, ((X0 + X1) / 2, (a + b) / 2, ZT - .08), (X1 - X0 + .40, b - a - .02, .16), (0, 0, 0), .03, .008, U(.2, .9))
    fr = 'paint'
    for s in (-1, 1): box(g, fr, (0, s * 1.12, ZT + .13), (4.44, .20, .26), (0, 0, 0), .03, .006, .5); box(g, fr, (s * 2.12, 0, ZT + .13), (.20, 2.04, .26), (0, 0, 0), .03, .006, .8)
    # the four kinds they buy, on the far side of the plate
    zp = ZT + .25; lumps('ironore', (-1.45, .52, zp), ((0, 0, .15, .27), (.36, -.16, .10, .17)), 700, 56); lumps('ore', (-.45, .60, zp), ((0, 0, .14, .25), (.32, -.14, .09, .16)), 710, 56); lumps('sulfur', (.55, .56, zp), ((0, 0, .14, .24), (.33, -.10, .09, .16)), 720, 56)
    bar(1.45, .62, zp + .09, 8); bar(1.45, .22, zp + .09, -5)
    # balance on the left end, across the table
    bx, by = -2.98, .10; lathe(g, 'brass', [(.40, 0), (.42, .06), (.12, .16), (.07, .30), (.06, 1.70), (.10, 1.78), (0, 1.90)], 8, (bx, by, ZT), .5); tl = .11; A = V((sin(.30), cos(.30), 0)); hz = ZT + 1.62
    beam(g, 'brass', V((bx, by, hz)) - A * .92 + V((0, 0, tl)), V((bx, by, hz)) + A * .92 - V((0, 0, tl)), .08, .12, .015, .003, (0, 0, 1), .6)
    for s in (-1, 1):
        e = V((bx, by, hz)) + A * .90 * s - V((0, 0, tl * s)); c = V((e.x, e.y, e.z - .98)); lathe(g, 'brass', [(.06, -.10), (.24, -.07), (.35, .015), (.20, -.04), (.02, -.06)], 9, c, .4)
        for j in range(3): t = 2 * pi * j / 3 + .4; tube(g, 'iron', [e - V((0, 0, .04)), c + V((cos(t) * .33, sin(t) * .33, .01))], .016, 3, False, tint=.6)
        if s < 0: lumps('ironore', c, ((-.05, .03, .06, .15), (.12, -.06, .04, .11)), 300, 40)
        else:
            for x, y, r, h in ((-.08, .02, .11, .22), (.13, .04, .08, .16)): lathe(g, 'brass', [(r, -.05), (r, h - .07), (r * .45, h), (0, h + .06)], 6, c + V((x, y, 0)), .8)
    # right end: cash box; below: crates with ore
    box(g, W3, (2.72, .42, ZT + .20), (.50, .86, .40), (0, 0, -8), .03, .008, .1); box(g, W3, (2.72, .42, ZT + .44), (.56, .92, .09), (0, 0, -8), .025, .006, .6); box(g, 'brass', (2.45, .38, ZT + .36), (.04, .16, .20), (0, 0, -8), .01, .003)
    crate(-2.15, -.45, zs, 1.85, 1.40, .66, 3, 'ironore', 500, 5); crate(.05, -.50, zs, 1.75, 1.35, .62, -4, 'coalore', 520, 5); crate(2.05, -.45, zs, 1.50, 1.30, .56, 5, 'sulfur', 540, 4)
    back(X0 + .28, X1 - .28, Y1 + .36, 6.0, (-2.75, 2.2, 5) if SAND else (-2.70, 2.15, 3), 1.05)
    # brass coin on the middle cloth: sign of the buyer
    mx = -.275; y = Y1 + .36 - .30
    n = 12; R_, zc = .36, 5.36
    for s in (-1, 1):
        vs = [(mx + cos(2 * pi * (j + .5) / n) * r, y - .03 * s + (0 if s > 0 else .02), zc + sin(2 * pi * (j + .5) / n) * r) for r in (R_, .13) for j in range(n)]; f = [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)]
        if s > 0: g.add(vs, f, 'brass', .6, k=1.6)
print(WHAT, VIL, g.tris(), flush=True)
c_ = {}
for f in g.f: c_[f[1]] = c_.get(f[1], 0) + len(f[0]) - 2
print(c_)
if WHAT == 'bench': VW = {'a': ((6.5, -15.5, 8.2), (-.3, 0, 2.7), 34), 'eye': ((-3, -9.5, 7.4), (.6, .6, 3.2), 26), 'back': ((-9, 15, 7), (0, 0, 2.7), 34), 'close': ((4.8, -4.4, 6.4), (4.2, 1.2, 3.9), 34)}
else: VW = {'a': ((5, -11.5, 6.4), (-.3, 0, 2.7), 36), 'eye': ((-2.6, -7.6, 6.4), (-.2, .3, 3.0), 28), 'back': ((-6, 11, 6), (-.3, 0, 2.7), 36), 'close': ((-1.8, -4.3, 5.4), (-1.3, .3, 3.3), 32)}
run(f'stand_{VIL}_{WHAT}', [g], VW, (VIL,), res=800, ground=(.62, .46, .26) if SAND else (.30, .27, .20))