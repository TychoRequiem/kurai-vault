"""Six glazed animal masks (fox cat hawk wolf bear hare). One smooth solid per animal (blended shapes), traced from inside the head, so muzzle and face are one curve.
python masks.py [fox ...] -> checks/am_*.jpg ; python masks.py export fox ... -> models/kurai_mask_<k>.glb + _color/_normal/_rough.png
Head frame: radius .60, front = -z, +x = wearer's right. Colour alpha = where the stroke tint works (TintMask)."""
import os, sys, numpy as np
from scipy.spatial import Delaunay, cKDTree
from scipy.ndimage import gaussian_filter as gf, map_coordinates, maximum_filter
from scipy.interpolate import PchipInterpolator
from PIL import Image, ImageDraw
from geo import Mesh, glb
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = 1024; FH = 640; A3 = lambda *a: np.array(a, float)
SS = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
# ---------- blended shapes
def ell(c, r): c, r = A3(*c), A3(*r); return lambda P: (lambda k0, k1: k0 * (k0 - 1) / np.maximum(k1, 1e-6))(np.linalg.norm((P - c) / r, axis=-1), np.linalg.norm((P - c) / r ** 2, axis=-1))
def cone(a, b, ra, rb):
    a, b = A3(*a), A3(*b); d = b - a; L = d @ d
    def f(P): t = np.clip(((P - a) @ d) / L, 0, 1); return np.linalg.norm(P - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
    return f
def drum(r, h, bev, cy=0):          # follows the round R6 head
    def f(P): q = np.stack([np.hypot(P[..., 0], P[..., 2]) - (r - bev), np.abs(P[..., 1] - cy) - (h - bev)], -1); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - bev
    return f
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def both(f): return lambda P: np.minimum(f(P), f(P * [-1, 1, 1]))
BASE = drum(.652, .63, .30, .0); ROUND = (ell((0, .0, -.13), (.61, .61, .625)), .16)
stub = lambda e, r=(.21, .10, .09), k=.16: (both(ell(np.array(e['base']) + [0, -.12, .075], r)), k)
# parts: (shape, blend). strokes: (points (angle, height angle), half width in studs, 't' tint / 'd' dark), mirrored. eye: (angle, height angle), inner corner first. The forehead middle stays empty (own symbol).
FOX = dict(base=(.385, .49, -.525), tip=(.545, 1.21, -.40), w=.225, prof=(.86, .98, .90, .70, .45, .20, .015), cup=.085, bend=-.05, turn=20)
CAT = dict(sink=.26, base=(.385, .49, -.555), tip=(.515, 1.03, -.55), w=.245, prof=(.92, 1.0, .84, .62, .38, .17, .03), cup=.080, bend=-.03, turn=20)
WLF = dict(base=(.365, .51, -.50), tip=(.455, 1.03, -.43), w=.205, prof=(.92, 1.03, .98, .82, .56, .27, .03), cup=.075, bend=-.04, turn=14)
BER = dict(sink=.30, base=(.435, .50, -.545), tip=(.560, .855, -.565), w=.225, prof=(.80, .96, 1.0, .90, .68, .40, .04), hs=(0, .26, .50, .73, .89, .97, 1.0), cup=.085, bend=0, turn=18)
HAR = dict(base=(.205, .53, -.53), tip=(.335, 1.64, -.38), w=.150, prof=(.70, .82, .98, 1.05, .98, .72, .08), cup=.060, bend=-.10, turn=10)
def leaf(b, t, w, turn=60, tips=1, lite=0): return dict(base=b, tip=t, w=w, prof=(.80, 1.0, .72, .36, .02) if lite else (.62, .90, 1.0, .92, .70, .38, .02), cup=.030, bend=.03, turn=turn, paint=0, tips=tips, lite=lite)
SIDE = [(97, 14), (93, 2), (97, -10), (88, -22), (74, -34), (50, -41), (25, -43), (0, -43)]
BEAK = [cone((0, -.08, -.80), (0, -.220, -.872), .094, .058), cone((0, -.220, -.872), (0, -.378, -.902), .058, .010)]
D = {
 'fox': dict(parts=[ROUND, (cone((0, -.06, -.52), (0, -.225, -1.02), .270, .068), .20), (both(ell((.45, -.12, -.34), (.27, .17, .20))), .14), (ell((0, -.198, -1.065), (.060, .046, .050)), .025), stub(FOX)],
   eye=[(12.5, 1.5), (17, 5), (23, 8.6), (30, 11.3), (36.5, 12.5), (32, 8), (26, 3.8), (18.5, 1)], out=[(0, 41), (18, 41.5), (40, 45), (72, 39), (92, 28)] + SIDE, ear=FOX,
   strokes=[([(39, 17), (48, 23.5), (58, 27), (70, 26)], .032, 't'), ([(28, -10), (42, -13), (57, -9.5), (75, 1)], .040, 't'), ([(31, -20), (45, -25), (60, -23.5), (76, -14)], .032, 't'), ([(20, 15.5), (17, 21), (18, 27), (22, 32)], .021, 't')], nose=((0, -.190, -1.092), .074, .054), line=True),
 'cat': dict(parts=[ROUND, (both(ell((.088, -.205, -.72), (.150, .108, .125))), .06), (ell((0, -.13, -.76), (.10, .10, .09)), .08), (ell((0, -.36, -.62), (.15, .10, .11)), .08), (both(ell((.42, -.14, -.36), (.25, .22, .22))), .14), stub(CAT, (.20, .12, .12))],
   eye=[(12, 1.5), (16.5, 6.5), (22.5, 9.6), (29, 10.2), (35.5, 7.8), (31, 3.2), (24, .2), (17, -.4)], out=[(0, 41), (18, 41.5), (40, 45), (72, 39), (92, 28)] + SIDE, ear=CAT,
   strokes=[([(27, -12), (42, -11.5), (58, -9), (74, -5)], .021, 't'), ([(28, -18), (43, -20), (58, -19.5), (74, -16.5)], .021, 't'), ([(27, -24), (41, -28), (56, -29), (70, -27)], .021, 't'), ([(23, 16), (28, 20.5), (33.5, 24)], .040, 't'), ([(38, 14), (46, 17), (54, 17.5)], .034, 't')], nose=((0, -.112, -.850), .058, .040), line=True, mid=[([(0, -13.6), (0, -17.5)], .011, 'd')]),
 # hawk (2026-12-23): no loose feathers. The bird is the beak, the brow and the feathers painted in low relief; nothing leaves the outline of the face.
 'hawk': dict(parts=[ROUND, (cone((0, .20, -.56), (0, -.10, -.80), .125, .086), .11), (BEAK[0], .035), (BEAK[1], .02), (cone((0, .12, -.70), (0, -.19, -.912), .030, .022), .03), (both(cone((.120, .105, -.640), (.450, .245, -.475), .072, .050)), .055), (both(ell((.38, -.17, -.41), (.22, .20, .20))), .13)],
   eye=[(13.5, -1.5), (17.5, 3), (23.5, 5.8), (30.5, 7.4), (38, 7.8), (34, 2.8), (27, -1), (19.5, -2.8)], out=[(0, 41), (18, 42), (40, 43), (62, 40), (77, 38), (86, 33), (87, 27), (96, 23), (90, 17), (100, 9), (91, 1), (98, -7), (87, -14), (91, -23), (77, -28), (74, -36), (50, -41), (25, -43), (0, -43)], jag=True, ear=[], target=.090,
   # feathers: (points, half width, tint starts at 0..1), painted from the back row to the front row
   feathers=[([(50, 27), (66, 33), (84, 33)], .058, .55), ([(48, -21), (62, -27), (80, -30)], .058, .60), ([(50, 19), (70, 24), (94, 23.5)], .066, .55), ([(48, -13), (68, -17), (89.5, -22)], .066, .58), ([(47, 11), (70, 12), (98, 9)], .070, .55), ([(47, -3), (70, -3), (96, -6.5)], .070, .58),
     ([(40, 13), (52, 16), (66, 17.5)], .044, .74), ([(41, -9), (52, -10.5), (65, -11)], .044, .74), ([(41, 3), (54, 4), (69, 3.5)], .048, .74)],
   strokes=[([(9, 12.5), (17, 13.5), (28, 18.5), (41, 25)], .038, 't'), ([(25, -7), (28, -15), (29, -24), (25, -33)], .060, 't'), ([(13, 24), (17, 29), (19, 35)], .020, 't'), ([(23, 26.5), (28, 31), (31, 36.5)], .020, 't')], beak=True, fine=6, line=True),
 'wolf': dict(parts=[ROUND, (cone((0, -.05, -.50), (0, -.190, -.93), .300, .152), .16), (ell((0, -.130, -1.055), (.082, .060, .052)), .03), (both(ell((.44, -.12, -.34), (.25, .20, .22))), .14), (both(ell((.24, .15, -.54), (.20, .07, .13))), .10), stub(WLF)],
   eye=[(16, 3), (20, 6.8), (26, 9.4), (32.5, 10), (38, 8.8), (34, 5), (28, 2.4), (21.5, 1.6)], out=[(0, 41), (18, 41.5), (40, 45), (72, 39), (92, 28)] + SIDE,
   ear=[WLF, leaf((.565, .00, -.30), (.85, -.12, -.02), .130, 48, 0, 1), leaf((.560, -.17, -.32), (.82, -.37, -.06), .130, 48, 0, 1), leaf((.50, -.32, -.38), (.68, -.56, -.18), .110, 40, 0, 1)],
   strokes=[([(15.5, -1), (13.5, -8), (15, -15), (24, -22)], .036, 't'), ([(20, 15.5), (30, 19.5), (42, 26), (50, 34)], .046, 't'), ([(41, 5), (52, 1), (62, -6), (68, -16)], .042, 't'), ([(37, -7), (45, -13), (50, -21), (50, -30)], .030, 't')], nose=((0, -.118, -1.088), .098, .066), line=True, mid=[([(0, -9.8), (0, -13.5)], .012, 'd')]),
 'bear': dict(parts=[ROUND, (ell((0, -.185, -.72), (.290, .215, .270)), .12), (ell((0, -.085, -.965), (.110, .068, .055)), .04), (both(ell((.44, -.13, -.32), (.27, .27, .24))), .14), stub(BER, (.18, .14, .13))],
   eye=[(17, 5.5), (19.5, 9.2), (24, 11), (28.5, 10.2), (31, 7.2), (28.5, 4), (24, 2.8), (19.5, 3.2)], out=[(0, 41), (18, 41.5), (40, 44), (72, 41), (92, 28)] + SIDE, ear=BER,
   strokes=[([(15, 14.5), (24, 18.5), (34, 15.5), (38.5, 7)], .046, 't'), ([(38, -10), (50, -9), (62, -5)], .058, 't'), ([(36, -21), (48, -21.5), (60, -19)], .058, 't'), ([(10, -27.5), (18, -31), (27, -32.5)], .036, 't')], nose=((0, -.070, -.995), .132, .082), line=False, mid=[([(0, -8.5), (0, -14)], .014, 'd')]),
 'hare': dict(parts=[ROUND, (both(ell((.075, -.185, -.69), (.135, .105, .115))), .07), (ell((0, -.115, -.74), (.080, .070, .070)), .06), (both(ell((.36, -.17, -.44), (.24, .20, .20))), .13), stub(HAR, (.13, .10, .11))],
   eye=[(17, 1), (20, 5.8), (25, 8.6), (30.5, 8.8), (35, 5.6), (32, 1.4), (26.5, -.8), (21, -.8)], out=[(0, 42), (18, 45), (40, 42), (72, 38), (92, 28)] + SIDE, ear=HAR,
   strokes=[([(37, 8), (45, 13), (55, 15.5), (68, 14)], .026, 't'), ([(34, -11), (42, -13.5), (51, -12)], .078, 't'), ([(20, 13), (24, 17.5), (30, 20)], .024, 't'), ([(60, -22), (68, -15), (74, -6)], .026, 't')], nose=((0, -.098, -.812), .050, .034), line=True, mid=[([(0, -11.5), (0, -16)], .010, 'd')]),
}
AN = 104.
def warp(q, c, w, k): return q + k * np.tanh((q - c) / w)
def tab(lo, hi, c, w, k): q = np.linspace(lo, hi, 2001); return q, warp(q, c, w, k)
QA, UA = tab(-AN, AN, 0, 20, 26); QE, UE = tab(-47, 50, -9, 15, 12)
def uv(q): q = np.asarray(q, float); return np.stack([S / 2 - np.interp(q[..., 0], QA, UA) / UA[-1] * (S / 2 - 6), 6 + (UE[-1] - np.interp(q[..., 1], QE, UE)) / (UE[-1] - UE[0]) * (FH - 12)], -1)
def unuv(p): p = np.asarray(p, float); return np.stack([np.interp((S / 2 - p[..., 0]) / (S / 2 - 6) * UA[-1], UA, QA), np.interp(UE[-1] - (p[..., 1] - 6) / (FH - 12) * (UE[-1] - UE[0]), UE, QE)], -1)
def ray(q): a, e = np.radians(q[..., 0]), np.radians(q[..., 1]); return np.stack([np.sin(a) * np.cos(e), np.sin(e), -np.cos(a) * np.cos(e)], -1)
def solid(k):
    def f(P):
        d = BASE(P)
        for g, b in D[k]['parts']: d = smin(d, g(P), b)
        return d
    return f
def trace(k, q):
    """point and normal of the outer surface in direction q (degrees)"""
    f = solid(k); d = ray(np.asarray(q, float)); t = np.full(d.shape[:-1], 1.45)
    for _ in range(46): t = t - f(d * t[..., None]) * .82
    P = d * t[..., None]; e = .004; n = np.stack([f(P + e * np.eye(3)[i]) - f(P - e * np.eye(3)[i]) for i in range(3)], -1); return P, n / np.linalg.norm(n, axis=-1, keepdims=True)
def curve(P, n): P = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; t = np.linspace(0, d[-1], n); return np.stack([PchipInterpolator(d, P[:, i])(t) for i in (0, 1)], 1)
def dense(P, st=5.):                 # corners stay sharp, long sides get points in between
    P = np.array(P, float); return np.vstack([np.linspace(a, b, max(1, int(np.ceil(np.hypot(*(b - a)) / st))), endpoint=False) for a, b in zip(P[:-1], P[1:])] + [P[-1:]])
def loops(k):
    s = D[k]; o = curve(s['out'], 25) if not s.get('jag') else dense(s['out']); o = np.vstack([o, (o * [-1, 1])[1:-1][::-1]]); e = np.array(s['eye'], float); c = curve(np.vstack([e, e[:1]]), 19)[:-1]; return o, c, (c * [-1, 1])[::-1]
def inside(P, L):
    x, y = P[:, 0][:, None], P[:, 1][:, None]; a, b = L, np.roll(L, -1, 0); s = (a[:, 1] > y) != (b[:, 1] > y); d = np.where(b[:, 1] == a[:, 1], 1e-12, b[:, 1] - a[:, 1]); return ((s & (x < (b[:, 0] - a[:, 0]) * (y - a[:, 1]) / d + a[:, 0])).sum(1) % 2) == 1
_f = {}
def field(k, step=2):
    if k not in _f:
        px, py = np.meshgrid(np.arange(0, S, step) + step / 2, np.arange(0, FH, step) + step / 2); q = unuv(np.stack([px, py], -1)); _f[k] = (q,) + trace(k, q)
    return _f[k]
def ear(M, e, side):
    """cupped leaf: front (hollow) and back, closed rim, foot sunk into the shell"""
    b, t = A3(*e['base']), A3(*e['tip']); n = len(e['prof']); h = np.array(e.get('hs', np.linspace(0, 1, n) ** .92)); hs = h.copy(); hs[0] = -e.get('sink', .16); x = np.linspace(-1, 1, 5 if e.get('lite') else 7); up = t - b; L = np.linalg.norm(up); up /= L; yaw = np.radians(e['turn']); fr = A3(np.sin(yaw), 0, -np.cos(yaw)); fr -= up * (fr @ up); fr /= np.linalg.norm(fr); sd = np.cross(up, fr)
    F, B = [], []
    for hh, w in zip(hs, e['prof']):
        c = b + up * L * hh + fr * e['bend'] * np.sin(np.pi * max(hh, 0)) * 1.2; ww = e['w'] * w; cup = e['cup'] * min(1, w * 1.3)
        F.append(c + sd * (x * ww)[:, None] - fr * (cup * (1 - np.abs(x) ** 2.2))[:, None] + fr * cup * .5); z = np.minimum(1, (1 - np.abs(x)) * 6)
        B.append(c + sd * (x * ww)[:, None] - fr * (cup * (1 - np.abs(x) ** 2.4) * 1.05 + z * .050 * max(w, .30))[:, None] + fr * cup * .5)
    F, B = np.array(F), np.array(B); m = A3(side, 1, 1); u0 = 180 + x[None] * np.array(e['prof'])[:, None] * 160; v = 1000 - h * 344
    M.grid((F * m), u0 + (356 if e.get('lite') else 0), v, flip=side > 0); M.grid((B * m), u0 + 356, v, flip=side < 0); return F
def build(k, target=.105):
    s = D[k]; target = s.get('target', target); o, e1, e2 = loops(k); q, P, N = field(k); M = Mesh('Mask', 'Head'); gx = np.linalg.norm(np.gradient(P, axis=1), axis=-1) / 2; gy = np.linalg.norm(np.gradient(P, axis=0), axis=-1) / 2; st = np.maximum(gx, gy)
    bend = np.linalg.norm(np.gradient(gf(N, (2, 2, 0)), axis=1), axis=-1) / 2 + np.linalg.norm(np.gradient(gf(N, (2, 2, 0)), axis=0), axis=-1) / 2; sp = np.clip(np.minimum(target / np.maximum(st, 1e-5), .40 / np.maximum(bend, 1e-5)), s.get('fine', 10), 46); sp = gf(sp, 3)
    spa = lambda p: map_coordinates(sp, [p[:, 1] / 2 - .5, p[:, 0] / 2 - .5], order=1, mode='nearest'); pin = [uv(L) for L in (o, e1, e2)]; ring = [(L - L.mean(0)) * [1.16, 1.34] + L.mean(0) for L in pin[1:]]; pins = np.vstack(pin + ring); rng = np.random.default_rng(3)
    keep = list(pins); ax = [];  y = 14.
    while y < FH: ax.append((S / 2, y)); y += float(spa(np.array([[S / 2, y]]))[0]) * .9
    c = np.stack(np.meshgrid(np.arange(6, S / 2 - 3, 5.), np.arange(6, FH, 5.)), -1).reshape(-1, 2); c = c + rng.uniform(-1.5, 1.5, c.shape); c = c[np.argsort(spa(c) + rng.uniform(0, 3, len(c)))]; c = np.vstack([np.array(ax), c]); r_ = spa(c)
    ins = inside(c, pin[0]) & ~inside(c, ring[0]) & ~inside(c, ring[1]); K = np.array(keep)
    for p, r, ok in zip(c, r_, ins):
        if not ok or ((K - p) ** 2).sum(1).min() < (r * .82) ** 2: continue
        if p[0] != S / 2 and S / 2 - p[0] < r * .45: continue
        K = np.vstack([K, p[None]] + ([[[S - p[0], p[1]]]] if p[0] != S / 2 else []))
    t = Delaunay(K).simplices; m = K[t].mean(1); t = t[inside(m, pin[0]) & ~inside(m, pin[1]) & ~inside(m, pin[2])]; V, n = trace(k, unuv(K)); E1, E2 = K[t[:, 1]] - K[t[:, 0]], K[t[:, 2]] - K[t[:, 0]]; fl = E1[:, 0] * E2[:, 1] - E1[:, 1] * E2[:, 0] < 0; t[fl] = t[fl][:, ::-1]; g = np.cross(V[t[:, 1]] - V[t[:, 0]], V[t[:, 2]] - V[t[:, 0]]); t = t if (g * n[t].mean(1)).sum() > 0 else t[:, ::-1]      # one winding for the whole shell
    L = []                                                   # finished pieces (V, N, UV, F)
    L.append((V, n, K, t))
    def piece(fn, crease=60): q_ = Mesh('p', 'Head'); fn(q_); q_.finish(crease); L.append((q_.V, q_.N, q_.UV, q_.F))
    def wall(q_, lp, f, inward):
        lp = np.vstack([lp, lp[:1]]); A, nn = trace(k, lp); m_ = lp[:-1].mean(0); lq = lp if not inward else (lp - m_) * .90 + m_; d = ray(lq); B = f(A, d, nn); n_ = len(lp); F = np.array([x for i in range(n_ - 1) for x in ((i, i + 1, n_ + i + 1), (i, n_ + i + 1, n_ + i))]); X = np.vstack([A, B])
        nf = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]]); mid = A.mean(0); w = ((X[F].mean(1) - mid) * nf).sum(1).sum() * (-1 if inward else 1); q_.add(X, np.vstack([uv(lp), uv(lq)]), F if w > 0 else F[:, ::-1]); return B
    piece(lambda q_: wall(q_, o, lambda A, d, nn: A - nn * .055, False))
    for e in (e1, e2):
        def eye(q_):
            B = wall(q_, e, lambda A, d, nn: d * np.minimum(.650 / np.maximum(np.hypot(d[:, 0], d[:, 2]), .1), np.linalg.norm(A, axis=1) - .008)[:, None], True)[:-1]; n_ = len(B); bm = B.mean(0); X = np.vstack([B, (bm * [.655 / np.hypot(bm[0], bm[2]), 1, .655 / np.hypot(bm[0], bm[2])])[None]]); F = np.array([(i, (i + 1) % n_, n_) for i in range(n_)]); nf = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]]); q_.add(X, np.tile([1000, 1000], (n_ + 1, 1)), F if (nf * B.mean(0)).sum() > 0 else F[:, ::-1])
        piece(eye)
    for e in ([s['ear']] if isinstance(s['ear'], dict) else s['ear']):
        for sd in (1, -1): piece(lambda q_: ear(q_, e, sd), 70)
    def cord(q_):
        a = np.radians(88); p = np.linspace(a, 2 * np.pi - a, 19); u = np.linspace(730, 1016, 19) * 1.; row = lambda r, y: np.stack([np.sin(p) * r, np.full(19, y) + .02 * np.cos(p), -np.cos(p) * r], 1); q_.grid([row(.598, .154), row(.630, .147), row(.630, .113), row(.598, .106)], u, [662, 668, 692, 698], flip=True)
        q_.box((0, .11, .62), (.125, .09, .05), (740, 708, 44, 36), rot=np.diag([-1., 1, -1]), taper=.7)
        for sg, ln in ((1, .34), (-1, .27)):
            yy = np.linspace(.10, .10 - ln, 5); x = sg * (.02 + .30 * (.10 - yy)); z = .655 + .03 * np.sin((.10 - yy) * 9); w = np.stack([np.stack([x - .023, yy, z], 1), np.stack([x + .023, yy, z], 1)], 1); q_.grid(w, [800, 826], 708 + (.10 - yy) * 300); q_.grid(w[:, ::-1], [800, 826], 708 + (.10 - yy) * 300)
    piece(cord); k0 = np.cumsum([0] + [len(x[0]) for x in L]); M.V, M.N, M.UV = (np.vstack([x[i] for x in L]) for i in range(3)); M.F = np.vstack([x[3] + b for x, b in zip(L, k0)]); M.lo, M.hi = M.V.min(0), M.V.max(0); M.center = (M.lo + M.hi) / 2; M.shell = len(t); return M
