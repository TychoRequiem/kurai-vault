"""Cloud 28 in HD (28-hd.png): straight light grey vest of heavy cloth, round neck, both shoulders, laced at the sides with black cords; over it ONE thick plaited white rope from the wearer's right shoulder to the left side of the waist, front and back, with a knot on the chest. Nothing moves. Everything for everyone. Sheet v28 (2048 x 1024).
Parts: CloudStraightVest (hem y -.42, under the wound wrap; cords painted black), CloudPlaitRope (own dye).
Not here: wrap, trousers, guards, shins, sandals (helper-cloud-shared). Drawn: cloud28_shirt (grey, no sleeves, round neck): "python cloud_28hd.py cloth".
After stone_22hd.py / stone_23hd.py (paint, shoulders, files). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from scipy.interpolate import PchipInterpolator
from mist_13hd import calm, dash
from mist_18hd import turned, line_, seam_
from mist_17hd import soft
from stone_19hd import same, uf_, pk
from cloud_25hd import white
S, KV = 'v28', 5.0; SIZE = (2048, 1024); TOP, HEM = 1.02, -.42; V = lambda y: (TOP - y) * 64
CORD = same('#2b2b2e')          # painted, not dyed
F_ = lambda t: float(uf_(t))
NW = .50; dipf = lambda x: .205 * np.cos(np.pi / 2 * np.clip(np.abs(np.asarray(x, float)) / NW, 0, 1)) ** 1.35; dipb = lambda x: .060 * np.cos(np.pi / 2 * np.clip(np.abs(np.asarray(x, float)) / NW, 0, 1)) ** 1.2          # round neck
XE = lambda y: np.interp(-np.asarray(y, float), [-1.1, -.80, -.55, -.38, -.20, .5], [.955, .930, .885, .845, .835, .840])          # edge of front and back panel: armhole, then the laced side
BY = (.40, .13)          # heights of the bows
# ---------------------------------------------------------------- paint
def paint_vest():
    H = V(HEM); J, c = split('vst', S, [(18, 8), (1044, 8)], 384, H, KV, 28001); c.ripple(.05, 9, 6)
    for a in ((F_(1.16), .34, F_(1.50), .16, .8), (F_(2.84), .34, F_(2.50), .16, .8), (F_(4.16), .40, F_(4.55), .20, .9), (F_(5.84), .40, F_(5.45), .20, .9), (F_(1.24), .10, F_(1.40), -.06, .7), (F_(2.76), .10, F_(2.60), -.06, .7), (F_(4.40), .14, F_(4.46), -.07, .7), (F_(5.60), .14, F_(5.54), -.07, .7)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .08, 4.2, 1.5 * a[4])
    seam_(c, [(F_(5.0), V(.98)), (F_(5.0), H)], (1.7, -1.7), .5, .8, .44); seam_(c, [(F_(2.0), V(.86)), (F_(2.0), V(-.3))], (), .4, .35, .16)
    ys = np.linspace(1.06, HEM - .05, 60)          # turned edge of the panels, the side piece lies under them
    for m, d in ((96, -1), (96, 1), (288, -1), (288, 1)):
        x = m + d * 64 * XE(TOP - c.y / 64); near = np.abs(c.x - m) < 80; e, q = line_(c, [(m + d * 64 * float(XE(y)), V(y)) for y in ys], (c.x - x) * d < 0); e = np.where(near, e, 99.); turned(c, np.where(e > 0, e, 99.), 4.6, q); c.D *= 1 - .60 * np.exp(-np.maximum(-e, 0) / 1.5) * (e < 0); c.D *= 1 - .5 * np.exp(-(e / .5) ** 2)
        for y in BY:          # eyelets and the shade of the bow
            u, v = m + d * 64 * (float(XE(y)) - .055), V(y); r = np.hypot(c.x - u, c.y - v); c.D *= 1 - .30 * np.exp(-(r / 5.0) ** 2)
    f = np.abs(c.x - 96) < 64 * NW + 6          # shade under the neck band
    c.D *= 1 - .30 * np.exp(-np.maximum(c.y - 64 * (dipf((96 - c.x) / 64) + .07), 0) / 2.2) * f
    c.H += .05 * np.sin((c.x * round(.45 * 384) / 384 - c.y * .45) * 2 * np.pi)          # heavy, coarse weave
    calm(c, .14); fine(J, 1.03, .97, celshade=.22, dirt=.01, wear=.22)
    B, c = pnt('bnd', S, 18, 500, 220, 8, 6.0, 28002, smooth=1.1); c.H += .7 * np.sin(np.pi * S01(c.y / 8)) ** .6; dash(c, c.y - 6.1, c.x, 1.); dash(c, c.y - 1.9, c.x, 1.); calm(c, .12); fine(B, 1.05, 1.03, celshade=.12, dirt=.01, wear=.35)
    T, c = pnt('should', S, 18, 600, 42, 60, 3.6, 28003, smooth=2); c.ripple(.06, 7, 6); ink(c, [(36.4, 0), (36.4, 60)], .45, .40); stitches(c, [(38.4, 0), (38.4, 60)], (0,)); c.H += .05 * (np.sin(c.x * 2.5) + np.sin(c.y * 2.5)); calm(c, .12); fine(T, 1.04, 1.04, celshade=.16, dirt=.01); lining(S, 220, 600, 28004, '#8d8b86')
    C, c = pnt('crd', S, 360, 600, 42, 5, 6, 28005, smooth=.8, col=CORD, tint=0); c.Cl = 1 + 0 * c.H; c.H += .8 * np.sin(np.pi * S01(c.y / 5)) ** .6; C.done(rough=.86, dirt=.03)
    K, c = pnt('knt', S, 360, 660, 24, 24, 5, 28006, smooth=1.0, col=CORD, tint=0); c.Cl = 1 + 0 * c.H; c.ripple(.2, 4, 4); K.done(rough=.86, dirt=.03)
PER, SA, SB, RB, RN = .585, .074, .044, .080, .064          # plait: length of one round, way of a strand sideways and in depth, its half width and thickness
LU, CU = 42., 30.          # painted strand: one round long, once about
def strand_(s, k): f = 2 * np.pi * s / PER + k * 2 * np.pi / 3; return np.stack([s, SA * np.sin(f), SB * np.sin(2 * f)], -1)          # along, sideways, outward
def paint_rope():
    from scipy.spatial import cKDTree
    R_, c = pnt('str', S, 700, 610, LU, CU, 7.5, 28010, True, 1.0); s = c.x / LU * PER; a = (c.y / CU - .5) * 2 * np.pi
    q = ((c.x / LU * 5 + 1.0 * c.y / CU * 1) % 1); g = np.minimum(q, 1 - q)          # yarns, laid slightly slanting
    z = (c.y / CU * 9 + c.x / LU * 2 + .10 * np.sin(c.x * .6)) % 1; h = np.minimum(z, 1 - z); c.H += .85 * np.sin(np.pi * z) ** .55; c.D *= 1 - .26 * np.exp(-(h / .11) ** 2); c.H += .12 * c.noise(.5, 2.4)
    p = strand_(s, 0); P_ = p + np.stack([0 * a, RB * np.sin(a), RN * np.cos(a)], -1); L = np.linspace(-PER, 2 * PER, 700); O = np.concatenate([strand_(L, k) * [1, 1, RB / RN] for k in (1, 2)]); d, _ = cKDTree(O).query((P_ * [1, 1, RB / RN]).reshape(-1, 3)); d = d.reshape(a.shape) - RB
    c.D *= 1 - .72 * np.exp(-np.maximum(d, 0) / .016) - .20 * np.exp(-np.maximum(d, 0) / .05) * (d > 0); c.D *= 1 - .30 * sstep(.02, -.07, P_[..., 2]); calm(c, .2); fine(R_, 1.04, 1.04, twill=.006, celshade=0, dirt=.02, wear=.35)
    K, c = pnt('ktr', S, 1060, 610, 60, 24, 7.5, 28011, smooth=1.0); z = (c.y / 24 * 6 + .12 * np.sin(c.x * .5)) % 1; h = np.minimum(z, 1 - z); c.H += 1.3 * np.sin(np.pi * S01(c.y / 24)) ** .6 + .7 * np.sin(np.pi * z) ** .55; c.D *= 1 - .24 * np.exp(-(h / .11) ** 2); e = np.minimum(c.y, 24 - c.y); c.D *= 1 - .62 * np.exp(-e / 1.7); c.D *= 1 - .45 * np.exp(-np.minimum(c.x, 60 - c.x) / 7); calm(c, .2); fine(K, 1.05, 1.05, twill=.006, celshade=0, dirt=.02, wear=.35)
# ---------------------------------------------------------------- vest
DP = [(1.02, .108, .108), (.72, .128, .114), (.40, .134, .118), (.14, .134, .120), (.02, .134, .124), (-.05, .120, .114), (-.10, .076, .074), (HEM, .062, .062)]          # straight and stiff, flat under the wrap
SQ = [(1.0, .050), (.60, .056), (.20, .058), (.02, .064), (-.05, .060), (-.10, .046), (HEM, .044)]
full = surf(DP, .040)
def off_(t, y): t = np.asarray(t, float); q = t % 6; x = np.where(q < 3.5, np.abs(q - 2), np.abs(q - 5)); s = side6(q); return np.where(s, pk(SQ, y), full(t, y) - .020 * S01((x - XE(np.mean(y)) + .015) / .04))          # the side piece lies lower than the panels
YS = [1.02, .95, .86, .74, .58, .40, .22, .08, .02, -.05, -.10, -.25, HEM]; GN = lambda y: .80 if np.mean(y) > -.06 else .45
def band(M):
    A = [(0, 0), (.13, 0), (.25, 0), (.35, 0), (.43, 0)]; f = [on(full, x, 1.0 - float(dipf(x)) - .030, .010) for x, _ in A]; n = [(0, .10, -1)] * 5; o = [(.488, 1.010, -.628), (.512, 1.056, -.555), (.528, 1.068, -.34), (.532, 1.066, 0), (.528, 1.068, .34), (.508, 1.056, .555), (.470, 1.008, .626)]; m = [(.10, .5, -.85), (.05, .85, -.5), (0, 1, -.1), (0, 1, 0), (0, 1, .1), (.05, .85, .5), (.10, .5, .85)]
    b = [on(full, x, 1.0 - float(dipb(x)) - .030, .010, True) for x in (.38, .26, .13)]; r = f + o + b; k = n + m + [(0, .10, 1)] * 3; X = lambda q: [(-x, y, z) for x, y, z in q]
    strip3(M, 'bnd', [on(full, .03, 1.0 - float(dipb(0)) - .030, .010, True)][::1] + r[::-1] + X(r[1:]) + [on(full, .0, 1.0 - float(dipb(0)) - .030, .012, True)], [(0, .1, 1)] + k[::-1] + X(k[1:]) + [(0, .1, 1)], [.105], .020, sub=2)
def ribbon(M, pts, n, w):
    a = np.array(pts); p = P['crd']; u = p.uv(np.linspace(2, 40, len(a)), 0)[0]; d = np.gradient(a, axis=0); s = np.cross(d, n); s /= np.linalg.norm(s, axis=1, keepdims=True); g = np.stack([a - s * w / 2, a + s * w / 2]); v = p.uv(0, np.array([.4, 4.6]))[1]; face(M, g + n * .016, u, v, tuple(n)); face(M, g, u, v, tuple(-n))
def bow(M, at, sg, k, w=.125, tail=.20):
    """bow of black cord (after cloud_shared.py) with the cord that goes on to the side; sg -1 front, 1 back; k = side"""
    at = np.array(at, float); n = np.array([0, 0, float(sg)]); up = np.array([0, 1., 0]); ax = np.array([1., 0, 0]); q = lambda a, b, c: tuple(at + ax * a + up * b + n * c)
    ribbon(M, [q(-.01 * k, 0, .002), q(.050 * k, .004, .004), q(.125 * k, .006, -.012)], n, .040)
    for s_ in (1, -1):
        ribbon(M, [q(0, 0, .012), q(s_ * w * .55, .044, .044), q(s_ * w, .006, .032), q(s_ * w * .55, -.034, .014)], n, .040); ribbon(M, [q(s_ * .008, -.004, .026), q(s_ * .036, -tail * .5, .024), q(s_ * (.044 + .014 * (s_ > 0)), -tail * (1 if s_ > 0 else .82), .014)], n, .037)
    r = .034; g = np.array([[q(r * a * j, r * b * j, c) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1), (1, 1))] for j, c in ((1.1, .0), (1., .044), (.05, .056))]); p = P['knt']; f = np.cross(g[1, 0] - g[0, 0], g[0, 1] - g[0, 0]) @ (g[0, 0] + g[0, 1] - 2 * at) > 0; M.grid(g, p.uv(np.linspace(1, 23, 5), 0)[0], p.uv(0, np.array([1., 12, 22]))[1], flip=not f)
def vest_():
    M = Mesh('CloudStraightVest', 'Torso'); p = P['vst']; k = dict(tuck=(1, 0), uf=uf_, med=MED(p), lp=P['lin'])
    yf = lambda dip, m: (lambda t, y: y - dip(m - np.asarray(t, float)) * float(S01((y - .55) / .45)) * (np.abs(np.asarray(t, float) - m) < NW + .01))
    sheet(M, p, 1, .5, [.5, .97, 1.03, 1.10, 1.16, 1.32, 1.50, 1.60, 1.72, 1.86, 2.0, 2.14, 2.28, 2.40, 2.50, 2.68, 2.84, 2.90, 2.97, 3.03, 3.5], YS, off_, TOP, None, GN, .034, 3, yf=yf(dipf, 2), **k)
    sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.10, 4.16, 4.33, 4.50, 4.68, 5.0, 5.32, 5.50, 5.67, 5.84, 5.90, 5.97, 6.03, 6.4999], YS, off_, TOP, None, GN, .034, 3, yf=yf(dipb, 5), **k)
    X = np.array([.47, .486, .58, .70, .82, .90, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .006, .010, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda b: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), 1.0)[0]) + .5; f, b = o(0), o(1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        a_, b_ = s_.uv(np.repeat(((X - .47) / .544 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), a_, b_, (0, 1, 0))
    band(M)
    for back in (0, 1):
        for d in (1, -1):
            for y in BY:
                if d < 0 and y < .3: continue          # there the rope lies
                x = d * (float(XE(y)) - .055); bow(M, on(full, x, y, .014, bool(back)), 1 if back else -1, d)
    return M.finish(56)
# ---------------------------------------------------------------- rope
UP = .090          # middle of the plait above the cloth
def path():
    """closed line of the rope and its outward direction: right shoulder, chest, left side of the waist, back"""
    fl = lambda x: float(PchipInterpolator([-.95, -.45, .15, .70], [.0, .245, .570, .950], extrapolate=True)(x)); bl = lambda x: .955 + (x - .70) * .600; Q, N = [], []
    for x in (.62, .40, .15, -.15, -.45, -.72, -.90): Q.append(on(lambda t, y: np.maximum(full(t, y), .118 if np.mean(y) < .03 else 0), x, fl(x), UP)); N.append((0, 0, -1))
    Q += [(-1.030, -.035, -.600), (-1.062, -.062, -.40), (-1.066, -.075, 0), (-1.062, -.082, .40), (-1.030, -.085, .600)]; N += [(-.7, 0, -.7), (-1, 0, -.12), (-1, 0, 0), (-1, 0, .12), (-.7, 0, .7)]
    for x in (-.90, -.72, -.45, -.15, .15, .40, .62): Q.append(on(lambda t, y: np.maximum(full(t, y), .118 if np.mean(y) < .03 else 0), x, bl(x), UP, True)); N.append((0, 0, 1))
    Q += [(.715, .990, .672), (.765, 1.085, .560), (.785, 1.128, .36), (.790, 1.140, 0), (.785, 1.128, -.36), (.765, 1.085, -.560), (.715, .990, -.682)]; N += [(0, .35, .93), (0, .80, .60), (0, 1, .15), (0, 1, 0), (0, 1, -.15), (0, .80, -.60), (0, .35, -.93)]
    Q, N = np.array(Q), np.array(N, float); k = len(Q); i = np.arange(-4, k + 5); A, B = Q[i % k], N[i % k]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))]; a, b = L[4], L[4 + k]; f = [PchipInterpolator(L, A[:, j]) for j in range(3)]; g = [PchipInterpolator(L, B[:, j]) for j in range(3)]; return (lambda s: np.stack([h(a + s % (b - a)) for h in f], -1)), (lambda s: np.stack([h(a + s % (b - a)) for h in g], -1)), b - a
def frame_(s):
    q, n, L = path(); C = q(s); e = .01; T = q(s + e) - q(s - e); T /= np.linalg.norm(T, axis=1, keepdims=True); N = n(s); N -= T * (N * T).sum(1, keepdims=True); N /= np.linalg.norm(N, axis=1, keepdims=True); return C, T, N, np.cross(T, N)
def rope():
    M = Mesh('CloudPlaitRope', 'Torso'); p = P['str']; L = path()[2]; m = int(round(L / PER)); R = 9; k = m * R; s = np.arange(k + 1) / k * L; C, T, N, B = frame_(s); C[-1], T[-1], N[-1], B[-1] = C[0], T[0], N[0], B[0]; an = np.linspace(-np.pi, np.pi, 7)
    flat = 1 - .30 * np.exp(-((C[:, 0] + 1.06) / .10) ** 2)          # flatter on the side, under the arm
    for j in range(3):
        f = 2 * np.pi * np.arange(k + 1) / R + j * 2 * np.pi / 3; y, z = SA * np.sin(f), SB * np.sin(2 * f) * flat; dy, dz = 2 * np.pi / PER * SA * np.cos(f), 4 * np.pi / PER * SB * np.cos(2 * f); O = C + B * y[:, None] + N * z[:, None]; t = T + B * dy[:, None] + N * dz[:, None]; t /= np.linalg.norm(t, axis=1, keepdims=True); n = N - t * (N * t).sum(1, keepdims=True); n /= np.linalg.norm(n, axis=1, keepdims=True); b = np.cross(t, n)
        G = O[:, None] + RB * np.sin(an)[None, :, None] * b[:, None] + (RN * np.cos(an)[None, :] * flat[:, None])[..., None] * n[:, None]; h = np.cross(G[1, 3] - G[0, 3], G[0, 4] - G[0, 3]) @ N[0]
        q = 3 * j; cut = [0] + [i for i in range(1, k) if (i + q) % R == 0] + [k]          # pieces of one painted round each
        for a_, b_ in zip(cut[:-1], cut[1:]): u = (np.arange(a_, b_ + 1) + q - ((a_ + q) // R) * R) / R * LU; M.grid(G[a_:b_ + 1], np.repeat(p.uv(u, 0)[0][:, None], 7, 1), np.repeat(p.uv(0, (an / 2 / np.pi + .5) * (CU - .6) + .3)[1][None], b_ - a_ + 1, 0), flip=h < 0, skip=lambda jj, ii: ii in (0, 5))
    knot(M); return M.finish(80)
def knot(M):
    """knot on the chest: three turns over the plait, two across them"""
    q, n, L = path(); s = np.linspace(0, 1.4, 400); i = np.argmin(np.abs(q(s)[:, 0] - .17)); C, T, N, B = (v[0] for v in frame_(s[i:i + 1])); p = P['ktr']
    def arc(psi, u, v, w, h, r, a0=100, k=8, lift=.0):
        d = np.cos(np.radians(psi)) * B + np.sin(np.radians(psi)) * T; e = np.cross(N, d); a = np.radians(np.linspace(-a0, a0, k)); c = C + T * u + B * v + w * np.sin(a)[:, None] * d + (h * np.cos(a) + lift)[:, None] * N; t = np.gradient(c, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); o = np.cross(e, t); o *= np.sign((o @ N).sum()); an = np.linspace(-np.pi * .62, np.pi * .62, 6); G = c[:, None] + r * (np.sin(an)[None, :, None] * e + np.cos(an)[None, :, None] * o[:, None] * .9); mid = k // 2; fl = np.cross(G[mid + 1, 2] - G[mid, 2], G[mid, 3] - G[mid, 2]) @ (G[mid, 2] - c[mid]) > 0
        X = np.repeat(p.uv(np.linspace(.5, 59.5, k), 0)[0][:, None], 6, 1); M.grid(G, X, np.repeat(p.uv(0, np.linspace(.4, 23.6, 6))[1][None], k, 0), flip=not fl)
    for u in (-.115, 0, .115): arc(24, u, 0, .170, .125, .068)
    for v in (-.060, .060): arc(66, 0, v, .165, .175, .062, 82, 7)
B28 = dict(CloudStraightVest=(vest_, S), CloudPlaitRope=(rope, S))
def shirt28(t, l):
    """grey under-shirt without sleeves, round neck a little deeper than that of the vest"""
    x = np.where(t.x < 192, (128 - t.x) / 64, 9.); m = np.where(np.abs(x) < NW + .06, sstep(-.3, .3, t.y - 64 * (dipf(x * NW / (NW + .06)) + .05)), 1.); t.layer(m, '#e2e2e2', 0); t.ripple(.3, 9, 6, m)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('cloud28', shirt28)
    ms = run('cloud28', {S: SIZE}, [paint_vest, paint_rope], B28, []); import geo; geo.glb(list(ms.values()), f'{R}/models/hq_{S}.glb', atlas=np.array(SIZE, float)); 'paint' in sys.argv and white(S); print('sum', sum(len(m.F) for m in ms.values()))
