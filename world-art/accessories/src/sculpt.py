# KuraiAccessories 2026-12-23: sculpted surfaces. A fine surface (numpy) gives the shape of the light mesh, the fine height and the painted light and shade.
from pieces import *
import acc_kit
from acc_kit import SC
def nz(x, y, seed=0, px=0):
    """smooth gradient noise 0..1; px: the pattern repeats after px in x"""
    g = np.random.default_rng(seed).uniform(0, 2 * pi, (128, 128)); gx, gy = np.cos(g), np.sin(g); x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j; a, b = u * u * u * (u * (u * 6 - 15) + 10), v * v * v * (v * (v * 6 - 15) + 10)
    m = px or 128; q = lambda di, dj: gx[((i + di) % m) % 128, (j + dj) % 128] * (u - di) + gy[((i + di) % m) % 128, (j + dj) % 128] * (v - dj); return np.clip(.5 + .75 * ((q(0, 0) * (1 - a) + q(1, 0) * a) * (1 - b) + (q(0, 1) * (1 - a) + q(1, 1) * a) * b), 0, 1)
def fbm(x, y, seed=0, px=0, o=4): return sum(nz(x * 2 ** k, y * 2 ** k, seed + k, px * 2 ** k) * .5 ** k for k in range(o)) / sum(.5 ** k for k in range(o))
def folds(x, y, seed=0, px=0, warp=1.0, calm=.75):
    """cloth: a few big folds of unequal width with sharp creases that die out in calm flat places, 0..1. Creases run along x."""
    w = fbm(x, y * .5, seed + 9, px, 2) - .5; y = np.asarray(y, float) * .62; y2 = y + .22 * np.sin(y * 2.1 + seed) + warp * w * 1.1; cre = lambda q, k: np.clip(np.abs(2 * q - 1) * k, 0, 1) ** .7; a = cre(nz(x * (1 if px else .7), y2, seed, px), 1.9); b = cre(nz(x * 2, y2 * 2.3 + 7, seed + 3, px * 2), 2.1)
    m = sm(.36, .60, nz(x, y * .9 + 3, seed + 21, px)); m = 1 - calm * (1 - m); return .72 + (a - .72) * m * .95 + (b - .72) * .16 * m
def lap(t, soft=.10):
    """one layer lying over the next: 0..1, high at the free edge"""
    f = t - np.floor(t); return np.where(f < soft, sm(0, soft, f), (1 - (f - soft) / (1 - soft)) ** .75)
def blur(a, n, cc=False):
    for ax in (0, 1):
        k = np.hanning(2 * n + 3)[1:-1]; k /= k.sum(); m = 'wrap' if (ax == 1 and cc) else 'edge'; pad = [(0, 0), (0, 0)]; pad[ax] = (n, n); a = np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), ax, np.pad(a, pad, mode=m))
    return a
def uvg(r, c): return np.meshgrid(np.linspace(0, 1, c), np.linspace(0, 1, r))
def norms(P, cc):
    a = (np.roll(P, -1, 1) - np.roll(P, 1, 1)) if cc else np.gradient(P, axis=1); return unit(np.cross(a, np.gradient(P, axis=0)))
class Paint:
    """colours over a sculpted part; a = how much the dye of the player colours it"""
    def __init__(s, shape, col=GREY, a=1.): s.c = np.ones((*shape, 4)); s.c[..., :3] = lin(col)[:3]; s.c[..., 3] = a
    def put(s, m, col, a=0., k=1.): m = np.clip(m, 0, 1)[..., None] * k; s.c = s.c * (1 - m) + np.array([*lin(col)[:3], a]) * m; return s
def stroke(X_, Y_, pts, wd, n=40, soft=.008):
    """brush stroke mask; wd = widths along it"""
    P = spline([(*p, 0) for p in pts], n)[:, :2]; W_ = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(wd)), wd); d = np.full(X_.shape, 9.)
    for (a, b), w in zip(P, W_): d = np.minimum(d, np.hypot(X_ - a, Y_ - b) - w)
    return sm(soft, -soft, d)
