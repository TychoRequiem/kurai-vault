"""Mist houses and towers. Narrow, tall, stone foot, plank ground floor, damp plaster above, roofs like upturned hulls."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkit import *

def box4(w, d): return ((-w / 2, -d / 2, 0, w), (w / 2, -d / 2, 90, d), (w / 2, d / 2, 180, w), (-w / 2, d / 2, 270, d))   # start corner, angle, length: front, right, back, left
def storey(k, w, d, z, h, mat, holes, c=(0, 0), posts=True, pw=.62, every=99, base=0, top=0, room=False):
    """four walls with openings. holes = {side: [(centre u from the middle, width, z above floor, height, kind)]}; kind letters: p pane, l lit, s shutters, g lattice, o open. room = walk-in: inner skin and wall colliders"""
    for i, (x, y, a, L) in enumerate(box4(w, d)):
        H = holes.get(i, []); p, dd, n = k.wall(mat, (c[0] + x, c[1] + y), a, L, z, h, [(L / 2 + u - ww / 2, L / 2 + u + ww / 2, z + b, z + b + hh) for u, ww, b, hh, _ in H], .7, room, base, top)
        if room:
            cuts = sorted((L / 2 + u - ww / 2, L / 2 + u + ww / 2, b + hh) for u, ww, b, hh, kd in H if kd == 'o'); u0 = 0
            for s0, s1, ht in cuts + [(L, L, h)]:
                if s0 - u0 > .05: q = p + dd * ((u0 + s0) / 2) - n * .35 + UPZ * (z + h / 2); k.col.append(['b', *q, s0 - u0, .7, h, a])
                if s1 > s0 and h - ht > .1: q = p + dd * ((s1 + s0) / 2) - n * .35 + UPZ * (z + (h + ht) / 2); k.col.append(['b', *q, s1 - s0, .7, h - ht, a])
                u0 = s1
        for u, ww, b, hh, kind in H:
            if kind == 'o': continue
            f = Fr(p + dd * (L / 2 + u) + UPZ * (z + b), n); wframe(k, f, ww, hh, 'l' in kind, bars=max(1, int(ww / 1.6)) if 'g' not in kind else int(ww / .55), cross=2 if 'g' not in kind else 0, shut=2 if 's' in kind else 0, dbl=room)
        if posts:
            k.beam('timber', p + n * .08 + UPZ * z, p + n * .08 + UPZ * (z + h), pw, pw, .06); m = int(L // every)
            for j in range(1, m + 1):
                q = p + dd * (L * j / (m + 1)) + n * .02
                if not any(abs(L * j / (m + 1) - L / 2 - u) < ww / 2 + .7 for u, ww, *_ in H): k.beam('timber', q + UPZ * z, q + UPZ * (z + h), pw * .8, pw * .8, 0)
def attic(k, H, rot=0, n=4):
    """solid boxes that fill the room under a hull roof"""
    for i in range(n):
        z0 = H.z + (H.rise) * i / n; z1 = H.z + H.rise * (i + 1) / n; ys = [y for y in [H.c[1] - H.W / 2 + H.W * j / 40 for j in range(41)] if H.under(H.c[0], y) > z1 - .1]
        if len(ys) < 3: break
        q = rz(rot) @ V((H.c[0], (ys[0] + ys[-1]) / 2, (z0 + z1) / 2)); k.col.append(['b', *q, H.L - .4, ys[-1] - ys[0], z1 - z0, rot])
def belt(k, w, d, z, c=(0, 0), t=.7, o=.3, mat='timber'):
    for x, y, a, L in box4(w, d): R = rz(a); m = V((c[0] + x, c[1] + y, z)) + R @ V((L / 2, -o + .3, 0)); k.box(mat, m, (L + (.94 if a % 180 == 0 else .50), .7, t - (0 if a % 180 == 0 else .04)), R, .05)
def doorway(k, f, w=4.6, h=8, lit=True, hood=True, cloth=None, lampside=1):
    """closed plank door deep in its frame, stone step, little hood"""
    k.box('board', f(0, -.42, h / 2), (w, .24, h), f.R, 0, 1.25, grain=(0, 0, 1)); [k.box('timber', f(0, -.27, h * q), (w - .1, .14, .5), f.R, 0) for q in (.14, .46, .9)]; k.box('iron', f(w * .36, -.2, h * .40), (.2, .2, .8), f.R, 0)
    if lit: k.quad('paper', [f(-w * .34, -.285, h * .53), f(w * .34, -.285, h * .53), f(w * .34, -.285, h * .84), f(-w * .34, -.285, h * .84)], [1, 1, .7, .7]); [k.box('timber', f(x * w, -.25, h * .685), (.14, .14, h * .34), f.R) for x in (-.35, -.21, -.07, .07, .21, .35)]
    for sx in (-1, 1): k.box('timber', f(sx * (w / 2 + .3), .06, h / 2), (.62, .95, h), f.R, .06)
    k.box('timber', f(0, .1, h + .33), (w + 2.0, 1.05, .68), f.R, .07); k.box('stone', f(0, 1.15, -.42), (w + 2.2, 2.3, .8), f.R, .1); k.box('stone', f(0, 2.6, -1.0), (w + 1.2, 1.4, .8), f.R, .1) if f.p.z > 1.6 else None
    if hood:
        for sx in (-1, 1): k.beam('timber', f(sx * (w / 2 + .7), .1, h + .3), f(sx * (w / 2 + .7), 2.9, h + 1.35), .34, .4, 0); k.beam('timber', f(sx * (w / 2 + .7), .3, h - 1.3), f(sx * (w / 2 + .7), 2.2, h + .95), .3, .3, 0)
        q = [f(-w / 2 - 1.6, 3.5, h + 1.3), f(w / 2 + 1.6, 3.5, h + 1.3), f(w / 2 + 1.6, .0, h + 3.0), f(-w / 2 - 1.6, .0, h + 3.0)]; u = f.n * .06 + UPZ * -.32; fq(k, 'tile', q, f.n + UPZ, 1, UPZ); b = [p + u for p in q]; fq(k, 'timber', b, -UPZ, .6); [fq(k, 'timber', [b[i], b[j], q[j], q[i]], nn, .85) for i, j, nn in ((0, 1, f.n), (1, 2, f.d), (3, 0, -f.d))]
    if cloth:
        n = 3
        for i in range(n): x = -w / 2 + w * (i + .5) / n; q = [f(x - w / n / 2 + .06, .34, h - 2.6), f(x + w / n / 2 - .06, .34, h - 2.6), f(x + w / n / 2 - .06, .36, h + .02), f(x - w / n / 2 + .06, .36, h + .02)]; fq(k, cloth, q, f.n, [.85, .85, 1, 1]); fq(k, cloth, [p - f.n * .05 for p in q], -f.n, .7)
        k.tube('timber', [f(-w / 2 - .3, .36, h + .02), f(w / 2 + .3, .36, h + .02)], .13, 6, 1, True, 1)
def porthole(k, f, r=1.5, lit=False, dep=.12, double=False):
    """round ship's window with a bolted ring; sits on the wall with its own deep collar"""
    n = 14; P = lambda q, o, b: f(q * math.cos(b), o, q * math.sin(b)); A = [2 * pi * i / n for i in range(n + 1)]
    for a, b in zip(A, A[1:]): k.poly('paper' if lit else 'pane', [f(0, dep, 0), P(r, dep, a), P(r, dep, b)], [(0, 0), (.1, 0), (.1, .1)], [1, .8, .8]); [fq(k, 'timber', [P(r0, o0, a), P(r0, o0, b), P(r1, o1, b), P(r1, o1, a)], nn(a), cc) for r0, o0, r1, o1, nn, cc in ((r, dep, r, .5, lambda a: -(f.d * math.cos(a) + UPZ * math.sin(a)), .7), (r, .5, r + .42, .5, lambda a: f.n, 1), (r + .42, .5, r + .42, -.15, lambda a: f.d * math.cos(a) + UPZ * math.sin(a), .9))]
    k.box('timber', f(0, dep + .1, 0), (r * 2, .16, .16), f.R); k.box('timber', f(0, dep + .08, 0), (.16, .16, r * 2), f.R)
