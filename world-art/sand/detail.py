"""Street-level detail set for the Sand village (2026-12-22). Same use as sand.py:
gentle_blender detail.py prev <name> [camZ lookZ] <names> | export <file> <names>   Front = -Y, units = studs."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sand
from sand import *
from sand import fq, Tw, portal, flagcloth, sail, pi

def slab(k, P, z, mat='strata', col=1.0, gap=.16, cham=.14, deep=.7):
    """one flat stone: shrunk outline, worn edge, skirt into the ground"""
    c = sum((V((x, y, 0)) for x, y in P), V((0, 0, 0))) / len(P)
    def ins(q, d): v = V((q[0], q[1], 0)) - c; return c + v * max(.2, 1 - d / max(.5, v.length))
    a = [ins(q, gap) for q in P]; b = [ins(q, gap + cham) for q in P]; T = TILE[mat] * .6; n = len(P); ou, ov = U(0, 1), U(0, 1)
    top = [V((q.x, q.y, z)) for q in b]; mid = [V((q.x, q.y, z - cham * .8)) for q in a]; low = [V((q.x, q.y, -deep)) for q in a]
    ar = sum(b[i].x * b[(i + 1) % n].y - b[(i + 1) % n].x * b[i].y for i in range(n))
    o = top if ar > 0 else top[::-1]; k.poly(mat, o, [(v.x / T + ou, v.y / T + ov) for v in o], col)
    for i in range(n):
        j = (i + 1) % n; m = (mid[i] + mid[j]) / 2 - V((c.x, c.y, 0)); m.z = 0
        fq(k, mat, [mid[i], mid[j], top[j], top[i]], m.normalized() + UPZ, col * .9); fq(k, mat, [low[i], low[j], mid[j], mid[i]], m, col * .6)

def paving(name, sd, W=23, L=26):
    """worn slab path, runs along Y, broken at its sides"""
    random.seed(sd); k = Kit(name); y = -L / 2; J = {}
    jit = lambda i, x, yy: J.setdefault((i, round(x, 2)), (x + U(-.35, .35), yy + (U(-.35, .35) if 0 < i < 6 else 0)))
    ys = [-L / 2 + L * i / 6 + (U(-.5, .5) if 0 < i < 6 else 0) for i in range(7)]
    for i in range(6):
        x = -W / 2 + U(-1.4, 1.2); hi = W / 2 + U(-1.2, 1.4)
        while x < hi - 1.5:
            w = min(U(3.2, 6.8), hi - x); w = hi - x if hi - x - w < 2 else w; edge = x < -W / 2 + 3 or x + w > W / 2 - 3
            if not (edge and U(0, 1) < .3) and U(0, 1) > .04:
                a, b = ys[i], ys[i + 1]; s = U(-.25, .25); P = [(x, a + s * .5), (x + w, a - s * .5), (x + w + s, b), (x + s, b)]
                if U(0, 1) < .35: P = [P[0], P[1], P[2], (x + w * .35, b), (x + s, b - U(.6, 1.2))]
                slab(k, P, U(.17, .30), 'strata', U(.78, 1.02))
            x += w
    k.cyl = []; k.bx = []; return k

def dais():
    """plaza sundial: ring of slabs, low round step, leaning clay finger with a bronze tip, twelve hour stones"""
    random.seed(5); k = Kit('dais')
    for r0, r1, n in ((7.2, 11.2, 18), (11.4, 15.6, 24), (15.8, 19.6, 30)):
        for i in range(n):
            if r0 > 15 and U(0, 1) < .22: continue
            a, b = 2 * pi * i / n + U(-.01, .01), 2 * pi * (i + 1) / n; m = (a + b) / 2
            slab(k, [(r0 * math.cos(a), r0 * math.sin(a)), (r1 * math.cos(a), r1 * math.sin(a)), (r1 * math.cos(m) * 1.01, r1 * math.sin(m) * 1.01), (r1 * math.cos(b), r1 * math.sin(b)), (r0 * math.cos(b), r0 * math.sin(b))], U(.18, .3), 'strata', U(.8, 1.02))
    k.ring('adobe', [(7.0, -.6), (7.0, .75), (6.8, .95), (5.6, .95), (5.5, 1.5), (5.3, 1.7), (0, 1.75)], 40, (0, 0), None, [.55, 1, 1, .8, 1, 1, .95]); k.ring('trim', [(5.62, 1.0), (5.68, 1.05), (5.68, 1.3), (5.5, 1.35)], 40, (0, 0), None, [.8, 1, 1, .9])
    pts = [V((0, 1.6 - 3.4 * (i / 8) ** 1.25, 1.5 + 13.5 * i / 8)) for i in range(9)]; k.tube('adobe', pts, [2.0, 1.7, 1.5, 1.35, 1.2, 1.02, .85, .66, .5], 14, [.7, .95] + [1] * 7)
    k.tube('bronze', [pts[-1] - UPZ * .2, pts[-1] + V((0, -.2, .8)), pts[-1] + V((0, -.5, 2.0))], [.58, .5, .04], 12, 1); [k.tube('trim', [pts[i] - UPZ * .12, pts[i] + UPZ * .3], r + .12, 14, 1, True, 1) for i, r in ((2, 1.5), (5, 1.02))]
    for i in range(12):
        a = 2 * pi * i / 12; R = Matrix.Rotation(a, 3, 'Z'); big = i % 3 == 0; k.box('strata', V((math.cos(a) * 9.2, math.sin(a) * 9.2, .7 if big else .4)), (1.5 if big else 1.1, .9, 1.9 if big else 1.2), R, .16, .95)
    k.cyl = [(0, 0, 7.0, -1, .95), (0, .4, 2.0, .9, 14)]; k.bx = []; return k

def annex():
    """small domed room that leans against a bigger house"""
    k = Kit('annex'); t = Tw(k, 7.4, seg=28); t.body(6.7, 9.6, .5, 4).lip(.7, 1.3).dome(3.6, 5); t.band(1.8, .7); t.slits(-150, 5.6, 3); t.slits(-25, 5.6, 3); t.done()
    portal(k, t.fr(-90, 0, .35), 3.8, 6.6, .9, 1.0, True, 'cloth', False, True); torons(k, t, 8.6, 9, 10, 1.3, .2); return wob(k, .3)

def stairs():
    """clay stair along a wall up to a small landing with a door; wall stands at +Y"""
    k = Kit('stairs'); n = 11; w = 4.6; run = 1.45; h = .95; x0 = -n * run / 2 - 2; R = Matrix.Identity(3); y = 0
    for i in range(n): z = (i + 1) * h; k.box('adobe', V((x0 + run * (i + .5), y, z / 2 - .5)), (run + .06, w, z + 1), R, .1, .82 + .16 * (i % 2))
    H = n * h; xl = x0 + n * run; k.box('adobe', V((xl + 3.2, y, H / 2 - .5)), (6.4, w, H + 1), R, .22)
    a, b = V((x0 - .4, y - w / 2 - .25, 0)), V((xl, y - w / 2 - .25, H)); T = TILE['adobe']
    for s, d in ((-1, 0), (1, .9)):
        yy = y - w / 2 - .45 + d; P = [(x0 - .6, -.6), (xl + 6.3, -.6), (xl + 6.3, H + 2.2), (xl, H + 2.2), (x0 - .6, 2.0)]; q = [V((px, yy, pz)) for px, pz in P]; q = q if s < 0 else q[::-1]; k.poly('adobe', q, [(v.x / T, v.z / T) for v in q], [.55, .55, 1, 1, .9] if s < 0 else [.9, 1, 1, .55, .55])
    for (x1, z1), (x2, z2) in (((x0 - .6, 2.0), (xl, H + 2.2)), ((xl, H + 2.2), (xl + 6.3, H + 2.2))): k.tube('adobe', [V((x1, y - w / 2, z1)), V((x2, y - w / 2, z2))], .56, 8, 1, True, 1)
    fq(k, 'adobe', [(x0 - .6, y - w / 2 - .45, -.6), (x0 - .6, y - w / 2 + .45, -.6), (x0 - .6, y - w / 2 + .45, 2), (x0 - .6, y - w / 2 - .45, 2)], (-1, 0, 0), .9)
    k.tube('adobe', [V((xl + 6.0, y - w / 2, H + 2.2)), V((xl + 6.0, y + w / 2, H + 2.2))], .56, 8, 1, True, 1); k.box('adobe', V((xl + 6.0, y, H + 1)), (.9, w, 2.4), R, .1)
    for i in range(3): k.box('dark', V((x0 + run * (5.5 + i * 2.2), y - w / 2 - .5, 2.2 + i * .9)), (.8, .1, 1.5), R); k.box('trim', V((x0 + run * (5.5 + i * 2.2), y - w / 2 - .55, 3.1 + i * .9)), (1.3, .25, .25), R, .04)
    portal(k, Fr((xl + 3.0, y + w / 2 - .3, H), (0, -1, 0)), 3.4, 6.2, .8, .7, True, 'cloth', False, False)
    k.cyl = []; k.bx = [(xl + 3.2, y, H / 2 - .5, 6.4, w, H + 1, 0), ('ramp', x0, xl, y, w, H)]; return k

def ladder():
    k = Kit('ladder'); [k.tube('timber', [V((s * 1.05, -2.6, -.4)), V((s * .95, .3, 13.5))], .2, 6, 1, True, 1) for s in (-1, 1)]
    for i in range(10): t = (i + .7) / 10.4; k.tube('timber', [V((-1.35, -2.6 + 2.9 * t - .12, 13.9 * t)), V((1.35, -2.6 + 2.9 * t - .12, 13.9 * t + U(-.08, .08)))], .15, 6, .9, True, 1)
    k.cyl = []; k.bx = []; return k

def rug(k, f, w, h, bands, drop=.0):
    """hung rug made of colour bands with a fringe, slightly wavy"""
    z = 0; n = 5; P = lambda a, zz: f(-w / 2 + w * a / n, .12 * math.sin(a * 1.7 + zz * .5) + drop, -zz)
    for m, b in bands:
        b *= h; T = TILE[m]
        for a in range(n): q = [P(a, z + b), P(a + 1, z + b), P(a + 1, z), P(a, z)]; uv = [(w * a / n / T, -(z + b) / T), (w * (a + 1) / n / T, -(z + b) / T), (w * (a + 1) / n / T, -z / T), (w * a / n / T, -z / T)]; k.poly(m, q, uv, 1); k.poly(m, q[::-1], uv[::-1], .75)
        z += b
    for i in range(14): x = -w / 2 + w * (i + .5) / 14; p = f(x, .1, -z); k.poly('linen', [p + f.d * .1, p - UPZ * .55, p - f.d * .1], [(0, 0)] * 3, .9); k.poly('linen', [p - f.d * .1, p - UPZ * .55, p + f.d * .1], [(0, 0)] * 3, .8)

def rugrack():
    """rug seller's frame: three woven rugs over a pole, rolled ones on the ground"""
    k = Kit('rugrack'); [k.beam('timber', (x, 0, -.6), (x * .98, 0, 8.6), .5, .5, .07) for x in (-8, 8)]; k.beam('timber', (-9, 0, 8.3), (9, 0, 8.3), .42, .42, .06)
    A = [('cloth', .12), ('linen', .05), ('ochre', .1), ('cloth', .18), ('linen', .1), ('cloth', .18), ('ochre', .1), ('linen', .05), ('cloth', .12)]; B = [('ochre', .1), ('trim', .06), ('ochre', .16), ('linen', .06), ('trim', .24), ('linen', .06), ('ochre', .16), ('trim', .06), ('ochre', .1)]; C = [('linen', .14), ('trim', .05), ('linen', .1), ('cloth', .1), ('linen', .22), ('cloth', .1), ('linen', .1), ('trim', .05), ('linen', .14)]
    for x, b, h in ((-5.1, A, 6.6), (0, B, 7.0), (5.1, C, 6.2)): rug(k, Fr((x, -.26, 8.5), (0, -1, 0)), 4.4, h, b); rug(k, Fr((x, .26, 8.5), (0, 1, 0)), 4.4, 2.4, b[:4])
    for i, (x, y, z, m) in enumerate(((-3.4, -2.6, .75, 'cloth'), (-3.0, -4.1, .75, 'ochre'), (-3.2, -3.35, 2.0, 'linen'))): k.tube(m, [V((x - 2.6, y, z)), V((x + 2.6, y + .3, z))], .75, 12, 1, True, 1); [k.tube('rope', [V((x + q, y + .15 + q * .06, z)), V((x + q + .18, y + .16 + q * .06, z))], .8, 12, 1, True, 1) for q in (-1.4, 1.4)]
    k.cyl = [(-8, 0, .5, -1, 8), (8, 0, .5, -1, 8)]; k.bx = []; return k

