"""Kurai hair kit: chunky strands on a cap, one shared strand texture. Head space: middle of the head = 0, face = -z, studs.
python hair.py [style ...]  -> models/<style>.npz + local .mesh files for Studio; texture.py makes the texture."""
import numpy as np, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'models')
V = lambda *a: np.array(a, float)
def unit(v): v = np.asarray(v, float); return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)

# texture columns (eighths): 0-4 outer strands, 5 cap, 6 underside, 7 tie
def col(i, a): return (i + .04 + .92 * a) / 8

class Skull:
    BASE = [(0, .90), (.12, .893), (.24, .87), (.36, .825), (.47, .76), (.57, .67), (.645, .55), (.69, .40), (.71, .22), (.715, .03), (.71, -.15), (.695, -.33), (.67, -.5)]
    def __init__(s, prof=None, back=.05, side=0., crown=.14):
        s.crown = crown  # the crown sits a little behind the middle
        p = np.array(prof or s.BASE, float); t = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        s.t, s.p, s.back, s.side = t, p, back, side
        from scipy.interpolate import PchipInterpolator as P
        s.f = P(t, p); s.len = t[-1]
    def at(s, az, t, lift=0.):
        a = np.radians(az); q = s.f(min(t, s.len)); d = s.f(min(t, s.len) + .0, 1); d = unit(d)
        if t > s.len: q = q + d * (t - s.len)
        k = 1 + s.back * (1 - np.cos(a)) / 2 + s.side * abs(np.sin(a)); r = max(q[0], 1e-4) * k
        out = V(np.sin(a), 0, -np.cos(a)); n = unit(out * -d[1] + V(0, 1, 0) * max(d[0], 0)) if t > .02 else V(0, 1, 0)
        if t > .02 and -d[1] < 0: n = out
        
        return out * r + V(0, q[1], s.crown * max(0, 1 - t / .85) ** 1.5) + n * lift, n
    def way(s, a0, t0, a1, t1, n=7, lift=.045, end=.03):
        """shortest way over the skull between two places: points with their normals"""
        g = np.linspace(0, s.len, 300); q = s.f(g); th = np.maximum.accumulate(np.arctan2(q[:, 0], q[:, 1] - .05)) + np.arange(300) * 1e-7
        def d(a, t): h, a = np.interp(t, g, th), np.radians(a); return V(np.sin(h) * np.sin(a), np.cos(h), -np.sin(h) * np.cos(a))
        p, r = d(a0, t0), d(a1, t1); w = np.arccos(np.clip(p @ r, -1, 1)); out = []
        for i, u in enumerate(np.linspace(0, 1, n)):
            v = unit(np.sin((1 - u) * w) * p + np.sin(u * w) * r); a = np.degrees(np.arctan2(v[0], -v[2]))
            out.append(np.r_[s.at(a, float(np.interp(np.arccos(np.clip(v[1], -1, 1)), th, g)), 0. if i == 0 else end if i == n - 1 else lift)])
        return [np.r_[a, b] for a, b in [(x[:3], x[3:]) if x.ndim == 1 else (x[0], x[1]) for x in out]]
    def comb(s, x0, x1, p0, p1, n=8, lift=.045, end=.03, pw=1.):
        """front to back over the top: x = how far to the side (0..1), p = angle from straight up, minus is the front"""
        g = np.linspace(0, s.len, 300); q = s.f(g); th = np.maximum.accumulate(np.arctan2(q[:, 0], q[:, 1] - .05)) + np.arange(300) * 1e-7; out = []
        for i, u in enumerate(np.linspace(0, 1, n)):
            x = x0 + (x1 - x0) * u ** pw; f = np.radians(p0 + (p1 - p0) * u); c = np.sqrt(1 - x * x); v = V(x, c * np.cos(f), c * np.sin(f)); a = np.degrees(np.arctan2(v[0], -v[2]))
            p, m = s.at(a, float(np.interp(np.arccos(np.clip(v[1], -1, 1)), th, g)), -.01 if i == 0 else end if i == n - 1 else lift); out.append(np.r_[p, m])
        return out
    def t_of_y(s, y): g = np.linspace(.3, s.len, 400); return float(np.interp(-y, -s.f(g)[:, 1], g))

def spline(P, n):
    P = np.asarray(P, float)
    if len(P) == 2: return P[0] + (P[1] - P[0]) * np.linspace(0, 1, n)[:, None]
    from scipy.interpolate import CubicSpline, PchipInterpolator
    d = np.r_[0, np.cumsum(np.maximum(np.linalg.norm(np.diff(P, axis=0), axis=1), 1e-3) ** .6)]
    c = CubicSpline(d, P) if len(P) < 4 else PchipInterpolator(d, P)
    # even steps along the length, a little closer to the tip
    f = np.linspace(0, d[-1], 160); q = c(f); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; L = L / L[-1] if L[-1] > 1e-6 else np.linspace(0, 1, 160)
    w = np.linspace(0, 1, n); return c(np.interp(w, L, f))

