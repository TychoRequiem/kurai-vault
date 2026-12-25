"""Clothing from the drafts (clothing-drafts/2026-12-24): shared shapes for outfits 1 to 30. KuraiCloth 2026-12-24.
Clean cloth (little dirt, few but clear folds), real hems with a lining, slits, zips, open-toe sandals with 3D toes.
Limb space in studs, +x = wearer's right, front = -z. Limb outline t: 0-1 right side, 1-2 front, 2-3 left side, 3-4 back (torso 0-1, 1-3, 3-4, 4-6).
Everything for a limb is made for the RIGHT one; mirror() makes the left one."""
from hq6 import *
CLO, D3, BONE = '#e6e6e6', '#bdbdbd', '#e6e7ea'                       # nearly white: the tint is the colour you get
S01 = lambda x: np.clip(x, 0, 1)
LQ = np.array([.02, .2, .5, .8, .97, 1.03, 1.2, 1.4, 1.6, 1.8, 1.97, 2.03, 2.35, 2.65, 2.97, 3.03, 3.25, 3.5, 3.75, 3.97, 4.02])

def pnt(n, s, x, y, w, h, k, seed, wrap=False, smooth=2.0, col=CLO, tint=1):
    p, c = paint(n, s, x, y, w, h, k, seed, wrap, smooth, col); c.layer(np.ones_like(c.H), col, 0, tint=tint); return p, c
def clean(p, a=1.05, b=.90, dirt=.05, wear=.22, weave=.028, **k): p.done(weave=weave, dirt=dirt, wear=wear, sun=.14, relief=1.35, shade=lerp(a, b, p.c.y / p.c.h), **k)
def crease(c, x0, y0, x1, y1, amp=1.7, w=2.2, bend=.16, m=None): c.fold((x0, y0), (x1, y1), bend=bend, w=w, amp=amp, taper=(.12, .04), mask=m)
def hemline(c, y, h=5, col=None):
    """stitched hem along the lower edge"""
    m = c.rect(-9, y, c.w + 9, y + h + 9)
    if col: c.layer(m, col, 1.1, shadow=.5)
    c.hem(m, 1.4, .8); c.seam([(-2, y), (c.w + 2, y)], .55, .45, True, 1.6)

def face(M, P, X, Y, out):
    """grid that always looks towards 'out' (a direction, or 'c' = away from the limb's axis)"""
    P = np.asarray(P, float); a, b, d, e = P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]; n = np.cross(e - a, d - a) + np.cross(d - a, b - a); m = (a + b + d + e) / 4
    o = np.asarray(m * [1, 0, 1] if isinstance(out, str) else out, float); s = (n * o).sum()
    M.grid(P, X, Y, flip=s < 0)
