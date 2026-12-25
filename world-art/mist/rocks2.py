"""Mist rocks, second set: every rock is one or more closed stacks of slate beds. Beds step back into real ledges, moss lies only on ledges wide enough to hold it.
python rocks2.py -> exp/rocks2.glb + rocks2.json + chk/_rocks2.jpg (no Blender). Same names, places and sizes as rocks.py, so the copies are swapped on the spot."""
import json, math, random, sys
import numpy as np
import quays as Q
D = Q.D; Q.T.update(slate=60, moss=14); TOP = {}; DIP = (.0, .0)
def plan_ring(r, w, d, n, amp, p=3.4, cl=2):
    f = np.linspace(0, 2 * math.pi, 721)[:-1]; c, s = np.cos(f), np.sin(f); q = (np.abs(c / (w / 2)) ** p + np.abs(s / (d / 2)) ** p) ** (-1 / p); P = np.stack([c * q, s * q], 1); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]]), axis=0), axis=1))]); T = L[-1]
    pos = [(i + r.uniform(-.24, .24)) / n * T % T for i in range(n)]; pos.sort(); pts = np.array([P[min(719, int(np.searchsorted(L, t)))] for t in pos]); nr = pts / np.linalg.norm(pts, axis=1)[:, None]; off = np.array([r.uniform(-1, 1) for _ in range(n)]) * amp
    for _ in range(cl): i = r.randrange(n); off[i] -= amp * 1.7; off[(i + 1) % n] -= amp * .5
    return pts + nr * off[:, None], nr, off
def stack(k, r, x, z, w, d, h, yaw=0, y0=-24, n=None, th=(9, 17), taper=.16, tone=1.0, tile=60, amp=.085, ledge=3, cap=True, mw=2.4, name=None, lean=0.0):
    m = min(w, d); n = n or max(9, min(26, round((w + d) * 1.75 / 13))); B, nr, off = plan_ring(r, w, d, n, amp * m); a = math.radians(yaw); ca, sa = math.cos(a), math.sin(a); lx, lz = r.uniform(-lean, lean), r.uniform(-lean, lean)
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
                if r.random() < .36:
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
                i2 = (i + 1) % n; q = [lo[i2], lo[i], hi[i], hi[i2]]; uv = [(U(i + 1), q[0][1] / tile), (U(i), q[1][1] / tile), (U(i), q[2][1] / tile + (.012 if hi is b2 else 0)), (U(i + 1), q[3][1] / tile + (.012 if hi is b2 else 0))]; k.quad('slate', [tuple(v) for v in q], uv, [sh(lo, i2, f0), sh(lo, i, f0), sh(hi, i, f1), sh(hi, i2, f1)])
        if j + 1 < len(R_):
            nx = R_[j + 1][0]
            for i in range(n):
                i2 = (i + 1) % n; q = [b2[i2], b2[i], nx[i], nx[i2]]; wd = min(np.linalg.norm(b2[i] - nx[i]), np.linalg.norm(b2[i2] - nx[i2])); up = np.cross(q[1] - q[0], q[2] - q[0])[1] > 0; mo = up and wd > mw and b2[i][1] > 2; tl = 14 if mo else tile
                k.quad('moss' if mo else 'slate', [tuple(v) for v in q], [(v[0] / tl, v[2] / tl) for v in q], [.95, .95, .55, .55] if mo else [sh(b2, i2, .92), sh(b2, i, .92), sh(nx, i, .55), sh(nx, i2, .55)])
    b2 = R_[-1][2]; c = b2.mean(0) + np.array([0, min(2.0, m * .05), 0]); In = c + (b2 - c) * .78; In[:, 1] = b2[:, 1] + min(1.0, m * .03); mo = m > 6 and mw < 50; tl = 14 if mo else tile; mt = 'moss' if mo else 'slate'
    for i in range(n):
        i2 = (i + 1) % n; q = [b2[i2], b2[i], In[i], In[i2]]; k.quad('slate', [tuple(v) for v in q], [(v[0] / tile, v[2] / tile) for v in q], [.95, .95, .8, .8]); t = [In[i2], In[i], c]; k.tri(mt, [tuple(v) for v in t], [(v[0] / tl, v[2] / tl) for v in t], [.72, .72, 1.0])
    b0 = R_[0][0]; c = b0.mean(0); [k.tri('slate', [tuple(b0[i]), tuple(b0[(i + 1) % n]), tuple(c)], [(0, 0), (1, 0), (0, 1)], .5) for i in range(n)]
    if name: TOP.setdefault(name, []).append([round(float(In.mean(0)[0]), 1), round(float(In[:, 1].mean()), 1), round(float(In.mean(0)[2]), 1), round(m * .22, 1)])
