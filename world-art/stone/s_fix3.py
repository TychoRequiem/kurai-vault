"""Round 3: 1 buttresses that never stand before a window (glass sampled densely), 2 loose stones along the gravel paths, 3 the four gate windows whose glass sat behind the wall.
python s_fix3.py [skip,skip..] -> exp/fix3.glb, exp/data_f3.png. Replaces the butt* meshes of round 2."""
import sys, inspect, math, random, json, collections, numpy as np
from glbkit import *
import s_merge as S, s_gorge as Gz, plan as P
D = P.D; T['pstone'] = 18; T['stone'] = 18; T['timber'] = 8; T['paper'] = 8; BK_ = 0; SKIP = set(int(v) for v in sys.argv[1].split(',')) if len(sys.argv) > 1 and sys.argv[1] else set(); M.all.clear()
W_ = [np.array((i / 6, j / 6, 1 - i / 6 - j / 6)) for i in range(7) for j in range(7 - i)]
def dense(v): t = v.reshape(-1, 3, 3); return np.concatenate([w[0] * t[:, 0] + w[1] * t[:, 1] + w[2] * t[:, 2] for w in W_])
src = inspect.getsource(S.buttresses); n0 = len(src)
src = src.replace("GL = np.concatenate([v for m, v in K[k]", "GL = np.concatenate([dense(v) for m, v in K[k]"); assert len(src) == n0 + 7; src = src.replace('wd * .5 + .9', 'wd * .5 + 1.0').replace('top + .6)', 'top + 1.3)'); src = src.replace("        for a, r0, dx, dz in use:\n", "        for a, r0, dx, dz in use:\n            NB[0] += 1\n            if NB[0] - 1 in SKIP: continue\n            ID.append((NB[0] - 1, k, a))\n"); a1 = "nxt = (lay[i + 1][2] if i < 2 else .2) * s; e0, e1 = R0 + nxt - .1, R0 + dp + .28; sx, sz = dz, -dx; hw = w_ / 2 + .22"; assert a1 in src      # top slab runs on into the leaning wall, blocks stand straight
src = src.replace(a1, "e0, e1 = (R0 + lay[i + 1][2] * s - .1 if i < 2 else R0 - 1.7 * s), R0 + dp + .24; sx, sz = dz, -dx; hw = w_ / 2 + .16").replace('yw + r.uniform(-1.2, 1.2)', 'yw').replace('y1 + .95 * s', 'y1 + (.95 if i < 2 else 1.75) * s'); NB = [0]; ID = []
ns = dict(S.__dict__); ns.update(dense=dense, NB=NB, ID=ID, SKIP=SKIP, D=D); exec(src, ns); J = json.load(open(D + '/placements.json')); BOX = ns['buttresses'](J['houses']); [b.append(i[0]) for b, i in zip(BOX, ID)]; print('ids', len(ID), len(BOX), collections.Counter(i[1] for i in ID))
# ---- gravel paths
r = random.Random(31); L = S.load(D + '/exp/land.glb', lambda n: n.startswith('street')); cat = lambda w: np.concatenate([g[0] for n, G in L.items() if w in n for g in G]); up = lambda t: t[np.abs(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])[:, 1]) > 1e-4]; DU, PV = up(cat('dust')), up(cat('pave')); TR = np.concatenate([DU, PV]); E = collections.defaultdict(list); key = lambda p: (round(p[0] * 20), round(p[1] * 4), round(p[2] * 20))
for t in DU:
    for i in range(3): E[tuple(sorted((key(t[i]), key(t[(i + 1) % 3]))))].append((t[i], t[(i + 1) % 3], t[(i + 2) % 3]))