def sheet(M, p, a, b, T, ys, off, top, warp=None, gain=.8, th=.035, line=0, tuck=(0, 0), ends=(0, 0), v0=0., kv=1., ku=1., u0=0., mod=None, yf=None, skip=None, med=None, fold=False, uf=None, lp=None):
    """cloth round a box limb. T columns, ys heights (yf(t, y) bends a row), off(t, y) distance, warp(T, y) moves columns (V-necks, slits).
    line = how many of the lowest rows get an inside; ends = open side edges (first, last) that show the thickness"""
    med = MED(p) if med is None else med; T = np.asarray(T, float); per = 4 * (a + b); G, I, X, Y = [], [], [], []
    for y in ys:
        t = warp(T, y) if warp else T; yy = yf(t, y) if yf else np.full(len(t), y, float); u = (t * U - u0) * ku; u = p.w - np.abs(np.abs(u) - p.w) if fold else u; u = uf(t) if uf else u; v = (top - yy) * U * kv + v0
        o = np.maximum(off(t, y) + (gain(y) if callable(gain) else gain) * (p.rel(u, v) - med), .012); q = lambda o_: (lambda r: np.stack([r[0], yy, r[1]], 1))(outline(t % per, a, b, o_)); g, i = q(o), q(np.maximum(o - th, .006))
        if mod: g, i = mod(g, y, t), mod(i, y, t)
        G.append(g); I.append(i); ux, vy = p.uv(u, v); X.append(ux); Y.append(vy)
    G, I, X, Y = map(np.array, (G, I, X, Y)); face_ = lambda P, x, y, o: face(M, P, x, y, o)
    n = np.cross(G[1, 1] - G[0, 1], G[1, 2] - G[0, 1]); fl = (n @ (G[0, 1] * [1, 0, 1])) < 0
    M.grid(G, X, Y, flip=fl, skip=(lambda j, i: skip((ys[j] + ys[j + 1]) / 2, (T[i] + T[i + 1]) / 2)) if skip else None)
    if tuck[0]: e = G[0]; r = I[0] * [1, 1, 1]; r = e + (outline_in(e, a, b) - e) * .92; r[:, 1] -= .012; face(M, [r, e], X[[0, 0]], np.array([Y[0] + 2, Y[0]]), (0, 1, 0))
    if line and lp: k = len(ys) - max(line, 2); u_ = 15 + 12 * np.sin(np.linspace(0, 6, len(T))); M.grid(I[k:], lp.uv(u_, 0)[0], lp.uv(0, np.linspace(3, 27, len(ys) - k))[1], flip=not fl); face(M, [G[-1], I[-1]], X[[-1, -1]], np.array([Y[-1], Y[-1] - 3 * p.c.k]), (0, -1, 0))
    elif line: k = len(ys) - max(line, 2); M.grid(I[k:], X[k:], Y[k:], flip=not fl); face(M, [G[-1], I[-1]], X[[-1, -1]], np.array([Y[-1], Y[-1] - 3 * p.c.k]), (0, -1, 0))
    elif tuck[1]: e = G[-1]; r = e + (outline_in(e, a, b) - e) * .92; r[:, 1] += .012; face(M, [e, r], X[[-1, -1]], np.array([Y[-1], Y[-1] - 2]), (0, -1, 0))
    for c_, on_ in ((0, ends[0]), (-1, ends[1])):
        if on_: k = max(0, len(ys) - max(line, 2)) if on_ < 0 else 0; o = (G[:, c_] - G[:, 1 if c_ == 0 else -2]).sum(0) * [1, 0, 1]; face(M, np.stack([G[k:, c_], I[k:, c_]], 1), np.stack([X[k:, c_], X[k:, c_] + (3 if c_ == 0 else -3) * p.c.k], 1), Y[k:, [c_, c_]], o)
    return G
def outline_in(e, a, b): return np.stack([np.clip(e[:, 0], -a - .004, a + .004), e[:, 1], np.clip(e[:, 2], -b - .004, b + .004)], 1)
def capend(M, p, r, h=.045, v=20):
    """closes a sleeve over the shoulder"""
    q = [r, r * [.95, 1, .95] + [0, h * .62, 0], r * [.80, 1, .80] + [0, h * .95, 0], r * [.45, 1, .45] + [0, h * 1.1, 0], r * [.02, 1, .02] + [0, h * 1.12, 0]]; flat(M, q, p, (0, 1, 0))
def mirror(M, name, limb):
    """the left one: same piece, other side"""
    Q = Mesh(name, limb); Q.v = [v * [-1, 1, 1] for v in M.v]; Q.uv = M.uv; Q.f = [f[:, ::-1] for f in M.f]; Q.g = M.g; Q.n = M.n; return Q
def pair(name, limb, build, cr=58):
    """R and L entries for the build list"""
    def R_(): M = Mesh(name + 'R', 'Right ' + limb); build(M); return M.finish(cr)
    def L_(): M = Mesh(name + 'R', 'Right ' + limb); build(M); return mirror(M, name + 'L', 'Left ' + limb).finish(cr)
    return R_, L_
def _limb(f, n, l, left, cr): M = Mesh(n, 'Right ' + l); f(M); return (mirror(M, n, 'Left ' + l) if left else M).finish(cr)
def two(s, n, l, f, g=None, cr=58):
    """R and L entries for the build list; g = another shape for the left side"""
    return {n + 'R': (lambda: _limb(f, n + 'R', l, False, cr), s), n + 'L': (lambda: _limb(g or f, n + 'L', l, True, cr), s)}