def cowl(k, x, y, z, h=4.5, r=.95, turn=0):
    """chimney with a wind scoop, the shape every roof here has"""
    k.ring('stone', [(r + .35, z - 2), (r + .3, z + .6), (r, z + .8), (r * .92, z + h)], 10, (x, y), 1, [.7, .9, 1, .9]); a = math.radians(turn); d = V((math.cos(a), math.sin(a), 0)); p = V((x, y, z + h)); k.tube('iron', [p - UPZ * .5, p + UPZ * .9, p + UPZ * 1.7 + d * .5, p + UPZ * 1.95 + d * 1.7], [r * .98, r * .98, r * 1.02, r * 1.2], 10, 1, True, 1); k.disc('ember' if False else 'iron', p + UPZ * 1.95 + d * 1.72, d + UPZ * .1, r * .9, .05, 10, .35)
def balcony(k, f, w, dep=3.4, cloth=True):
    """timber balcony on brackets"""
    k.box('trim', f(0, dep / 2 - .1, -.18), (w, dep + .2, .36), f.R, .04, .9, None);
    for x in (-w / 2 + .5, 0, w / 2 - .5): k.beam('timber', f(x, -.2, -.5), f(x, dep, -.5), .42, .42, 0); k.beam('timber', f(x, .05, -3.0), f(x, dep * .8, -.62), .34, .34, 0)
    a = [f(-w / 2 + .2, 0, 0), f(-w / 2 + .2, dep - .15, 0), f(w / 2 - .2, dep - .15, 0), f(w / 2 - .2, 0, 0)]
    for p, q in zip(a, a[1:]):
        L = (q - p).length; k.beam('timber', p + UPZ * 3, q + UPZ * 3, .34, .3, .04); n = max(2, round(L / 1.3))
        for i in range(n + 1): b = p.lerp(q, i / n); big = i in (0, n); k.beam('timber', b - UPZ * (.1 if big else 0), b + UPZ * (3.25 if big else 2.9), .38 if big else .17, None, 0)
        k.beam('timber', p + UPZ * .55, q + UPZ * .55, .2, .22, 0)
def beamends(k, w, d, z, c=(0, 0), n=5, sides=(0, 2), o=.9):
    B = box4(w, d)
    for s in sides:
        x, y, a, L = B[s]; R = rz(a)
        for i in range(n): p = V((c[0] + x, c[1] + y, z)) + R @ V((.8 + (L - 1.6) * i / (n - 1), 0, 0)); q = R @ V((0, -1, 0)); k.beam('timber', p - q * .5, p + q * o, .5, .62, .04)
def mossy(k, H, n=6, mat='moss', sd=0):
    """moss cushions sitting in the roof surface"""
    r = random.Random(sd)
    for i in range(n): u, v, s = r.uniform(-.85, .85), r.uniform(.06, .8), r.choice((-1, 1)); p = H.S(u, v, s); lump(k, mat, p - UPZ * .28, r.uniform(.7, 1.7), r.uniform(.45, .8), 8, i + sd, .3)

