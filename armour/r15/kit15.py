"""Block-body armour kit for R15. Everything is a grid that Sculta turns into a shell.
World studs above the ground: +x character's right, +y front, +z up. Only the right-hand limbs are modelled; the left ones are mirrored in game."""
import numpy as np, subprocess, os

CENT = dict(Head=(0, 0, 4.86), UpperTorso=(0, 0, 3.436), LowerTorso=(0, 0, 2.386), RightUpperArm=(1.472, 0, 3.614), RightLowerArm=(1.472, 0, 2.984),
            RightHand=(1.472, 0, 2.321), RightUpperLeg=(.498, 0, 1.715), RightLowerLeg=(.498, 0, .852), RightFoot=(.498, 0, .15))
# the standard blocky R15 body, measured in Studio: limb centres above the ground
BODY = dict(Head=(0, 0, 4.586), UpperTorso=(0, 0, 3.2), LowerTorso=(0, 0, 2.2), RightUpperArm=(1.5, 0, 3.369), RightLowerArm=(1.5, 0, 2.776),
            RightHand=(1.5, 0, 2.15), RightUpperLeg=(.5, 0, 1.579), RightLowerLeg=(.5, 0, .799), RightFoot=(.5, 0, .15))
FIT = dict(arm=((2.171, 1.99), (2.453, 2.282), (3.259, 3.051), (4.033, 3.788), (4.198, 3.99)), body=((0, 0), (.256, .256), (1.265, 1.212), (2.186, 2.0), (2.586, 2.351), (4.236, 4.045)))


def fit(limb, P):
    P = np.array(P, float)
    if limb == 'Head': return (P - CENT['Head']) * (1.05, 1.05, 1.07) + BODY['Head']
    arm = 'Arm' in limb or 'Hand' in limb; a, b = np.array(FIT['arm' if arm else 'body']).T; z = P[:, 2]
    P[:, 2] = np.where(z < a[0], b[0] + z - a[0], np.where(z > a[-1], b[-1] + z - a[-1], np.interp(z, a, b))); P[:, 0] += .015 * arm; return P


ATLAS = {k: ('A' if k in ('Head', 'UpperTorso', 'LowerTorso') else 'B') for k in CENT}
SQ = np.array([q * 90 + a for q in range(4) for a in (0, 14, 27, 36, 45, 54, 63, 76)], float)
RD = np.arange(36) * 10.
SCULTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'sculta-0.4.7', 'bin', 'sculta.exe')


def ridge(at, h, w=10, lo=-9., hi=99.):
    def f(ph, v, z):
        d = (ph - at + 180) % 360 - 180
        return h * np.exp(-(d / w) ** 2) * ((z >= lo) & (z <= hi))
    return f