def capri_paint(n, s, x, y, k, seed, puff=False):
    """trouser leg to just below the knee, 256 x 78"""
    A, c = pnt(n, s, x, y, 256, 78, k, seed, True, 2.6); c.ripple(.35, 10, 5); r = np.random.default_rng(seed)
    for i in range(6): u = i * 42 + r.uniform(-8, 8); w = 58 + r.uniform(-7, 6); crease(c, u, w, u + r.uniform(12, 20), w + r.choice([-1, 1]) * r.uniform(5, 13), 1.25, 2.6, r.uniform(-.08, .08))
    for u, w, d, q in ((120, 8, -26, 14), (124, 14, -20, 24), (196, 8, 26, 12), (194, 16, 18, 22), (88, 30, 10, 18), (224, 34, -10, 16)): crease(c, u, w, u + d, w + q, 1.4, 2.4, .08)
    if puff: [c.fold((u, 77), (u + r.uniform(-4, 4), 77 - r.uniform(9, 17)), w=2.6, amp=1.7, taper=(.45, .1)) for u in np.arange(5, 256, 13) + r.uniform(-3, 3, 20)]
    [c.seam([(u, 0), (u, 78)], .55, .5, True, 1.4) for u in (32, 160)]; hemline(c, 71 if not puff else 74, 6); clean(A, 1.03, .92); return A
def neckband(M, bs, pc, side, x0, y1, x1, wd=.20, up=.0, th=.045):
    """collar band of a wrap top: one end behind the neck (a little past the middle), over the shoulder, down across the front to (x1, y1). side +1 = the wearer's right"""
    f = lambda y: lerp(side * x0, x1, np.clip((.95 - y) / (.95 - y1), 0, 1) ** .96); ys = np.linspace(.88, y1, 8)
    pts = [(-side * .06, 1.04, .625), (side * .20, 1.045, .61), (side * .41, 1.06, .48), (side * .50, 1.075, .18), (side * .50, 1.075, -.12), (side * .475, 1.06, -.36), (side * .435, .985, -.555)] + [on(bs, f(y), y, up) for y in ys]
    nr = [(0, .15, 1), (side * .2, .2, .95), (side * .6, .5, .6), (side * .7, .7, 0), (side * .5, .8, -.2), (side * .3, .75, -.6), (side * .1, .3, -.95)] + [(0, .06, -1)] * len(ys); return strip3(M, pc, pts, nr, [wd * .95, wd, wd], th)
def bag(n, s, x, y, xf, yf, w, h, k, seed, col, dark):
    """leather pouch: body n and flap n + 'f'"""
    B, c = pnt(n, s, x, y, w, h, k, seed, False, 1.8, col, 0); c.H += .8 * np.sin(np.pi * S01(c.x / w)) ** .5; c.ripple(.4, 4, 5); c.seam([(2, 0), (2, h - 2), (w - 2, h - 2), (w - 2, 0)], .55, .42, True, 0); clean(B, 1.02, .9, rough=.66)
    F, c = pnt(n + 'f', s, xf, yf, w + 1, h * .58, k, seed + 1, False, 1.6, col, 0); g = h * .58; e = np.minimum(np.minimum(c.x, w + 1 - c.x), g - c.y); m = sstep(1.8, 1.4, e); c.layer(m, dark, .7, tint=0, shadow=.3); c.hem(m, .8, .5); xm = (w + 1) / 2; q = c.rect(xm - 5.5, g - 8, xm + 5.5, g - 2.2, 1.2); c.layer(q, dark, 1.0, tint=0, shadow=.5); c.hem(q, .9, .5); clean(F, 1.05, 1.0, rough=.66)
def lim(Y, V): Y, V = np.array(Y, float)[::-1], np.array(V, float)[::-1]; return lambda y: float(np.interp(np.mean(y), Y, V))
def limb_off(pts, inner=.5):
    f = lim([q[0] for q in pts], [q[1] for q in pts]); return lambda t, y: rnd(t % 4, f(y), inner)