N_ = [0]
def sculpt(p, P, lo, mat, cc=False, t=.03, back=None, paint=None, shade_=1.6, w=1., out=None, rim=True, smooth=60, edges=None, seg=1.7, cav=6, rows=None, hk=1.):
    """P fine surface R x C x 3; lo = (rows, columns) of the light mesh; mat = (kind, colour, tint, options)"""
    P = np.asarray(P, float); Rn, Cn = P.shape[:2]; r, c = lo; ri = np.round(np.linspace(0, Rn - 1, r)).astype(int) if rows is None else np.array(rows); ci = np.round(np.linspace(0, Cn, c + 1)[:-1] if cc else np.linspace(0, Cn - 1, c)).astype(int); L = P[np.ix_(ri, ci)]
    # height of the fine surface over the light one, measured along the normal
    vi = np.interp(np.arange(Rn), ri, np.arange(len(ri))); a = np.clip(vi.astype(int), 0, len(ri) - 2); fa = (vi - a)[:, None, None]; cx = np.append(ci, Cn) if cc else ci; ui = np.interp(np.arange(Cn), cx, np.arange(len(cx))); b = np.clip(ui.astype(int), 0, len(cx) - 2); fb = (ui - b)[None, :, None]; b2 = (b + 1) % c if cc else b + 1
    I = (L[a][:, b] * (1 - fb) + L[a][:, b2] * fb) * (1 - fa) + (L[a + 1][:, b] * (1 - fb) + L[a + 1][:, b2] * fb) * fa; n = norms(I, cc); ref = np.asarray(out[1], float) if (isinstance(out, tuple) and out[0] == 'd') else None
    d = np.broadcast_to(ref, P.shape) if ref is not None else P - (P.reshape(-1, 3).mean(0) if out is None else np.asarray(out, float) if not isinstance(out, str) else P * [0, 1, 0]); n = n if (n * d).sum() > 0 else -n; h = ((P - I) * n).sum(-1); h = np.clip(h, -.09, .09) * hk
    # painted light: creases dark, ridges worn light, in two sizes
    fn = norms(P, cc); fn = fn if (fn * n).sum() > 0 else -fn; g = np.linalg.norm(np.roll(P, -1, 1) - P, axis=-1).mean(); s_ = max(2, int(.035 / max(g, 1e-4))); big = P - np.stack([blur(P[..., k], min(s_ * 3, 40), cc) for k in range(3)], -1); fine = P - np.stack([blur(P[..., k], max(1, min(s_, 16)), cc) for k in range(3)], -1); C1, C2 = (big * fn).sum(-1), (fine * fn).sum(-1)
    e = 14; ed = np.ones(P.shape[:2]); ed[:e] *= np.linspace(0, 1, e)[:, None]; ed[-e:] *= np.linspace(1, 0, e)[:, None]
    if not cc: ed[:, :e] *= np.linspace(0, 1, e)[None]; ed[:, -e:] *= np.linspace(1, 0, e)[None]
    sh = 1 + shade_ * ed * (np.clip(C1 / .035, -1, .55) * .42 + np.clip(C2 / .012, -1, .7) * .30); sh *= 1 + .16 * fn[..., 1] * shade_
    if edges is not None: sh = sh * edges
    amp = max(2 * np.abs(h).max(), 1e-3); hs = np.stack([h / amp + .5, np.clip(sh, .15, 1.7) / 2, 0 * h, 0 * h + 1], -1); N_[0] += 1; key = f'S{N_[0]}'; SC[key] = dict(hs=hs, amp=amp, cc=cc, paint=None if paint is None else paint.c)
    kind, col, ti, k = mat; m = M(kind, '#ffffff' if paint is not None else col, ti, sc=key, **k); Q = L - norms(L, cc) * t * (1 if (norms(L, cc) * n[np.ix_(ri, ci)]).sum() > 0 else -1); o = out if (isinstance(out, tuple) and out[0] == 'd') else (None if isinstance(out, str) else (P.reshape(-1, 3).mean(0) if out is None else out)); k0 = p.grid(L, m, cc=cc, out=o, w=w, smooth=smooth, seg=seg); vv, uu = ri / (Rn - 1), (np.append(ci, Cn) / Cn if cc else ci / (Cn - 1)); q = p.parts[k0]; q['img'] = [[(float(np.interp(a_ * (len(uu) - 1), np.arange(len(uu)), uu)), float(np.interp(b_ * (r - 1), np.arange(r), vv))) for a_, b_ in f] for f in q['img']]; plain = M(kind, col if paint is None else '#8c857a', ti, **{**k, 'stitch': 0, 'trim': 0}) if not back else back
    if back is not False: hs_ = lambda n_: sorted({*range(0, n_, 2), n_ - 1}); Q2 = Q[hs_(r)][:, hs_(c)] if not cc and min(r, c) > 8 else Q; j = p.grid(Q2, plain, cc=cc, out=o, w=w * .5, smooth=smooth, seg=seg); q = p.parts[j]; [q.__setitem__(z, [f[::-1] for f in q[z]]) for z in ('F', 'UV', 'pos', 'img')]
    if rim:
        mid = P.reshape(-1, 3).mean(0)
        if cc:
            for a_, b_, dr in ((L[0], Q[0], L[0] - L[1]), (L[-1], Q[-1], L[-1] - L[-2])):
                j = p.grid(np.stack([a_, b_]), plain, cc=True, w=w * .6, flip=False); q = p.parts[j]; f = q['F'][0]; v = q['V']
                if np.cross(v[f[1]] - v[f[0]], v[f[2]] - v[f[0]]) @ dr.mean(0) < 0: [q.__setitem__(z, [y[::-1] for y in q[z]]) for z in ('F', 'UV', 'pos', 'img')]
        else: ring = lambda A: np.vstack([A[0], A[1:, -1], A[-1, -2::-1], A[-2:0:-1, 0]]); p.grid(np.stack([ring(L), ring(Q)]), plain, cc=True, w=w * .6, out=mid)
    return k0
