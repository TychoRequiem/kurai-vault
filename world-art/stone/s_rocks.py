"""Stone Village canyon: closed stacks of rock beds that step back in ledges. Built once along the outline of plan.py, no copies.
Three rows (front, shoulder, skyline), the road out, a rock span over the road, fallen blocks at the feet, rocks in the water.
python s_rocks.py -> exp/rocks.glb, exp/rocks.json (pos, tops for houses on ledges, NoClimb ring)"""
import json, math, random
import numpy as np
from glbkit import *
import plan as P, s_land as L
D = P.D; TOP = []
def ring_plan(r, w, d, n, amp, p=7.0, cl=2):
    f = np.linspace(0, 2 * math.pi, 721)[:-1]; c, s = np.cos(f), np.sin(f); q = (np.abs(c / (w / 2)) ** p + np.abs(s / (d / 2)) ** p) ** (-1 / p); O = np.stack([c * q, s * q], 1); S = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([O, O[:1]]), axis=0), axis=1))]); t = S[-1]
    pos = sorted((i + r.uniform(-.24, .24)) / n * t % t for i in range(n)); pts = np.array([O[min(719, int(np.searchsorted(S, u)))] for u in pos]); nr = pts / np.linalg.norm(pts, axis=1)[:, None]; off = np.array([r.uniform(-1, 1) for _ in range(n)]) * amp
    for _ in range(cl): i = r.randrange(n); off[i] -= amp * 1.7; off[(i + 1) % n] -= amp * .5
    return pts + nr * off[:, None], nr, off
def stack(k, r, x, z, w, d, h, yaw=0.0, y0=-16, n=None, th=(9, 17), taper=.16, tone=1.0, tile=60, amp=.07, mw=2.0, lean=0.0, dip=(0, 0), solid=True, grass=False):
    """one closed rock; returns the flat top (x, y, z, radius)"""
    m = min(w, d); n = n or max(9, min(26, round((w + d) * 1.75 / 13))); B, nr, off = ring_plan(r, w, d, n, amp * m); a = math.radians(yaw); ca, sa = math.cos(a), math.sin(a); lx, lz = r.uniform(-lean, lean), r.uniform(-lean, lean); ys = [y0]
    while ys[-1] < h - th[0] * .5: ys.append(min(h, ys[-1] + (r.uniform(th[0] * .45, th[0]) if r.random() < .34 else r.uniform(*th))))
    ys[-1] = h; J = len(ys) - 1; R_ = []; cum = np.zeros(n); lim = min(.36, taper * 1.6) * m; dx, dz = dip; brk = sorted(r.sample(range(n), max(3, n // 4)))
    def ring(o_, y, jit):
        q = B - nr * jit[:, None]; q = q * np.stack([np.maximum(.42, 1 - 2 * o_ / w), np.maximum(.42, 1 - 2 * o_ / d)], 1); X_, Z_ = x + q[:, 0] * ca + q[:, 1] * sa, z - q[:, 0] * sa + q[:, 1] * ca; yy = (y if np.ndim(y) else np.full(n, float(y))); f = (yy - y0) / max(1, h - y0); return np.stack([X_ + lx * f, yy + np.clip(f * 4, 0, 1) * ((X_ - x) * dx + (Z_ - z) * dz), Z_ + lz * f], 1)
    for j in range(J):
        jit = np.array([r.uniform(-.022, .022) for _ in range(n)]) * m; H_ = ys[j + 1] - ys[j]
        if j:
            for u, v in zip(brk, brk[1:] + [brk[0] + n]):
                if r.random() < .36:
                    s_ = r.uniform(.035, .15) * m
                    for i in range(u, v): cum[i % n] = min(lim, cum[i % n] + s_ * r.uniform(.85, 1.1))
        if J > 2 and j == J - 1: cum = cum + .045 * m
        b = min(1.0, H_ * .10, m * .04); und = min(1.6, m * .03) * r.uniform(.2, 1.2); yt = ys[j + 1] + np.array([r.uniform(-.05, .05) for _ in range(n)]) * H_; R_.append((ring(cum + und, ys[j], jit), ring(cum, yt - b, jit), ring(cum + b * .9, yt, jit), r.random(), r.uniform(.90, 1.06)))
    for j in range(J - 1): R_[j + 1][0][:, 1] = R_[j][2][:, 1]
    peri = lambda Q: np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([Q, Q[:1]])[:, [0, 2]], axis=0), axis=1))]); cre = np.clip(1 + off / (amp * m) * .13, .66, 1.05); wet = lambda y: .60 + .40 * max(0, min(1, (y + 1) / 3)); T['rock'] = tile
    def sh(Q, i, f, t=1.0): return float(min(1, tone * t * f * cre[i] * wet(Q[i][1])))
    for j, (b0, b1, b2, ru, tn) in enumerate(R_):
        S = peri(b1); U = lambda i: S[i] / tile + ru
        for lo, hi, f0, f1 in ((b0, b1, .66, .98), (b1, b2, .98, 1.02)):
            for i in range(n): i2 = (i + 1) % n; q = [lo[i2], lo[i], hi[i], hi[i2]]; e = .012 if hi is b2 else 0; k.quad('bed', [tuple(v) for v in q], [(U(i + 1), q[0][1] / tile), (U(i), q[1][1] / tile), (U(i), q[2][1] / tile + e), (U(i + 1), q[3][1] / tile + e)], [sh(lo, i2, f0, tn), sh(lo, i, f0, tn), sh(hi, i, f1, tn), sh(hi, i2, f1, tn)])
        if j + 1 < len(R_):
            nx = R_[j + 1][0]
            for i in range(n):
                i2 = (i + 1) % n; q = [b2[i2], b2[i], nx[i], nx[i2]]; wd = min(np.linalg.norm(b2[i] - nx[i]), np.linalg.norm(b2[i2] - nx[i2])); up = np.cross(q[1] - q[0], q[2] - q[0])[1] > 0; mo = up and wd > mw; tl = 16 if mo else tile
                k.quad('dust' if mo else 'bed', [tuple(v) for v in q], [(v[0] / tl, v[2] / tl) for v in q], [1, 1, .62, .62] if mo else [sh(b2, i2, .92), sh(b2, i, .92), sh(nx, i, .55), sh(nx, i2, .55)])
    b2 = R_[-1][2]; c = b2.mean(0) + np.array([0, min(1.2, m * .04), 0]); mt, tl = ('dust', 16) if m > 9 else ('bed', tile)
    for i in range(n): t = [b2[(i + 1) % n], b2[i], c]; k.tri(mt, [tuple(v) for v in t], [(v[0] / tl, v[2] / tl) for v in t], [.86, .86, 1.0])
    b0 = R_[0][0]; c0 = b0.mean(0); [k.tri('bed', [tuple(b0[i]), tuple(b0[(i + 1) % n]), tuple(c0)], [(0, 0), (1, 0), (0, 1)], .5) for i in range(n)]
    if solid:                                                # two convex bodies: foot and head follow the step back
        mid = max(1, J // 2); [k.hull([tuple(v) for q in (R_[a][0], R_[b - 1][2]) for v in q]) for a, b in ((0, mid), (mid, J)) if b > a]
    return [round(float(c[0]), 1), round(float(b2[:, 1].min()), 1), round(float(c[2]), 1), round(float(np.linalg.norm((b2 - c)[:, [0, 2]], axis=1).min()), 1)]
def rim(step):
    """points along the canyon outline, step studs apart: x, z, tangent, outward normal"""
    A = [(P.rb(a / 4) * math.cos(math.radians(a / 4)), P.rb(a / 4) * math.sin(math.radians(a / 4))) for a in range(1440)]; o, s = [], 0
    for i in range(1440):
        a, b = A[i], A[(i + 1) % 1440]; s += math.dist(a, b)
        if s >= step: s -= step; l = math.dist(a, b); t = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); o.append((*b, *t, t[1], -t[0]))
    return o