def sleeve_(M, p, pts, ys, inner=.45, line=2, cap=True, gain=.7, T=None, th=.035, kv=1., yf=None):
    G = sheet(M, p, .5, .5, LT if T is None else T, ys, limb_off(pts, inner), 1.0, gain=lambda y: gain * float(S01((1.0 - y) / .14)), line=line, th=th, kv=kv, yf=yf)
    if cap: capend(M, p, G[0])
def vneck(apex, wide, top=.98, lo=1.03):
    """moves the front columns apart above 'apex': wide = half the opening at 'top'"""
    def w(T, y):
        v = wide * S01((y - apex) / (top - apex)) ** .95; r = (T > lo) & (T <= 2); l = (T > 2) & (T < 4 - lo); return np.where(r, lo + (T - lo) * (2 - v - lo) / (2 - lo), np.where(l, 4 - lo - (4 - lo - T) * (2 - v - lo) / (2 - lo), T))
    return w
def shoulder(M, lift=0., x0=.36, x1=1.045, z=.565): tops(M, x0=x0, x1=x1, lift=lift, z=z)
def neckmod(f=.93, b=.985, x=.42):
    def m(Q, y, t): k = np.abs(Q[:, 0]) < x; Q = Q.copy(); Q[k, 1] = np.minimum(Q[k, 1], np.where(Q[k, 2] < 0, f, b)); return Q
    return m
RT = [.02, .5, .97, 1.03, 1.14, 1.3, 1.48, 1.66, 1.84, 2.0]              # right half of the torso, front edge last
BT = [4.03, 4.22, 4.5, 4.75, 5.0, 5.25, 5.5, 5.78, 5.97, 6.02]
armhole = lambda y, t: False                                              # KuraiCloth4: the side under the arm is closed too; it shows when the arm swings
def arm_side(bs): return lambda t, y: np.where(side6(np.asarray(t, float) % 6) & (np.mean(y) > .42), .016, bs(t, y))          # thin there, so it stays inside the arm
def legtop(M, p, r, v=14):
    """closes a trouser leg over the top of the leg: that comes out from under the coat in a kick, a dash or sitting down"""
    q = [r, r * [.90, 1, .90] + [0, .030, 0], r * [.02, 1, .02] + [0, .042, 0]]; flat(M, q, p, (0, 1, 0))
def flat(M, q, p, d, s=20., at=None):
    """rings of a closed end, painted flat with a quiet bit of the cloth: no fan of stripes"""
    q = np.array(q); u0, v0 = at or (min(p.w * .36, 100), p.h * .5); s = min(s, p.h * .42); u, v = u0 + q[..., 0] * s, v0 + q[..., 2] * s
    if hasattr(p, 'at'): x, y = p.at[0][0] + u * p.c.k, p.at[0][1] + v * p.c.k
    else: x, y = p.uv(u, v)
    face(M, q, x, y, d)
def tread(s, x, y, seed, k=3.8):
    """underside of a shoe, 80 x 104 units, seen flat: rim, zigzag lugs, plain waist in the middle"""
    T, c = pnt('trd', s, x, y, 80, 104, k, seed, False, .8, '#77777b', 0); z = np.abs(((c.x - 1) / 13) % 1 - .5) * 2; b = ((c.y + 5 * z) / 9.5) % 1; g = sstep(.60, .66, b); arch = sstep(5, 8, 12 - np.abs(c.y - 66)); c.H -= 1.8 * g * (1 - arch); c.D *= 1 - .62 * g * (1 - arch); m = np.exp(-((np.abs(c.x - 40) - 27) / .9) ** 2); c.H -= 1.4 * m; c.D *= 1 - .55 * m; [c.seam([(18, q), (62, q)], .8, .6, False) for q in (60, 66, 72)]; T.done(weave=0, dirt=.25, wear=.6, rough=.88, pad=8)