def house_a(tile='tile', sd=1, flip=1):
    """gable to the street, jettied plaster floor, porthole, balcony over the water behind"""
    k = Kit('house_a'); k.col = []; w, d, e = 17, 27, 1.3; slab(k, 'stone', w + 1.0, d + 1.0, -8, 2.0, batter=.35); storey(k, w, d, 2.0, 9.6, 'board', {0: [(-3.4 * flip, 4.6, 0, 8, 'o'), (3.9 * flip, 5.2, 3.0, 4.2, 'lg')], 1: [(-6, 2.6, 4, 3.4, 'p'), (5, 2.6, 4, 3.4, 'p')], 3: [(-4, 2.6, 4, 3.4, 'l')], 2: [(3, 3.0, 3.6, 3.8, 'p')]}, base=1)
    doorway(k, Fr((-3.4 * flip, -d / 2, 2.0), (0, -1, 0))); W, D = w + 2 * e, d + 2 * e; z = 11.6; belt(k, w, d, z - .3); beamends(k, w, d, z + .1, n=6, sides=(0, 1, 2, 3), o=e + .35); k.box('timber', (0, 0, z + .42), (W + .1, D + .1, .5), None, .06, .85); z += .66
    storey(k, W, D, z, 9.0, 'plaster', {0: [(-4.6, 3.0, 2.6, 4.2, 'l'), (4.6, 3.0, 2.6, 4.2, 'p')], 1: [(-7, 2.8, 2.8, 4, 'ps'), (4, 2.8, 2.8, 4, 'p')], 2: [(5.2, 2.8, 2.8, 4, 'p'), (-3, 4.2, 0, 7.4, 'pg')], 3: [(-8, 2.8, 2.8, 4, 'p'), (2, 2.8, 2.8, 4, 'ls')]}, every=8, top=1); zt = z + 9.0; belt(k, W, D, zt - .3)
    H = Hull(D, W, zt, 11.0, prow=2.6, lift=2.0, eave=2.3); q = Kit('r'); H.roof(q, 'tile'); [H.gable(q, sx * D / 2, sx) for sx in (-1, 1)]; mossy(q, H, 5, sd=sd)
    for sx in (-1, 1): q.beam('timber', (sx * (D / 2 + .05), -W * .24, zt + 5.0), (sx * (D / 2 + .05), W * .24, zt + 5.0), .5, .55, 0)
    porthole(q, Fr((-D / 2, 0, zt + 2.6), (-1, 0, 0)), 1.45, True); porthole(q, Fr((D / 2, 0, zt + 2.6), (1, 0, 0)), 1.2); merge(k, q, (0, 0, 0), 90); cowl(k, W * .22, 5, zt + 8.0, 5.4, .95, 200)
    balcony(k, Fr((3 * 1, D / 2, z + .1), (0, 1, 0)), 9.5); lamp(k, -3.4 * flip + 3.3 * flip, -d / 2 - 2.4, 11.4, .9, True); k.beam('timber', (-.1 * flip, -d / 2 + .1, 11.3), (-.1 * flip, -d / 2 - 2.7, 11.3), .26, .3, 0)
    # gutter pipe into a butt
    x = -(W / 2 - .3); y = d / 2 - 2.2; k.tube('iron', [(x - .35, y, zt - .8), (x - .35, y, z), (-w / 2 - .7, y, z - 2.2), (-w / 2 - .7, y, 5.0)], .2, 6, 1, True, 1); k.ring('trim', [(0, 1.6), (1.15, 1.6), (1.35, 3.0), (1.15, 4.7), (.95, 4.7), (.95, 4.3), (0, 4.3)], 12, (-w / 2 - 1.5, y), 3, [.6, .8, 1, 1, .9, .5, .4]); [k.ring('iron', [(1.18, q), (1.33 if q > 3 else 1.27, q + .05), (1.33 if q > 3 else 1.27, q + .2), (1.18, q + .25)], 12, (-w / 2 - 1.5, y), 1) for q in (2.1, 3.7)]; k.box('stone', (-w / 2 - 1.5, y, .7), (2.6, 2.6, 2.0), None, .1)
    k.col += [['b', 0, 0, 1.5, w - .3, d - .3, 20, 0], ['b', 0, 0, z + 4.4, W - .3, D - .3, 8.8, 0]]; attic(k, H, 90); return k

def tower_a():
    """tall round house: slightly waisted shaft, seven window rings, gallery, copper brim and a garden on the crown"""
    k = Kit('tower_a'); R0, R1, H = 11.0, 9.4, 74; r = random.Random(4); k.ring('stone', [(R0 + 2.2, -8), (R0 + 1.6, 0), (R0 + 1.0, 5.6), (R0 + .95, 6.2), (R0 + .4, 6.5), (R0 - 1.2, 6.5)], 36, (0, 0), 4, [.6, .8, 1, 1, .9, .8]); holes = [(270, 4.6, 6.5, 14.5)]; W = []; Rz = lambda z: R0 + (R1 - R0) * (z - 6.5) / (H - 6.5)
    for f in range(6):
        z = 9.5 + 10.2 * f + (1.2 if f == 0 else 0); n = 9
        for i in range(n):
            a = 270 + 360 * (i + (.5 if f % 2 else 0)) / n
            if (f == 0 and i in (0, 1, n - 1)) or r.random() < .16: continue
            W.append((a % 360, 2.0, z, z + 4.0)); holes.append(W[-1])
    rwall(k, 'plaster', R0, R1, 6.5, H, holes, 36, .7, nz=8, cols=(.72, 1)); 
    for a, w, z0, z1 in W: wframe(k, rfr(Rz((z0 + z1) / 2), a, z0), w, z1 - z0, r.random() < .3, bars=1, cross=2, shut=0 if r.random() < .8 else 1)
    for f in range(6): z = 8.0 + 10.2 * (f + 1); q = Rz(z); k.ring('timber', [(q - .3, z), (q + .32, z + .06), (q + .32, z + .62), (q - .3, z + .7)], 36, (0, 0), 6, [.7, 1, 1, .9])
    f = rfr(R0, 270, 6.5); doorway(k, f, 4.6, 8)
    for i in range(6): zz = 6.5 - 1.05 * (i + 1); k.box('stone', (0, -R0 - 3.0 - 1.15 * i, zz / 2 - 1.2), (8.2 + .5 * i, 1.5, zz + 2.4 + .22), None, .08, .85 + .1 * (i % 2))
    # gallery under the brim
    zg = H - 11.5; R = Rz(zg); k.ring('trim', [(R - .3, zg - .1), (R + 3.4, zg - .1), (R + 3.4, zg + .4), (R - .3, zg + .4)], 36, (0, 0), 8, [.5, .7, 1, 1]); m = 18
    for i in range(m):
        g = rfr(R, 360 * i / m, zg); k.beam('timber', g(0, -.3, -.35), g(0, 3.3, -.35), .42, .5, 0); k.beam('timber', g(0, .0, -3.2), g(0, 2.7, -.5), .32, .32, 0); k.beam('timber', g(0, 3.1, .3), g(0, 3.1, 3.6), .36, .36, 0)
        g2 = rfr(R, 360 * (i + 1) / m, zg); k.beam('timber', g(0, 3.1, 3.4), g2(0, 3.1, 3.4), .3, .34, 0); k.beam('timber', g(0, 3.1, 1.0), g2(0, 3.1, 1.0), .2, .2, 0); [k.beam('timber', g(0, 3.1, 1.0).lerp(g2(0, 3.1, 1.0), q), g(0, 3.1, 3.4).lerp(g2(0, 3.1, 3.4), q), .15, None, 0) for q in (.33, .67)]
    # crown: brim, stone rim, garden
    ribroof(k, [(R1 + 4.6, H - .6), (R1 + 3.0, H + .5), (R1 + 1.5, H + 2.4), (R1 + .7, H + 4.6)], 36, ribs=12, tails=18); k.ring('stone', [(R1 + .2, H + 4.3), (R1 + 1.0, H + 4.5), (R1 + 1.0, H + 6.2), (R1 + .7, H + 6.5), (R1 - .3, H + 6.5), (R1 - .6, H + 6.1), (R1 - .6, H + 5.4)], 36, (0, 0), 3, [.6, .8, 1, 1, 1, .9, .5]); lump(k, 'moss', (0, 0, H + 5.6), R1 - .5, 2.6, 18, 3, 1.0)
    k.at = dict(crown=[0, 0, H + 7.6], ivy=[[R1 + .9, H + 6.2]]); k.col = [['c', 0, 0, R0 - .2, -6, H + 4], ['c', 0, 0, R1 - .4, H, H + 6.4]]; return k

