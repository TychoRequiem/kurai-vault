"""Stone Village houses: round clay drums with leaning walls, rolled bands and roofs that climb in steps. Front = -Y, z 0 = ground.
Roof tiles use 'tile' everywhere: the colour of each copy is set in Studio. heavy.ps1 blender s_homes.py <log> prev|export <out> <names|all>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from homes import *
SEG = 32
def new(n): k = Kit(n); k.col = []; k.at = {}; return k
def steproof(k, R, z, rise, n, c=(0, 0), kind='cone', seg=SEG, top=1.0, mat='tile', wall=None, tails=0, solid=True):
    """roof of n rings, each ring a thick lip with a sloping back that slides under the next lip"""
    e = {'cone': 1.0, 'dome': .0}[kind]; rr = lambda t: top + (R - top) * (e * (1 - t) + (1 - e) * math.cos(t * pi / 2) ** .85); zz = lambda t: z + rise * (e * t + (1 - e) * math.sin(t * pi / 2)); P, C = [(R, z)], [.7]
    for i in range(n):
        r0, r1, z0, z1 = rr(i / n), rr((i + 1) / n), zz(i / n), zz((i + 1) / n); lip = min(.95, (z1 - z0) * .5 + .12); P += [(r0 - .10, z0 + lip), (r1 - .15, max(z1 + .05, z0 + lip + .1))]; C += [1.0, .62]
        if i < n - 1: P.append((r1 + .28, max(z1, z0 + lip + .06))); C.append(.55)
    k.ring(mat, P, seg, c, None, C); w = wall if wall is not None else R - 2.6; k.ring('timber', [(w - .3, z + .1), (R - .4, z - .28), (R, z)], seg, c, None, [.45, .7, .85])
    for i in range(tails): a = 2 * pi * (i + .5) / tails; q = V((math.cos(a), math.sin(a), 0)); k.beam('timber', V((*c, z - .42)) + q * (w - .3), V((*c, z - .42)) + q * (R - .55), .42, .5, 0, .8)
    if solid: m = 3; [k.col.append(['c', *c, rr((i + .15) / m), zz(i / m) - (.2 if i == 0 else 0), zz((i + 1) / m)]) for i in range(m)]
    return zz(1)
def knob(k, x, y, z, s=1.0, mat='band'): k.ring(mat, [(.95 * s, z - .5 * s), (.8 * s, z + .3 * s), (.45 * s, z + .6 * s), (.85 * s, z + 1.2 * s), (.9 * s, z + 1.7 * s), (.5 * s, z + 2.3 * s), (0, z + 2.6 * s)], 12, (x, y), 1, [.7, .9, .7, 1, 1, 1, 1])
def roll(k, r, z, c=(0, 0), h=.9, o=.42, mat='plaster', seg=SEG, a0=0, a1=2 * pi): k.ring(mat, [(r - .15, z - h / 2), (r + o * .7, z - h * .36), (r + o, z), (r + o * .7, z + h * .36), (r - .15, z + h / 2)], seg, c, None, [.62, .8, 1, 1, .9], a0, a1)
def paint(k, r0, r1, z0, z1, c=(0, 0), mat='band', seg=SEG): k.ring(mat, [(r0 - .02, z0 - .05), (r0 + .10, z0), (r1 + .10, z1), (r1 - .02, z1 + .05)], seg, c, None, [.7, .95, 1, .9])
def plinth(k, R, z, c=(0, 0), out=1.2, dep=6): k.ring('stone', [(R + out + .5, -dep), (R + out, 0), (R + out * .72, z - .35), (R + out * .45, z), (R - .8, z)], SEG, c, None, [.55, .78, 1, 1, .8])
def wins(n, w, z0, z1, a0=270.0, skip=(), arc=360.0): return [((a0 + arc * i / n) % 360, w, z0, z1) for i in range(n) if i not in skip]
def drum(k, R0, R1, z0, z1, W=(), c=(0, 0), mat='plaster', lit=(1, 4), seg=SEG, bars=1, cross=1, open_=(), dep=.6, nz=3, solid=True, sill=True, lintel=True):
    """leaning round wall with real window recesses; open_ = holes that get their own dressing (doors)"""
    H = list(open_) + list(W); rwall(k, mat, R0, R1, z0, z1, H, seg, .7, c, cols=(.70, 1), nz=nz); Rz = lambda z: R0 + (R1 - R0) * (z - z0) / (z1 - z0)
    for i, (a, w, b, e) in enumerate(W): f = rfr(Rz((b + e) / 2), a, b, c); wframe(k, f, w, e - b, i % 5 in lit, dep=dep, bars=bars, cross=cross, fw=.30, sill=sill)
    if solid: k.col.append(['c', *c, (R0 + R1) / 2 - .1, z0 - (6 if z0 < 4 else 0), z1])
    return Rz
def vigas(k, r, z, n, c=(0, 0), o=1.7, a0=0.0, skip=()):
    for i in range(n):
        if i not in skip: f = rfr(r, a0 + 360 * i / n, z, c); k.beam('timber', f(0, -.6, 0), f(0, o + .3 * (i % 2), -.05), .52, .52, .05, .85 + .12 * (i % 2))
def cdoor(k, f, w=4.8, h=8.2, cloth=None, hood=None, lit=True, steps=1):
    """plank door deep between thick clay jambs, timber lintel, stone step; hood = little stepped tile roof"""
    k.box('board', f(0, -.50, h / 2), (w, .26, h), f.R, 0, 1.15, grain=(0, 0, 1)); [k.box('timber', f(0, -.33, h * q), (w - .1, .16, .5), f.R, 0) for q in (.14, .48, .9)]; k.box('iron', f(w * .36, -.26, h * .42), (.22, .22, .8), f.R, 0)
    if lit: k.quad('paper', [f(-w * .30, -.355, h * .56), f(w * .30, -.355, h * .56), f(w * .30, -.355, h * .82), f(-w * .30, -.355, h * .82)], [1, 1, .7, .7]); [k.box('timber', f(x * w, -.30, h * .69), (.16, .14, h * .28), f.R) for x in (-.31, -.105, .105, .31)]
    for s in (-1, 1): k.box('clayb', f(s * (w / 2 + .62), .02, h / 2 - .3), (1.3, 1.5, h + .6), f.R, .26)
    k.box('timber', f(0, .16, h + .36), (w + 3.4, 1.5, .84), f.R, .10); z = f.p.z; n = max(1, round(z / 1.05)) if steps else 0
    for i in range(n): t = z * (n - i) / (n + 1); p = f(0, 1.3 + 1.5 * i, 0); k.box('stone', (p.x, p.y, t / 2 - 1.0), (w + 2.6 + .5 * i, 1.8, t + 2.0), f.R, .12, .86 + .1 * (i % 2)); k.col.append(['b', p.x, p.y, t / 2 - 1.0, w + 2.6 + .5 * i, 1.8, t + 2.0, math.degrees(math.atan2(f.d.y, f.d.x))])
    if hood:
        for s in (-1, 1): k.beam('timber', f(s * (w / 2 + 1.2), .1, h + .9), f(s * (w / 2 + 1.2), 3.1, h + 1.25), .36, .42, 0); k.beam('timber', f(s * (w / 2 + 1.2), .35, h - 1.2), f(s * (w / 2 + 1.2), 2.4, h + 1.0), .32, .32, 0)
        for i in range(3): y0, y1, zz = 3.7 - 1.15 * i, 3.7 - 1.15 * (i + 1) - .25, h + 1.42 + .62 * i; q = [f(-w / 2 - 1.9, y0, zz), f(w / 2 + 1.9, y0, zz), f(w / 2 + 1.9, y1, zz + .55), f(-w / 2 - 1.9, y1, zz + .55)]; u = UPZ * -.42; fq(k, 'tile', q, f.n + UPZ, [1, 1, .65, .65], UPZ); b = [p + u for p in q]; fq(k, 'timber', b, -UPZ, .55); [fq(k, 'tile' if j == 0 else 'timber', [b[j], b[m], q[m], q[j]], nn, .9) for j, m, nn in ((0, 1, f.n), (1, 2, f.d), (3, 0, -f.d))]
    if cloth:
        n = 3
        for i in range(n): x = -w / 2 + w * (i + .5) / n; q = [f(x - w / n / 2 + .06, .30, h - 2.7), f(x + w / n / 2 - .06, .30, h - 2.7), f(x + w / n / 2 - .06, .34, h - .1), f(x - w / n / 2 + .06, .34, h - .1)]; fq(k, cloth, q, f.n, [.85, .85, 1, 1]); fq(k, cloth, [p - f.n * .06 for p in q], -f.n, .7)
        k.tube('timber', [f(-w / 2 - .4, .33, h - .1), f(w / 2 + .4, .33, h - .1)], .14, 6, 1, True, 1)
def shade(k, f, w, dep, h, drop=1.6, mat='cloth', gz=0.0):
    """striped sun cloth from the wall to two posts: tied at four corners"""
    n = 6; A = lambda u, v: f(-w / 2 + w * u, dep * v, h - drop * v - .55 * math.sin(pi * v) * (.6 + .4 * math.sin(pi * u)))
    for i in range(n):
        for j in range(4): q = [A(i / n, (j + 1) / 4), A((i + 1) / n, (j + 1) / 4), A((i + 1) / n, j / 4), A(i / n, j / 4)]; m = mat if i % 2 == 0 else 'sail'; fq(k, m, q, UPZ, [.95, .95, .9, .9]); fq(k, m, [p - UPZ * .07 for p in q], -UPZ, .65)
    k.beam('timber', f(-w / 2 - .4, .12, h + .02), f(w / 2 + .4, .12, h + .02), .34, .34, .03)
    for s in (-1, 1): t = f(s * w / 2, dep, h - drop); g = V((t.x, t.y, gz)); k.beam('timber', g - UPZ * .8, t + UPZ * .5, .5, .5, .06); k.box('stone', g + UPZ * .05, (1.3, 1.3, .8), f.R, .14); k.tube('rope', [t + UPZ * .1, t - f.n * .5 - UPZ * .0], .09, 5, 1, True, 1); k.col.append(['b', g.x, g.y, gz + 4.5, .6, .6, 9, 0])
    k.beam('timber', f(-w / 2 - .4, dep, h - drop + .05), f(w / 2 + .4, dep, h - drop + .05), .32, .32, .03)
def jarset(k, x, y, sd=1, z=0):
    r = random.Random(sd)
    for i, (u, v, s) in enumerate(((0, 0, 1.25), (1.9, .5, .95), (.9, -1.5, .75))): m = ('clayb', 'band', 'plaster')[(i + sd) % 3]; k.ring(m, [(0, z - .1), (.72 * s, z - .1), (1.15 * s, z + 1.1 * s), (1.0 * s, z + 2.0 * s), (.55 * s, z + 2.5 * s), (.68 * s, z + 2.75 * s), (.46 * s, z + 2.75 * s), (0, z + 2.3 * s)], 12, (x + u, y + v), 1, [.5, .65, 1, 1, .85, 1, .5, .3])
    k.col.append(['b', x + .8, y - .3, z + 1.2, 3.6, 3.2, 2.6, 0])
def tank(k, x, y, z, s=1.0):
    """round water jar on four legs with a pipe"""
    for i in range(4): a = pi / 4 + pi / 2 * i; k.beam('timber', (x + 2.0 * s * math.cos(a), y + 2.0 * s * math.sin(a), z - .1), (x + 1.7 * s * math.cos(a), y + 1.7 * s * math.sin(a), z + 3.4 * s), .42 * s, .42 * s, .05)
    k.box('timber', (x, y, z + 3.4 * s), (4.0 * s, 4.0 * s, .4), None, .05); k.ring('plaster', [(0, z + 3.5 * s), (1.9 * s, z + 3.5 * s), (2.5 * s, z + 4.8 * s), (2.5 * s, z + 7.0 * s), (1.9 * s, z + 8.2 * s), (1.0 * s, z + 8.5 * s)], 18, (x, y), 1, [.5, .65, .95, 1, 1, .9]); k.ring('tile', [(1.7 * s, z + 8.2 * s), (1.6 * s, z + 8.7 * s), (0, z + 9.5 * s)], 14, (x, y), 1, [.8, 1, 1]); k.ring('iron', [(2.45 * s, z + 5.6 * s), (2.62 * s, z + 5.7 * s), (2.62 * s, z + 6.0 * s), (2.45 * s, z + 6.1 * s)], 18, (x, y), 1); k.tube('iron', [(x, y, z + 3.4 * s), (x, y, z - .2)], .2, 6, 1, True, 1); k.col.append(['c', x, y, 2.5 * s, z, z + 8.8 * s])
def flue(k, x, y, z, h=4.0, r=.95): k.ring('clayb', [(r + .4, z - 2), (r + .25, z + .4), (r, z + .7), (r * .9, z + h), (r * 1.25, z + h + .3), (r * 1.25, z + h + .8), (r * .8, z + h + .8), (r * .7, z + h - .2)], 12, (x, y), 1, [.7, .9, 1, .95, 1, 1, .5, .15]); k.ring('coal', [(r * .75, z + h + .1), (0, z + h + .1)], 10, (x, y), 1)
def balrail(k, r, z, c=(0, 0), n=28, h=2.6, mat='timber', a0=0.0, a1=360.0):
    full = a1 - a0 >= 359.9; m = max(3, round(n * (a1 - a0) / 360)); G = [rfr(r, a0 + (a1 - a0) * i / m, z, c) for i in range(m + (0 if full else 1))]
    for i, f in enumerate(G):
        k.beam(mat, f(0, 0, -.3), f(0, 0, h + (.25 if i % 4 == 0 else 0)), .34 if i % 4 == 0 else .20, None, 0)
        if i + 1 < len(G) or full: g = G[(i + 1) % len(G)]; k.beam(mat, f(0, 0, h - .1), g(0, 0, h - .1), .32, .28, 0); k.beam(mat, f(0, 0, h * .35), g(0, 0, h * .35), .2, .2, 0)

def pot():
    """small round house under a tall stepped hat"""
    k = new('pot'); plinth(k, 11, 1.4); D = (270, 4.8, 1.4, 9.6); W = [(215, 2.4, 5.2, 8.8), (325, 2.4, 5.2, 8.8), (20, 2.4, 5.2, 8.8), (160, 2.4, 5.2, 8.8), (90, 3.2, 5.0, 9.0)]; U_ = wins(14, 1.3, 13.2, 15.4, 277)
    Rz = drum(k, 11, 10.1, 1.4, 12.0, W, open_=[D]); roll(k, 10.2, 12.2, o=.7, h=1.1); drum(k, 10.12, 9.7, 12.3, 16.8, U_, bars=0, cross=0, nz=1, sill=False); cdoor(k, rfr(11, 270, 1.4), hood=True)
    z = steproof(k, 13.0, 16.4, 9.6, 7, wall=9.6, tails=16); knob(k, 0, 0, z, 1.1); flue(k, 5.0, 4.6, 21.4, 3.6); vigas(k, 10.1, 11.0, 10, a0=18, skip=(7,)); jarset(k, 8.6, -9.4, 1); return k
def hive():
    """beehive of four clay rings, each pulled in, with a stone cap"""
    k = new('hive'); plinth(k, 11, 1.2); D = (270, 4.6, 1.2, 9.2); drum(k, 11.2, 10.4, 1.2, 10.4, [(205, 2.2, 4.8, 8.2), (335, 2.2, 4.8, 8.2), (30, 2.2, 4.8, 8.2), (150, 2.2, 4.8, 8.2)], open_=[D], mat='clayb'); roll(k, 10.5, 10.7, o=.65, h=1.3, mat='clayb'); drum(k, 9.7, 8.7, 11.1, 17.6, wins(9, 1.7, 12.9, 15.7, 270), mat='clayb'); roll(k, 8.8, 17.9, o=.6, h=1.2, mat='clayb'); drum(k, 7.8, 6.4, 18.2, 23.4, wins(7, 1.4, 19.8, 22.2, 290), mat='clayb', lit=(0,), nz=2); roll(k, 6.5, 23.6, o=.5, h=1.0, mat='clayb')
    z = steproof(k, 7.0, 23.9, 4.2, 4, kind='dome', top=.9, wall=6.0); knob(k, 0, 0, z, .9); cdoor(k, rfr(11.1, 270, 1.2), 4.6, 8, cloth='rust'); vigas(k, 9.0, 17.0, 9, a0=10, o=1.4); [k.ring('clayb', [(r0 - 1.35, zz + .1), (r0 + .6, zz - .1)], SEG, (0, 0), None, [.6, .9]) for r0, zz in ((10.4, 11.4), (8.7, 18.5))]; jarset(k, -9.6, -8.0, 2); flue(k, -4.6, 4.4, 21.0, 4.4, .8); return k
def tier():
    """broad ground floor with a roof terrace and a domed room on it"""
    k = new('tier'); plinth(k, 14, 1.4); D = (270, 5, 1.4, 9.8); W = [(a, 2.6, 5.0, 8.8) for a in (222, 318, 354, 30, 66, 114, 150, 186)]; drum(k, 14, 13.2, 1.4, 12.4, W, open_=[D]); paint(k, 13.55, 13.45, 10.3, 11.2); vigas(k, 13.2, 11.8, 16, a0=11.25, o=1.6)
    k.ring('plaster', [(13.0, 12.2), (13.9, 12.3), (13.9, 15.3), (13.6, 15.6), (12.9, 15.6), (12.7, 15.3), (12.7, 13.0)], SEG, (0, 0), None, [.7, .85, 1, 1, 1, .9, .6]); k.ring('flag', [(12.8, 13.05), (8.6, 13.1)], SEG, (0, 0), None, [.75, .7]); k.col.append(['c', 0, 0, 13.6, 12.4, 13.1]); U_ = [(270, 4.2, 13.1, 20.4)] ; drum(k, 9.4, 8.9, 13.0, 23.4, [(a, 2.0, 16.8, 20.2) for a in (222, 318, 354, 30, 66, 114, 150, 186)], open_=U_); cdoor(k, rfr(9.4, 270, 13.1), 4.2, 7.3, steps=0, lit=False)
    roll(k, 8.95, 22.4, o=.5, mat='band'); z = steproof(k, 11.6, 23.2, 7.6, 7, kind='dome', wall=8.9, tails=14); knob(k, 0, 0, z, 1.2); cdoor(k, rfr(14, 270, 1.4), 5, 8.4); shade(k, rfr(13.6, 270, 0), 11, 5.4, 11.8, 2.0, 'cloth'); jarset(k, 10.4, -10.8, 3); jarset(k, -9.6, 5.4, 4, 13.0); return k
def tall():
    """slim tower with an open lookout under a wide hat"""
    k = new('tall'); plinth(k, 9.2, 2.2, out=1.5); D = (270, 4.4, 2.2, 10.2); hs = [((270 + 100 * i) % 360, 1.6, 7.0 + 5.2 * i, 10.2 + 5.2 * i) for i in range(1, 5)] + [((90 + 100 * i) % 360, 1.6, 8.0 + 5.2 * i, 11.2 + 5.2 * i) for i in range(4)]; Rz = drum(k, 9.2, 7.6, 2.2, 32, hs, open_=[D], nz=5, lit=(2,), bars=0); [roll(k, Rz(zz), zz, o=.45, h=.9) for zz in (12.4, 22.4)]; cdoor(k, rfr(9.2, 270, 2.2), 4.4, 7.8, hood=True)
    k.ring('plaster', [(7.4, 30.8), (9.6, 32.4), (9.6, 35.6), (8.9, 35.9), (8.6, 35.6), (8.6, 33.2), (0, 33.2)], SEG, (0, 0), None, [.6, .85, 1, 1, .9, .7, .6]); n = 8; paint(k, 9.62, 9.62, 33.4, 34.4)
    for i in range(n): f = rfr(8.9, 22.5 + 45 * i, 35.4); k.box('plaster', f(0, .05, 3.6), (1.9, 1.5, 7.6), f.R, .2); k.col.append(['b', *f(0, 0, 3.6), 1.9, 1.5, 7.6, 22.5 + 45 * i + 90])
    k.ring('plaster', [(8.0, 42.6), (8.0, 41.6), (9.7, 41.6), (9.8, 43.4), (8.0, 43.6)], SEG, (0, 0), None, [.5, .55, .7, 1, .9]); k.ring('timber', [(8.1, 42.5), (0, 42.6)], SEG, (0, 0), None, [.5, .35]); k.m['timber'][-SEG:] = [(p[0][::-1], p[1][::-1], p[2][::-1]) if (p[0][1] - p[0][0]).cross(p[0][2] - p[0][0]).z > 0 else p for p in k.m['timber'][-SEG:]]
    z = steproof(k, 12.4, 43.2, 9.8, 8, wall=9.6, tails=16); knob(k, 0, 0, z, 1.1); k.col += [['c', 0, 0, 9.4, 32, 33.2], ['c', 0, 0, 9.4, 41.6, 43.4]]; k.tube('iron', [(0, 0, 42.6), (0, 0, 41.2)], .12, 6, 1, True, 1); k.ring('bronze', [(0, 41.4), (.7, 41.2), (1.2, 40.4), (1.4, 38.9), (1.75, 38.0), (1.5, 37.95), (1.1, 39.2), (0, 40.6)], 14, (0, 0), 1, [1, 1, 1, .9, 1, .7, .4, .3]); return k
def twin():
    """low drum with a cone and a slimmer, higher drum grown together"""
    k = new('twin'); a, b = (-4.8, 0), (8.4, 3.4); plinth(k, 12, 1.4, a); plinth(k, 8.2, 1.34, b); drum(k, 12, 11.2, 1.4, 15.6, [(x, 2.4, 5.0, 8.8) for x in (222, 180, 140, 100)] + [(x, 1.4, 11.8, 14.0) for x in (285, 262, 240, 217, 194, 171, 148, 125, 102)], a, open_=[(270, 4.8, 1.4, 9.6)], bars=0); cdoor(k, rfr(12, 270, 1.4, a), hood=True); z = steproof(k, 14.0, 15.4, 8.6, 6, a, wall=11.2, tails=16); knob(k, *a, z, 1.1)
    drum(k, 8.2, 7.4, 1.4, 25.6, [(x, 1.8, y, y + 3.2) for x, y in ((300, 5), (0, 5), (60, 5), (330, 12), (30, 12), (80, 12), (290, 19.6), (345, 19.6), (40, 19.6), (95, 19.6), (150, 19.6), (205, 19.6), (250, 19.6))], b, mat='clayb', nz=4); [roll(k, 8.2 - .8 * (zz - 1.4) / 24.2, zz, b, o=.45, mat='clayb') for zz in (10.2, 17.8)]; z = steproof(k, 9.8, 25.4, 6.2, 6, b, 'dome', wall=7.4, tails=12); knob(k, *b, z, 1.0); jarset(k, 4.6, -9.2, 6); vigas(k, 11.6, 10.4, 12, a, a0=15, skip=(0, 1, 11)); return k
def flat():
    """round house with a flat roof: rail all around, a water jar and a cloth on poles"""
    k = new('flat'); plinth(k, 12.8, 1.4); D = (270, 4.8, 1.4, 9.6); W = [(a, 2.6, 5.0, 8.8) for a in (218, 322, 0, 45, 90, 135, 180)]; Rz = drum(k, 12.8, 11.4, 1.4, 18.6, W + wins(12, 1.5, 13.4, 16.0, 285), open_=[D], nz=4, mat='plaster'); roll(k, Rz(11.4), 11.4, o=.55); paint(k, 11.55, 11.45, 16.6, 17.5); vigas(k, 11.6, 17.9, 14, a0=8, o=1.9); k.ring('plaster', [(11.2, 18.3), (12.3, 18.5), (12.3, 19.5), (11.9, 19.8), (11.5, 19.8), (11.3, 19.4)], SEG, (0, 0), None, [.7, .85, 1, 1, .9, .7]); k.ring('flag', [(11.6, 19.35), (0, 19.45)], SEG, (0, 0), None, [.8, .95]); balrail(k, 11.7, 19.6, n=30); k.col += [['c', 0, 0, 12.1, 18.4, 19.4]]
    tank(k, 4.2, 4.6, 19.3, .95); cdoor(k, rfr(12.8, 270, 1.4), cloth='cloth', hood=False); P = [(-8.0, -2.4), (-1.6, -7.6), (2.6, -1.2), (-3.8, 4.0)]; [k.beam('timber', (*p, 19.2), (*p, 26.8), .42, .42, .05) for p in P]; g = lambda u, v: V((*P[0], 26.4)).lerp(V((*P[1], 26.4)), u).lerp(V((*P[3], 26.4)).lerp(V((*P[2], 26.4)), u), v) - UPZ * (1.0 * 4 * u * (1 - u) * .5 + 1.0 * 4 * v * (1 - v) * .5) * min(1, 6 * min(u, 1 - u) + .3)
    for i in range(6):
        for j in range(5): q = [g(i / 6, j / 5), g((i + 1) / 6, j / 5), g((i + 1) / 6, (j + 1) / 5), g(i / 6, (j + 1) / 5)]; m = 'rust' if i % 2 else 'sail'; fq(k, m, q, UPZ, .95); fq(k, m, [p - UPZ * .07 for p in q], -UPZ, .65)
    jarset(k, 9.0, -10.4, 7); flue(k, -5.6, 7.0, 20.8, 3.4); return k
def trio():
    """three grown-together drums of different height, one long family house"""
    k = new('trio'); C = [((-7.6, -.6), 10.2, 9.4, 16.0, 'plaster', 'cone', 7.6), ((7.4, -1.6), 9.4, 8.6, 21.6, 'clayb', 'dome', 6.4), ((.4, 8.0), 9.6, 8.4, 29.0, 'plaster', 'cone', 9.4)]
    for i, (c, r0, r1, h, m, kd, rise) in enumerate(C):
        plinth(k, r0, 1.4 - .05 * i, c); A = [(a, 1.9, zz, zz + 3.2) for a, zz in {0: [(222, 5), (180, 5), (135, 5), (300, 5)], 1: [(270, 5), (312, 5), (0, 5), (45, 5), (290, 13), (330, 13), (15, 13), (235, 13)], 2: [(60, 5), (90, 5), (130, 5), (45, 13), (90, 13), (140, 13), (20, 22.2), (70, 22.2), (120, 22.2), (170, 22.2), (225, 22.2), (270, 22.2), (315, 22.2)]}[i]]
        if i == 0: A = A[:3]
        drum(k, r0, r1, 1.4, h, A, c, m, open_=[(270, 4.8, 1.4, 9.6)] if i == 0 else (), nz=3 if h < 25 else 5, seg=28); [roll(k, r0 + (r1 - r0) * (zz - 1.4) / (h - 1.4), zz, c, o=.45, mat=m) for zz in ((11.0,) if i < 2 else (11.0, 20.4))]; z = steproof(k, r1 + 2.2, h - .2, rise, 6, c, kd, wall=r1, tails=12); knob(k, *c, z, 1.0)
    cdoor(k, rfr(10.2, 270, 1.4, C[0][0]), cloth='blue'); jarset(k, 3.4, -11.6, 8); return k
def block():
    """square house cut from the rock: dark and light courses, flat roofs with deep slabs"""
    k = new('block'); w, d = 25, 21; slab(k, 'stone', w + 1.6, d + 1.6, -6, 1.4, batter=.5); storey(k, w, d, 1.4, 12.2, 'stone', {0: [(-5.4, 4.8, 0, 8.2, 'o'), (2.4, 2.2, 3.8, 3.8, 'l'), (6.4, 2.2, 3.8, 3.8, 'p'), (10.0, 2.2, 3.8, 3.8, 'p')], 1: [(x, 2.2, 3.8, 3.8, 'p') for x in (-6, -2, 2, 6)], 2: [(x, 2.2, 3.8, 3.8, 'l' if x == 2 else 'p') for x in (-8, -3, 2, 7)], 3: [(x, 2.2, 3.8, 3.8, 'p') for x in (-6, 0, 6)]}, posts=False, base=1); cdoor(k, Fr((-5.4, -d / 2, 1.4), (0, -1, 0)), hood=True)
    q = Kit('q'); [merge(k, slab(q, 'band', w + .7, d + .7, 10.6, 11.7, bev=.1, col=(.8, 1)) or q) for _ in (0,)]; k.box('stone', (0, 0, 14.2), (w + 3.4, d + 3.4, 1.3), None, .25, 1.0); k.box('plaster', (0, 0, 15.2), (w + 1.6, d + 1.6, .8), None, .15, .95); k.col += [['b', 0, 0, 4.2, w, d, 19, 0], ['b', 0, 0, 14.4, w + 3.2, d + 3.2, 2.2, 0]]
    W2, D2, c = 15, 14, (3.6, 1.6); storey(k, W2, D2, 15.4, 8.6, 'plaster', {0: [(-4, 1.8, 3.0, 3.6, 'l'), (0, 1.8, 3.0, 3.6, 'l'), (4, 1.8, 3.0, 3.6, 'p')], 1: [(-3, 1.8, 3.0, 3.6, 'p'), (3, 1.8, 3.0, 3.6, 'p')], 2: [(-3, 1.8, 3.0, 3.6, 'p'), (3, 1.8, 3.0, 3.6, 'l')], 3: [(-3, 1.8, 3.0, 3.6, 'p'), (3, 1.8, 3.0, 3.6, 'p')]}, c, posts=False); k.box('stone', (*c, 24.4), (W2 + 3, D2 + 3, 1.2), None, .25); k.box('band', (*c, 25.2), (W2 + 1.4, D2 + 1.4, .7), None, .12); k.col += [['b', *c, 19.8, W2, D2, 9, 0], ['b', *c, 24.6, W2 + 2.8, D2 + 2.8, 1.9, 0]]; tank(k, 5.8, 3.0, 25.4, .8); flue(k, -8.4, 6.0, 17.0, 4); shade(k, Fr((-7.8, -8.6, 24.0), (-1, 0, 0)), 9, 0.1, 0) if False else None; jarset(k, -9.4, -4.6, 9, 15.6); jarset(k, 9.0, -13.4, 10); return k

HOMES = dict(pot=pot, tall=tall, hive=hive, tier=tier, twin=twin, flat=flat, trio=trio, block=block)
if __name__ == '__main__': run(HOMES)