def soleflat(M, e, p, d=-1): face(M, [e, e * [.02, 1, .02]], p.uv((np.stack([e[:, 0], e[:, 0] * .02]) + .625) * 64, 0)[0], p.uv(0, (np.stack([e[:, 2], e[:, 2] * .02]) + 1.0) * 64)[1], (0, d, 0))
def lining(s, x, y, seed, col='#4e4e52'):
    L, c = pnt('lin', s, x, y, 30, 30, 3, seed, False, 2, col); c.ripple(.2, 5, 5); clean(L, 1, 1, dirt=0, pad=10)
def hipshell(name, p, y0=-.50, o=.034, v0=0., ku=None, crease_v=None):
    """the trousers on the hips, closed underneath: belongs to every pair of trousers"""
    M = Mesh(name, 'Torso'); T = [.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]; ku = ku or p.w / 384
    G = sheet(M, p, 1, .5, T, [y0, y0 - .012, (y0 - 1.0) / 2, -1.0, -1.022], lambda t, y: 0 * t + o, y0, gain=lambda y: .5 * float(S01((y + 1.0) / .12)), tuck=(1, 0), ku=ku, v0=v0)
    e = G[-1]; flat(M, [e, e * [.5, 1, .5] - [0, .006, 0], e * [.02, 1, .02] - [0, .008, 0]], p, (0, -1, 0)); return M.finish(56)
def open_body(M, p, prof, ys, warp, side=.045, top=1.02, line=2, gain=.85, th=.045, edge=1, mod=None, back=True):
    """upper body that is open (or zipped) in front: two halves with their own front edge"""
    bs = surf(prof, side); full = bs; bs = arm_side(full); L = [4 - x for x in RT[:1:-1]] + [3.5, 3.97] + BT; md = mod or neckmod(1.0, .985)
    sheet(M, p, 1, .5, RT, ys, bs, top, warp, gain, th, line, tuck=(1, 0), ends=(0, edge), mod=md, skip=armhole); L[0] = 2.0001; sheet(M, p, 1, .5, L, ys, bs, top, warp, gain, th, line, tuck=(1, 0), ends=(edge, 0), mod=md, skip=armhole); return full
def wrapped(M, p, pts, y0, y1, n, inner=.55, gain=1.1, T=None):
    ys = np.linspace(y0, y1, n); sheet(M, p, .5, .5, LQ if T is None else T, ys, limb_off(pts, inner), y0, gain=gain, tuck=(1, 1), med=float(np.percentile(p.S, 25)) / U, fold=p.w < 200)

def stand(M, back, front, r0, r1, half, n=19, base=.93, th=.045):
    """standing collar, open in front; r0 / r1 = (sideways, forward) radius at the foot and at the top. Returns the outer front edge (wearer's right), foot to top"""
    c, ci = P['collar'], P['collarin']; ph = np.radians(np.linspace(-half, half, n)); f = (1 - np.cos(ph)) / 2; top = back - (back - front) * f ** 1.6; cu = np.linspace(2, 198, n); q = np.array([0, .10, .35, .65, 1.])
    ring_ = lambda k, d, dy=0: np.stack([np.sin(ph) * (lerp(r1[0], r0[0], k ** .8) - d), lerp(top + dy, base, k), np.cos(ph) * (lerp(r1[1], r0[1], k ** .8) - d)], 1); rl = lambda k: c.rel(cu, np.full(n, k * 27)) * .7 - MED(c) * .7
    O = [ring_(k, -rl(k)) for k in q]; I = [ring_(k, th) for k in q]; lip = ring_(0, th * .5, .014); X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], lip, I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
    for a, d in ((0, -1), (-1, 1)): t_ = A3(np.cos(ph[a]) * d, 0, -np.sin(ph[a]) * d); face(M, np.stack([[o[a] for o in O], [i[a] for i in I]], 1), c.uv(np.array([2., 5.]) if a == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], t_)
    return np.array([o[-1] for o in O])[::-1]
