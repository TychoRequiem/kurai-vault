"""Price board for the shop counters and a plain one for the craft plates. 4 x 2 x 0.2, z 0 to 0.2; scaled by the script (always 2:1).
usage: plate.py <log> <size> <samples> [geo]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
kit_g = 1.7   # finer grain than on beams
def plate(name, coin, seed):
    random.seed(seed); g = Geo(name); X, Y = 2., 1.; R = [(0, 0), (0, .135), (.055, .188), (.235, .188), (.315, .10)]
    def ring(d, z): return [V((-X + d, -Y + d, z)), V((X - d, -Y + d, z)), V((X - d, Y - d, z)), V((-X + d, Y - d, z))]
    Q = [ring(*r) for r in R]
    for s in range(4):       # mitred frame, grain along each side
        a, b = s, (s + 1) % 4; vs = []; lc = []
        for q in Q:
            for p in (q[a], q[b]): vs.append(p); lc.append(V((p.x, p.y, p.z)) * kit_g if s % 2 == 0 else V((p.y, p.x, p.z)) * kit_g)
        g.add(vs, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(len(Q) - 1)], 'wood', (.18, .30, .22, .34)[s], lc)
    g.add(Q[0], [[3, 2, 1, 0]], 'wood', .2, k=.15)
    x0, y0 = X - .29, Y - .29; w = 2 * y0 / 3; zt = .135      # three boards with a groove between them
    for i in range(3):
        a, b = -y0 + i * w, -y0 + (i + 1) * w; P = [(a, .10), (a + .022, zt), (b - .022, zt), (b, .10)]; vs = [V((x, y, z)) for y, z in P for x in (-x0, x0)]
        g.add(vs, [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(3)], 'wood', (.78, .60, .92)[i], [v * kit_g for v in vs])
    for sx in (-1, 1):
        for sy in (-1, 1): rivet(g, 'iron', (sx * (X - .145), sy * (Y - .145), .186), (0, 0, 1), .060, .014, 6)
    if coin:                 # old coin with a square hole, let into the board
        n = 16; r = .40; q = .125; A = [2 * pi * (j + .5) / n + pi / 4 - pi / n for j in range(n)]
        def sq(j): t = (j % 4) / 4; c = [V((q, q, 0)), V((-q, q, 0)), V((-q, -q, 0)), V((q, -q, 0))]; return c[j // 4].lerp(c[(j // 4 + 1) % 4], t)
        ringv = lambda rr, z: [V((cos(a) * rr, sin(a) * rr, z)) for a in A]
        vs = ringv(r, .12) + ringv(r - .02, .172) + ringv(r - .065, .172) + ringv(r - .085, .158) + [sq(j) * 1.35 + V((0, 0, .158)) for j in range(n)] + [sq(j) * 1.18 + V((0, 0, .172)) for j in range(n)]
        g.add(vs, [[i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j] for i in range(5) for j in range(n)], 'brass', .5, k=1.5)
        c4 = [5 * n + 4 * j for j in range(4)]; h = [vs[i] for i in c4]; g.add(h + [V((v.x, v.y, .13)) for v in h] , [[j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j] for j in range(4)] + [[4, 5, 6, 7]], 'iron', .1)
    print(name, g.tris(), flush=True); return g
G = [plate('plate_shop', True, 2), plate('plate_craft', False, 2)]
if __name__ == '__main__':
    SHARP[0] = 28; KEEPK[0] = 1
    O = run('plate', G, {'a': ((.6, -5.6, 5.2), (0, 0, 0), 42), 'close': ((-1.2, -2.6, 1.9), (0, 0, .1), 40)}, ('plate',), res=800, ground=(.16, .10, .06), spread=4.4)
    json.dump([[f[1], [list(o.data.uv_layers[0].data[l].uv) for l in p.loop_indices]] for o, g in zip(O, G) for p, f in zip(o.data.polygons, g.f)], open(f'{W}/plate/uv.json', 'w'))