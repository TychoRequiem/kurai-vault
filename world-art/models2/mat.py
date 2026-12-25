"""Display cloths for the shop counters in Leaf: green linen with cream stripes, hem and fringe. Lies on z = 0; width along x, depth along y. Sizes: s 1.44 x 1.60, l 2.70 x 1.60.
usage: mat.py <log> <size> <samples> [geo]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
kit.set_flag(70.)
def mat(name, W_, D, seed):
    random.seed(seed); g = Geo(name); o = V((seed * 3.1, seed * 1.7, 0))
    def F(x, y):   # soft folds, flat where the goods lie
        e = max(abs(x) / (W_ / 2), abs(y) / (D / 2)); f = .030 + .022 * mn.noise(V((x * 1.9, y * 1.5, 0)) + o) * ss(.35, .95, e) + .018 * ss(.80, .97, e) * sin(9 * x + 5 * y + seed)
        w = .012 * sin(4.1 * y + seed) + .010 * sin(9 * y); d = .012 * sin(3.7 * x + seed); return V((x + w * abs(x) * 2 / W_, y + d * abs(y) * 2 / D, max(.016, f)))
    b = [-1, -.90, -.80, -.72, -.66, .66, .72, .80, .90, 1]; kinds = ['cloth', 'clothw', 'cloth', 'clothw', 'cloth', 'clothw', 'cloth', 'clothw', 'cloth']; ny = 12
    for (u0, u1), k in zip(zip(b, b[1:]), kinds):      # stripes run along the depth
        nx = max(1, round((u1 - u0) * W_ / 2 / .16))
        cloth(g, k, lambda u, v: F(lerp(u0, u1, u) * W_ / 2, lerp(-D / 2, D / 2, v)), nx, ny, .5, False)
    # rolled hem on the long sides, folded edge on the ends
    for s in (-1, 1):
        tube(g, 'cloth', [F(s * W_ / 2, lerp(-D / 2, D / 2, i / 10)) * 1 - V((0, 0, .008)) for i in range(11)], .021, 5, tint=.4)
        tube(g, 'clothw', [F(lerp(-W_ / 2, W_ / 2, i / 12), s * D / 2) - V((0, 0, .008)) for i in range(13)], .019, 5, tint=.4)
        n = round(W_ / .085)
        for i in range(n):   # fringe
            p = F(lerp(-W_ / 2 + .03, W_ / 2 - .03, i / (n - 1)), s * D / 2); q = p + V((U(-.022, .022), s * U(.085, .125), 0)); q.z = .010; tube(g, 'clothw', [p - V((0, 0, .008)), (p + q) / 2 + V((0, 0, .003)), q], [.014, .013, .017], 4, True, tint=U(.2, .8))
    print(name, g.tris(), flush=True); return g
G = [mat('mat_s', 1.44, 1.60, 3), mat('mat_l', 2.70, 1.60, 5)]
if __name__ == '__main__': run('mat_leaf', G, {'a': ((1.2, -4.2, 3.0), (0, 0, 0), 34), 'close': ((-1.9, -2.0, 1.2), (-1.2, -.3, 0), 34)}, ('leaf',), res=800, ground=(.20, .12, .08), spread=3.0)