# ---------------------------------------------------------------- open-toe sandal and toes
def sandal(M, up, cuff, sole, top=-.545, cuffh=.15, bulge=1., cuffo=.10):
    """closed heel, high cuff, cut-out over the toes; the sole sticks out in front"""
    fr = lambda t: np.where((t % 4 > 1) & (t % 4 < 2), np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)), 0.)
    if cuff is not None: q = (0, .012, cuffh * .5, cuffh - .012, cuffh); sheet(M, cuff, .5, .5, LQ, [top - k for k in q], limb_off([(top, cuffo), (top - cuffh, cuffo + .012)], .75), top, gain=.6, tuck=(1, 1))
    y0 = top - cuffh * .7 if cuff is not None else top; yb = lambda t: -.905 + .150 * fr(t) ** .45; q = np.array([0, .25, .5, .72, .9, 1.]); yf = lambda t, y: y0 + (yb(t) - y0) * (y0 - y) / (y0 + .905)
    def off(t, y): yy = yf(t, y); return rnd(t % 4, .068, .7) + fr(t) ** .42 * np.interp(yy, [-.905, -.80, -.74, -.68, -.60], [.23, .20, .145, .07, 0]) * bulge
    sheet(M, up, .5, .5, LT, [y0 - k * (y0 + .905) for k in q], off, y0, gain=.6, line=2, yf=yf, th=.04)
    so = lambda t, o: rnd(t, o, .8) + .335 * fr(t) ** .30 * (o > .02); G = []
    for y, o in ((-.892, .078), (-.900, .092), (-.938, .096), (-.950, .082), (-.992, .088), (-1.006, .070)): x, z = outline(LT, .5, .5, so(LT, o)); G.append(np.stack([x, 0 * x + y, z], 1))
    v = np.array([.3, 1.0, 3.0, 4.0, 6.6, 7.7]); face(M, G, sole.uv(LT * U, 0)[0], sole.uv(0, v)[1], 'c')
    if 'trd' in P: soleflat(M, G[-1], P['trd'])
    for e, d, y in ((G[0], 1, .4), (G[-1], -1, 7.4))[:1 if 'trd' in P else 2]: c_ = e.mean(0) * [0, 1, 0]; X, Y = sole.uv(np.stack([LT * U, LT * U]), np.stack([0 * LT + y, 0 * LT + (y + .3)])); face(M, [e, np.repeat(c_[None], len(e), 0)], X, Y, (0, d, 0))
def toes(M, p):
    x = -.335
    for w, l, r in ((.205, .345, .070), (.140, .355, .060), (.130, .325, .056), (.120, .285, .053), (.112, .235, .050)):
        c_ = x + w / 2; x += w * .97; a = np.linspace(-.5 * np.pi, 1.5 * np.pi, 8); G = []
        for z, k in ((-.44, .92), (-.5 - l * .45, .90), (-.5 - l * .72, 1.03), (-.5 - l * .92, .86), (-.5 - l, .52)): G.append(np.stack([c_ + np.cos(a) * w / 2 * k, -.862 + np.sin(a) * r * k * (1 if z > -.7 else .95), 0 * a + z], 1))
        tip = np.repeat(G[-1].mean(0)[None], 8, 0) - [0, 0, .008]; X, Y = p.uv(np.linspace(1, p.w - 1, 8), np.array([1, 6, 11, 15, 18, 19])); G.append(tip); P_ = np.array(G); m = P_.mean((0, 1)); n = np.cross(P_[1, 3] - P_[0, 3], P_[0, 4] - P_[0, 3]); M.grid(P_, X, Y, flip=np.cross(P_[1, 3] - P_[0, 3], P_[1, 4] - P_[0, 3])[1] < 0)

