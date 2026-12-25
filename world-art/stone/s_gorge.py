"""Round 2: real ledges, joints (cracks) and fallen rock on the walls next to the road through the gorge, broken stones along the paving,
sand slopes on the plateaus. No Blender. python s_gorge.py -> exp/round2.glb, exp/round2.json (positions), exp/data_r2.png (collision boxes, sand cells)"""
import s_rocks as K, s_land as L, plan as P, json, math, random, numpy as np
from glbkit import *
D = P.D; M.all.clear(); K.rock_rows(); K.gorge()
TR = np.array([[v for v in t[0]] for n, k in M.all.items() if n.startswith(('gorge', 'wall0')) for mt, Ls in k.m.items() if not mt.startswith('col') for t in Ls], float); M.all.clear()
A_, E1, E2 = TR[:, 0], TR[:, 1] - TR[:, 0], TR[:, 2] - TR[:, 0]; near = (np.abs(TR[:, :, 0]).min(1) < 90) & (TR[:, :, 2].max(1) > 420); A_, E1, E2 = A_[near], E1[near], E2[near]; print('wall triangles', len(A_))
def ray(o, d):
    d = np.array(d, float); p = np.cross(d, E2); q = (E1 * p).sum(1); ok = np.abs(q) > 1e-9; t = np.array(o, float) - A_; u = (t * p).sum(1) / np.where(ok, q, 1); s = np.cross(t, E1); v = (s * d).sum(1) / np.where(ok, q, 1); w = (E2 * s).sum(1) / np.where(ok, q, 1); h = w[ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (w > .05)]
    return float(h.min()) if len(h) else 99.0
BOX = []; S = P.spline(P.GORGE, 5); U_ = [0]; [U_.append(U_[-1] + math.dist(a, b)) for a, b in zip(S, S[1:])]
KEEP = [(-6, 552, 8), (-14, 552, 8), (-26, 520, 5), (-7, 570, 5), (0, 448, 24), (0, 614, 9)]      # arrivals, lamps, gate, way out
def at(u):
    u = max(0, min(U_[-1] - .01, u)); i = next(i for i in range(len(U_) - 1) if U_[i + 1] > u); f = (u - U_[i]) / (U_[i + 1] - U_[i]); a, b = S[i], S[i + 1]; l = math.dist(a, b); return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, (b[0] - a[0]) / l, (b[1] - a[1]) / l