def baskets():
    """open baskets and sacks of spice and grain"""
    k = Kit('baskets')
    for x, y, s, m in ((0, 0, 1.25, 'ochre'), (2.7, .5, 1.05, 'trim'), (1.3, -2.2, .95, 'horn'), (-2.4, -.9, 1.05, 'cloth')):
        k.ring('timber', [(.95 * s, -.1), (1.25 * s, .5 * s), (1.32 * s, 1.0 * s), (1.2 * s, 1.35 * s), (1.32 * s, 1.5 * s), (1.12 * s, 1.55 * s), (1.0 * s, 1.2 * s)], 16, (x, y), 2, [.55, .9, 1, .8, 1, 1, .5]); k.ring(m, [(1.08 * s, 1.25 * s), (.6 * s, 1.65 * s), (0, 1.95 * s)], 14, (x, y), 1, [.7, 1, 1.05])
    for x, y, s in ((-1.6, 2.0, 1.1), (1.2, 2.3, 1.0)): k.ring('linen', [(.9 * s, -.1), (1.3 * s, .5 * s), (1.25 * s, 1.4 * s), (.7 * s, 2.1 * s), (.35 * s, 2.35 * s), (.6 * s, 2.85 * s), (0, 2.7 * s)], 12, (x, y), 1, [.55, .9, 1, .9, .7, 1, .8]); k.ring('rope', [(.4 * s, 2.25 * s), (.5 * s, 2.35 * s), (.4 * s, 2.45 * s)], 10, (x, y), 1)
    k.cyl = [(0, 0, 2.6, -1, 2)]; k.bx = []; return k

