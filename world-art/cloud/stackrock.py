"""Mist rocks, second set: every rock is one or more closed stacks of slate beds. Beds step back into real ledges, moss lies only on ledges wide enough to hold it.
python rocks2.py -> exp/rocks2.glb + rocks2.json + chk/_rocks2.jpg (no Blender). Same names, places and sizes as rocks.py, so the copies are swapped on the spot."""
import json, math, random, sys
import numpy as np
import q as Q
D = Q.D; TOP = {}; DIP = (.0, .0)
def plan_ring(r, w, d, n, amp, p=3.4, cl=2):
    f = np.linspace(0, 2 * math.pi, 721)[:-1]; c, s = np.cos(f), np.sin(f); q = (np.abs(c / (w / 2)) ** p + np.abs(s / (d / 2)) ** p) ** (-1 / p); P = np.stack([c * q, s * q], 1); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]]), axis=0), axis=1))]); T = L[-1]
    pos = [(i + r.uniform(-.24, .24)) / n * T % T for i in range(n)]; pos.sort(); pts = np.array([P[min(719, int(np.searchsorted(L, t)))] for t in pos]); nr = pts / np.linalg.norm(pts, axis=1)[:, None]; off = np.array([r.uniform(-1, 1) for _ in range(n)]) * amp
    for _ in range(cl): i = r.randrange(n); off[i] -= amp * 1.7; off[(i + 1) % n] -= amp * .5
    return pts + nr * off[:, None], nr, off
def stack(k, r, x, z, w, d, h, yaw=0, y0=-24, n=None, th=(9, 17), taper=.16, tone=1.0, tile=60, amp=.085, ledge=3, cap=True, mw=2.4, name=None, lean=0.0, mat='rock', cl=3, step=.36):
    m = min(w, d); n = n or max(9, min(26, round((w + d) * 1.75 / 13))); B, nr, off = plan_ring(r, w, d, n, amp * m, 2.7, cl); a = math.radians(yaw); ca, sa = math.cos(a), math.sin(a); lx, lz = r.uniform(-lean, lean), r.uniform(-lean, lean)
    ys = [y0]
    while ys[-1] < h - th[0] * .5: ys.append(min(h, ys[-1] + (r.uniform(th[0] * .45, th[0]) if r.random() < .34 else r.uniform(*th))))
    if h - ys[-1] > .01: ys[-1] = h
    J = len(ys) - 1; R_ = []; cum = np.zeros(n); lim = min(.36, taper * 1.6) * m; dx, dz = DIP; brk = sorted(r.sample(range(n), max(3, n // 4)))
    def ring(o_, y, jit):
        q = B - nr * jit[:, None]; q = q * np.stack([np.maximum(.42, 1 - 2 * o_ / w), np.maximum(.42, 1 - 2 * o_ / d)], 1); X_, Z_ = x + q[:, 0] * ca + q[:, 1] * sa, z - q[:, 0] * sa + q[:, 1] * ca; yy = (y if np.ndim(y) else np.full(n, float(y))); f = (yy - y0) / max(1, h - y0); return np.stack([X_ + lx * f, yy + np.clip(f * 4, 0, 1) * ((X_ - x) * dx + (Z_ - z) * dz), Z_ + lz * f], 1)
    for j in range(J):
        jit = np.array([r.uniform(-.022, .022) for _ in range(n)]) * m; H_ = ys[j + 1] - ys[j]; rest = J - 1 - j
        if j:                                       # each stretch of the wall steps back at its own height
            for u, v in zip(brk, brk[1:] + [brk[0] + n]):
                if r.random() < step:
                    s_ = r.uniform(.035, .15) * m
                    for i in range(u, v): cum[i % n] = min(lim, cum[i % n] + s_ * r.uniform(.85, 1.1))
        if cap and J > 2 and rest == 0: cum = cum + .055 * m
        b = min(1.0, H_ * .10, m * .04); und = min(1.1, m * .025) * r.uniform(.2, 1.2); yt = ys[j + 1] + np.array([r.uniform(-.09, .09) for _ in range(n)]) * H_; R_.append((ring(cum + und, ys[j], jit), ring(cum, yt - b, jit), ring(cum + b * .9, yt, jit), r.random()))
    for j in range(J - 1): R_[j + 1][0][:, 1] = R_[j][2][:, 1]     # a bed starts exactly where the one below ends
    peri = lambda P: np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]])[:, [0, 2]], axis=0), axis=1))]); cre = np.clip(1 + off / (amp * m) * .13, .66, 1.05)
    wet = lambda y: .58 + .42 * max(0, min(1, (y + 1) / max(5, .10 * h)))
    def sh(P, i, f): return float(min(1, tone * f * cre[i] * wet(P[i][1])))
    for j, (b0, b1, b2, ru) in enumerate(R_):
        S = peri(b1); U = lambda i: S[i] / tile + ru
        for lo, hi, f0, f1 in ((b0, b1, .60, .96), (b1, b2, .96, 1.0)):
            for i in range(n):
                i2 = (i + 1) % n; q = [lo[i2], lo[i], hi[i], hi[i2]]; uv = [(U(i + 1), q[0][1] / tile), (U(i), q[1][1] / tile), (U(i), q[2][1] / tile + (.012 if hi is b2 else 0)), (U(i + 1), q[3][1] / tile + (.012 if hi is b2 else 0))]; k.quad(mat, [tuple(v) for v in q], uv, [sh(lo, i2, f0), sh(lo, i, f0), sh(hi, i, f1), sh(hi, i2, f1)])
        if j + 1 < len(R_):
            nx = R_[j + 1][0]
            for i in range(n):
                i2 = (i + 1) % n; q = [b2[i2], b2[i], nx[i], nx[i2]]; wd = min(np.linalg.norm(b2[i] - nx[i]), np.linalg.norm(b2[i2] - nx[i2])); up = np.cross(q[1] - q[0], q[2] - q[0])[1] > 0; mo = up and wd > mw and b2[i][1] > 2; tl = 14 if mo else tile
                k.quad('moss' if mo else mat, [tuple(v) for v in q], [(v[0] / tl, v[2] / tl) for v in q], [.95, .95, .55, .55] if mo else [sh(b2, i2, .92), sh(b2, i, .92), sh(nx, i, .55), sh(nx, i2, .55)])
    b2 = R_[-1][2]; c = b2.mean(0) + np.array([0, min(2.0, m * .05), 0]); In = c + (b2 - c) * .78; In[:, 1] = b2[:, 1] + min(1.0, m * .03); mo = m > 6 and mw < 50; tl = 14 if mo else tile; mt = 'moss' if mo else mat
    for i in range(n):
        i2 = (i + 1) % n; q = [b2[i2], b2[i], In[i], In[i2]]; k.quad(mat, [tuple(v) for v in q], [(v[0] / tile, v[2] / tile) for v in q], [.95, .95, .8, .8]); t = [In[i2], In[i], c]; k.tri(mt, [tuple(v) for v in t], [(v[0] / tl, v[2] / tl) for v in t], [.72, .72, 1.0])
    b0 = R_[0][0]; c = b0.mean(0); [k.tri(mat, [tuple(b0[i]), tuple(b0[(i + 1) % n]), tuple(c)], [(0, 0), (1, 0), (0, 1)], .5) for i in range(n)]
    if name: TOP.setdefault(name, []).append([round(float(In.mean(0)[0]), 1), round(float(In[:, 1].mean()), 1), round(float(In.mean(0)[2]), 1), round(m * .22, 1)])
