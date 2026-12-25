"""Sand village kit, third round (2026-12-22): pieces made for their exact spot in the village (lines and shade cloths tied to real anchors).
gentle_blender sand3.py prev <name> <names> | export <file> <names>   World data comes from anchors3.json (Roblox studs); origin of every model = its own 'o'."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sand, sand2
from sand2 import *
from sand2 import mats as _mats2
HERE = os.path.dirname(os.path.abspath(__file__))
AN = json.load(open(HERE + '/anchors3.json')) if os.path.exists(HERE + '/anchors3.json') else {'pen': [], 'tarp': []}
def wb(p, o): return V((-(p[0] - o[0]), p[2] - o[2], p[1] - o[1]))      # Roblox world -> Blender, about origin o
def wn(n): return V((-n[0], n[2], n[1])).normalized()
def frame(n):
    z = V(n).normalized(); u = V((0, 0, 1)) if abs(z.z) < .9 else V((1, 0, 0)); x = u.cross(z).normalized(); return Matrix((x, z.cross(x), z)).transposed()
def torus(k, mat, c, R, r, n, seg=14, s2=6):
    F = frame(n); P = [V(c) + F @ V((R * math.cos(a), R * math.sin(a), 0)) for a in [2 * pi * i / seg for i in range(seg + 1)]]; k.tube(mat, P, r, s2, 1, False, 1)
def wallring(k, p, n):
    """iron plate on the wall with an eye and a ring; returns the point where a rope is tied"""
    n = V(n).normalized(); F = frame(n); k.box('iron', V(p) + n * .02, (.8, .8, .34), F, .05); [k.box('iron', V(p) + n * .2 + F @ V((a * .27, b * .27, 0)), (.13, .13, .1), F, .03) for a in (-1, 1) for b in (-1, 1)]
    k.tube('iron', [V(p), V(p) + n * .62], .1, 6, 1, True, 1); e = V(p) + n * .62; side_ = n.cross(V((0, 0, 1))); side_ = side_.normalized() if side_.length > .1 else V((1, 0, 0)); torus(k, 'iron', e - V((0, 0, .3)), .36, .075, side_); return e - V((0, 0, .3)) + n * .36
def pole(k, base, top, r=.36, foot='adobe', lean=V((0, 0, 0))):
    """standing timber with an iron band; returns the tie point"""
    b, t = V(base), V(top); d = (t - b).normalized(); k.tube('timber', [b - d * 1.6, b + (t - b) * .5 + V((.05, -.04, 0)), t + d * .7], [r * 1.12, r, r * .86], 9, [.7, 1, 1], True, 1)
    if foot: k.ring(foot, [(r + 1.0, b.z - .7), (r + .95, b.z + .35), (r + .55, b.z + 1.0), (r + .05, b.z + 1.25)], 12, (b.x, b.y), 1, [.6, .95, 1, .8])
    k.tube('iron', [t - d * .75, t - d * .3], r * 1.08, 10, 1, True, 1); torus(k, 'rope', t - d * .02, r * .95 + .06, .11, d, 12); torus(k, 'rope', t + d * .17, r * .92 + .06, .11, d, 12); return t + d * .06
def hangcurve(a, b, sag, n): return [a.lerp(b, i / n) - UPZ * (4 * sag * (i / n) * (1 - i / n)) for i in range(n + 1)]

def tarp(s):
    """one large shade cloth: thick, hemmed, patched, sagging between ropes that end at wall rings or posts"""
    o = s['o']; k = Kit(s['name']); random.seed(s['seed']); C = [wb(q['c'], o) for q in s['cs']]; mt, bd, pc = s['mat'], s['band'], s['patch']; n, m = 18, 8; T = TILE[mt]; sag = s['sag']; ph = U(0, 6)
    # order in file: (-z,-x) (-z,+x) (+z,-x) (+z,+x)
    def G(i, j, off=0.0):
        u, v = i / n, j / m; p = C[0].lerp(C[1], v).lerp(C[2].lerp(C[3], v), u); eu, ev = 4 * u * (1 - u), 4 * v * (1 - v); c = (C[0] + C[1] + C[2] + C[3]) / 4; ax = (C[2] - C[0]).normalized(); bx = (C[1] - C[0]).normalized()
        p = p - bx * ((v - .5) * 2 * .55 * eu) - ax * ((u - .5) * 2 * .45 * ev) - UPZ * (sag * (.45 * eu + .55 * eu * ev + .22 * ev)); w = .10 * math.sin(i * 1.25 + ph + .5 * math.sin(j)) * ev + .05 * math.sin(j * 2.1 + i * .6 + ph); return p + UPZ * (w * min(1, 4 * min(u, 1 - u) + 4 * min(v, 1 - v)) + off)
    cu = lambda i: bd if i < 1 or i >= n - 1 else mt; L0, L1 = (C[2] - C[0]).length, (C[1] - C[0]).length; h = .055
    for i in range(n):
        for j in range(m):
            q = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; M = cu(i); uv = [(b / m * L1 / T, a / n * L0 / T) for a, b in q]; tn = .95 + .07 * math.sin(i * .9 + j * 1.7 + ph); up = [G(a, b, h) for a, b in q]; dn = [G(a, b, -h) for a, b in q]; f = (up[1] - up[0]).cross(up[3] - up[0]).z > 0
            k.poly(M, up if f else up[::-1], uv if f else uv[::-1], tn); k.poly(M, dn[::-1] if f else dn, uv[::-1] if f else uv, .72 * tn)
    edge = [(i, 0) for i in range(n + 1)] + [(n, j) for j in range(1, m + 1)] + [(i, m) for i in range(n - 1, -1, -1)] + [(0, j) for j in range(m - 1, -1, -1)]; k.tube(bd, [G(*e) for e in edge], [.13 + .03 * math.sin(i * 1.9) for i in range(len(edge))], 6, .92, False, 1)
    for a, b, w, l in s['patches']:
        for i in range(l):
            for j in range(w): q = [(a + i, b + j), (a + i, b + j + 1), (a + i + 1, b + j + 1), (a + i + 1, b + j)]; g = lambda x, y, z: G(a + (x - a) * .72 + .1, b + (y - b) * .8 + .1, z); up = [g(x, y, h + .035) for x, y in q]; f = (up[1] - up[0]).cross(up[3] - up[0]).z > 0; uv = [(y * .3, x * .3) for x, y in q]; k.poly(pc, up if f else up[::-1], uv if f else uv[::-1], .9); dn = [g(x, y, -h - .035) for x, y in q]; k.poly(pc, dn[::-1] if f else dn, uv[::-1] if f else uv, .66)
    ties = []
    for q, c in zip(s['cs'], C):
        if 'wall' in q: ties.append(wallring(k, wb(q['wall'], o), wn(q['n'])))
        else: b = wb(q['post'], o); t = V((b.x, b.y, q['top'] - o[1])); ties.append(pole(k, b, t))
        d = (ties[-1] - c).normalized(); torus(k, 'iron', c + d * .1, .24, .07, d.cross(UPZ).cross(d))
    for a, b, j in ((0, 2, 0), (1, 3, m)):
        e0, e1 = ties[a], ties[b]; c0, c1 = C[a], C[b]; pts = [e0] + [p for p in hangcurve(e0, c0, .02 * (e0 - c0).length, 4)[1:-1]] + [G(i, j, .02) for i in range(n + 1)] + [p for p in hangcurve(c1, e1, .02 * (e1 - c1).length, 4)[1:-1]] + [e1]; k.tube('rope', pts, .1, 6, 1, True, 1)
    k.cyl = []; k.bx = []; return k

def pen(s):
    """flag line from a post on the parapet to a ring in the main hall's wall, length as measured"""
    o = s['o']; k = Kit(s['name']); random.seed(s['seed']); b = wb(s['post'], o); t = wb(s['ring'], o); a = pole(k, V((b.x, b.y, b.z)), t, .3, 'adobe'); w = wallring(k, wb(s['wall'], o), wn(s['n'])); L = (w - a).length; n = max(12, int(L / 2)); C = hangcurve(a, w, s['sag'], n); k.tube('rope', C, .1, 6, 1, True, 1)
    at = lambda q: C[min(n - 1, int(q * n))].lerp(C[min(n - 1, int(q * n)) + 1], q * n - min(n - 1, int(q * n))); m = int(L / 2.7); cs = s['mats']; d = (w - a).normalized(); y = d.cross(UPZ).normalized()
    for i in range(m):
        if (i * 7 + s['seed']) % 13 == 5: continue
        q0, q1 = (i + .2) / m, (i + .8) / m; p, r = at(q0) - UPZ * .06, at(q1) - UPZ * .06; M = cs[(i + (i // 4)) % len(cs)]; h = U(1.9, 2.5); c = (p + r) / 2 - UPZ * h + y * U(-.35, .35); e = (p + c) / 2 + y * U(-.12, .12); f = (r + c) / 2 + y * U(-.12, .12); T = TILE[M]; uv = lambda P: [(v.dot(d) / T, v.z / T) for v in P]
        for P in ([p, e, f, r], [e, c, f]): k.poly(M, [v + y * .025 for v in P], uv(P), 1); k.poly(M, [v - y * .025 for v in P][::-1], uv(P)[::-1], .82)
    k.cyl = []; k.bx = []; return k

S3 = {}
for i, s in enumerate(AN['pen']): S3['pen' + chr(97 + i)] = lambda s=s, i=i: pen({**s, 'name': 'pen' + chr(97 + i), 'seed': i + 3})
for i, s in enumerate(AN['tarp']): S3['tarp' + chr(97 + i)] = lambda s=s, i=i: tarp({**s, 'name': 'tarp' + chr(97 + i), 'seed': i + 11})
sand.SAND.clear(); sand.SAND.update(S3)
if __name__ == '__main__': sand.run()