def cluster(n, sd, P, foot, spread, lo, hi, size):
    global DIP; k = Q.M(n); r = random.Random(sd); DIP = (r.uniform(-.14, .14), r.uniform(-.10, .10))
    for x, z, w, d, h, yaw in P: stack(k, r, x, z, w, d, h, yaw, th=(7, 17), taper=.24, name=n, amp=.12, lean=6, tone=r.uniform(.93, 1.04), n=max(12, round((w + d) * 1.75 / 5.5)), mw=1.6)
    for i in range(foot): a = 2 * math.pi * (i + r.uniform(-.3, .3)) / foot; w = r.uniform(*size); stack(k, r, math.cos(a) * spread[0], math.sin(a) * spread[1], w, w * r.uniform(.7, 1.1), r.uniform(lo, hi), r.uniform(0, 90), y0=-20, th=(4, 8), taper=.3, amp=.12, tone=.95, n=10, mw=1.6)
def cliff(n, sd, W, D_, h0, h1):
    global DIP; k = Q.M(n); r = random.Random(sd); DIP = (r.choice((-1, 1)) * r.uniform(.05, .09), .05); q = lambda **kw: dict(name=n, amp=.10, tone=r.uniform(.88, 1.03), lean=5, **kw); stack(k, r, 0, D_ * .14, W * 2.42, D_ * 1.72, h0 * .84, r.uniform(-3, 3), n=24, th=(13, 24), taper=.20, **q())
    for i in range(3): stack(k, r, W * (-.78 + .78 * i + r.uniform(-.14, .14)), -D_ * r.uniform(.52, .68), W * r.uniform(.50, .74), D_ * r.uniform(.62, .84), h0 * (.30, .52, .40)[(i + sd) % 3] * r.uniform(.85, 1.15), r.uniform(-24, 24), n=13, th=(10, 18), taper=.26, **q())
    H = [h1, h1 * .74, h1 * .86, h1 * .62]; r.shuffle(H)
    for i in range(4): stack(k, r, W * (-.84 + .56 * i + r.uniform(-.10, .10)), D_ * r.uniform(.10, .46), W * r.uniform(.56, .80), D_ * r.uniform(.86, 1.10), H[i], r.uniform(-28, 28), n=13, th=(13, 25), taper=.30, **q())
def mount(n, sd, R, H, m):
    global DIP; k = Q.M(n); r = random.Random(sd); DIP = (r.uniform(-.10, .10), 0)
    for i in range(m):
        t = i / m; a = r.uniform(0, 6.28); q = .0 if i == 0 else r.uniform(.45, .85); hh = H * (1 if i == 0 else r.uniform(.42, .82)); w = R * (1.0 if i == 0 else r.uniform(.55, .85)); stack(k, r, math.cos(a) * q * R * 1.05, math.sin(a) * q * R * .62, w, w * r.uniform(.66, .9), hh, r.uniform(0, 90), y0=-30, n=15, th=(22, 40), taper=.24, tile=120, amp=.11, tone=r.uniform(.9, 1.0), mw=9, lean=20)