CL_ = lambda **k: ('cloth', GREY, 1, {'stitch': 0, 'fold': .25, **k}); KN = lambda **k: ('knit', GREY, 1, {'stitch': 0, 'fold': .2, 'rib': 'u', **k})
def drape(p, top, down, w0, w1, lo=(10, 7), side=(1, 0, 0), out=(0, 0, 1), seed=0, depth=.10, n=3.2, mat=None, t=.03, hem=.06, curve=0., paint=None, fringe=0, fr=(160, 120), w=1., band=None):
    """hanging end of cloth: gathered at the top, folds run down and open, sewn hem; fringe = number of threads"""
    U, V = uvg(*fr); top, down = A3(*top), A3(*down); s_, o_ = unit(side), unit(out); x = (U - .5); wd = w0 + (w1 - w0) * sm(0, .55, V); fo = folds(V * 1.3 + 3, U * n + .5 * np.sin(V * 3 + seed), seed); f2 = np.sin(U * n * 2.6 + seed + .9 * np.sin(U * 5 + seed) + V * .8) * .5 + .5
    z = depth * (fo * .55 + f2 * .45) * (.55 + .45 * V) + curve * np.sin(V * pi) + .012 * fbm(U * 14, V * 12, seed + 5); e = np.minimum(np.minimum(U, 1 - U) * w1, (1 - V) * np.linalg.norm(top - down)); roll = np.exp(-((e - hem * .5) / (hem * .34)) ** 2) * .016 - np.exp(-((e - hem) / .010) ** 2) * .012; z = z + roll
    sway = .05 * np.sin(V * 4.2 + seed) * V; P = top * (1 - V[..., None]) + down * V[..., None] + s_ * (x * wd + sway)[..., None] + o_ * z[..., None] - A3(0, 1, 0) * (.05 * np.sin(U * pi) * V)[..., None]
    if band is not None: paint = Paint(U.shape); L_ = np.linalg.norm(top - down); [paint.put(sm(.006, -.006, np.abs((1 - V) * L_ - y - .012 * np.sin(U * 9)) - h_), c, a) for y, h_, c, a in band]
    k = sculpt(p, P, lo, mat or CL_(), t=t, out=('d', out), paint=paint, w=w, back=True and None)
    if fringe:
        E = P[-1]; g = np.random.default_rng(seed); q = M('rope', GREY, 1, p=16, h=.006)
        for i in range(fringe): c = E[int((i + .5) / fringe * (len(E) - 1))]; l = .10 + .05 * g.uniform(); p.tube([c + A3(0, .02, 0), c + A3(g.uniform(-.015, .015), -l * .5, 0), c + A3(g.uniform(-.03, .03), -l, 0)], [.014, .018, .008], q, 4, caps=False)
    return P
def rolls_(p, y, R_, a, b, seed=0, laps=3.0, front=-.10, lo=(11, 30), mat=None, tilt=.0, amp=.075, fold=.055, fr=(150, 420), t0=-128, t1=132, paint=None, full=.18, w=1., kx=5, ky=5.5, pull=None):
    """cloth wound round the neck: overlapping turns with long creases. R_ = (x, z) of the middle, a, b = half depth and half height"""
    U, V = uvg(fr[0], fr[1] + 1); U, V = U[:, :-1], V[:, :-1]; th = U * 2 * pi; ph = np.radians(t1 + (t0 - t1) * V); c, s = np.cos(ph), np.sin(ph); wander = .55 * np.sin(th + seed) + .30 * np.sin(2 * th + 1.7 * seed) + .8 * (fbm(U * 5, V * 0 + 2, seed, 5, 2) - .5)
    fo_ = folds(U * kx, V * ky + wander * .8, seed + 1, kx)
    for q in pull or ():   # folds that start at a knot and open out
        s_ = np.abs((U - q + .5) % 1 - .5); v_ = (V - .5) / (.16 + 1.5 * s_); g_ = np.exp(-(s_ / .20) ** 1.5); fo_ = fo_ * (1 - .85 * g_) + g_ * .85 * np.clip(np.abs(2 * nz(v_ * 1.7 + 3 + .4 * wander, s_ * 1.3, seed + 31) - 1) * 2, 0, 1) ** .75 - .35 * np.exp(-(s_ / .035) ** 2)
    d = amp * lap(V * laps + wander * .55 + 5, .07) + fold * fo_ + .005 * fbm(U * 40, V * 9, seed + 2, 40, 3); fr_ = (1 + np.cos(th)) / 2; k = 1 + full * fr_ ** 2
    rad_ = (a * k) * c + d * c; hgt = (b * k) * s + d * s; X_ = np.sin(th) * (R_[0] + rad_); Z_ = -np.cos(th) * (R_[1] + rad_); Y_ = y + hgt + front * fr_ ** 1.5 + tilt * np.sin(th) + .02 * np.sin(3 * th + seed)
    return sculpt(p, np.stack([X_, Y_, Z_], -1), lo, mat or CL_(), cc=True, t=.02, back=False, rim=False, out=(0, y, 0), paint=paint, w=w), d