def noise(rng, q, sh=(S, S)): z = gf(rng.standard_normal(sh), q); return z / z.std()
def brush(rng, d_along, s, w, L):
    """one stroke: full start, dry frayed tail. s = signed distance from the middle, d_along = 0..1"""
    prof = np.interp(d_along, [0, .06, .28, .7, 1], [.55, .86, 1, .66, .10]); hair = rng.standard_normal(64); lane = np.interp((s / w * .5 + .5) * 63, np.arange(64), gf(hair, .9) * 1.6); edge = prof * (1 + .05 * lane); a = SS(1.0, .86, np.abs(s) / w / np.maximum(edge, .02)); dry = SS(.55, 1.0, d_along) * SS(.1, 1.1, lane + 1.1 * d_along - .55); return a * (1 - .85 * dry), .5 + .5 * np.clip(lane, -1, 1)
def tex(k):
    s = D[k]; rng = np.random.default_rng(sum(map(ord, k))); q, P2, N2 = field(k); up = lambda a: np.stack([map_coordinates(a[..., i], np.meshgrid((np.arange(FH) - .5) / 2, (np.arange(S) - .5) / 2, indexing='ij'), order=1, mode='nearest') for i in range(3)], -1); P, Nn = up(P2), up(N2)
    im = lambda L: np.asarray((lambda I: (ImageDraw.Draw(I).polygon([tuple(p * 3) for p in uv(L)], fill=255), I.resize((S, FH), Image.LANCZOS))[1])(Image.new('L', (S * 3, FH * 3))), float) / 255
    o, e1, e2 = loops(k); mo, me = im(o), np.maximum(im(e1), im(e2)); full = lambda a, v=0.: np.concatenate([a, np.full((S - FH,) + a.shape[1:], v)]); T = np.zeros((FH, S)); DK = np.zeros((FH, S)); lum = np.ones((FH, S)); tree = cKDTree(P.reshape(-1, 3))
    dn = (noise(rng, 26), noise(rng, 5), noise(rng, 1.3)); hollow = np.clip((gf(N2, (9, 9, 0))[..., 0] * 0), 0, 1); r2 = np.linalg.norm(P2, axis=-1); ao = np.clip(sum(w * (gf(r2, z, mode='nearest') - r2) for z, w in ((5, 1.5), (14, 1.1))) * 7, -.05, .30); ao = map_coordinates(ao, np.meshgrid((np.arange(FH) - .5) / 2, (np.arange(S) - .5) / 2, indexing='ij'), order=1, mode='nearest')
    def paint(pts, w, kind, mir=True):
        for m in ((1, -1) if mir else (1,)):
            C, nn = trace(k, curve(pts, 120) * [m, 1]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; idx = np.unique(np.concatenate(tree.query_ball_point(C, w * 1.6))).astype(int); X = P.reshape(-1, 3)[idx]; d, j = cKDTree(C).query(X); tg = np.gradient(C, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); sd = np.cross(nn, tg); v = X - C[j]; al = np.clip((L[j] + (v * tg[j]).sum(1)) / L[-1], -.05, 1.05); sg = (v * sd[j]).sum(1); a, l = brush(rng, np.clip(al, 0, 1), sg, w, L[-1]); over = np.maximum(np.maximum(-(L[j] + (v * tg[j]).sum(1)), L[j] + (v * tg[j]).sum(1) - L[-1]), 0); a = a * SS(w * .5, 0, over)
            tgt = T if kind == 't' else DK; f = tgt.reshape(-1); f[idx] = np.maximum(f[idx], a); g = lum.reshape(-1); g[idx] = np.where(a > .05, .80 + .22 * l, g[idx])
    RL, SH = np.zeros((FH, S)), np.ones((FH, S))
    def feather(pts, w, tf):
        """one feather lying on the face: raised edge, shaft, barbs, shadow on the feather under it, coloured tip"""
        for m in (1, -1):
            C, nn = trace(k, curve(pts, 120) * [m, 1]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; idx = np.unique(np.concatenate(tree.query_ball_point(C, w * 1.7))).astype(int); X = P.reshape(-1, 3)[idx]; _, j = cKDTree(C).query(X); tg = np.gradient(C, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); sd = np.cross(nn, tg); v = X - C[j]; run = L[j] + (v * tg[j]).sum(1); al = run / L[-1]; sg = (v * sd[j]).sum(1)
            hw = w * np.interp(al, [0, .12, .45, .72, .88, 1], [.50, .74, 1, .88, .56, .0]); split = .10 * w * SS(.86, 1, np.sin(run * 95 + np.abs(sg) * 60 + 3 * m)); out_ = np.maximum(np.abs(sg) - hw + split, np.maximum(-run, run - L[-1])); a = SS(.0035, -.0035, out_) * SS(-.02, .30, al)
            f = SH.reshape(-1); f[idx] = np.minimum(f[idx], 1 - .34 * np.exp(-np.maximum(out_, 0) / .013) * SS(.05, .35, al)); shade = 1 - .16 * SS(.35, 0, al) - .06 * SS(.3, 1, np.abs(sg) / np.maximum(hw, 1e-3)); f[idx] = f[idx] * (1 - a) + shade * a
            barb = np.sin((run - np.abs(sg) * 1.1) * 2 * np.pi / .017); shaft = np.exp(-(sg / .0055) ** 2) * SS(1, .8, al); g = RL.reshape(-1); g[idx] = g[idx] * (1 - a) + a * (2.6 + 1.6 * (1 - np.clip(np.abs(sg) / np.maximum(hw, 1e-3), 0, 1) ** 2) + .16 * barb + 1.1 * shaft)
            q_ = T.reshape(-1); col = SS(tf, tf + .10, al + .07 * barb * .5 + .10 * np.abs(sg) / w) * (1 - .55 * shaft); q_[idx] = q_[idx] * (1 - a) + a * col; l_ = lum.reshape(-1); l_[idx] = np.where(a > .5, .90 + .08 * barb, l_[idx])
    for ft in s.get('feathers', []): feather(*ft)
    for pts, w, kind in s['strokes']: paint(pts, w, kind)
    for pts, w, kind in s.get('mid', []): paint(pts, w, kind, False)
    if s.get('line'):                                         # thin dark line round the eye
        rim = np.clip(gf(me, 3.2) * 2.6, 0, 1) * (1 - me); DK = np.maximum(DK, SS(.25, .75, rim + .10 * dn[2][:FH]) * .92)
    if s.get('beak'):                                         # the horn of the beak: everything that stands clear of the face without it, underside too
        D['_'] = dict(parts=[ROUND] + s['parts'][5:]); X = r2 - np.linalg.norm(trace('_', q)[0], axis=-1); X = map_coordinates(X, np.meshgrid((np.arange(FH) - .5) / 2, (np.arange(S) - .5) / 2, indexing='ij'), order=1, mode='nearest')
        X = maximum_filter(X, (61, 33)); DK = np.maximum(DK, SS(.085, .115, X + .006 * dn[1][:FH]) * SS(-.045, -.065, P[..., 1] + 3.5 * P[..., 0] ** 2 + .004 * dn[1][:FH]))
    if s.get('nose'): c, a, b = s['nose']; X = (P - A3(*c)) / [a, b, .09]; DK = np.maximum(DK, SS(1.08, .96, np.linalg.norm(X, axis=-1) + .03 * dn[1][:FH]))
    chip = SS(1.55, 1.75, dn[1][:FH] + .55 * dn[2][:FH]); T = T * (1 - chip); DK = DK * (1 - .8 * chip * (SS(1.95, 2.15, dn[1][:FH] + .55 * dn[2][:FH]) if s.get('nose') or s.get('beak') else 1))
    # fine crackle in the glaze + a few longer cracks from the edge
    y_, x_ = np.mgrid[0:S, 0:S]; pp = rng.uniform(0, S, (420, 2)); warpx, warpy = noise(rng, 14) * 7, noise(rng, 14) * 7; dd, _ = cKDTree(pp).query(np.stack([x_ + warpx, y_ + warpy], -1).reshape(-1, 2), k=2); cr = SS(1.7, .3, (dd[:, 1] - dd[:, 0]).reshape(S, S)) * SS(-.5, .9, noise(rng, 60)) ; I = Image.new('L', (S * 2, S * 2)); dr = ImageDraw.Draw(I)
    for a, yy, dx, dy, n in ((78, 24, 1, .3, 8), (-84, -6, -1, .4, 7), (58, -34, .4, 1, 7), (-34, 41, .2, -1, 8), (88, 6, 1, -.1, 5)):
        p = uv((a, yy)) * 2
        for i in range(n): p2 = p + np.array([dx, dy]) * 17 + rng.normal(0, 9, 2); dr.line([tuple(p), tuple(p2)], fill=int(230 - 150 * i / n), width=2 if i > 2 else 3); p = p2
    long_ = np.asarray(I.resize((S, S), Image.LANCZOS), float) / 255; edge = full(np.clip(gf(1 - mo, 4) * 2.4, 0, 1) * mo); wear = np.clip(edge * 1.35 + .33 * dn[1] + .12 * dn[2] - .72, 0, 1)
    # ears: rim wear, tinted hollow, soft shadow at the foot
    E = np.zeros((S, S)); u = np.arange(S) + .5; EA = np.zeros((S, S)); es = [s['ear']] if isinstance(s['ear'], dict) else s['ear']; e = es[0] if es else FOX; h = np.clip((1000 - (np.arange(S) + .5)) / 344, 0, 1); pr = np.interp(h, e.get('hs', np.linspace(0, 1, len(e['prof'])) ** .92), e['prof'])[:, None]; low = (np.arange(S) >= 648)[:, None]
    xf = np.abs(u[None] - 180) / 160 / np.maximum(pr, .02); xb = np.abs(u[None] - 536) / 160 / np.maximum(pr, .02); front, back = low & (u[None] < 358), low & (u[None] >= 358) & (u[None] < 716); hh = h[:, None] * np.ones((1, S)); hr2 = noise(rng, (18, 1.4)); inn = SS(.72, .58, xf + .035 * hr2 + .9 * np.clip(.16 - hh, 0, 1)) * SS(.90, .80, hh + .02 * dn[1]) * SS(.04, .12, hh)
    if e.get('paint', 1): hair = noise(rng, (26, 1.1)); E = np.where(front, inn * (1 - .75 * SS(.5, 1.3, hair + 2.2 * (hh - .60))), 0)
    tipc = np.where(back | front, SS(.60, .66, hh + .05 * hr2), 0) * e.get('tips', 0); E = np.maximum(E, tipc); wear = np.where(front | back, np.clip(SS(.86, 1.0, np.where(front, xf, xb)) * .8 + .33 * dn[1] - .45, 0, 1), wear); ea = np.where(front, .20 * SS(.9, 0, xf) * SS(1, .2, hh) + .35 * SS(.24, .06, hh), np.where(back, .30 * SS(.24, .06, hh), 0))
    A = full(ao + .30 * np.clip(gf(me, 6), 0, 1) * (1 - me)) + ea; tint = np.maximum(full(T), E); dk = full(DK); ml = full(me); lm = full(lum, 1.); lm = np.where(front | back, .86 + .10 * np.clip(dn[1], -1, 1), lm)
    base = A3(.80, .79, .755) * (1 + .012 * dn[0] + .005 * dn[1])[..., None]; A = np.clip(A, -.04, .55)[..., None]; c = base * (1 - A) * (1 - A * [0, .06, .16]); c *= 1 - (.13 * cr + .50 * long_)[..., None] * [.8, .9, 1.0]; clay = A3(.52, .44, .36); c = c * (1 - .75 * wear[..., None]) + clay * .75 * wear[..., None]
    c = c * (1 - (1 - full(SH, 1.))[..., None] * [.90, .97, 1.0])
    tc = A3(.80, .80, .80) * lm[..., None] * (1 - A * .8) * (1 - .3 * long_[..., None]) * full(SH, 1.)[..., None]; tint = tint * (1 - .8 * wear); c = c * (1 - tint[..., None]) + tc * tint[..., None]; ink = A3(.075, .068, .072) * (.8 + .5 * lm[..., None]); dk = dk * (1 - .6 * wear); c = c * (1 - dk[..., None]) + ink * dk[..., None]; c = c * (1 - ml[..., None]) + .025 * ml[..., None]; tint = tint * (1 - dk) * (1 - ml)
    z = (y_ > 655) & (x_ > 722) & (y_ < 860); c[z] = (A3(.17, .135, .125) * (1 + .25 * np.sin((x_ + y_ * 1.5) * .9) + .07 * dn[2])[..., None])[z]; c[960:, 940:] = .022; tint[z] = 0
    hg = -.9 * cr - 2.2 * long_ - 1.4 * wear + .55 * np.maximum(tint, dk) + .10 * tint * (lm - .9) * 6 + .06 * dn[0] + full(RL); hg = np.where(z, 1.3 * np.sin((x_ + y_ * 1.5) * .9), hg); gy, gx = np.gradient(gf(hg, .8)); N = np.dstack([-gx * .75, gy * .75, np.ones_like(gx)]); N /= np.linalg.norm(N, axis=2, keepdims=True)
    ro = .23 + .03 * np.clip(dn[0], -1, 1) + .02 * dn[1] + .24 * np.maximum(tint, dk) + .5 * wear + .20 * cr + .4 * long_ + .25 * np.clip(A[..., 0], 0, .5); ro = np.where(z, .92, ro); ro = np.where(ml > .5, .95, ro); ro[960:, 940:] = .95; return np.clip(c, 0, 1), N * .5 + .5, np.clip(ro, .16, .96), np.clip(tint, 0, 1)
STROKE = A3(.62, .10, .085)
def shots(k):
    from preview import render, head_mesh
    M = build(k); c, n, ro, t = tex(k); T = M.preview(np.dstack([c * (1 - t[..., None]) + c * (STROKE / .8) * t[..., None], np.ones((S, S))])); out = Image.new('RGB', (5 * 400, 520))
    for i, (yw, pt, sp) in enumerate(((0, 2, 2.0), (38, 7, 2.0), (90, 3, 2.0), (180, 5, 2.0), (0, 2, 7.0))): out.paste(render(head_mesh(A3(.80, .62, .49)), yaw=yw, pitch=pt, size=(400, 520), center=(0, 1.86, 0) if i < 4 else (0, .3, 0), span=2.25 if i < 4 else sp, tris=[T]), (i * 400, 0))
    out.save(f'{R}/checks/am_{k}.jpg', quality=92); Image.fromarray((c * 255).astype('u1')).resize((512, 512)).save(f'{R}/checks/am_{k}_tex.jpg'); print(k, 'tris', len(M.F), 'shell', M.shell, 'size', (M.hi - M.lo).round(3), 'centre', M.center.round(4), flush=True)
if __name__ == '__main__':
    if sys.argv[1:2] == ['export']:
        for k in sys.argv[2:]:
            M = build(k); glb([M], f'{R}/models/kurai_mask_{k}.glb', atlas=S); c, n, ro, t = tex(k); s = lambda a, x: Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('u1')).save(f'{R}/models/kurai_mask_{k}_{x}.png'); s(np.dstack([c, t]), 'color'); s(n, 'normal'); s(ro, 'rough'); print(k, len(M.F), [round(float(x), 4) for x in M.center], (M.hi - M.lo).round(4))
    else:
        for k in sys.argv[1:] or D: shots(k)