def rocks():
    cluster('pil_a', 3, [(0, 0, 25, 22, 102, 12), (14, -7, 18, 16, 66, 38), (-12, 7, 16, 17, 40, -8)], 5, (19, 16), 3, 13, (9, 15)); cluster('pil_b', 8, [(0, 0, 33, 29, 142, 8), (-19, -8, 23, 21, 92, 30), (17, 10, 21, 23, 60, -14)], 6, (28, 24), 4, 17, (12, 20)); cluster('pil_c', 13, [(0, 0, 17, 16, 67, 20), (-9, 5, 12, 13, 34, -10)], 4, (13, 11), 2, 9, (6, 11))
    cliff('cliff_a', 21, 74, 40, 104, 162); cliff('cliff_b', 22, 62, 36, 84, 118); cliff('cliff_c', 23, 82, 42, 122, 206)
    for n, sd, R, H, m in (('mount_a', 31, 330, 305, 6), ('mount_b', 35, 300, 350, 5), ('mount_c', 33, 350, 238, 7)): mount(n, sd, R, H, m)
    for n, sd, w, h, m in (('bould_a', 41, 8, 5.2, 3), ('bould_b', 42, 14, 9.4, 4), ('bould_c', 43, 4.8, 2.6, 2)):
        k = Q.M(n); r = random.Random(sd)
        for i in range(m): a = 2.4 * i + .7; q = w * (0 if i == 0 else .48); s = w * (1 if i == 0 else r.uniform(.5, .7)); hh = h * (1 if i == 0 else r.uniform(.36, .62)); stack(k, r, math.cos(a) * q, math.sin(a) * q * .8, s, s * r.uniform(.72, .92), hh, r.uniform(0, 90), y0=-h * .5, n=10, th=(hh * .32, hh * .5), taper=.30, tile=26, amp=.10, mw=1.1 if w > 9 else 99, tone=1.0)
if __name__ == '__main__':
    rocks(); info = Q.glb(D + '/exp/rocks2.glb'); json.dump(dict(pos=info, top=TOP), open(D + '/exp/rocks2.json', 'w')); g = {}
    for n, v in info.items(): e = g.setdefault(n.split('__')[0], [0, 0, 0, 0]); e[0] += v[6]; e[1:] = [max(a, b) for a, b in zip(e[1:], v[3:6])]
    print(g)
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (1500, 940), (176, 190, 198)); d = ImageDraw.Draw(im); L = np.array((-.45, .7, -.55)); L = L / np.linalg.norm(L)
    for c, n in enumerate(('pil_a', 'pil_b', 'pil_c', 'bould_b', 'bould_a', 'cliff_a', 'cliff_c', 'mount_a', 'mount_b')):
        F = [(t[0], mt, t[3], t[2]) for mt, l in Q.M.all[n].m.items() for t in l]; P = np.array([v for f in F for v in f[0]]); s = min(270 / np.ptp(P[:, 0]), 290 / (P[:, 1].max() + 4)); ox, oy = (c % 5) * 300 + 150, 440 if c < 5 else 910; ya = .5; e = lambda v: (v[0] * math.cos(ya) + v[2] * math.sin(ya), v[1] + .12 * v[2], -v[0] * math.sin(ya) + v[2] * math.cos(ya))
        if c >= 5: ox = 190 + (c - 5) * 370; s *= 1.2
        for f, mt, nn, co in sorted(F, key=lambda f: -sum(e(v)[2] for v in f[0])):
            if e(nn)[2] > .2: continue
            gl = max(.2, min(1.2, .45 + .7 * float(np.dot(nn, L)))) * (sum(co) / 3); col = (94, 124, 80) if mt == 'moss' else (116, 126, 134); d.polygon([(ox + e(v)[0] * s, oy - max(e(v)[1], -4) * s) for v in f], fill=tuple(int(q * gl) for q in col))
    im.save(D + '/chk/_rocks2.jpg', quality=88)