class Hair:
    def __init__(s, skull=None, seed=1): s.sk = skull or Skull(); s.v, s.n, s.uv, s.f = [], [], [], []; s.c = 0; s.r = np.random.default_rng(seed); s.k = 0
    def add(s, v, n, uv, f):
        s.v.append(np.asarray(v, float)); s.n.append(unit(n)); s.uv.append(np.asarray(uv, float)); s.f.append(np.asarray(f, int) + s.c); s.c += len(v)
    def pts(s, spec):
        P, N = [], []; k = 0
        while k < len(spec) and isinstance(spec[k], tuple): k += 1
        if k > 1:   # the part that lies on the skull is interpolated along the skull, not through it
            q = np.array(spec[:k], float); m = int(max(k, np.abs(np.diff(q[:, 0])).sum() / 14 + 2)); m = max(m, k)
            if np.abs(np.diff(q[:, 0])).sum() > 40:
                g = np.linspace(0, k - 1, m); from scipy.interpolate import PchipInterpolator as PI
                q = PI(np.arange(k), q)(g) if k > 2 else q[0] + (q[1] - q[0]) * (g / (k - 1))[:, None]
                spec = [tuple(x) for x in q] + list(spec[k:])
        for q in spec:
            if isinstance(q, tuple): p, n = s.sk.at(*q)
            else:
                q = np.asarray(q, float); p = q[:3]; n = q[3:6] if len(q) == 6 else unit(V(p[0], 0, p[2]))
            P.append(p); N.append(n)
        return np.array(P), np.array(N)
    def lock(s, spec, w, h=.07, seg=6, prof=(.7, 1, 1, .75, 0), hp=(.6, 1, 1, .8, .1), under=False, strip=None, v0=0., v1=1., bend=1., dip=None, on=None):
        """one strand: spec = points on the skull (azimuth, distance from the crown, lift) or free [x,y,z(,nx,ny,nz)]"""
        on = [1. if isinstance(q, tuple) else 0. for q in spec] if on is None else on
        P, N = s.pts(spec); C = spline(P, seg + 1); M = unit(spline(N, seg + 1))
        T = unit(np.gradient(C, axis=0)); M = unit(M - T * (M * T).sum(1, keepdims=True)); B = np.cross(T, M)
        t = np.linspace(0, 1, seg + 1); pr = lambda p: np.interp(t, np.linspace(0, 1, len(p)), p)
        W = (w * pr(prof) / 2)[:, None]; H = (h * pr(hp))[:, None]
        # cross-section: a rounded ridge a little off the middle
        k = s.k; s.k += 1; st = k % 5 if strip is None else strip; off = .12 * (1 if k % 2 else -1)
        X = [(-1, 0), (-.62, .62), (off, 1), (.62, .62), (1, 0)]
        # on the skull the edges dip into the hair below, so no light shows under them
        o = np.interp(t, np.linspace(0, 1, len(on)), on)[:, None]; D = o * (np.minimum(.055, .30 * W) if dip is None else dip)
        ring = np.stack([C + B * W * x + M * (H * (y - (0 if y else .15 * bend)) - D * (1 if y == 0 else .35 if y < 1 else 0)) for x, y in X], 1)  # seg+1,5,3
        nr = np.stack([unit(M * (.55 + .45 * y) + B * x * .85) for x, y in X], 1)
        uv = np.stack([np.stack([np.full(seg + 1, col(st, i / 4)), v0 + (v1 - v0) * t], 1) for i in range(5)], 1)
        f = [];
        for i in range(seg):
            for j in range(4):
                a, b, c, d = i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5; f += [(a, b, c), (a, c, d)]
        s.add(ring.reshape(-1, 3), nr.reshape(-1, 3), uv.reshape(-1, 2), s.orient(ring.reshape(-1, 3), f, nr.reshape(-1, 3)))
        if under:
            u = np.stack([ring[:, 0], C - M * H * .25, ring[:, 4]], 1); nu = np.stack([unit(-M - B * .4), -M, unit(-M + B * .4)], 1)
            uv = np.stack([np.stack([np.full(seg + 1, col(6, i / 2)), v0 + (v1 - v0) * t], 1) for i in range(3)], 1); f = []
            for i in range(seg):
                for j in range(2):
                    a, b, c, d = i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3; f += [(a, b, c), (a, c, d)]
            s.add(u.reshape(-1, 3), nu.reshape(-1, 3), uv.reshape(-1, 2), s.orient(u.reshape(-1, 3), f, nu.reshape(-1, 3)))
        return C
    @staticmethod
    def orient(v, f, n):
        f = np.array(f); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); bad = (g * n[f].sum(1)).sum(1) < 0; f[bad] = f[bad][:, ::-1]; return f
    def cap(s, end, lift=-.045, na=22, nt=5, start=0., strip=5, v=(.05, .75)):
        """scalp under the strands; end(az) = how far down"""
        az = np.linspace(-180, 180, na + 1); vv, nn, uu, f = [], [], [], []
        for i, a in enumerate(az):
            a_ = a if a > -180 else 180; e = end(a_); st_ = start(a_) if callable(start) else start
            for j in range(nt + 1):
                p, n = s.sk.at(a, st_ + (e - st_) * j / nt, lift); vv.append(p); nn.append(n); uu.append((col(strip, (i * 3 % 8) / 8 if 0 else abs((i % 4) - 2) / 2), v[0] + (v[1] - v[0]) * j / nt))
        for i in range(na):
            for j in range(nt):
                a, b, c, d = i * (nt + 1) + j, i * (nt + 1) + j + 1, (i + 1) * (nt + 1) + j + 1, (i + 1) * (nt + 1) + j
                f += [(a, b, c)] + [(a, c, d)]
        vv, nn = np.array(vv), np.array(nn); s.add(vv, nn, uu, s.orient(vv, f, nn))
    def tube(s, P, R, sides=6, strip=None, v0=0., v1=1., seg=None, cap=True, flat=1., hint=None, rep=1):
        """closed round strand (braids, locs, ties)"""
        C = spline(P, seg + 1) if seg else np.asarray(P, float); n = len(C); T = unit(np.gradient(C, axis=0))
        h = np.array(hint if hint is not None else (0, 0, 1.)); h = h if h.ndim > 1 else np.repeat(h[None], n, 0)
        M = unit(h - T * (h * T).sum(1, keepdims=True)); B = np.cross(T, M); t = np.linspace(0, 1, n)
        R = np.interp(t, np.linspace(0, 1, len(np.atleast_1d(R))), np.atleast_1d(R))[:, None]; k = s.k; s.k += 1; st = k % 5 if strip is None else strip
        a = np.linspace(0, 2 * np.pi, sides + 1); dirs = [B * np.cos(x) + M * np.sin(x) * flat for x in a]
        vv = np.stack([C + d * R for d in dirs], 1).reshape(-1, 3); nn = np.stack([unit(B * np.cos(x) + M * np.sin(x) / max(flat, .3)) for x in a], 1).reshape(-1, 3)
        uv = np.stack([np.stack([np.full(n, col(st, i / sides)), v0 + (v1 - v0) * t], 1) for i in range(sides + 1)], 1).reshape(-1, 2); f = []
        for i in range(n - 1):
            for j in range(sides):
                q = i * (sides + 1) + j; f += [(q, q + 1, q + sides + 2), (q, q + sides + 2, q + sides + 1)]
        s.add(vv, nn, uv, s.orient(vv, f, nn))
        if cap:
            for e, d in ((0, -1), (n - 1, 1)):
                if R[e, 0] < .012: continue
                q = [C[e] + x[e] * R[e] for x in dirs[:-1]]; m = len(q); nn = np.repeat(T[e][None] * d, m, 0)
                s.add(q, nn, [(col(st, .5), .9)] * m, s.orient(np.array(q), [(0, i, i + 1) for i in range(1, m - 1)], nn))
    def tie(s, c, axis, r, h=.09, sides=8):
        axis = unit(axis); s.tube([c - axis * h / 2, c - axis * h * .28, c + axis * h * .28, c + axis * h / 2], [r * .9, r * 1.06, r * 1.06, r * .9], sides, 7, .1, .9, hint=unit(np.cross(axis, V(1, .01, .02))))
    def mesh(s): return np.concatenate(s.v), np.concatenate(s.n), np.concatenate(s.uv), np.concatenate(s.f)