def bandage(c, n, seed, tilt=1.6, y0=-1.):
    """clear flat turns of bandage, each over the one below it (canvas = half way round, mirrored)"""
    r = np.random.default_rng(seed); st = (c.h - y0 + 1.) / n; ph = c.x / c.w * np.pi; c.H += .10 * c.noise(1.2, 9)
    for i in range(n):
        e = y0 + (i + 1) * st + r.uniform(-.10, .10) * st + tilt * (.5 if i % 2 else -.5) * np.cos(ph + r.uniform(-.5, .5)) + r.uniform(-.3, .3) * np.sin(2 * ph); d = c.y - e; up = np.clip(-d / st, 0, 1)
        c.H += np.where((d <= 0) & (d > -st * 1.15), 1.15 * (1 - up) ** .8, 0) * .9; c.D *= 1 - .52 * np.exp(-((d - .35) / .42) ** 2) - .16 * np.exp(-((d - .9) / 1.1) ** 2) * (d > 0); c.H -= .35 * np.exp(-((d + 1.0) / .25) ** 2)
    [c.fold((x, y), (x + r.uniform(8, 18), y + r.uniform(-2, 2)), w=.9, amp=.35) for x, y in zip(r.uniform(0, c.w, 9), r.uniform(0, c.h, 9))]
def toe_paint(s, x, y, seed):
    """one toe: skin (white, fully tinted with the wearer's own colour) with a nail and the crease of the joint"""
    T, c = pnt('toe', s, x, y, 14, 20, 5, seed, False, 1.6, '#ffffff'); nail = np.exp(-(((c.x - 7) / 3.0) ** 2 + ((c.y - 14.6) / 2.6) ** 2) ** 3); c.H += .5 * nail; c.C = lerp(c.C, rgb('#ffffff'), (.8 * nail)[..., None]); e = np.exp(-(((np.hypot((c.x - 7) / 3.0, (c.y - 14.6) / 2.6)) - 1.05) / .12) ** 2); c.D *= 1 - .13 * e; c.D *= 1 - .16 * np.exp(-((c.y - 8.5) / .5) ** 2) * np.exp(-((c.x - 7) / 4) ** 2); c.D *= 1 - .35 * sstep(5.2, 7, np.abs(c.x - 7)); T.done(weave=0, dirt=0, wear=0, sun=.05, rough=.62)
    import json; json.dump([x - 6, y - 6, 82, 112], open(f'{R}/models/hq_{s}_neutral.json', 'w'))          # small.py takes the warm cast out of this patch: skin colour must stay true
# ---------------------------------------------------------------- drawn shirt and trousers (classic template), under the 3D
def net(c, m, cell=9.0, lw=1.5, col='#8f8f92', a=.95):
    n = max(1, round(c.w / cell)); u, v = c.x * n / c.w + c.y / cell, c.x * n / c.w - c.y / cell; du, dv = np.abs((u % 1) - .5) * cell * .7, np.abs((v % 1) - .5) * cell * .7
    l = np.maximum(sstep(lw * .62, lw * .38, du), sstep(lw * .62, lw * .38, dv)) * m; c.C = lerp(c.C, rgb(col), (m > .02)[..., None] * 1.); c.A = np.maximum(c.A, np.clip(l * a + .30 * m, 0, 1)); return l
def drawn_cloth(name, shirt=None, pants=None):
    """shirt / pants = function(torso canvas, limb canvas); writes templates/game/<name>_shirt.png and _pants.png"""
    for kind, f in (('shirt', shirt), ('pants', pants)):
        if not f: continue
        t, l = Canvas(384, 128, 5, True), Canvas(256, 128, 6, True); f(t, l); T_ = Template()
        for c in (t, l): c.light(relief=.8, wear=0, dirt=0, weave=0, brush=.01)
        im = l.image(); T_.torso(t.image()); T_.limb(im, 'R'); l.mirror(); l.light(relief=.8, wear=0, dirt=0, weave=0, brush=.01); T_.limb(l.image(), 'L')
        k = T_.k; full = np.zeros((64 * k, 64 * k, 4)); full[..., :3] = .80; full[..., 3] = 1; capped = kind == 'pants'
        if capped: T_.put(full, 217, 289, 64, 64); T_.put(full, 308, 289, 64, 64); T_.put(np.concatenate([full, full], 1), 231, 204, 128, 64)          # hip joint: cloth, not skin, when the leg swings
        T_.save(f'{R}/templates/{name}_{kind}.png')
