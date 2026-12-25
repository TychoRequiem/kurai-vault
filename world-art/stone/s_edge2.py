"""Round 3: broken paving stones exactly on the real edge of the paving meshes (land.glb), so no straight cut stays visible.
python s_edge2.py -> exp/edge3.glb, exp/data_e3.png. Replaces the curb* meshes of round 2."""
import math, random, json, collections, numpy as np
from glbkit import *
import s_merge as S, s_gorge as Gz, plan as P
D = P.D; M.all.clear(); T['pstone'] = 18; r = random.Random(12)
L = S.load(D + '/exp/land.glb', lambda n: 'pave' in n); TR = np.concatenate([g[0] for G in L.values() for g in G]); UP = np.cross(TR[:, 1] - TR[:, 0], TR[:, 2] - TR[:, 0])[:, 1]; TR = TR[np.abs(UP) > 1e-4]
key = lambda p: (round(p[0] * 20), round(p[1] * 4), round(p[2] * 20)); E = collections.defaultdict(list)
for t in TR:
    for i in range(3): a, b, c = t[i], t[(i + 1) % 3], t[(i + 2) % 3]; E[tuple(sorted((key(a), key(b))))].append((a, b, c))
BD = [v[0] for v in E.values() if len(v) == 1]; print('triangles', len(TR), 'edge pieces', len(BD), 'length', round(sum(math.dist(a[::2], b[::2]) for a, b, _ in BD)))
A2, B2, C2 = TR[:, 0][:, ::2], TR[:, 1][:, ::2], TR[:, 2][:, ::2]; YY = TR[:, :, 1].mean(1); den = (B2[:, 1] - C2[:, 1]) * (A2[:, 0] - C2[:, 0]) + (C2[:, 0] - B2[:, 0]) * (A2[:, 1] - C2[:, 1])
def inside(x, z, y):
    u = ((B2[:, 1] - C2[:, 1]) * (x - C2[:, 0]) + (C2[:, 0] - B2[:, 0]) * (z - C2[:, 1])) / den; v = ((C2[:, 1] - A2[:, 1]) * (x - C2[:, 0]) + (A2[:, 0] - C2[:, 0]) * (z - C2[:, 1])) / den; return bool(((u > -.001) & (v > -.001) & (u + v < 1.001) & (np.abs(YY - y) < 1.5)).any())
H = collections.defaultdict(list); cnt = skip = 0; DB = []
def free(x, z, y, s):
    k = (int(x // 4), int(z // 4)); return all(math.dist((x, z), q[:2]) > (s + q[2]) * .74 or abs(q[3] - y) > 2 for i in (-1, 0, 1) for j in (-1, 0, 1) for q in H[(k[0] + i, k[1] + j)])
def stone(x, z, y, s, ya, rise, kx):
    global cnt
    H[(int(x // 4), int(z // 4))].append((x, z, s, y)); q = r.randint(5, 6); a0 = r.uniform(0, 6.3); tx, tz = r.uniform(-.035, .035), r.uniform(-.035, .035); ca, sa = math.cos(ya), math.sin(ya); ring = []
    for i in range(q): a = a0 + (i + r.uniform(-.24, .24)) * 2 * math.pi / q; e, f = math.cos(a) * s * kx, math.sin(a) * s * .86; ring.append((e * ca - f * sa, e * sa + f * ca))
    n = f'edge{int(y > P.LOW + 1)}{int(x > 0)}{int(z > 150)}'; g = M.all.get(n) or M(n); c = r.uniform(.84, 1.1); uo, vo = r.random(), r.random(); f3 = lambda p, k_, yy, t=1: (x + p[0] * k_, yy + (p[0] * tx + p[1] * tz) * t, z + p[1] * k_); top = y + rise; Tp = [f3(p, .86, top) for p in ring]; Lo = [f3(p, 1.03, y - .5, 0) for p in ring]
    o = 1 if np.cross(np.array(Tp[1]) - Tp[0], np.array(Tp[2]) - Tp[0])[1] > 0 else -1; w3 = lambda p: (p[0] / 18 + uo, p[2] / 18 + vo)
    for i in range(1, q - 1): t = [Tp[0], Tp[i], Tp[i + 1]][::o]; g.tri('pstone', t, [w3(p) for p in t], c)
    for i in range(q): j = (i + 1) % q; f = [Tp[i], Tp[j], Lo[j], Lo[i]]; cc = [c * .95, c * .95, c * .5, c * .5]; f, cc = (f, cc) if o < 0 else (f[::-1], cc[::-1]); g.quad('pstone', f, [(p[0] / 18 + uo, (p[2] + p[1]) / 18 + vo) for p in f], cc)
    cnt += 1
r.shuffle(BD); PT = []
for a, b, c in BD:
    l = math.dist(a[::2], b[::2])
    if l < .05: continue
    nx, nz = -(b[2] - a[2]) / l, (b[0] - a[0]) / l
    if (c[0] - a[0]) * nx + (c[2] - a[2]) * nz > 0: nx, nz = -nx, -nz
    m = max(1, round(l / .55))
    for i in range(m): f = (i + .5) / m; PT.append((a[0] + (b[0] - a[0]) * f, a[2] + (b[2] - a[2]) * f, a[1] + (b[1] - a[1]) * f, nx, nz))
r.shuffle(PT)
def base(y): return min((8, 26, 46), key=lambda q: abs(q - y))
for big in (1.75, 1.3, .95, .7):
    for x, z, y, nx, nz in PT:
        if inside(x + nx * .5, z + nz * .5, y): continue
        s = big * r.uniform(.88, 1.12); o = r.uniform(-.25, .45) * s; X, Z = x + nx * o, z + nz * o
        if not free(X, Z, y, s): continue
        if Gz.door(X, Z, base(y)): skip += 1; continue
        stone(X, Z, y - .02, s, math.atan2(nx, -nz) + r.uniform(-.3, .3), r.uniform(.05, .12), r.uniform(.95, 1.3))
        if r.random() < .13 and big < 1.5:                       # a loose piece further out
            o = r.uniform(2.2, 3.8); X, Z = x + nx * o, z + nz * o; s2 = r.uniform(.45, .8)
            if not inside(X, Z, y) and free(X, Z, y, s2) and Gz.solidground(X, Z, base(y)) and not Gz.door(X, Z, base(y)): stone(X, Z, base(y), s2, r.uniform(0, 6), r.uniform(.16, .3), 1.1)
info = glb(D + '/exp/edge3.glb'); pack(D + '/exp/data_e3.png', dict(pos={n: [round(q, 3) for q in v[:6]] for n, v in info.items()})); print('stones', cnt, 'door skip', skip, 'triangles', sum(v[6] for v in info.values()), 'meshes', len(info))