def awning(k, f, w, dep=5.0, h=10.2, drop=2.0, mat='tileb', posts=True, gz=0):
    """lean-to roof along a wall, on posts that stand on the ground (gz = ground height under the front)"""
    a, b, c, e = f(-w / 2, dep, h - drop), f(w / 2, dep, h - drop), f(w / 2, -.1, h), f(-w / 2, -.1, h); u = V((0, 0, -.36)); n = (b - a).cross(e - a).normalized(); n = n if n.z > 0 else -n
    fq(k, mat, [a, b, c, e], n, [.92, .92, .85, .85], c - b); fq(k, 'timber', [p + u for p in (a, b, c, e)], -n, .6); [fq(k, 'timber', [p + u, q + u, q, p], nn, .85) for p, q, nn in ((a, b, f.n), (b, c, f.d), (e, a, -f.d))]
    m = max(2, int(w // 2.6))
    for i in range(m + 1): x = -w / 2 + .4 + (w - .8) * i / m; k.beam('timber', f(x, 0, h - .62), f(x, dep - .3, h - drop - .50), .3, .42, 0, .8)
    k.beam('timber', f(-w / 2 + .1, dep - .8, h - drop - .62), f(w / 2 - .1, dep - .8, h - drop - .62), .5, .5, .05)
    if posts:
        for i in range(p_ := max(2, round(w / 9) + 1)):
            x = -w / 2 + .9 + (w - 1.8) * i / (p_ - 1); t = f(x, dep - .8, h - drop - .8); g = V((t.x, t.y, gz)); k.beam('timber', g + UPZ * .3, t, .6, .6, .07); k.box('stone', g + UPZ * .1, (1.2, 1.2, 1.0), f.R, .12)
def finial(k, x, y, z, s=1.0): k.ring('bronze', [(.55 * s, z), (.35 * s, z + .5 * s), (.8 * s, z + 1.1 * s), (.8 * s, z + 1.5 * s), (.3 * s, z + 2.0 * s), (.16 * s, z + 3.6 * s), (0, z + 4.4 * s)], 10, (x, y), 1)

def house_b():
    """slim three-storey house: stone ground floor, two leaning plaster floors, eaves to the street, outside stair"""
    k = Kit('house_b'); k.col = []; w, d = 15, 20; slab(k, 'stone', w + 1.2, d + 1.2, -8, 1.4, batter=.35); storey(k, w, d, 1.4, 10.2, 'stone', {0: [(-2.6, 4.8, 0, 8.2, 'o'), (4.2, 2.2, 3.4, 3.6, 'l')], 1: [(3, 2.2, 4, 3.4, 'p')], 2: [(-3, 2.4, 4, 3.4, 'p')], 3: [(5, 2.2, 4, 3.4, 'p')]}, posts=False, base=1); doorway(k, Fr((-2.6, -d / 2, 1.4), (0, -1, 0)), 4.8, 8.2); z = 11.6
    for i, e in ((1, .9), (2, 1.8)):
        W, D = w + 2 * e, d + 2 * e; belt(k, W, D, z - .1); beamends(k, w + 2 * (e - .9), d + 2 * (e - .9), z - .1, n=5, sides=(0, 1, 2, 3), o=1.3); k.box('timber', (0, 0, z + .25), (W, D, .3), None, 0, .8); z += .3
        storey(k, W, D, z, 8.6, 'plaster', {0: [(-3.6, 3.0, 2.4, 4.0, 'l' if i == 1 else 'p'), (3.8, 3.0, 2.4, 4.0, 'ps' if i == 1 else 'l')], 1: [(-5, 2.6, 2.6, 3.8, 'p')] + ([(4, 4.0, 0, 7.4, 'pg')] if i == 1 else [(4, 2.6, 2.6, 3.8, 'l')]), 2: [(0, 5.4, 2.4, 4.0, 'pg')], 3: [(-4, 2.6, 2.6, 3.8, 'p'), (5, 2.6, 2.6, 3.8, 'ps')]}, every=9, top=1); k.col.append(['b', 0, 0, z + 4.3, W - .3, D - .3, 8.6, 0]); z += 8.6
    belt(k, W, D, z - .3); H = Hull(W, D, z, 8.6, prow=1.8, lift=1.5, eave=2.3); H.roof(k, 'tileb'); [H.gable(k, s * W / 2, s) for s in (-1, 1)]; [porthole(k, Fr((s * W / 2, 0, z + 2.6), (s, 0, 0)), 1.15, s > 0) for s in (-1, 1)]; mossy(k, H, 4, sd=7); cowl(k, -4.5, 3.4, z + 7.0, 4.6, .9, 30); attic(k, H)
    x = w / 2 + 1.9; n = 11; y1 = 4.0 + 2.2   # stair on the right side up to the first floor door
    for i in range(n): zz = 11.9 * (i + 1) / (n + 1); y = -d / 2 + .4 + 1.12 * i; k.box('trim', (x + 1.0, y, zz), (3.4, 1.3, .3), None, .04, .9); k.col.append(['b', x + 1.0, y, zz - .5, 3.4, 1.3, 1.3, 0])
    ye = -d / 2 + .4 + 1.12 * n + 1.6; k.box('trim', (x + 1.0, ye, 11.75), (3.6, 4.6, .36), None, .04); k.col.append(['b', x + 1.0, ye, 11.6, 3.6, 4.6, .66, 0]); s0, s1 = V((0, -d / 2 - .4, .6)), V((0, -d / 2 + .4 + 1.12 * n - .4, 11.3))
    for sx in (x - .7, x + 2.7): k.beam('timber', s0 + V((sx, 0, -.6)), s1 + V((sx, 0, 0)), .4, 1.0, .04); k.beam('timber', (sx, ye + 2.0, -.5), (sx, ye + 2.0, 11.6), .5, .5, .05); k.beam('timber', (sx, ye - 1.9, -.5), (sx, ye - 1.9, 11.6), .5, .5, .05)
    for a, b in (((x + 2.7, s0.y + .3, 3.6), (x + 2.7, s1.y, 14.6)), ((x + 2.7, s1.y, 14.6), (x + 2.7, ye + 2.1, 14.6)), ((x + 2.7, ye + 2.1, 14.6), (x - .7, ye + 2.1, 14.6))): k.beam('timber', a, b, .32, .32, .04)
    for y, z0, z1 in ((s0.y + .4, .2, 3.7), (-d / 2 + 5, 5.0, 8.4), (s1.y, 11.2, 14.7), (ye + 2.1, 11.6, 14.8)): k.beam('timber', (x + 2.7, y, z0), (x + 2.7, y, z1), .34, .34, 0)
    k.beam('timber', (x - .7, ye + 2.1, 11.6), (x - .7, ye + 2.1, 14.8), .34, .34, 0); k.col.append(['b', 0, 0, 1.8, w - .3, d - .3, 19.6, 0]); return k

def house_c():
    """shop house: shuttered front behind a shingle awning, long lattice window above"""
    k = Kit('house_c'); k.col = []; w, d = 24, 21; slab(k, 'stone', w + 1.2, d + 1.2, -8, 1.6, batter=.3); storey(k, w, d, 1.6, 11, 'board', {0: [(-7.4, 4.6, 0, 8, 'o'), (3.6, 13, 2.8, 5.0, 'o')], 1: [(0, 2.8, 4, 3.6, 'p')], 2: [(-6, 2.8, 4, 3.6, 'p'), (6, 2.8, 4, 3.6, 'l')], 3: [(3, 2.8, 4, 3.6, 'p')]}, base=1); doorway(k, Fr((-7.4, -d / 2, 1.6), (0, -1, 0)), 4.6, 8, hood=False)
    f = Fr((3.6, -d / 2, 4.4), (0, -1, 0)); k.box('trim', f(0, .5, -.18), (13.8, 2.6, .4), f.R, .06)   # counter with goods, shutters behind
    for i in range(5): k.box('board', f(-5.2 + 2.6 * i, -.42, 2.5), (2.5, .2, 5.0), f.R, .04, 1.1 + .1 * (i % 2), grain=(0, 0, 1))
    for i in range(6): k.box('timber', f(-6.5 + 2.6 * i, -.2, 2.5), (.24, .3, 5.0), f.R, 0)
    k.box('timber', f(0, .05, 5.2), (14, .7, .5), f.R, .05)
    for i, x in enumerate((-5.2, -2.2, .9, 4.4)): k.ring(('stone', 'trim', 'stone', 'trim')[i], [(0, 4.4), (.7, 4.4), (1.0, 5.1), (.95, 5.9), (.5, 6.4), (.62, 6.7), (.45, 6.7), (.4, 6.3), (0, 6.2)], 12, (3.6 + x, -d / 2 - .9), 1, [.5, .6, .9, 1, .9, 1, .8, .5, .4])
    awning(k, Fr((0, -d / 2, 1.0), (0, -1, 0)), w + 1.4, 5.6, 11.6, 2.6, 'tileb'); z = 12.6; belt(k, w, d, z - .1); z += .2
    storey(k, w, d, z, 8.4, 'plaster', {0: [(0, 16, 2.4, 4.2, 'lg')], 1: [(-5, 2.8, 2.6, 3.8, 'p'), (5, 2.8, 2.6, 3.8, 'ps')], 2: [(-7, 2.8, 2.6, 3.8, 'l'), (0, 2.8, 2.6, 3.8, 'p'), (7, 2.8, 2.6, 3.8, 'p')], 3: [(0, 2.8, 2.6, 3.8, 'ps')]}, every=7, top=1); z += 8.4; belt(k, w, d, z - .3); H = Hull(w, d, z, 9.4, prow=2.2, lift=1.7, eave=2.5); H.roof(k, 'tileb'); [H.gable(k, s * w / 2, s) for s in (-1, 1)]; [porthole(k, Fr((s * w / 2, 0, z + 2.8), (s, 0, 0)), 1.3, s < 0) for s in (-1, 1)]; mossy(k, H, 5, sd=3); cowl(k, 7, 4, z + 7, 5, 1, 150); attic(k, H); k.col += [['b', 0, 0, 2.3, w - .3, d - .3, 20.6, 0], ['b', 0, 0, z - 4.2, w - .3, d - .3, 8.4, 0]]
    for x in (-10.6, 11.2): lamp(k, x, -d / 2 - 4.6, 9.1, .9, True)
    return k

def house_d():
    """round house: stone drum, plaster drum, flared copper hat with a lantern room"""
    k = Kit('house_d'); R = 12.0; k.ring('stone', [(R + 1.6, -8), (R + 1.0, 0), (R + .6, 1.4), (R + .1, 1.8), (R - 1, 1.8)], 36, (0, 0), 4, [.6, .8, 1, 1, .8]); r = random.Random(8); H1 = [(270, 4.8, 1.8, 10.0)] + [(a, 2.2, 5.6, 9.2) for a in (215, 325, 20, 70, 110, 160)]; rwall(k, 'stone', R, R - .3, 1.8, 12.4, H1, 36, .7, cols=(.7, 1)); [wframe(k, rfr(R - .15, a, z0), w, z1 - z0, i % 3 == 0) for i, (a, w, z0, z1) in enumerate(H1[1:])]; doorway(k, rfr(R, 270, 1.8), 4.8, 8.2)
    k.ring('timber', [(R - 1.2, 12.0), (R + 1.3, 12.0), (R + 1.3, 12.9), (R - 1.2, 12.9)], 36, (0, 0), 8, [.6, .8, 1, .9]); [k.beam('timber', rfr(R - .3, 360 * i / 20, 11.7)(0, -.6, 0), rfr(R - .3, 360 * i / 20, 11.7)(0, 1.9, 0), .5, .6, .04) for i in range(20)]
    R2 = R + .9; H2 = [(270 + 360 * i / 11, 2.6, 15.4, 19.6) for i in range(11)]; H2 = [(a % 360, *q) for a, *q in H2]; rwall(k, 'plaster', R2, R2 - .2, 12.9, 22.6, H2, 44, .7, cols=(.75, 1)); [wframe(k, rfr(R2 - .1, a, z0), w, z1 - z0, i % 4 == 1, shut=0 if i % 3 else 1) for i, (a, w, z0, z1) in enumerate(H2)]; [k.beam('timber', rfr(R2, 270 + 360 * (i + .5) / 11, 12.9)(0, .05, 0), rfr(R2 - .2, 270 + 360 * (i + .5) / 11, 22.6)(0, .05, 0), .6, .5, 0) for i in range(11)]
    z = 22.4; ribroof(k, [(R2 + 3.6, z - .9), (R2 + 1.6, z + .4), (R2 - 2.6, z + 3.6), (R2 - 6.4, z + 7.8), (4.6, z + 10.4)], 36, ribs=11, tails=22); H3 = [(270 + 360 * i / 6, 1.8, z + 11.4, z + 14.0) for i in range(6)]; H3 = [(a % 360, *q) for a, *q in H3]; rwall(k, 'board', 4.4, 4.4, z + 10.0, z + 14.8, H3, 18, .5, nz=2); [wframe(k, rfr(4.4, a, z0), w, z1 - z0, True, dep=.4, cross=1) for a, w, z0, z1 in H3]; ribroof(k, [(6.6, z + 14.4), (5.0, z + 15.2), (2.4, z + 17.6), (.4, z + 20.6)], 18, ribs=6); finial(k, 0, 0, z + 20.2, .8)
    k.col = [['c', 0, 0, R - .2, -6, 12.6], ['c', 0, 0, R2 - .3, 12.6, z + 1], ['c', 0, 0, R2 - 3.2, z + 1, z + 4], ['c', 0, 0, 5.6, z + 4, z + 9], ['c', 0, 0, 4.2, z + 9, z + 16]]; return k

def dormer(k, x, y, z, w=5, dep=6, rot=0, lit=True, mat='tile'):
    """small gabled window house that runs back into the roof"""
    q = Kit('dm'); q.col = []; h = 4.8
    for sx in (-1, 1): fq(q, 'plaster', [(sx * w / 2, 0, -3), (sx * w / 2, dep, -3), (sx * w / 2, dep, h), (sx * w / 2, 0, h)], (sx, 0, 0), .9)
    q.wall('plaster', (-w / 2, 0), 0, w, -3, h + 3, [(w / 2 - 1.3, w / 2 + 1.3, .9, 4.2)], .7, False, 0, 0); f = Fr((0, 0, .9), (0, -1, 0)); wframe(q, f, 2.6, 3.3, lit)
    H = Hull(dep, w, h, 2.8, eave=1.0, over=1.2, prow=.7, lift=.5, lifte=.2); p = Kit('r'); H.c = (-dep / 2, 0); H.roof(p, mat, 3, 3, tail=False); H.gable(p, 0, 1, n=4); merge(q, p, (0, 0, 0), -90); merge(k, q, (x, y, z), rot)
def house_e():
    """tall steep house, half of it roof, with four dormers"""
    k = Kit('house_e'); k.col = []; w, d = 30, 20; slab(k, 'stone', w + 1.2, d + 1.2, -8, 2.0, batter=.35); storey(k, w, d, 2.0, 11.5, 'plaster', {0: [(-8, 4.8, 0, 8.2, 'o'), (-1, 3, 3, 4.4, 'l'), (5, 3, 3, 4.4, 'p'), (11, 3, 3, 4.4, 'ps')], 1: [(-5, 3, 3, 4.4, 'p'), (4, 3, 3, 4.4, 'l')], 2: [(-10, 3, 3, 4.4, 'p'), (-3, 3, 3, 4.4, 'p'), (8, 5, 3, 4.4, 'lg')], 3: [(0, 3, 3, 4.4, 'p')]}, every=6, base=1, top=1); doorway(k, Fr((-8, -d / 2, 2.0), (0, -1, 0)), 4.8, 8.2); z = 13.5; belt(k, w, d, z - .3)
    H = Hull(w, d, z, 18.5, prow=2.4, lift=1.8, eave=2.6, curve=1.5); H.roof(k, 'tile', 8, 6); [H.gable(k, s * w / 2, s, n=12) for s in (-1, 1)]
    for s in (-1, 1): [k.beam('timber', (s * (w / 2 + .05), -y, z + q), (s * (w / 2 + .05), y, z + q), .5, .55, 0) for q, y in ((5.6, 5.0), (11.2, 2.4))]; f = Fr((s * w / 2, 0, z + 1.6), (s, 0, 0)); porthole(k, Fr((s * w / 2, 0, z + 8.2), (s, 0, 0)), 1.2, s < 0); [porthole(k, Fr((s * w / 2, y, z + 3.0), (s, 0, 0)), 1.1, y > 0) for y in (-3.6, 3.6)]
    for x in (-7.5, 7.5): dormer(k, x, -8.1, z + 2.4, 5, 6.6, 0, x < 0); dormer(k, x, 8.1, z + 2.4, 5, 6.6, 180, x > 0)
    mossy(k, H, 6, sd=12); cowl(k, 0, 3.2, z + 13, 7, 1.1, 90); attic(k, H, 0, 6); k.col.append(['b', 0, 0, 3.75, w - .3, d - .3, 19.5, 0]); return k

def house_f():
    """two joined houses of unequal height around a small yard corner"""
    k = Kit('house_f'); k.col = []; q = Kit('a'); q.col = []; w, d = 18, 18; slab(k, 'stone', 31, 19, -8, 1.8, (0, 0), .3); c1, c2 = (-6.2, 0), (9.08, 1.6)
    storey(k, w, d, 1.8, 10, 'stone', {0: [(3.4, 4.8, 0, 8.2, 'o'), (-4, 2.4, 3.4, 3.8, 'l')], 3: [(0, 2.4, 3.4, 3.8, 'p')], 2: [(-3, 2.4, 3.4, 3.8, 'p')]}, c1, posts=False, base=1); doorway(k, Fr((c1[0] + 3.4, -d / 2, 1.8), (0, -1, 0)), 4.8, 8.2); belt(k, w, d, 11.8, c1); beamends(k, w, d, 11.7, c1, 5, (0, 3)); storey(k, w, d, 12.0, 8.8, 'plaster', {0: [(-4, 3, 2.6, 4, 'p'), (4, 3, 2.6, 4, 'l')], 1: [(-4, 2.4, 3.6, 3, 'p')], 2: [(-4, 3, 2.6, 4, 'ps'), (4, 3, 2.6, 4, 'p')], 3: [(-4, 3, 2.6, 4, 'l'), (4, 3, 2.6, 4, 'p')]}, c1, every=8, top=1); H = Hull(w, d, 20.8, 8.4, prow=1.8, lift=1.5, eave=2.2, c=c1); H.roof(k, 'tileb'); [H.gable(k, c1[0] + s * w / 2, s) for s in (-1, 1)]; belt(k, w, d, 20.5, c1); porthole(k, Fr((c1[0] - w / 2, 0, 23.6), (-1, 0, 0)), 1.2, True); mossy(k, H, 4, sd=21)
    w2, d2 = 13.2, 14.6; storey(k, w2, d2, 1.8, 10.4, 'board', {0: [(0, 6.4, 2.8, 4.4, 'lg')], 1: [(-3, 2.6, 3.4, 3.6, 'p'), (4, 2.6, 3.4, 3.6, 'l')], 2: [(2, 2.6, 3.4, 3.6, 'p')]}, c2, base=1); H2 = Hull(w2 + 3, d2, 12.2, 6.6, prow=1.6, lift=1.2, eave=2.0, c=(c2[0] - 1.5, c2[1])); H2.roof(k, 'tileb', 5); H2.gable(k, c2[0] + w2 / 2, 1); belt(k, w2, d2, 11.9, c2); porthole(k, Fr((c2[0] + w2 / 2, c2[1], 14.4), (1, 0, 0)), 1.0); cowl(k, 11, 4.6, 16, 4.6, .85, 0)
    k.col += [['b', *c1, 6.4, w - .3, d - .3, 28.8, 0], ['b', *c2, 2.1, w2 - .3, d2 - .3, 20.2, 0]]; attic(k, H); attic(k, H2); return k

def ware():
    """long net store: plank walls on a stone foot, wide doors at the gable, hoist beam, ridge vent"""
    k = Kit('ware'); k.col = []; w, d = 38, 22; slab(k, 'stone', w + 1.2, d + 1.2, -8, 2.4, batter=.4); storey(k, w, d, 2.4, 13, 'board', {0: [(x, 2.6, 7.4, 3, 'p' if x else 'l') for x in (-12, -4, 4, 12)], 2: [(x, 2.6, 7.4, 3, 'p') for x in (-12, -4, 4, 12)], 1: [(0, 9, 0, 10, 'o')], 3: [(0, 2.8, 5, 4, 'p')]}, every=6, base=1)
    f = Fr((w / 2, 0, 2.4), (1, 0, 0)); [k.box('trim', f(s * 2.25, -.4, 5), (4.4, .26, 10), f.R, .04, .85, grain=(0, 0, 1)) for s in (-1, 1)]
    for s in (-1, 1): [k.box('timber', f(s * 2.25, -.2, q), (4.2, .2, .55), f.R, 0) for q in (1.2, 8.8)]; k.beam('timber', f(s * 2.25 - 1.8, -.22, 1.5), f(s * 2.25 + 1.8, -.22, 8.5), .4, .2, 0)
    k.box('timber', f(0, .1, 10.4), (11.4, 1, .8), f.R, .08); [k.box('timber', f(s * 4.8, .08, 5), (.7, .9, 10), f.R, .06) for s in (-1, 1)]; k.box('stone', f(0, 2.0, -1.5), (11, 4, 2.0), f.R, .15); k.box('stone', f(0, 4.4, -2.2), (10, 1.8, 1.8), f.R, .15)
    z = 15.4; belt(k, w, d, z - .3); H = Hull(w, d, z, 10.5, prow=3.0, lift=2.4, eave=2.6); H.roof(k, 'tileb', 8); [H.gable(k, s * w / 2, s, 'board') for s in (-1, 1)]; mossy(k, H, 7, sd=5); a = V((w / 2 - 1, 0, z + 6.6)); b = V((w / 2 + 6.2, 0, z + 6.6)); k.beam('timber', a, b, .8, .9, .08); k.beam('timber', (w / 2 - .1, 0, z + 2.6), (w / 2 + 4.4, 0, z + 6.3), .5, .5, .05); k.disc('trim', b - V((1.0, 0, .9)), (0, 1, 0), .7, .4, 12); p = b - V((1.7, 0, .9)); rope(k, p, V((w / 2 + .42, 6.2, 12.9)), .4); k.box('timber', (w / 2 + .22, 6.2, 12.9), (.5, 1.5, .5), None, .04); k.box('board', (w / 2 + .1, 0, z + 2.4), (.4, 4.6, 5.2), None, .05, 1.2, (0, 0, 1)); [k.box('timber', (w / 2 + .28, 0, z + q), (.3, 5.2, .4), None, .03) for q in (-.2, 5.0)]
    attic(k, H); k.col.append(['b', 0, 0, 4.7, w - .3, d - .3, 21.4, 0]); return k

def tower_b():
    """slim watch tower: stone lower half, open belfry with a bronze bell under a copper hat"""
    k = Kit('tower_b'); r = random.Random(5); k.ring('stone', [(9.6, -8), (8.8, 0), (8.0, 4.4), (7.5, 5), (6.6, 5)], 30, (0, 0), 3, [.6, .8, 1, 1, .8]); hs = [(270, 4.4, 5, 12.6)] + [((270 + 72 * i + 36 * j) % 360, 1.7, 17 + 9 * j, 20.4 + 9 * j) for j in range(2) for i in range(5)]; rwall(k, 'stone', 7.4, 6.6, 5, 32, hs, 30, .7, nz=4, cols=(.75, 1)); Rz = lambda z: 7.4 - .8 * (z - 5) / 27; [wframe(k, rfr(Rz(z0 + 1.7), a, z0), w, z1 - z0, r.random() < .4) for a, w, z0, z1 in hs[1:]]; doorway(k, rfr(7.4, 270, 5), 4.4, 7.6)
    for i in range(4): zz = 5 - 1.1 * (i + 1); k.box('stone', (0, -10.2 - 1.15 * i, zz / 2 - 1.2), (7.6 + .4 * i, 1.5, zz + 2.6), None, .08, .85 + .1 * (i % 2))
    k.ring('timber', [(6.0, 31.8), (8.2, 31.8), (8.2, 32.8), (6.0, 32.8)], 30, (0, 0), 6, [.6, .8, 1, .9]); [k.beam('timber', rfr(6.6, 24 * i, 31.4)(0, -.4, 0), rfr(6.6, 24 * i, 31.4)(0, 2.0, 0), .45, .6, .04) for i in range(15)]; hs = [((270 + 60 * i) % 360, 2.0, 36, 40) for i in range(6)]; rwall(k, 'plaster', 7.5, 7.3, 32.8, 44, hs, 30, .7, cols=(.75, 1)); [wframe(k, rfr(7.4, a, z0), w, z1 - z0, i % 3 == 0) for i, (a, w, z0, z1) in enumerate(hs)]
    k.ring('trim', [(0, 43.9), (9.4, 43.9), (9.4, 44.5), (0, 44.5)], 30, (0, 0), 6, [.6, .8, 1, .95]); n = 8
    for i in range(n):
        f, g = rfr(8.6, 360 * i / n, 44.4), rfr(8.6, 360 * (i + 1) / n, 44.4); k.beam('timber', f(0, 0, 0), f(0, 0, 10.4), .7, .7, .08); [k.beam('timber', f(0, 0, h), g(0, 0, h), .3, .34, 0) for h in (1.0, 3.2, 9.6)]; [k.beam('timber', f(0, 0, 1).lerp(g(0, 0, 1), q), f(0, 0, 3.2).lerp(g(0, 0, 3.2), q), .16, None, 0) for q in (.2, .4, .6, .8)]
    ribroof(k, [(12.4, 53.6), (10.4, 54.6), (6.6, 57.4), (3.2, 61.4), (.5, 66)], 30, ribs=8, tails=16); finial(k, 0, 0, 65.6, 1.0); k.beam('timber', (-8.6, 0, 53.4), (8.6, 0, 53.4), .8, .9, .08); k.tube('iron', [(0, 0, 53.2), (0, 0, 51.6)], .14, 6, 1, True, 1); k.ring('bronze', [(0, 51.9), (.9, 51.7), (1.5, 50.8), (1.7, 49), (2.1, 47.9), (1.9, 47.8), (1.4, 49.2), (0, 50.9)], 16, (0, 0), 1, [1, 1, 1, .9, 1, .8, .4, .3])
    k.col = [['c', 0, 0, 7.2, -6, 5], ['c', 0, 0, 6.5, 5, 32], ['c', 0, 0, 7.2, 32, 44.4], ['c', 0, 0, 7, 55, 58]]; return k

KIT = dict(house_a=house_a, tower_a=tower_a, house_b=house_b, house_c=house_c, house_d=house_d, house_e=house_e, house_f=house_f, ware=ware, tower_b=tower_b)
if __name__ == '__main__': run(KIT)