class Suit:
    def __init__(s, name):
        s.name, s.lines, s.meta, s.limb, s.details, s.cuts = name, [], {}, None, {}, []

    def on(s, limb): s.limb = limb; s.details.setdefault(limb, [])
    def paint(s, *f): s.details[s.limb] += f

    def grid(s, G, mat, out=None, keep=False, t=.012):
        """G rows x cols x 3 (world). out = (point, direction) telling which side faces outwards."""
        G = np.asarray(G, float); R, C = G.shape[:2]; n = len(s.lines) + 1; name = f'{s.limb}__{mat}__{n}'
        U = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=2).max(0))]); V = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).mean(1))])
        L = G - np.array(CENT[s.limb])
        s.lines.append(f"{name} = sheet([" + ','.join('[' + ','.join('(%.4f,%.4f,%.4f)' % tuple(p) for p in r) + ']' for r in L) + f"], t={t})")
        i, j = R // 2, C // 2
        if out is None: p = G[i, j]; c = G.reshape(-1, 3).mean(0); d = p - c; out = (p, d)
        s.meta[name] = dict(R=R, C=C, U=U.tolist(), V=V.tolist(), p=(np.array(out[0]) - CENT[s.limb]).tolist(), d=np.asarray(out[1], float).tolist(), keep=keep)

    # rows bottom -> top: (z, hx, hy)
    def loft(s, rows, mat, c=(0, 0), n=5, arc=None, dz=None, dr=None, fold=.05, keep=False, t=.012):
        base = SQ if n >= 3.4 else RD
        if arc is None: ph = np.append(base, 360.) + 0.
        else:
            a, b = arc; al = np.concatenate([base - 360, base, base + 360]); ph = np.concatenate([[a], al[(al > a + 4) & (al < b - 4)], [b]])
        G = []
        for i, (z, hx, hy) in enumerate(rows):
            v = i / max(len(rows) - 1, 1); C, S = np.cos(np.radians(ph)), np.sin(np.radians(ph)); k = (np.abs(C) ** n + np.abs(S) ** n) ** (-1 / n)
            x, y = C * k * hx, S * k * hy
            if dr is not None: d = dr(ph, v, z); L = np.hypot(x, y) + 1e-9; x, y = x + x / L * d, y + y / L * d
            G.append(np.stack([x + c[0], y + c[1], z + (0 if dz is None else dz(ph, v)) + 0 * x], -1))
        G = np.array(G)
        if arc is not None and fold:
            def inn(col): d = col - np.array([c[0], c[1], 0]); d[:, 2] = 0; return col - d / (np.linalg.norm(d, axis=1)[:, None] + 1e-9) * fold
            G = np.concatenate([inn(G[:, 0].copy())[:, None], G, inn(G[:, -1].copy())[:, None]], 1)
        i, j = int(np.argmax([r[1] + r[2] for r in rows])), len(ph) // 2 + (1 if arc is not None and fold else 0)
        if j >= G.shape[1]: j = G.shape[1] // 2
        k = min(max(i, 1), len(rows) - 2) if len(rows) > 2 else 0
        p = (G[k, j] + G[min(k + 1, len(rows) - 1), j]) / 2; d = p - np.array([c[0], c[1], p[2]])
        s.grid(G, mat, (p, d), keep, t)

    def lame(s, z0, z1, h0, h1, mat='steel', c=(0, 0), n=5, arc=None, bulge=.02, lip=.02, t=.06, rh=.045, dz=None, dr=None, top=True):
        """overlapping plate: rolled rim below, soft belly, tucked top"""
        L = lambda k, o: (h0[0] + (h1[0] - h0[0]) * k + o, h0[1] + (h1[1] - h0[1]) * k + o); H = z1 - z0
        rows = [(z0 + .05, *L(0, -t)), (z0 + .004, *L(0, -t * .5)), (z0, *L(0, lip * .6)), (z0 + rh * .5, *L(0, lip)), (z0 + rh, *L(0, lip * .6)), (z0 + rh + .012, *L(rh / H, 0)), (z0 + H * .5, *L(.5, bulge)), (z1 - .02, *L(1, 0))]
        if top: rows += [(z1, *L(1, -.012)), (z1 + .004, *L(1, -t))]
        s.loft(rows, mat, c, n, arc, dz, dr)

    def box(s, ctr, h, mat, bev=.02):
        hx, hy, hz = h; ctr = np.array(ctr, float)
        def rect(x, y, z, k=1.): return [ctr + np.array([px * k, py * k, z]) for px, py in ((x, -y + bev), (x, y - bev), (x - bev, y), (-x + bev, y), (-x, y - bev), (-x, -y + bev), (-x + bev, -y), (x - bev, -y), (x, -y + bev))]
        G = [rect(hx, hy, -hz, .02), rect(hx - bev, hy - bev, -hz), rect(hx, hy, -hz + bev), rect(hx, hy, hz - bev), rect(hx - bev, hy - bev, hz), rect(hx, hy, hz, .02)]
        s.grid(G, mat, (ctr + (0, hy, 0), (0, 1, 0)), t=.004)

    def disc(s, p, nrm, r, h, mat, seg=12):
        w = np.array(nrm, float); w /= np.linalg.norm(w); u = np.cross(w, (0, 0, 1) if abs(w[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(w, u); th = np.arange(seg + 1) / seg * 2 * np.pi; p = np.array(p, float)
        G = [[p + (u * np.cos(q) + v * np.sin(q)) * r * k + w * o for q in th] for k, o in ((1, -.03), (1, h * .4), (.9, h * .7), (.65, h * .93), (.03, h))]
        s.grid(G, mat, (np.array(G[3][0]), w), t=.004)

    def tube(s, P, r, mat, seg=8, close=False):
        P = np.asarray(P, float); T = np.gradient(P, axis=0) if not close else np.roll(P, -1, 0) - np.roll(P, 1, 0); T /= np.linalg.norm(T, axis=1)[:, None]; r = np.broadcast_to(r, len(P))
        u = np.cross(T[0], (0, 0, 1) if abs(T[0][2]) < .9 else (0, 1, 0)); u /= np.linalg.norm(u); G = []
        for i in range(len(P)):
            u = u - T[i] * u.dot(T[i]); u /= np.linalg.norm(u); v = np.cross(T[i], u); G.append([P[i] + (u * np.cos(q) + v * np.sin(q)) * r[i] for q in np.arange(seg + 1) / seg * 2 * np.pi])
        if close: G.append(G[0])
        m = len(G) // 2; s.grid(G, mat, (np.array(G[m][0]), np.array(G[m][0]) - P[m % len(P)]), t=.004)

    def strap(s, P, W, mat='leather', th=.03):
        """flat band along points P, W = width direction per point, bulging along the surface normal"""
        P, W = np.asarray(P, float), np.asarray(W, float); T = np.gradient(P, axis=0); G = []
        for p, w, t in zip(P, W, T):
            n = np.cross(w, t); n /= np.linalg.norm(n) + 1e-9; G.append([p - w - n * th, p - w + n * th * .6, p - w * .85 + n * th, p + w * .85 + n * th, p + w + n * th * .6, p + w - n * th])
        m = len(G) // 2; w, t = W[m], T[m]; n = np.cross(w, t); s.grid(G, mat, (P[m] + n / np.linalg.norm(n) * th, n), t=.004)

    def build(s, folder):
        f = f'{folder}/{s.name}.sculta'; open(f, 'w').write('\n'.join(s.lines) + '\n'); o = f'{folder}/{s.name}.obj'
        r = subprocess.run([SCULTA, 'eval', '--scene', '--no-strict', '--out', o, f], capture_output=True, text=True)
        if r.returncode: raise SystemExit('SCULTA ' + (r.stdout + r.stderr)[-1500:])
        return o