def studio_dir():
    import glob
    d = glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Roblox\Versions\*\RobloxStudioBeta.exe')); return os.path.join(os.path.dirname(max(d, key=os.path.getmtime)), 'content', 'kurai', 'hair')
def write_mesh(path, v, n, uv, f):
    t = np.concatenate([v, n, uv, np.zeros((len(v), 1))], 1)[f.reshape(-1)]
    with open(path, 'w') as o: o.write('version 1.01\n%d\n' % len(f)); o.write(''.join('[%.4f,%.4f,%.4f][%.3f,%.3f,%.3f][%.4f,%.4f,0]' % tuple(r[:8]) for r in t))

if __name__ == '__main__':
    import styles, json
    d = studio_dir(); os.makedirs(d, exist_ok=True); tag = sys.argv[1]; names = sys.argv[2:] or list(styles.ALL)
    for k in names:
        h = styles.ALL[k](); v, n, uv, f = h.mesh(); g = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1); f = f[g > 1e-7]
        np.savez_compressed(os.path.join(OUT, k + '.npz'), v=v, n=n, uv=uv, f=f); write_mesh(os.path.join(d, k + '_' + tag + '.mesh'), v, n, uv, f)
        # face free? points in front of the eyes / inside collar room behind
        eye = (np.abs(np.abs(v[:, 0]) - .24) < .13) & (np.abs(v[:, 1] - .16) < .1) & (v[:, 2] < -.45)
        low = (v[:, 1] < -.62) & (v[:, 2] < .88)
        print(k, 'tris', len(f), 'eye', int(eye.sum()), 'body', int(low.sum()), 'box', v.min(0).round(2), v.max(0).round(2))