def rock_rows():
    r = random.Random(77); H1 = [84, 118, 66, 132, 96, 74, 126, 104]
    for row, (step, out, w, d, hh, th) in enumerate(((58, 4, (74, 96), (62, 84), None, (8, 17)), (84, 62, (108, 136), (88, 104), (140, 196), (12, 22)), (124, 150, (150, 196), (120, 140), (205, 292), (16, 30)))):
        for i, (x, z, tx, tz, nx, nz) in enumerate(rim(step)):
            w_, d_ = r.uniform(*w), r.uniform(*d); h = H1[i % 8] * r.uniform(.92, 1.08) if hh is None else r.uniform(*hh); a = math.degrees(math.atan2(z, x)) % 360
            if z > 300 and abs(x) < (62 if row == 0 else 78 if row == 1 else 112): continue      # the road out
            o = out + d_ / 2; k = M.all.get(f'wall{row}_{int(a // (30 if row == 0 else 45))}') or M(f'wall{row}_{int(a // (30 if row == 0 else 45))}'); t = stack(k, r, x + nx * o, z + nz * o, w_, d_, h, math.degrees(math.atan2(-tz, tx)) + r.uniform(-7, 7), th=th, taper=.13 if row == 0 else .2, dip=(r.uniform(-.03, .03), 0), solid=row == 0, tile=60 if row < 2 else 90, tone=(1.0, .97, .94)[row], amp=.06); TOP.append([row, *t])