BD = [v[0] for v in E.values() if len(v) == 1]; A2, B2, C2 = TR[:, 0][:, ::2], TR[:, 1][:, ::2], TR[:, 2][:, ::2]; YY = TR[:, :, 1].mean(1); den = (B2[:, 1] - C2[:, 1]) * (A2[:, 0] - C2[:, 0]) + (C2[:, 0] - B2[:, 0]) * (A2[:, 1] - C2[:, 1])
def inside(x, z, y):
    u = ((B2[:, 1] - C2[:, 1]) * (x - C2[:, 0]) + (C2[:, 0] - B2[:, 0]) * (z - C2[:, 1])) / den; v = ((C2[:, 1] - A2[:, 1]) * (x - C2[:, 0]) + (A2[:, 0] - C2[:, 0]) * (z - C2[:, 1])) / den; return bool(((u > -.001) & (v > -.001) & (u + v < 1.001) & (np.abs(YY - y) < 1.5)).any())
H = collections.defaultdict(list); cnt = 0; base = lambda y: min((8, 26, 46), key=lambda q: abs(q - y))
def free(x, z, y, s): k = (int(x // 4), int(z // 4)); return all(math.dist((x, z), q[:2]) > (s + q[2]) * .8 or abs(q[3] - y) > 2 for i in (-1, 0, 1) for j in (-1, 0, 1) for q in H[(k[0] + i, k[1] + j)])
def cobble(x, z, y, s, ya, rise):
    """low worn stone: 5 or 6 sides, flat crown, sunk into the ground"""
    global cnt
    H[(int(x // 4), int(z // 4))].append((x, z, s, y)); q = r.randint(5, 6); a0 = r.uniform(0, 6.3); kx = r.uniform(1.0, 1.5); tx, tz = r.uniform(-.09, .09), r.uniform(-.09, .09); ca, sa = math.cos(ya), math.sin(ya); ring = []; n = f'grav{int(y > 9)}{int(x > 0)}{int(z > 100)}'; g = M.all.get(n) or M(n)
    for i in range(q): a = a0 + (i + r.uniform(-.28, .28)) * 2 * math.pi / q; e, f = math.cos(a) * s * kx, math.sin(a) * s * .9; ring.append((e * ca - f * sa, e * sa + f * ca))
    c = r.uniform(.62, .98); uo, vo = r.random(), r.random(); f3 = lambda p, k_, yy, t=1: (x + p[0] * k_, yy + (p[0] * tx + p[1] * tz) * t, z + p[1] * k_); Tp = [f3(p, .66, y + rise) for p in ring]; Lo = [f3(p, 1.0, y - .35, 0) for p in ring]; o = 1 if np.cross(np.array(Tp[1]) - Tp[0], np.array(Tp[2]) - Tp[0])[1] > 0 else -1; w3 = lambda p: (p[0] / 14 + uo, p[2] / 14 + vo)
    for i in range(1, q - 1): t = [Tp[0], Tp[i], Tp[i + 1]][::o]; g.tri('pstone', t, [w3(p) for p in t], c)
    for i in range(q): j = (i + 1) % q; f = [Tp[i], Tp[j], Lo[j], Lo[i]]; cc = [c * .92, c * .92, c * .5, c * .5]; f, cc = (f, cc) if o < 0 else (f[::-1], cc[::-1]); g.quad('pstone', f, [(p[0] / 14 + uo, (p[2] + p[1]) / 14 + vo) for p in f], cc)
    cnt += 1
PT = []
for a, b, c in BD:
    l = math.dist(a[::2], b[::2])
    if l < .05: continue
    nx, nz = -(b[2] - a[2]) / l, (b[0] - a[0]) / l
    if (c[0] - a[0]) * nx + (c[2] - a[2]) * nz > 0: nx, nz = -nx, -nz
    m = max(1, round(l / .8))
    for i in range(m): f = (i + .5) / m; PT.append((a[0] + (b[0] - a[0]) * f, a[2] + (b[2] - a[2]) * f, a[1] + (b[1] - a[1]) * f, nx, nz))
r.shuffle(PT); dens = lambda x, z: .5 + .5 * math.sin(x * .21 + 1.3 * math.sin(z * .13)) * math.cos(z * .17)
for big, pr in ((1.25, .16), (.85, .8), (.55, 1.0)):
    for x, z, y, nx, nz in PT:
        if r.random() > pr * (.45 + .75 * dens(x, z)) * (.55 if y > 9 else 1) or inside(x + nx * .5, z + nz * .5, y) or Gz.door(x, z, base(y)): continue
        s = big * r.uniform(.8, 1.2); o = r.uniform(-.45, .5); X, Z = x + nx * o, z + nz * o
        if free(X, Z, y, s): cobble(X, Z, y - .02, s, r.uniform(0, 6.3), r.uniform(.08, .2) + .08 * s)
        if big < 1 and r.random() < .16:
            o = r.uniform(1.4, 3.6); X, Z = x + nx * o, z + nz * o; s2 = r.uniform(.28, .6)
            if not inside(X, Z, y) and free(X, Z, y, s2) and Gz.solidground(X, Z, base(y)): cobble(X, Z, base(y), s2, r.uniform(0, 6.3), r.uniform(.12, .28))
# ---- life on the open ground: chips and pebbles in clumps, tufts of dry grass next to the worn tracks, at house walls and round the two stone yards
WORK = [(-150, 318), (150, 232)]; HS = [(h[1], h[3]) for h in J['houses'] if h[2] < 12]; DR = [(q['x'], q['z'], q['m']) for q in json.load(open(D + '/dress.json'))]; TC = [tuple(int(v) for v in c.split(',')) for c in open(D + '/tracks.txt').read().split()]; Y = S.load(D + '/exp/green.glb', lambda n: n.startswith('tough')); r = random.Random(77); CL = []; nt = 0; T['vegg'] = 8
def ok(x, z, gap): return not inside(x, z, 8) and P.near_way(x, z, 1.5) > 0 if False else not inside(x, z, 8) and Gz.solidground(x, z, 8) and all(math.dist((x, z), c) > gap for c in CL)
def clump(x, z, n, rad):
    for _ in range(n): a, q = r.uniform(0, 6.3), rad * r.random() ** .7; s = r.choice((.22, .3, .4, .55)) * r.uniform(.8, 1.2); X, Z = x + math.cos(a) * q, z + math.sin(a) * q; (free(X, Z, 8, s) and not inside(X, Z, 8) and Gz.solidground(X, Z, 8)) and cobble(X, Z, 8, s, a, s * r.uniform(.35, .6))
for x, z in WORK: clump(x, z, 34, 8); clump(x + 3, z - 2, 14, 4)
SP = []
for i, j in TC: a = r.uniform(0, 6.3); SP.append((i * 4 + 2 + math.cos(a) * 5.6, j * 4 + 4 + math.sin(a) * 5.6))
for hx, hz in HS: SP += [(hx + math.cos(a) * R_, hz + math.sin(a) * R_) for a, R_ in ((r.uniform(0, 6.3), r.uniform(13.5, 17)) for _ in range(3))]
r.shuffle(SP); keep = [(i * 4 + 2, j * 4 + 4) for i, j in TC]
for x, z in SP:
    if not (-190 < x < 160 and -60 < z < 425) or not ok(x, z, 17) or min(math.dist((x, z), k) for k in keep) < 4.4 or min(math.dist((x, z), q[:2]) for q in DR) < 2.5 or min(math.dist((x, z), h) for h in HS) < 12.5: continue
    CL.append((x, z)); west = x < -20 and z > 200; clump(x, z, r.randint(4, 8), 2.6)
    if r.random() < (.75 if west else .45): S.put(M.all.get(f'dry{int(x > 0)}{int(z > 200)}') or M(f'dry{int(x > 0)}{int(z > 200)}'), 'vegg', Y['tough__vegg'], x + 1.2, 8, z + .6, r.uniform(0, 360), r.uniform(.6, .95), r.uniform(.85, 1.1)); nt += 1
print('clumps', len(CL), 'tufts', nt)
# ---- gate windows, in the gate's own axes (x along the road front, z out)
g = M('gatewin')
for zs in (-1, 1):
    for x in (-6.2, 6.2):
        q = [(x - 1.05 * zs, 21.75, 3.66 * zs), (x + 1.05 * zs, 21.75, 3.66 * zs), (x + 1.05 * zs, 24.85, 3.66 * zs), (x - 1.05 * zs, 24.85, 3.66 * zs)]; g.quad('paper', q, None, [1, 1, .72, .72]); g.beam('timber', (x, 21.75, 3.72 * zs), (x, 24.85, 3.72 * zs), .16, .12, .9, (0, 0, 1)); [g.beam('timber', (x - 1.0, 21.75 + 3.1 * f, 3.71 * zs), (x + 1.0, 21.75 + 3.1 * f, 3.71 * zs), .12, .10, .9) for f in (.34, .67)]
# ---- tea house: glazed pots with spout and handle over the plain iron ones (world axes, room 80 46, floor 27.2)
T['verdi'] = 6; tp = M('teapots')
def face(mat, F_, mid, c=1.0): nn = np.cross(np.array(F_[1]) - F_[0], np.array(F_[2]) - F_[0]); nn = nn if abs(nn).sum() > 1e-9 else np.cross(np.array(F_[2]) - F_[0], np.array(F_[3]) - F_[0]); F_ = F_ if nn @ (np.mean(F_, 0) - mid) > 0 else F_[::-1]; tp.quad(mat, F_, None, c)
def teapot(x, y, z, s, a):
    PR = [(.46, 0), (.64, .16), (.69, .42), (.58, .74), (.36, .92), (.33, 1.0), (.10, 1.05), (.13, 1.16), (.02, 1.24)]; q = math.radians(a); ux, uz = math.cos(q), math.sin(q); n = 10
    P_ = lambda r, h, i: (x + r * s * math.cos(2 * math.pi * i / n), y + h * s, z + r * s * math.sin(2 * math.pi * i / n)); W = lambda u, h: (x + ux * u * s, y + h * s, z + uz * u * s)
    for (r0, h0), (r1, h1) in zip(PR, PR[1:]):
        for i in range(n): face('verdi', [P_(r0, h0, i), P_(r0, h0, i + 1), P_(r1, h1, i + 1), P_(r1, h1, i)], np.array((x, y + (h0 * .5 + .25) * s, z)), .86 + .16 * h0)
    tp.beam('verdi', W(.52, .34), W(.88, .62), .26 * s, .28 * s, .95); tp.beam('verdi', W(.84, .56), W(1.06, .98), .17 * s, .18 * s, 1.0)
    A_ = [(-.56 * math.cos(math.pi * i / 6), .72 + .95 * math.sin(math.pi * i / 6)) for i in range(7)]; [tp.beam('timber', W(*p), W(*q_), .09 * s, .11 * s, .9) for p, q_ in zip(A_, A_[1:])]
for (X, Y), a in zip(((5.4, 7.0), (10.6, .4), (3.4, -1.6), (9.0, -7.0)), (40, 200, 120, 300)): teapot(80 + Y, 26 + 1.2 + 1.79, 46 + X, .96, a)
teapot(80 + 7.4, 26 + 1.2 + 3.93, 46 - 9.1, 1.75, 60)
info = glb(D + '/exp/fix3.glb'); pack(D + '/exp/data_f3.png', dict(box=BOX, pos={n: [round(q, 3) for q in v[:6]] for n, v in info.items()})); s = collections.Counter()
for n, v in info.items(): s[n[:4]] += v[6]
print('stones', cnt, 'triangles', dict(s), 'meshes', len(info)); json.dump(BOX, open(D + '/exp/fix3_box.json', 'w'))