def nobori():
    """tall street banner on a pole"""
    k = Kit('nobori'); k.ring('adobe', [(1.2, -.6), (1.1, 1.3), (.7, 1.8), (0, 1.85)], 12, (0, 0), 1, [.6, .9, 1, 1]); k.tube('timber', [V((0, 0, 1.4)), V((0, 0, 17.5))], [.26, .18], 7, 1); k.beam('timber', (-.5, 0, 16.6), (3.5, 0, 16.6), .2, .2, .03)
    m, g = 9, 3; w, h = 2.9, 11.5; T = TILE['cloth']; P = lambda a, b: V((.3 + w * a / g, .22 * math.sin(b * .8 + a * .6) * (a / g + .3), 16.4 - h * b / m))
    for a in range(g):
        for b in range(m): q = [P(a, b + 1), P(a + 1, b + 1), P(a + 1, b), P(a, b)]; mt = 'cloth' if 1 <= b < m - 1 else 'ochre'; uv = [(v.x / T, v.z / T) for v in q]; k.poly(mt, q, uv, 1); k.poly(mt, q[::-1], uv[::-1], .78)
    for z in (15.6, 12.2, 8.8, 5.6): k.tube('rope', [V((-.05, 0, z)), V((.42, .02, z))], .1, 5)
    k.cyl = [(0, 0, .8, -1, 12)]; k.bx = []; return k

