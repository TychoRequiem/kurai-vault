"""Sand village kit, fifth file (2026-12-22): closed rock bodies (bridges, lived-in crags, far mesas), canyon gate, caravan camp.
heavy.ps1 blender sand5.py <log> prev <name> [camZ lookZ] <names> | export <file> <names>.   All rock bodies are watertight and reach 14 studs into the ground."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sand, sand2
from sand2 import *
TILE['strata'] = 64
def cl(a, b, x): return min(b, max(a, x))
def ss(a, b, x): t = cl(0, 1, (x - a) / (b - a)); return t * t * (3 - 2 * t)
def n3(x, y, z=0): return NZ.noise(V((x, y, z)))

# ---------- closed rock bodies
def body(k, P, seg, zs, R, tone=None, cap=4.0, sd=0, mat='strata'):
    """closed body from rings P(angle, z); level beds, true texture length round the body"""
    T = TILE[mat]; G = [[P(2 * pi * i / seg, z) for z in zs] for i in range(seg)]; M = len(zs); ln = [0]
    for i in range(seg): ln.append(ln[-1] + sum((G[(i + 1) % seg][j] - G[i][j]).length for j in range(1, M, 2)) / len(range(1, M, 2)))
    W = max(1, round(ln[-1] / T)); u = [q / ln[-1] * W for q in ln]; d = lambda q: math.hypot(q.x, q.y); vv = [z / T * 1.06 for z in zs]
    def tn(i, j):
        q = G[i % seg][j]; a = d(G[(i - 2) % seg][j]) + d(G[(i + 2) % seg][j]); c = cl(.66, 1.03, .97 + (d(q) - a / 2) * .06); c *= .95 + .10 * n3(i * .3 + sd, zs[j] * .02); return c * (tone(zs[j]) if tone else 1) * (.86 if zs[j] < 1 else 1)
    C = [[tn(i, j) for j in range(M)] for i in range(seg)]
    for i in range(seg):
        I = (i + 1) % seg
        for j in range(M - 1): k.poly(mat, [G[i][j], G[I][j], G[I][j + 1], G[i][j + 1]], [(u[i], vv[j]), (u[i + 1], vv[j]), (u[i + 1], vv[j + 1]), (u[i], vv[j + 1])], [C[i][j], C[I][j], C[I][j + 1], C[i][j + 1]])
    c = sum((g[-1] for g in G), V((0, 0, 0))) / seg; ts = [0, .12, .34, .62, 1]
    def Q(i, t): p = G[i % seg][-1]; q = p.lerp(c, t); q.z = p.z * (1 - ss(0, 1, t)) + (c.z + cap) * ss(0, 1, t) + (1.6 * n3(q.x * .09, q.y * .09, sd) if 0 < t < 1 else 0); return q
    for i in range(seg):
        for a, b in zip(ts, ts[1:]): q = [Q(i, a), Q(i + 1, a), Q(i + 1, b), Q(i, b)] if b < 1 else [Q(i, a), Q(i + 1, a), Q(0, 1)]; k.poly(mat, q, [(p.x / T, p.y / T) for p in q], 1)
    b = sum((g[0] for g in G), V((0, 0, 0))) / seg
    for i in range(seg): q = [G[(i + 1) % seg][0], G[i][0], b]; k.poly(mat, q, [(p.x / T, p.y / T) for p in q], .6)
    return G
def flute(a, z, sd, am=1.0):
    c, s = math.cos(a), math.sin(a); cv = abs(n3(c * 2.1 + sd, s * 2.1, z / 150)); return am * (4.5 * n3(c * 1.5 + sd * 2, s * 1.5, z / 90) + 2.0 * n3(c * 5 + sd, s * 5, z / 26) + .9 * n3(c * 12, s * 12 + sd, z / 9) - 4.2 * math.exp(-(cv / .05) ** 2))
def crag(name, sd, rx, ry, h, prof, lean=(0, 0), seg=64):
    """wind-carved rock: undercut foot, belly, neck and cap; returns kit and surface function"""
    k = Kit(name); zs = sorted({-14, -4, 0, 2.5, 5, 8, 11, 14, 18, 22, 27, 32, 37, 42, 47, 52, 57, 62, 67, 72, 77, 82, 87} | {h}); zs = [z for z in zs if z <= h]
    def pr(z):
        for (z0, r0), (z1, r1) in zip(prof, prof[1:]):
            if z <= z1: return r0 + (r1 - r0) * ss(z0, z1, z)
        return prof[-1][1]
    def P(a, z):
        c, s = math.cos(a), math.sin(a); e = (abs(c) ** 2.4 + abs(s) ** 2.4) ** (-1 / 2.4); q = pr(z); t = max(0, z) / h; led = .9 * math.sin(z * .55 + 2 * n3(c * 1.5, s * 1.5, sd)) * ss(4, 14, z); o = flute(a, z, sd) + led
        return V((c * (rx * e * q + o) + lean[0] * t * t, s * (ry * e * q + o) + lean[1] * t * t, z + (1.4 * n3(c * 2, s * 2, z * .05 + sd) if z > 2 else 0)))
    body(k, P, seg, zs, (rx + ry) / 2, lambda z: 1, 4.5, sd); k.P = P; k.cyl = []; k.bx = []; return k
def onrock(k, deg, z, out=0):
    """frame standing upright on the rock face at an angle (deg) and height"""
    a = math.radians(deg); p, q = k.P(a, z), k.P(a, z + 4); l, r = k.P(a - .12, z + 3), k.P(a + .12, z + 3); d = r - l; n = V((d.y, -d.x, 0)).normalized(); n = n if n.x * math.cos(a) + n.y * math.sin(a) > 0 else -n; p = V((p.x, p.y, z)) + n * out; return Fr(p, n)
def cutfront(k, f, w, h, door=None, wins=(), beams=0, cloth=None, cap=True, lamp_=True):
    """clay house front built into rock: thick slab, coping, own door and deep windows. f = frame at its foot on the rock"""
    k.box('adobe', f(0, -2.6, h / 2 - 1), (w, 7.2, h + 2), f.R, .7); s = Fr(f(0, 1.0, 0), f.n)
    if cap: k.box('adobe', f(0, -2.4, h + .5), (w + 1.1, 7.8, 1.3), f.R, .45, .97)
    if door is not None: portal(k, Fr(s(door, 0, 0), f.n), 4.6, 7.8, .9, 1.0, cloth=cloth, light=lamp_)
    for x, z, n in wins: slitf(k, Fr(s(x, 0, z), f.n), n) if n else shutter(k, Fr(s(x, 0, z), f.n), 2.3, 2.9)
    for i in range(beams): x = -w / 2 + 1.4 + (w - 2.8) * i / max(1, beams - 1); k.tube('timber', [s(x, -.4, h - 1.5), s(x, 1.7, h - 1.45)], .26, 6, .85, True, 1)
    return s
def deck(k, f, w, d, z=0):
    """plank deck on struts that run back into the rock, with a rail"""
    n = int(d / .8)
    for i in range(n): k.box('timber', f(U(-.08, .08), -1.2 + (d + 1.2) * (i + .5) / n, z), (w + U(-.3, .3), (d + 1.2) / n - .05, .3), f.R, .04, U(.8, 1.08))
    for x in (-w / 2 + .7, 0, w / 2 - .7): k.beam('timber', f(x, -2.2, z - .35), f(x, d - .1, z - .35), .4, .45, .05); k.beam('timber', f(x, -1.6, z - 4.6), f(x, d - .7, z - .6), .36, .36, .05)
    P = [f(-w / 2 + .15, -.6, z), f(-w / 2 + .15, d - .2, z), f(w / 2 - .15, d - .2, z), f(w / 2 - .15, -.6, z)]
    for q in P: k.beam('timber', q, q + UPZ * 3.2, .34, .34, .04)
    for a, b in zip(P, P[1:]):
        for hh in (1.5, 3.0): k.beam('timber', a + UPZ * hh, b + UPZ * hh, .22, .26, .03)
def crag_a():
    """broad rock with three homes cut into it, one of them on a deck reached by ladder"""
    k = crag('crag_a', 4, 37, 31, 88, [(-14, 1.12), (0, 1.06), (9, .90), (17, .91), (30, 1.02), (44, .97), (52, .86), (64, .93), (76, .84), (88, .58)], (3, -2)); random.seed(8)
    f = onrock(k, -92, 0, .4); cutfront(k, f, 17, 13.5, 1.8, ((-5.2, 5.2, 0), (6.4, 6.4, 0)), 6, 'cloth'); g = onrock(k, -62, 21, 1.2); cutfront(k, g, 13, 11, -2.2, ((3.4, 4.6, 0),), 4, 'ochre'); deck(k, Fr(g(0, 1.0, 0), g.n), 13, 5.4); q = g(5.2, 6.2, 0); a = math.degrees(math.atan2(-g.n.x, g.n.y)) + 180; lad(k, q.x, q.y, -.3, 22.6, a, 3.0)
    h = onrock(k, -128, 27, .8); cutfront(k, h, 10, 9, None, ((0, 3.2, 3),), 3); h = onrock(k, 20, 0, .4); cutfront(k, h, 13, 11.5, -1.6, ((3.6, 5, 0),), 4, 'linen'); [cutfront(k, onrock(k, e, z, .3), 7.5, 7, None, ((0, 2.2, 2),), 0) for e, z in ((-20, 34), (150, 24), (95, 38))]; vjar(k, *f(-7.4, 3.6, 0).xy, 0, .9); vjar(k, *f(-6.0, 5.0, 0).xy, 0, .6, 'trim'); return k
def crag_b():
    """tall leaning rock with a neck and a heavy cap; watch room high up, home at the foot"""
    k = crag('crag_b', 11, 33, 30, 87, [(-14, 1.15), (0, 1.08), (10, .88), (24, .80), (38, .86), (50, .74), (60, .86), (72, .96), (80, .90), (87, .62)], (-6, 4)); random.seed(5)
    f = onrock(k, -88, 0, .4); cutfront(k, f, 15, 12.5, -2.6, ((3.6, 5, 0),), 5, 'ochre'); g = onrock(k, -120, 0, .4); cutfront(k, g, 9, 9.5, 0, (), 3, 'cloth', True, False); h = onrock(k, -84, 26, 1.4); cutfront(k, h, 12, 10, 2.4, ((-2.8, 4.2, 0),), 4, 'cloth'); deck(k, Fr(h(0, 1.0, 0), h.n), 12, 5.2); q = h(-4.8, 6.0, 0); a = math.degrees(math.atan2(-h.n.x, h.n.y)) + 180; lad(k, q.x, q.y, -.3, 27.6, a, 3.2)
    [cutfront(k, onrock(k, e, z, .3), 7.5, 7, None, ((0, 2.2, 2),), 0) for e, z in ((-40, 38), (70, 20), (160, 30))]; vjar(k, *f(6.2, 3.8, 0).xy, 0, .85); return k
def mesa(name, sd, rx, ry, h):
    """far flat-topped mountain, closed; only seen from the gate"""
    k = Kit(name); zs = [-14, 0, 8, 18, 30, 30.6, 44, 58, 72, 86, 87, 100, 116, 130, 142, h]; led = (30.3, 86.5)
    def P(a, z):
        c, s = math.cos(a), math.sin(a); e = (abs(c) ** 2.6 + abs(s) ** 2.6) ** (-1 / 2.6); o = 9 * n3(c * 1.8 + sd, s * 1.8, z / 260) + 5 * n3(c * 5 + sd, s * 5, z / 120) - 7 * math.exp(-(abs(n3(c * 3 + sd, s * 3, z / 300)) / .06) ** 2) - sum((7 + 6 * n3(c * 2, s * 2, q + sd)) for q in led if z > q) + 12 * max(0, 1 - max(0, z + 14) / 44) ** 2; return V((c * (rx * e + o), s * (ry * e + o), z + (5 * n3(c * 1.5 + sd, s * 1.5, 7) if z > 120 else 0)))
    body(k, P, 56, zs, (rx + ry) / 2, None, 3, sd); k.cyl = []; k.bx = []; return k
def span(name, sd, W, z0, zt, wy, th, skew=0):
    """natural rock bridge from cliff to cliff: flat worn back, hollowed belly; both ends run into the rock"""
    k = Kit(name); T = TILE['strata']; n = 34; seg = 20; R = []
    for i in range(n + 1):
        t = i / n; x = -W + 2 * W * t; e = abs(2 * t - 1); top = zt + 5 * e ** 2 + 2.2 * n3(x * .05, sd); bot = z0 + (zt - th - z0) * (1 - e ** 2.6) ** .5 if e < 1 else z0; bot = min(bot, top - th * .8); y0 = skew * (2 * t - 1) + 4 * n3(x * .03, sd, 4); w = wy * (1 + .35 * e ** 2) * (1 + .22 * n3(x * .07, sd, 9)); L = []
        for j in range(seg):
            a = 2 * pi * j / seg; c, s = math.cos(a), math.sin(a); u = math.copysign(abs(c) ** .62, c); v = math.copysign(abs(s) ** .7, s); z = (top + bot) / 2 + v * (top - bot) / 2; y = y0 + u * w / 2 * (1 - .18 * (v < 0) * abs(v)); o = 1.1 * n3(x * .11, z * .16, y * .1 + sd) + .5 * math.sin(z * .8 + 2 * n3(x * .04, sd)) ; L.append(V((x, y + o * u, z + o * v * .8)))
        R.append(L)
    cx = sum(R[n // 2], V((0, 0, 0))) / seg
    for i in range(n):
        for j in range(seg):
            J = (j + 1) % seg; q = [R[i][j], R[i][J], R[i + 1][J], R[i + 1][j]]; nn = (q[1] - q[0]).cross(q[3] - q[0]); up = abs(nn.normalized().z) > .72 if nn.length > 1e-6 else True; uv = [(p.x / T, p.y / T) for p in q] if up else [(p.x / T, p.z / T) for p in q]; k.poly('strata', q[::-1], uv[::-1], [(.62 if p.z < zt - th * .55 else 1) for p in q[::-1]])
    for L, rev in ((R[0], False), (R[-1], True)):
        c = sum(L, V((0, 0, 0))) / seg
        for j in range(seg): q = [c, L[j], L[(j + 1) % seg]]; q = q[::-1] if not rev else q; k.poly('strata', q[::-1], [(p.y / T, p.z / T) for p in q[::-1]], .8)
    k.cyl = []; k.bx = []; return k

# ---------- cloth sheets
def sheet(k, G, n, m, mat, th=.09, T=None):
    """thick cloth over a grid G(i,j); closed at the edges by a hem"""
    N = {}
    for i in range(n + 1):   # one normal per grid point, so neighbouring pieces share their corners and nothing shows between them
        for j in range(m + 1):
            q = (G(min(n, i + 1), j) - G(max(0, i - 1), j)).cross(G(i, min(m, j + 1)) - G(i, max(0, j - 1))); q = q.normalized() if q.length > 1e-9 else UPZ; N[i, j] = q
    for i in range(n):
        for j in range(m):
            M = mat(i, j) if callable(mat) else mat; I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; uv = [(b / m * 3, a / n * 3) for a, b in I]; up = [G(*e) + N[e] * th * .5 for e in I]; dn = [G(*e) - N[e] * th * .5 for e in I]; s = N[i, j].z >= -.05
            k.poly(M, up, uv, .97 if s else .7); k.poly(M, dn[::-1], uv[::-1], .7 if s else .97)
    E = [(i, 0) for i in range(n + 1)] + [(n, j) for j in range(1, m + 1)] + [(i, m) for i in range(n - 1, -1, -1)] + [(0, j) for j in range(m - 1, -1, -1)]; k.tube(mat(0, 0) if callable(mat) else mat, [G(*e) for e in E], .11, 5, .85, False, 1)
def tent(k, c, rot, L=22, D=15, H=9.5, mats=('cloth', 'linen'), open_=True, sd=0):
    """long desert tent: cloth over three ridge poles, low at the back, front held up on side poles, ropes to pegs"""
    R = Matrix.Rotation(math.radians(rot), 3, 'Z'); P = lambda x, y, z: V((c[0], c[1], 0)) + R @ V((x, y, z)); n, m = 18, 12; poles = (-L * .32, 0, L * .32)
    def Z(x, y):
        rx = min(abs(x - p) for p in poles) / (L * .16); e = abs(x) / (L / 2); r = H - 1.5 * min(1, rx) ** 1.4 - 2.2 * max(0, e - .7) / .3; f = 6.2 if open_ else 1.2; t = y / (D / 2); return r + (f - r) * (-t) ** 1.25 if t < 0 else r + (.35 - r) * t ** 1.15
    G = lambda i, j: P(-L / 2 + L * i / n, -D / 2 + D * j / m, Z(-L / 2 + L * i / n, -D / 2 + D * j / m) + .12 * math.sin(i * 1.7 + j + sd)); sheet(k, G, n, m, lambda i, j: mats[(i // 2) % len(mats)])
    for x in poles: k.tube('timber', [P(x, 0, -1), P(x, 0, Z(x, 0) + .7)], .26, 7, 1, True, 1)
    for x in (-L / 2 + .4, -L / 6, L / 6, L / 2 - .4):
        if open_: k.tube('timber', [P(x, -D / 2 + .15, -.8), P(x, -D / 2 + .15, Z(x, -D / 2 + .15) + .5)], .18, 6, 1, True, 1)
        a = P(x, -D / 2, Z(x, -D / 2)); b = P(x * 1.08, -D / 2 - 6.5, .1); k.tube('rope', [a, a.lerp(b, .5) - UPZ * .25, b], .07, 5, 1, True, 1); k.tube('timber', [b - UPZ * .8 + (b - a).normalized() * -.1, b + UPZ * .7], .13, 5, .9, True, 1)
    for x in (-L / 2 + 1, 0, L / 2 - 1): b = P(x * 1.05, D / 2 + 2.6, .1); a = P(x, D / 2, .5); k.tube('rope', [a, b], .07, 5, 1, True, 1); k.tube('timber', [b - UPZ * .8, b + UPZ * .5], .13, 5, .9, True, 1)
    k.box('cloth', P(0, -.6, .12), (L * .74, D * .62, .22), R, .06); k.box('ochre', P(0, -.6, .2), (L * .60, D * .44, .16), R, .04)
    for x, y, m_ in ((-L * .3, 2.6, 'cloth'), (-L * .12, 3.0, 'linen'), (L * .1, 2.8, 'ochre'), (L * .3, 2.4, 'cloth')): k.box(m_, P(x, y, .8), (3.0, 1.7, 1.1), R, .42)
    return P
def bundle(k, x, y, z, s=1.0, m='linen', a=0):
    R = Matrix.Rotation(math.radians(a), 3, 'Z'); k.box(m, (x, y, z + .8 * s), (2.6 * s, 1.7 * s, 1.6 * s), R, .5 * s); [k.box('rope', V((x, y, z + .8 * s)) + R @ V((q * s, 0, 0)), (.14, 1.76 * s, 1.66 * s), R, .06) for q in (-.7, .7)]
def firering(k, x, y):
    for i in range(9): a = 2 * pi * i / 9; k.box('strata', (x + 1.7 * math.cos(a), y + 1.7 * math.sin(a), .25), (U(.8, 1.1), .8, U(.7, 1.0)), (0, 0, math.degrees(a) + 90), .22, U(.6, .85))
    k.ring('dark', [(1.4, .1), (0, .16)], 12, (x, y), 1); [k.tube('timber', [V((x + 1.0 * math.cos(a), y + 1.0 * math.sin(a), .15)), V((x - .5 * math.cos(a + .4), y - .5 * math.sin(a + .4), .75))], .16, 6, .4, True, 1) for a in (0, 1.4, 2.7, 4.1, 5.3)]
    T = V((x, y, 5.2)); [k.tube('timber', [V((x + 2.3 * math.cos(a), y + 2.3 * math.sin(a), -.2)), T + V((-.2 * math.cos(a), -.2 * math.sin(a), .5))], .12, 5, .9, True, 1) for a in (.4, 2.5, 4.6)]; k.tube('iron', [T, V((x, y, 2.75))], .05, 5); k.ring('iron', [(0, 1.5), (.7, 1.6), (.95, 2.1), (.85, 2.7), (.78, 2.7), (.8, 2.2), (0, 1.9)], 12, (x, y), 1)
def camp_a():
    """caravan camp: big striped tent, fire with a hanging pot, stacked loads"""
    k = Kit('camp_a'); random.seed(3); tent(k, (0, 4), 0, 26, 16, 10, ('cloth', 'linen', 'cloth')); firering(k, -3, -11); [bundle(k, x, y, z, s, m, a) for x, y, z, s, m, a in ((15.6, 0, 0, 1.2, 'linen', 12), (18.6, 1, 0, 1.1, 'ochre', -8), (17, .4, 1.9, 1.0, 'cloth', 30), (16, 3.6, 0, 1.0, 'linen', 80))]; vjar(k, 9.6, -5.8, 0, .9); vjar(k, 11.4, -6.6, 0, .7, 'trim'); vjar(k, -10.6, -5.6, 0, .55, 'ochre')
    [k.box('timber', (x, y, .45), (3.6, 1.1, .9), (0, 0, a), .18, .8) for x, y, a in ((-7.8, -12.5, 70), (1.4, -14.6, 25))]; k.cyl = []; k.bx = []; return k
def camp_b():
    """pack animals' rail, water trough, small closed tent and saddles"""
    k = Kit('camp_b'); random.seed(6); tent(k, (-7, 3), 6, 15, 12, 7.6, ('ochre', 'ochre', 'linen'), True, 2)
    for x in (3.5, 9.5, 15.5): k.tube('timber', [V((x, -3, -1.2)), V((x, -3, 4.1))], .28, 7, 1, True, 1)
    k.tube('timber', [V((2.6, -3, 3.5)), V((9.5, -3.05, 3.4)), V((16.4, -3, 3.55))], .22, 7, 1, True, 1)
    for x, m in ((5.2, 'cloth'), (8.0, 'ochre'), (12.6, 'linen')):   # saddles laid over the rail
        for s in (-1, 1): k.box(m, (x, -3 + s * .62, 3.05), (2.0, .3, 1.7), (s * 24, 0, 0), .12)
        k.box('trim', (x, -3, 3.86), (2.1, 1.0, .42), I3, .18)
    k.box('strata', (9.5, 2.4, .9), (10, 3.0, 1.9), I3, .25, .95); k.box('pane', (9.5, 2.4, 1.72), (8.8, 1.9, .3), I3); [bundle(k, *q) for q in ((17.6, 1.6, 0, 1.1, 'linen', 5), (19.0, -1.8, 0, 1.0, 'cloth', 60), (18.0, .3, 1.7, .9, 'ochre', -20))]; k.cyl = []; k.bx = []; return k