def gorge():
    r = random.Random(12); G = P.GORGE; S = P.spline(G, 6); k = M('gorge'); k2 = M('gorge_high'); seen = [0]
    for i in range(1, len(S)): seen.append(seen[-1] + math.dist(S[i - 1], S[i]))
    for sg in (-1, 1):
        for row, (step, off, w, d, hh) in enumerate(((38, 21, (50, 62), (46, 60), (62, 108)), (62, 66, (86, 104), (74, 90), (130, 188)))):
            u = -8 if row == 0 else 14
            while u < seen[-1] + 30:
                j = min(range(len(S)), key=lambda q: abs(seen[q] - max(0, u))); j1 = min(len(S) - 1, j + 1); a, b = S[j1 - 1], S[j1]; l = math.dist(a, b); t = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); w_, d_ = r.uniform(*w), r.uniform(*d); o = off + d_ / 2 + (9 if row == 0 and u < 10 else 0); e = u - seen[j]; x, z = S[j][0] + t[0] * e - t[1] * o * sg, S[j][1] + t[1] * e + t[0] * o * sg
                stack(k if row == 0 else k2, r, x, z, w_, d_, r.uniform(*hh), math.degrees(math.atan2(-t[1], t[0])) + r.uniform(-8, 8), th=(7, 15), taper=.14, solid=row == 0, amp=.06); u += step
    x, z = S[-1]; stack(k, r, x + 8, z + 34, 110, 48, 118, 0, th=(8, 16)); stack(k2, r, x, z + 84, 210, 84, 178, 4, th=(12, 22), solid=False)
def feet():
    """fallen blocks along the foot of the walls and rocks in the pools: only where nobody walks"""
    r = random.Random(41); k = {}; n = 0; done = []
    for x, z, tx, tz, nx, nz in rim(15):
        for _ in range(2):
            o = r.uniform(-20, 1); s = r.uniform(5, 15) if o > -9 else r.uniform(3.5, 7); q = (x + nx * o + tx * r.uniform(-7, 7), z + nz * o + tz * r.uniform(-7, 7)); w = P.water(*q)
            if r.random() < .30 or P.top(*q) > 0 or (z > 380 and abs(q[0]) < 60): continue
            if min([math.dist(q, (i['x'], i['z'])) - P.RAD[i['m']] - s * .7 for i in P.I if i['m'] in P.RAD] + [min(math.dist(q, p) for p in P.WP[n_]) - P.ST[n_][1] - s * .7 for n_ in P.ST]) < 1.5 or any(math.dist(q, d_[:2]) < (s + d_[2]) * .5 for d_ in done) or math.dist(q, P.QUARRY[:2]) < 46 or math.dist(q, P.DRILL[:2]) < 54: continue
            if any(P.segd(q, (f[0], f[2]), (t[0], t[2]))[0] < w_ / 2 + s for f, t, w_ in P.STAIR.values()) or any(P.segd(q, (f[0], f[2]), (t[0], t[2]))[0] < w_ / 2 + s for _, f, t, w_ in P.BRIDGE.values()): continue
            g = 'feet_%d' % (int(math.degrees(math.atan2(z, x)) % 360) // 60); kk = k.setdefault(g, None) or M(g); k[g] = kk; b = -13 if w > -8 else 3; h = P.LOW + s * r.uniform(.25, .75) if w < 0 else r.uniform(1, 7); stack(kk, r, *q, s, s * r.uniform(.7, 1.05), h, r.uniform(0, 90), y0=b, n=9, th=(max(1.4, (h - b) * .28), (h - b) * .5), taper=.28, tile=34, amp=.10, mw=99, solid=False, dip=(r.uniform(-.2, .2), r.uniform(-.2, .2))); kk.hbox((q[0], (b + h - .4) / 2, q[1]), (s * .8, h - b - .4, s * .7)); done.append((*q, s)); n += 1
    print('fallen blocks', n)
def shaded(n): L.arch(n, (-44, 84, 548), (26, 92, 536), 30, thick=9, down=30, rail=False)
if __name__ == '__main__':
    rock_rows(); gorge(); feet(); shaded('span'); 
    print(list(M.all)); names = sorted(M.all, key=lambda n: -sum(len(v) for v in M.all[n].m.values())); G = [[0, set()] for _ in range(3)]
    for n in names: q = min(G, key=lambda v: v[0]); q[0] += sum(len(v) for v in M.all[n].m.values()); q[1].add(n)
    info = {}; [info.update(glb(D + f'/exp/rocks{i}.glb', lambda n, q=q: n in q[1])) for i, q in enumerate(G)]
    json.dump(dict(pos=info, top=TOP), open(D + '/exp/rocks.json', 'w')); g = {}
    for n, v in info.items(): a = g.setdefault(n.split('__')[0], [0, 0]); a[0] += v[6] if '__col' not in n else 0; a[1] += '__col' in n
    print('meshes', len(info), 'visible', sum(1 for n in info if '__col' not in n), 'triangles', sum(a[0] for a in g.values()), 'bodies', sum(a[1] for a in g.values())); print(g); print('house ledges', [t for t in TOP if t[0] == 0 and t[4] > 14][:40])
    a = np.array(list(info.values()))[:, :6]; print('box', (a[:, :3] - a[:, 3:] / 2).min(0), (a[:, :3] + a[:, 3:] / 2).max(0))
