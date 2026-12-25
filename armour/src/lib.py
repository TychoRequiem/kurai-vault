"""Kurai armour kit: lofted plates around the R6 body (1 unit = 1 stud, z up, front = -y, character's left = +x)."""
import numpy as np

COLS = np.array([a + q * 90 for q in range(4) for a in (0, 26, 40, 50, 64)], float) - 180  # corner-weighted ring
PIECES = {}


class Piece:
    def __init__(s, name, weld, mirror=False, hinge=None):
        s.name, s.weld, s.mirror, s.hinge = name, weld, mirror, hinge
        s.v, s.f, s.m, s.uv, s.ox = [], [], [], [], 0.
        s.details = []  # fn(P, matid_name_mask) run by the painter
        PIECES[name] = s

    def grid(s, G, mat, closed=False, flip=False):
        """G: rows x cols x 3; mat: one name or one per row gap"""
        G = np.asarray(G, float)
        R, C = G.shape[:2]
        b = len(s.v)
        s.v += [tuple(p) for p in G.reshape(-1, 3)]
        # unroll: u = mean column spacing, v = mean row spacing (islands are laid side by side, packed later)
        X = np.concatenate([G, G[:, :1]], 1) if closed else G
        U = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(X, axis=1), axis=2).max(0))]) + s.ox
        V = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).mean(1))])
        s.ox = U[-1] + .5
        for i in range(R - 1):
            mm = mat if isinstance(mat, str) else mat[i]
            for j in range(C if closed else C - 1):
                k = (j + 1) % C
                q = (b + i * C + j, b + i * C + k, b + (i + 1) * C + k, b + (i + 1) * C + j)
                s.f.append(q[::-1] if flip else q)
                w = [(U[j], V[i]), (U[j + 1], V[i]), (U[j + 1], V[i + 1]), (U[j], V[i + 1])]
                s.uv.append(w[::-1] if flip else [*w])
                s.m.append(mm)

    # rows bottom -> top: (z, hx, hy[, n[, cx[, cy]]])
    def loft(s, rows, mat, c=(0, 0), n=5, arc=None, dz=None, dr=None, cap=.06):
        COLS = np.arange(24) * 15. - 180 if n < 3.5 else globals()['COLS']
        rows = [tuple(r) + (None,) * (6 - len(r)) for r in rows]
        if arc is None:
            ph = COLS
        else:
            a, b = arc
            allc = np.concatenate([COLS - 360, COLS, COLS + 360])
            ph = np.concatenate([[a], allc[(allc > a + 5) & (allc < b - 5)], [b]])
        G = []
        for i, (z, hx, hy, nn, cx, cy) in enumerate(rows):
            nn = nn or n
            v = i / max(len(rows) - 1, 1)
            C, S = np.cos(np.radians(ph)), np.sin(np.radians(ph))
            k = (np.abs(C) ** nn + np.abs(S) ** nn) ** (-1 / nn)
            x, y = C * k * hx, S * k * hy
            if dr is not None:
                d = dr(ph, v, z)
                L = np.hypot(x, y) + 1e-9
                x, y = x + x / L * d, y + y / L * d
            zz = z + (0 if dz is None else dz(ph, v)) + 0 * x
            G.append(np.stack([x + c[0] + (cx or 0), y + c[1] + (cy or 0), zz], -1))
        G = np.array(G)
        if arc is not None and cap:  # fold the open ends inwards so plates have thickness
            ctr = np.array([[[c[0], c[1], 0]]])
            def inn(col):
                d = col - ctr[0]
                d[:, 2] = 0
                return col - d / (np.linalg.norm(d, axis=1)[:, None] + 1e-9) * cap
            G = np.concatenate([inn(G[:, 0].copy())[:, None], G, inn(G[:, -1].copy())[:, None]], 1)
        s.grid(G, mat, arc is None)

    def lame(s, z0, z1, h0, h1, mat='steel', rim=None, c=(0, 0), n=5, arc=None, bulge=.02, lip=.007, t=.07, rh=.03, dz=None, dr=None, top=True):
        """one overlapping plate: rolled rim at the bottom, soft belly, tucked top. h0/h1 = (hx, hy) bottom/top"""
        rim = rim or mat
        L = lambda k, o: (h0[0] + (h1[0] - h0[0]) * k + o, h0[1] + (h1[1] - h0[1]) * k + o)
        H = z1 - z0
        rows = [(z0 + rh * 1.6, *L(0, -t)), (z0, *L(0, -t)), (z0, *L(0, lip)), (z0 + rh, *L(0, lip)), (z0 + rh + .012, *L(rh / H, 0)),
                (z0 + H * .55, *L(.55, bulge)), (z1, *L(1, 0))]
        mats = [mat, rim, rim, rim, mat, mat]
        if top:
            rows.append((z1 + .012, *L(1, -t)))
            mats.append(mat)
        s.loft(rows, mats, c, n, arc, dz, dr)

    def box(s, ctr, half, mat, bev=.02, rz=0.):
        """chamfered box"""
        hx, hy, hz = half
        a = np.radians(rz)
        def tr(p):
            return (ctr[0] + p[0] * np.cos(a) - p[1] * np.sin(a), ctr[1] + p[0] * np.sin(a) + p[1] * np.cos(a), ctr[2] + p[2])
        def rect(x, y, z):
            q = [(x, -y + bev, z), (x, y - bev, z), (x - bev, y, z), (-x + bev, y, z), (-x, y - bev, z), (-x, -y + bev, z), (-x + bev, -y, z), (x - bev, -y, z)]
            return [tr(p) for p in q]
        G = [rect(hx - bev, hy - bev, -hz), rect(hx, hy, -hz + bev), rect(hx, hy, hz - bev), rect(hx - bev, hy - bev, hz)]
        b = len(s.v)
        s.grid(G, mat, True)
        s.f += [tuple(b + i for i in range(7, -1, -1)), tuple(b + 24 + i for i in range(8))]
        s.m += [mat, mat]
        for sg in (-1, 1):
            a8 = np.arange(8) / 8 * 2 * np.pi * sg
            s.uv.append([(s.ox + hx * (1 + np.cos(q)), hy * (1 + np.sin(q))) for q in a8]); s.ox += 2 * hx + .5

    def disc(s, p, nrm, r, h, mat, seg=10, mid=None):
        """low dome (rivet, pivot, boss) at p facing nrm"""
        w = np.array(nrm, float); w /= np.linalg.norm(w)
        u = np.cross(w, (0, 0, 1) if abs(w[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u)
        v = np.cross(w, u)
        th = np.arange(seg) / seg * 2 * np.pi
        prof = [(1, -.03), (1, h * .45), (.78, h * .85), (.02, h)] if mid is None else mid
        G = [[np.array(p) + (u * np.cos(q) + v * np.sin(q)) * r * k + w * o for q in th] for k, o in prof]
        s.grid(G, mat, True)

    def tube(s, pts, r, mat, seg=6, close=False):
        P = np.asarray(pts, float)
        T = np.gradient(P, axis=0) if not close else np.roll(P, -1, 0) - np.roll(P, 1, 0)
        T /= np.linalg.norm(T, axis=1)[:, None]
        r = np.broadcast_to(r, len(P))
        u = np.cross(T[0], (0, 0, 1) if abs(T[0][2]) < .9 else (0, 1, 0)); u /= np.linalg.norm(u)
        G = []
        for i in range(len(P)):
            u = u - T[i] * u.dot(T[i]); u /= np.linalg.norm(u)
            v = np.cross(T[i], u)
            G.append([P[i] + (u * np.cos(q) + v * np.sin(q)) * r[i] for q in np.arange(seg) / seg * 2 * np.pi])
        if close:
            G.append(G[0])
        s.grid(G, mat, True)

    def sheet(s, G, mat, t=.035):
        """two-sided cloth from rows(top->bottom) x cols points facing -y (outside)"""
        G = np.asarray(G, float)
        s.grid(G, mat, flip=True)
        B = G + np.array([0, t, 0])
        s.grid(B, mat)
        for a, b, fl in ((G[-1], B[-1], True), (G[:, 0], B[:, 0], False), (G[:, -1], B[:, -1], True)):
            s.grid(np.array([a, b]), mat, flip=fl)


def ridge(at, h, w=10, lo=0., hi=9.):
    """keel along one angle"""
    def f(ph, v, z):
        d = (ph - at + 180) % 360 - 180
        return h * np.exp(-(d / w) ** 2) * (lo <= z <= hi)
    return f


# ---------------------------------------------------------------- painter helpers (numpy, P = N x 3 positions)
from concurrent.futures import ThreadPoolExecutor
_EX = ThreadPoolExecutor(6)


def _h(i, j, k):
    n = i * np.uint32(374761393) + j * np.uint32(668265263) + k * np.uint32(1274126177)
    n = (n ^ (n >> np.uint32(13))) * np.uint32(1274126177)
    return ((n ^ (n >> np.uint32(16))) & np.uint32(0xffff)).astype(np.float32) / np.float32(65535)


def _noise(q):
    i = np.floor(q)
    w = (q - i).astype(np.float32)
    w = w * w * (3 - 2 * w)
    i = i.astype(np.int64).astype(np.uint32)
    x, y, z = w.T
    I, J, K = i.T
    o = np.uint32(1)
    m = lambda a, b, k: a + (b - a) * k
    e = lambda jj, kk: m(_h(I, jj, kk), _h(I + o, jj, kk), x)
    return m(m(e(J, K), e(J + o, K), y), m(e(J, K + o), e(J + o, K + o), y), z)


def noise(P, f, seed=0):
    f = np.asarray(f, float)
    n = 60000
    r = list(_EX.map(lambda a: _noise(P[a:a + n] * f + 1000 + seed * 17.3), range(0, len(P), n)))
    return np.concatenate(r) if r else np.zeros(0, np.float32)

def fbm(P, f, o=4, seed=0):
    r = t = 0
    for k in range(o):
        r = r + noise(P, np.asarray(f) * 2 ** k, seed + k) * .5 ** k
        t += .5 ** k
    return r / t


def step(a, b, x):
    q = np.clip((x - a) / (b - a), 0, 1)
    return q * q * (3 - 2 * q)


def line(d, w):
    """1 on the line d=0, fading to 0 at w"""
    return 1 - step(w * .55, w, np.abs(d))


def dots(pts, r=.03, h=.022):
    """painted rivets"""
    pts = np.asarray(pts, float)
    def f(P, o):
        for p in pts:
            w = np.nonzero((np.abs(P - p) < r * 1.6).all(1))[0]
            d = np.linalg.norm(P[w] - p, axis=1)
            k = np.clip(1 - (d / r) ** 2, 0, 1)
            o['h'][w] += h * np.sqrt(k)
            o['cav'][w] = np.maximum(o['cav'][w], line(d - r * 1.12, r * .35) * .8)
            o['edge'][w] = np.maximum(o['edge'][w], step(.55, .95, k) * .6)
    return f


def around(c, hx, hy, z, phis, n=5):
    r = []
    for p in phis:
        C, S = np.cos(np.radians(p)), np.sin(np.radians(p))
        k = (abs(C) ** n + abs(S) ** n) ** (-1 / n)
        r.append((c[0] + C * k * hx, c[1] + S * k * hy, z))
    return r