def keepout(x, z): return min(math.hypot(x - a, z - b) - r for a, b, r in KEEP)
def gorge_near():
    r = random.Random(33); wid = []; n = 0; rub = []
    for sg in (-1, 1):
        u = 8.0; prev = 0
        while u < U_[-1] - 34:
            w = r.choice((r.uniform(5, 8), r.uniform(8, 13), r.uniform(12, 18))); x, z, tx, tz = at(u + w / 2); nx, nz = -tz * sg, tx * sg; ds = [ray((x, y, z), (nx, 0, nz)) for y in (9.5, 13, 18, 26, 36)]; d0 = min(ds[:3])
            if d0 > 60 or r.random() < .13: rub += [(u + w * r.random(), sg, d0)] * 3; u += w * .7; continue
            c = r.random(); h = r.uniform(12.5, 17) if c < .36 else r.uniform(20, 32) if c < .74 else r.uniform(36, 58); out = r.uniform(1.8, 6.0) * (1.15 if h < 18 else .9); k = max(0, min(1, keepout(x + nx * d0, z + nz * d0) / 8)); out = .5 + (out - .5) * k; far = max(v for v, y in zip(ds, (9.5, 13, 18, 26, 36)) if y < h + 6 and v < 90); dep = min(26, max(7, far - d0 + out + 4)); o = d0 - out + dep / 2; wid.append((round(z), sg, round(d0 - out, 1)))
            g = M.all.get(f'gl{int(sg > 0)}_{int(u // 75)}') or M(f'gl{int(sg > 0)}_{int(u // 75)}'); yaw = math.degrees(math.atan2(-tz, tx)) + r.uniform(-6, 6); px, pz = x + nx * o, z + nz * o
            K.stack(g, r, px, pz, w, dep, h, yaw, y0=5, n=max(10, min(20, int((w + dep) * .8))), th=(2.2, 5.4), taper=.13, tone=r.uniform(.92, 1.08), tile=44, amp=.085, mw=1.3, dip=(r.uniform(-.05, .05), r.uniform(-.03, .03)), solid=False); n += 1
            if out > .9: BOX.append([round(v, 2) for v in (px, (5 + h) / 2, pz, w * .9, h - 5, dep - .5, yaw)])
            if r.random() < .55: rub.append((u + w * r.random(), sg, d0 - out))
            u += w + (r.uniform(.35, 1.1) if r.random() < .72 else r.uniform(2.5, 6))
    done = []; m = 0
    for u, sg, d0 in rub:                                   # fallen rock: one big piece with small ones round it, always at the foot of the wall
        x, z, tx, tz = at(u); nx, nz = -tz * sg, tx * sg; big = r.uniform(2.4, 5.0); lim = 13.5
        for i in range(r.randint(4, 7)):
            s = big if i == 0 else r.uniform(.7, 2.2); o = min(d0 - s * .25, 60) - (0 if i == 0 else r.uniform(0, 4.0)); a = r.uniform(-1, 1) * (1 if i == 0 else 5.5); q = (x + nx * o + tx * a, z + nz * o + tz * a)
            if o < lim * .62 or keepout(*q) < s * .6 - (0 if s < 1.6 else -2) or min(math.dist(q, p) for p in S) < 9.5 + s * .5 or any(math.dist(q, v[:2]) < (s + v[2]) * .42 for v in done): continue
            g = M.all[min((n_ for n_ in M.all if n_.startswith(f'gl{int(sg > 0)}')), key=lambda n_: abs(int(n_.split('_')[1]) - int(u // 75)))]; h = 8 + s * r.uniform(.35, .8); K.stack(g, r, *q, s * r.uniform(1, 1.5), s, h, r.uniform(0, 180), y0=7.2, n=8, th=(max(.7, s * .3), max(.9, s * .55)), taper=.25, tile=22, amp=.11, mw=99, solid=False, dip=(r.uniform(-.25, .25), r.uniform(-.25, .25)), tone=1.05); done.append((*q, s)); m += 1
            if s > 1.5: BOX.append([round(v, 2) for v in (q[0], (7 + h) / 2, q[1], s, h - 7, s * .85, 0)])
    print('buttresses', n, 'rocks', m, 'narrowest', sorted(wid, key=lambda q: q[2])[:8])
# ---------------------------------------------------------------- paving edges
DISC = [(0, 356, 45, P.LOW, .40, 2), (18, 174, 36, P.LOW, .42, 3), (0, -150, 21, 26, .30, 4)]; EDGE = []; WAY = []
for j, (n, (p, hw, y, mat)) in enumerate(P.ST.items()):
    r = random.Random(j + 5); pts = P.spline(p, 5); m = len(pts); A, B_ = [], []; lift = .07 + .035 * j if y == P.LOW else .07 + .03 * (j % 6)
    for i in range(m): a, b = pts[max(0, i - 1)], pts[min(m - 1, i + 1)]; l = math.dist(a, b); u, v = -(b[1] - a[1]) / l, (b[0] - a[0]) / l; w0, w1 = hw + r.uniform(-.7, .7), hw + r.uniform(-.7, .7); A.append((pts[i][0] + u * w0, pts[i][1] + v * w0, u, v)); B_.append((pts[i][0] - u * w1, pts[i][1] - v * w1, -u, -v))
    EDGE += [(n, A, y, lift, mat, 0), (n, B_, y, lift, mat, 0)]; WAY.append((n, pts, hw, y))
for i, (cx, cz, rad, y, lift, sd) in enumerate(DISC): r = random.Random(sd); E = [(cx + math.cos(2 * math.pi * q / 40) * rad * r.uniform(.97, 1.03), cz + math.sin(2 * math.pi * q / 40) * rad * r.uniform(.97, 1.03), math.cos(2 * math.pi * q / 40), math.sin(2 * math.pi * q / 40)) for q in range(40)]; EDGE.append((f'd{i}', E + E[:1], y, lift, 'pave', 1))
def covered(x, z, y, own, pad=-.9): return any(n != own and y_ == y and min(P.segd((x, z), a, b)[0] for a, b in zip(p, p[1:])) < hw + pad for n, p, hw, y_ in WAY) or any(f'd{i}' != own and d[3] == y and math.hypot(x - d[0], z - d[1]) < d[2] + pad for i, d in enumerate(DISC))
FEET = [(f, w) for f, t, w in P.STAIR.values()] + [(t, w) for f, t, w in P.STAIR.values()] + [(e, w) for _, f, t, w in P.BRIDGE.values() for e in (f, t)]
def door(x, z, y): return any(abs(f[1] - y) < 3 and math.hypot(x - f[0], z - f[2]) < w / 2 + 2.6 for f, w in FEET)
def solidground(x, z, y): return P.top(x, z) == y and all(P.sd((x, z), Q) > 1.2 for yy, Q in P.MESA.values() if yy == y and P.inside((x, z), Q)) if y > P.LOW else P.top(x, z) < 0 and P.water(x, z) < -1.5
CELL = {}
def edges():
    r = random.Random(8); cnt = 0; sl = 0
    for n, E, y, lift, mat, isd in EDGE:
        C = [0]; [C.append(C[-1] + math.dist(a[:2], b[:2])) for a, b in zip(E, E[1:])]
        def pt(u): i = min(len(E) - 2, next((i for i in range(len(E) - 1) if C[i + 1] >= u), len(E) - 2)); f = (u - C[i]) / max(1e-6, C[i + 1] - C[i]); return [a + (b - a) * f for a, b in zip(E[i], E[i + 1])]
        if y > P.LOW:                                       # plateau tops: sand drifted over the edge of the path
            g = M.all.get('drift') or M('drift'); m = max(2, int(C[-1] / 2.2)); prev = None
            for i in range(m + 1):
                x, z, u, v = pt(C[-1] * i / m); a, b = r.uniform(.1, 1.5), r.uniform(1.6, 2.9); cur = None if covered(x, z, y, n) or door(x, z, y) or not solidground(x + u * b, z + v * b, y) else ((x - u * a, y + lift + .025, z - v * a), (x + u * .5, y + lift + .02, z + v * .5), (x + u * b, y - .03, z + v * b))
                if prev and cur:
                    for q in range(2):
                        f = [prev[q], cur[q], cur[q + 1], prev[q + 1]]; nn = np.cross(np.array(f[1]) - f[0], np.array(f[2]) - f[0]); f = f if nn[1] > 0 else f[::-1]; g.quad('dust', f, [(p[0] / 16, p[2] / 16) for p in f], [L.shade(p[0], p[2]) for p in f]); sl += 2
                prev = cur
        else:                                               # low ground is terrain: list of 4 stud cells that get a thin bank of sand
            m = max(2, int(C[-1] / 1.5))
            for i in range(m + 1):
                x, z, u, v = pt(C[-1] * i / m)
                for o in (1.4, 3.4, 5.2):
                    X, Z = x + u * o, z + v * o
                    if door(X, Z, y) or not solidground(X, Z, y): continue
                    ci, cj = math.floor((X + 2) / 4), math.floor((Z) / 4); cx, cz = ci * 4, cj * 4 + 2                       # world grid: 8750 = 4k + 2, 24000 = 4k
                    if covered(cx, cz, y, '', 1.0): continue
                    t = lift + .14 + .30 * P.noise(cx, cz, .11); CELL[(ci, cj)] = max(CELL.get((ci, cj), 0), round(t if o < 2 else t * .72, 3))
        if mat != 'pave': continue
        u_ = r.uniform(0, 2)
        while u_ < C[-1]:
            s = r.uniform(.75, 1.5) if r.random() < .75 else r.uniform(1.4, 2.0); u_ += s * r.uniform(1.1, 1.9); x, z, u, v = pt(min(C[-1], u_))
            if r.random() < .16: u_ += r.uniform(1, 5); continue
            o = r.uniform(-.55, .85) if r.random() < .8 else r.uniform(1.2, 3.2); x, z = x + u * o, z + v * o
            if covered(x, z, y, n, .3) or door(x, z, y) or not solidground(x, z, y): continue
            sz = s * (1 if o < 1.2 else .62); top = y + (lift + r.uniform(.07, .17) if o < 1.2 else r.uniform(.16, .34)); q = r.randint(5, 7); a0 = r.uniform(0, 6.3); tx, tz = r.uniform(-.05, .05), r.uniform(-.05, .05); kx = r.uniform(.8, 1.35); ya = math.atan2(-u, v) + r.uniform(-.5, .5); ca, sa = math.cos(ya), math.sin(ya); ring = []
            for i in range(q): a = a0 + (i + r.uniform(-.22, .22)) * 2 * math.pi / q; e, f = math.cos(a) * sz * kx, math.sin(a) * sz * .8; ring.append((e * ca - f * sa, e * sa + f * ca))
            g = M.all.get(f'curb{int(y > P.LOW)}{int(x > 0)}{int(z > 150)}') or M(f'curb{int(y > P.LOW)}{int(x > 0)}{int(z > 150)}'); c = r.uniform(.86, 1.12); uo, vo = r.random(), r.random(); f3 = lambda p, k_, yy: (x + p[0] * k_, yy + (p[0] * tx + p[1] * tz) * k_, z + p[1] * k_); T_ = [f3(p, .86, top) for p in ring]; Bm = [f3(p, 1.0, top - .13) for p in ring]; Lo = [f3(p, 1.02, y - .25) for p in ring]; ord_ = 1 if np.cross(np.array(T_[1]) - T_[0], np.array(T_[2]) - T_[0])[1] > 0 else -1; w3 = lambda p: (p[0] / 18 + uo, p[2] / 18 + vo)
            for i in range(1, q - 1): t = [T_[0], T_[i], T_[i + 1]][::ord_]; g.tri('pstone', t, [w3(p) for p in t], c)
            for lo, hi, s0, s1 in ((Bm, T_, .85, 1), (Lo, Bm, .55, .85)):
                for i in range(q): i2 = (i + 1) % q; f = [hi[i], hi[i2], lo[i2], lo[i]]; cc = [c * s1, c * s1, c * s0, c * s0]; f, cc = (f, cc) if ord_ < 0 else (f[::-1], cc[::-1]); f = f; g.quad('pstone', f, [(p[0] / 18 + uo, (p[2] + p[1]) / 18 + vo) for p in f], cc)
            cnt += 1
    print('stones', cnt, 'slope triangles', sl, 'sand cells', len(CELL))
T['pstone'] = 18
if __name__ == '__main__':
    gorge_near(); edges(); info = glb(D + '/exp/round2.glb'); json.dump(info, open(D + '/exp/round2.json', 'w')); pack(D + '/exp/data_r2.png', dict(box=BOX, cell=[[a, b, c] for (a, b), c in CELL.items()], pos={n: [round(q, 3) for q in v[:6]] for n, v in info.items()}))
    bad = 0
    for n, k in M.all.items():                              # winding: stones must face up on top
        for mt, Ls in k.m.items():
            if mt == 'pstone': bad += sum(1 for t in Ls if t[3][1] < -.3)
    print({n: v[6] for n, v in info.items()}, 'sum', sum(v[6] for v in info.values()), 'boxes', len(BOX), 'down', bad)