def pennants():
    """rope with small cloth pennants, spans 40"""
    k = Kit('pennants'); P = lambda t: V((-20 + 40 * t, 0, -4.2 * 4 * t * (1 - t))); k.tube('rope', [P(i / 20) for i in range(21)], .1, 5, 1, False, 1); n = 17
    for i in range(n):
        a, b = P((i + .22) / n), P((i + .78) / n); m = ('cloth', 'ochre', 'linen')[i % 3]; c = (a + b) / 2 - UPZ * U(2.0, 2.5) + V((0, U(-.3, .3), 0)); q = [c, b, a]; uv = [(v.x / 6, v.z / 6) for v in q]; k.poly(m, q, uv, 1); k.poly(m, q[::-1], uv[::-1], .8)
    k.cyl = []; k.bx = []; return k

def winshade():
    """cloth shade over a window row; wall at y=0, hangs forward"""
    k = Kit('winshade'); w = 10.5; m = 5; g = 8; T = TILE['ochre']; P = lambda a, b: V((-w / 2 + w * a / g, -.1 - 4.0 * b / m, 0 - 2.0 * (b / m) - .35 * math.sin(pi * b / m) + (.12 * math.sin(a * 1.3) if b == m else 0) - .18 * math.sin(pi * a / g) * b / m))
    for a in range(g):
        for b in range(m): q = [P(a, b + 1), P(a + 1, b + 1), P(a + 1, b), P(a, b)]; mt = 'cloth' if a % 4 in (1, 2) else 'linen'; uv = [(v.x / T, v.y / T) for v in q]; k.poly(mt, q, uv, 1); k.poly(mt, q[::-1], uv[::-1], .7)
        e = [P(a, m), P(a + 1, m)]; q = [e[0] - UPZ * .9, e[1] - UPZ * .9, e[1], e[0]]; mt = 'cloth' if a % 4 in (1, 2) else 'linen'; uv = [(v.x / T, v.z / T) for v in q]; k.poly(mt, q, uv, 1); k.poly(mt, q[::-1], uv[::-1], .75)
    for s in (-1, 1): k.tube('timber', [V((s * (w / 2 - .2), 1.4, -3.6)), V((s * (w / 2 - .2), -4.0, -1.95))], .16, 6, 1, True, 1); k.tube('timber', [V((s * (w / 2 - .2), 1.6, .1)), V((s * (w / 2 - .2), -4.1, -1.95))], .16, 6, 1, True, 1)
    k.beam('timber', (-w / 2 - .4, -4.0, -1.95), (w / 2 + .4, -4.0, -1.95), .28, .28, .04); k.cyl = []; k.bx = []; return k

sand.SAND.update(paving_a=lambda: paving('paving_a', 11), paving_b=lambda: paving('paving_b', 29), dais=dais, annex=annex, stairs=stairs, ladder=ladder, rugrack=rugrack, baskets=baskets, nobori=nobori, pennants=pennants, winshade=winshade)
if __name__ == '__main__': sand.run()