# ---------- canyon gate
def gate():
    """way out of the canyon: two clay towers against the rock, a gallery across, open plank doors, long banners. Passage runs along Y, 44 wide"""
    k = Kit('gate'); random.seed(12)
    for s in (-1, 1):
        t = Tw(k, 10.2, (s * 33, 0), 36, -3).body(8.8, 21, .8).lip(1.0, 1.7); t.step(8.2); t.body(7.6, 9.5, .3); t.colon(6.0, 5.2, 14, None, 1.8); t.step(6.6); t.dome(5.2, 7); t.band(5.0, .9); t.done(); torons(k, t, 17.6, 12, 10); [t.slits(a, 11.5, 3) for a in (-90, 90)]; [t.slits(a, 26, 3) for a in (-90, 90, 0 if s < 0 else 180)]
        k.tube('timber', [V((s * 33, 0, t.z - .4)), V((s * 33, 0, t.z + 6))], [.3, .12], 7, 1, True, 1); [k.tube('timber', [V((s * 33 - 1.4 * q, 0, t.z + h)), V((s * 33 + 1.4 * q, 0, t.z + h))], .12, 5, 1, True, 1) for q, h in ((1, 3.2), (.7, 4.6))]
        mudwall(k, (s * 40, 0), (s * 66, 0), 23, 4.2, .5, s * 3); [but(k, s * x, y, 19, 2.4, 1.2, 2.8) for x in (46.5, 54) for y in (-2.6, 2.6)]
        # door leaf standing open along the passage
        a = Matrix.Rotation(math.radians(90 + s * 6), 3, 'Z'); c = V((s * 21.6, -9.5, 9.6)); k.box('trim', c, (15, .8, 18.4), a, .1, 1, (0, 0, 1)); [k.box('iron', c + UPZ * z + a @ V((0, o, 0)), (14.6, .16, .7), a, .04) for z in (-6.5, 0, 6.5) for o in (-.45, .45)]; [k.box('timber', c + a @ V((x, 0, 0)), (.8, 1.1, 18.8), a, .1) for x in (-7.3, 7.3)]; k.tube('timber', [V((s * 22.4, -1.9, -1)), V((s * 22.4, -1.9, 20.4))], .62, 8, 1, True, 1)
        f = Fr(V((s * 26.5, -9.6, 15)), V((-s * .25, -1, 0)))
    # gallery between the towers
    W = 25.5
    for y in (-3.6, 3.6): k.beam('timber', (-W, y, 23.2), (W, y, 23.2), 1.5, 1.7, .18)
    [k.beam('timber', (x, -4.45, 24.3), (x, 4.45, 24.3), .7, .7, .08) for x in [-24 + 48 * i / 16 for i in range(17)]]; k.box('adobe', (0, 0, 25.0), (2 * W, 8.4, .9), I3, .2, .95)
    for s in (-1, 1):
        k.box('adobe', (0, s * 3.8, 27.0), (2 * W, 1.0, 3.4), I3, .3); [k.beam('trim', (x, s * 3.8, 28.6), (x, s * 3.8, 34.2), .75, .75, .1) for x in [-22 + 44 * i / 8 for i in range(9)]]; k.box('adobe', (0, s * 3.6, 34.9), (2 * W, 1.7, 1.6), I3, .35)
    k.box('adobe', (0, 0, 35.4), (2 * W, 7.6, .8), I3, .2, .95); [k.tube('timber', [V((x, -5.7, 34.7)), V((x, 5.7, 34.7))], .3, 6, .85, True, 1) for x in [-22 + 44 * i / 8 for i in range(9)]]
    for x, m, L in ((-13, 'cloth', 13), (0, 'cloth', 15.5), (13, 'cloth', 13)):
        for s in (-1, 1):
            G = lambda i, j, x=x, L=L - (6.5 if s > 0 else 0), s=s: V((x - 2.9 + 5.8 * i / 6, s * (4.72 + .22 * math.sin(j * .9 + i * .5 + x)), 30 - L * j / 10 - (1.3 * abs(i - 3) / 3 * -1 if j == 10 else 0))); sheet(k, G, 6, 10, lambda i, j: 'ochre' if j in (0, 8) else m, .12); k.beam('timber', (x - 3.3, s * 4.7, 30.1), (x + 3.3, s * 4.7, 30.1), .3, .3, .04); [k.beam('timber', (x + q, s * 4.0, 30.1), (x + q, s * 4.9, 30.1), .24, .24, .03) for q in (-2.6, 2.6)]
    # the village mark on the middle banner is a decal plate placed in Studio (flat patches here cut into the wavy cloth)
    for s in (-1, 1):
        for y in (-1, 1): p = V((s * 19.5, y * 4.2, 23.0)); k.tube('iron', [p, p - UPZ * 2.2], .06, 5); k.ring('paper', [(.55, 18.5), (1.0, 18.9), (1.05, 19.7), (.95, 20.4), (.5, 20.8)], 12, (p.x, p.y), 1); k.ring('iron', [(.6, 18.3), (.62, 18.55), (0, 18.55)], 12, (p.x, p.y), 1); k.ring('iron', [(.6, 20.7), (.55, 21.0), (0, 21.05)], 12, (p.x, p.y), 1)
    k.cyl = []; k.bx = []; return k

S5 = dict(crag_a=crag_a, crag_b=crag_b, mesa_a=lambda: mesa('mesa_a', 3, 92, 50, 158), mesa_b=lambda: mesa('mesa_b', 9, 66, 48, 148), span_a=lambda: span('span_a', 2, 84, 34, 84, 26, 17, 10), span_b=lambda: span('span_b', 7, 92, 26, 70, 20, 12, -14), gate=gate, camp_a=camp_a, camp_b=camp_b)
sand.SAND.clear(); sand.SAND.update(S5)
if __name__ == '__main__': sand.run()
