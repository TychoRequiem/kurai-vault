"""HD cloth (KuraiCloth HD 2026-12-24): tools on top of draft.py. More definition with the same triangles:
Split = one painting round the body, stored as islands of 128 units, so they can be larger; twill weave, double stitching, ink lines at seams, crisp fold shadows as in the drawings."""
import draft; from draft import *

class Split(Piece):
    """a wrapped canvas cut into equal parts (torso: right half of the front with the side, left half with the side, back). at = [(x, y)] per part"""
    def __init__(p, s, at, w, h, k, seed, smooth=2.4):
        Piece.__init__(p, s, 0, 0, w, h, k, seed, True, smooth); p.at = [(int(x * SC), int(y * SC)) for x, y in at]; p.sec = w / len(at)
    def done(p, **kw):
        p.S = p.c.blur(p.c.H, p.sm)
        if not PAINT.get(p.set): return p
        c = p.c; tmp = Set('tmp', c.W, c.Hh); tmp.put(c, 0, 0, p.S, pad=0, **kw); Z = ST[p.set]; pd = int(16 * SC); n = len(p.at)
        for i, (x, y) in enumerate(p.at):
            a, b = round(i * c.W / n), round((i + 1) * c.W / n); ix = np.arange(a - pd, b + pd) % c.W; iy = np.clip(np.arange(-6, c.Hh + 6), 0, c.Hh - 1); X0, Y0 = max(0, x - pd), max(0, y - 6)
            for A, B in ((Z.C, tmp.C), (Z.T, tmp.T), (Z.N, tmp.N), (Z.Ro, tmp.Ro), (Z.M, tmp.M)): q = B[iy][:, ix][Y0 - y + 6:, X0 - x + pd:]; q = q[:Z.h - Y0, :Z.w - X0]; A[Y0:Y0 + q.shape[0], X0:X0 + q.shape[1]] = q
        return p
    def uv(p, x, y):
        x = np.asarray(x, float); i = int(np.floor(np.median(x) / p.sec + 1e-6)); j = i % len(p.at); return p.at[j][0] + (x - i * p.sec) * p.c.k, p.at[j][1] + np.asarray(y, float) * p.c.k
def split(n, s, at, w, h, k, seed, smooth=2.4, col=CLO, tint=1):
    p = P[n] = Split(s, at, w, h, k, seed, smooth); base(p.c, col); p.c.layer(np.ones_like(p.c.H), col, 0, tint=tint); return p, p.c

# ---------------------------------------------------------------- paint
def ink(c, pts, w=.5, a=.5, mask=1):
    """thin dark line, as the drawing has at seams and edges"""
    d, _, _ = c.dist(pts); c.D *= 1 - a * np.exp(-(d / w) ** 2) * mask
def thread(c, g, col, a=.75):
    """thread of another colour (not tinted)"""
    m = np.clip(g, 0, 1) * a; c.C = lerp(c.C, rgb(col), m[..., None]); c.T = lerp(c.T, 0., m)
def stitches(c, pts, offs=(1.6,), long=2.6, gap=1.3, h=.38, mask=1, col=None):
    """rows of raised thread beside a line: lighter thread with its own small shadow"""
    d, t, L = c.dist(pts)
    for o in offs:
        q = (t * L / (long + gap)) % 1; f = long / (long + gap) / 2; on_ = sstep(f + .03, f - .05, np.abs(q - .5)) * (t > .002) * (t < .998); g = np.exp(-((d - o) / .34) ** 2) * on_ * mask; r = np.exp(-((d - o) / .85) ** 2) * mask
        c.H += h * g - .20 * r; c.D *= (1 - .20 * r * (1 - g)) * (1 + .26 * g); thread(c, g, col) if col else None
def seamline(c, pts, offs=(1.6, 3.2), w=.6, depth=.9, a=.42):
    """a sewn seam: groove, ink line and its stitching (offs on the side of the seam that lies on top)"""
    c.seam(pts, depth, w, False); ink(c, pts, w * .8, a); stitches(c, pts, offs) if offs else None
def panel(c, pts, th=1.3, offs=(1.5, 3.0), col=None, tint=1, w=.25, shadow=.55):
    """a second layer of cloth (patch, yoke, pocket) with a turned edge"""
    m = c.poly(pts, w); c.layer(m, col or CLO, th, tint=tint, keep=1, shadow=shadow, sr=1.7); c.hem(m, 1.1, .7); q = list(pts) + [pts[0]]; ink(c, q, .45, .38)
    for o in offs: inset(c, m, o)
    return m
def inset(c, m, o, long=2.6, gap=1.3, col=None):
    """stitching that follows the edge of a mask, o units inside"""
    from scipy.ndimage import distance_transform_edt as edt
    d = edt(m > .5) / c.k; g0 = np.gradient(c.blur(d, 1.2)); a = np.arctan2(g0[0], g0[1]); s = np.where(np.abs(np.cos(a)) > np.abs(np.sin(a)), c.y, c.x); q = (s / (long + gap)) % 1; f = long / (long + gap) / 2; g = np.exp(-((d - o) / .34) ** 2) * sstep(f + .03, f - .05, np.abs(q - .5)) * (m > .5); r = np.exp(-((d - o) / .85) ** 2) * (m > .5)
    c.H += .38 * g - .20 * r; c.D *= (1 - .20 * r * (1 - g)) * (1 + .26 * g); thread(c, g, col) if col else None
def gather(c, y, up, n, seed, amp=1.6, x0=0, x1=None):
    """cloth that bunches over a waistband or a cuff"""
    r = np.random.default_rng(seed); x1 = x1 or c.w
    for x in np.linspace(x0, x1, n, endpoint=False) + r.uniform(-3, 3, n): c.fold((x, y), (x + r.uniform(-6, 6), y - up * r.uniform(.5, 1.25)), bend=r.uniform(-.08, .08), w=r.uniform(1.7, 2.9), amp=amp * r.uniform(.5, 1.2), taper=(.48, .04))
def cel(c, a=.26, soft=.07, r=1.5, lo=.16):
    """crisp shadow shapes on the side of a fold that looks away from the light (from above, a little from the left), plus a soft light edge"""
    H = c.blur(c.H, r); gy, gx = np.gradient(H * c.k); s = -(gy * -1.0 + gx * -.45) if False else (gy * -.95 + gx * -.40) * -1; s = c.blur(-s, .35); m = sstep(lo, lo + soft, s); m2 = sstep(lo * 2.1, lo * 2.1 + soft, s); c.D *= (1 - a * m) * (1 - a * .55 * m2); c.D *= 1 + .07 * sstep(lo * .8, lo * 2.2, -s)
def fine(p, a=1.05, b=.92, twill=.030, celshade=.34, dirt=.07, wear=.55, **k):
    """finish: crisp folds, twill that shows from close by, light wear on the ridges"""
    c = p.c
    if celshade: cel(c, celshade)
    c.C = np.clip(c.C * (1 + (.035 * c.noise(9, 14) + .020 * c.noise(3, 4))[..., None]), 0, 1)          # cloth is never one flat colour
    if twill:
        t = np.sin((c.x * round(c.w * .62) / c.w + c.y * .62) * 2 * np.pi); f = np.clip(c.T + getattr(c, 'Cl', 0), 0, 1) * (1 - c.M); c.H += twill * t * f; c.C = np.clip(c.C * (1 + (.030 * t + .022 * c.noise(.35, .9))[..., None] * f[..., None]), 0, 1)
    None if isinstance(p, Split) else k.setdefault('pad', 14)          # wide edge: smaller mips do not pull in the empty part of the sheet
    p.done(weave=.018, dirt=dirt, wear=wear, sun=.16, relief=1.5, shade=lerp(a, b, c.y / c.h), **k)

# ---------------------------------------------------------------- shapes
def open_body(M, p, prof, ys, warp, side=.045, top=1.02, line=2, gain=.85, th=.045, edge=1, mod=None, back=None):
    """back = dict(ys, step=(y, h)): rows of the back alone, h thicker above y (a yoke). As in draft.py, but the left half and the back are strips of their own when the painting is split"""
    if not isinstance(p, Split): return draft.open_body(M, p, prof, ys, warp, side, top, line, gain, th, edge, mod)
    full = surf(prof, side); bs = arm_side(full); md = mod or neckmod(1.0, .985); A = [4 - x for x in RT[:1:-1]] + [3.5, 3.97, 4.0]; A[0] = 2.0001; sheet(M, p, 1, .5, RT, ys, bs, top, warp, gain, th, line, tuck=(1, 0), ends=(0, edge), mod=md)
    sheet(M, p, 1, .5, A, ys, bs, top, warp, gain, th, line, tuck=(1, 0), ends=(edge, 0), mod=md); k = back or {}; sy, sh = k.get('step', (9, 0)); sheet(M, p, 1, .5, [4.0] + BT, k.get('ys', ys), lambda t, y: bs(t, y) + sh * (y > sy), top, warp, gain, th, line, tuck=(1, 0), mod=md); return full

def limb2(M, p, T, ys, off, top, **k):
    """cloth round an arm or leg whose painting lies in two halves (0-2 side and front, 2-4 side and back)"""
    T = np.array(T, float); A = np.r_[T[(T > 0) & (T < 1.999)], 2.0]; B = np.r_[2.0, T[(T > 2.001) & (T < 4)], 4.0, 4.02]; G = [sheet(M, p, .5, .5, t, ys, off, top, **k) for t in (A, B)]; return np.concatenate([G[0], G[1][:, 1:]], 1)
LT2 = [.02, .25, .5, .75, .97, 1.03, 1.2, 1.4, 1.6, 1.8, 1.97, 2.03, 2.3, 2.65, 2.97, 3.03, 3.25, 3.5, 3.75, 3.97]
def capring(M, p, q, v=12, a=2, b=126, m=60):
    """closes a sleeve or trouser leg over the top of the limb, with a painting in halves"""
    legtop(M, p, q)
def sleeve2(M, p, pts, ys, inner=.45, line=2, cap=True, gain=.7, T=None, th=.035, top=1.0):
    G = limb2(M, p, LT2 if T is None else T, ys, limb_off(pts, inner), top, gain=lambda y: gain * float(S01((1.0 - y) / .14)), line=line, th=th)
    if cap: capring(M, p, G[0])
    return G

class Half:
    """painting half way round a limb, mirrored at the middle of the outer and the inner side"""
    def __init__(s, p): s.p, s.w, s.h, s.S, s.c = p, 256, p.h, p.S, p.c
    m = staticmethod(lambda x: np.clip(np.abs((np.asarray(x, float) - 32) % 256 - 128), .3, 127.7))
    def rel(s, x, y): return s.p.rel(s.m(x), y)
    def uv(s, x, y): return s.p.uv(s.m(x), y)
def button(c, x, y, r=2.3, col='#4c443c'):
    d = np.hypot(c.x - x, c.y - y); m = sstep(r + .2, r - .15, d); c.layer(m, col, 1.2, tint=0, shadow=.7, sr=.9); c.H += .5 * np.exp(-((d - r * .8) / .3) ** 2); [c.shade(sstep(.45, .2, np.hypot(c.x - x - a, c.y - y - b)), .4) for a, b in ((.55, .55), (-.55, .55), (.55, -.55), (-.55, -.55))]
def shoe_paint(s, x, y, seed):
    """sandal: closed heel with a patch, strap over the instep, cuff, side of a thick sole with lugs. 256 units wide at 7.6: rows 27, 11, 11"""
    U_, c = pnt('upp', s, x, y, 256, 27, 7.6, seed, True, 1.7); c.ripple(.3, 5, 6); [crease(c, a, 6, a + d, 15, 1.5, 2., .1) for a, d in ((72, 9), (120, -9), (150, 8), (46, -8))]
    yb = 26.6 - 9.6 * np.where((c.x > 64) & (c.x < 128), np.sin(np.pi * np.clip((c.x - 64) / 64, 0, 1)).clip(0) ** .45, 0); d = yb - c.y; e = sstep(4.2, 3.7, d); c.layer(e, CLO, 1.1, shadow=.6, keep=.5); c.hem(e, 1., .7); c.D *= 1 - .45 * np.exp(-((d - 4.2) / .5) ** 2); q = (c.x / 3.9) % 1; g = np.exp(-((d - 2.0) / .34) ** 2) * sstep(.36, .28, np.abs(q - .5)); c.H += .38 * g; c.D *= 1 + .25 * g
    panel(c, [(198, 30), (198, 14), (206, 7), (242, 7), (250, 14), (250, 30)], 1.2, (1.5,)); [seamline(c, p_, (1.5,), .5, .7, .4) for p_ in ([(40, 0), (54, 14), (60, 27)], [(152, 0), (138, 14), (132, 27)])]; fine(U_, 1.04, .88, twill=.012, dirt=.14, rough=.72)
    V, c = pnt('cuf', s, x, y + 236, 256, 11, 7.6, seed + 1, True, 1.2); c.H += 1.5 * np.sin(np.pi * S01(c.y / 11)) ** .6; c.ripple(.35, 2, 9); [stitches(c, [(-2, q), (258, q)], (0,)) for q in (2., 9.)]; m = c.rect(26, -3, 42, 14); c.layer(m, CLO, 1., keep=1, shadow=.6); ink(c, [(42, 0), (42, 11)], .6, .5); ink(c, [(26, 0), (26, 11)], .6, .5); fine(V, 1.05, .95, twill=.012, rough=.72)
    V, c = pnt('sol', s, x, y + 360, 256, 11, 7.6, seed + 2, True, .8, '#8f8f92'); ink(c, [(-2, 4.2), (258, 4.2)], .5, .6); c.seam([(-2, 2.2), (258, 2.2)], .5, .4, False); g = sstep(.20, .15, np.abs((c.x / 9.14) % 1 - .5)) * sstep(6.6, 7.2, c.y); c.H -= 1.6 * g; c.D *= 1 - .72 * g; c.D *= 1 + .12 * np.exp(-((c.y - 5.) / .5) ** 2); clean(V, 1., .85, dirt=.25, rough=.85)
def sandal2(M, up, cuff, sole, trd, top=-.535, cuffh=.155):
    """ankle-high sandal: rolled cuff, cut-out over the toes, thick sole that sticks out in front"""
    fr = lambda t: np.where((t % 4 > 1) & (t % 4 < 2), np.sin(np.pi * np.clip(t % 4 - 1, 0, 1)), 0.); q = (0, .014, cuffh * .5, cuffh - .014, cuffh); sheet(M, cuff, .5, .5, LQ, [top - k for k in q], limb_off([(top, .098), (top - cuffh * .5, .120), (top - cuffh, .104)], .75), top, gain=.7, tuck=(1, 1), kv=11 / (cuffh * 64))
    y0 = top - cuffh * .7; yb = lambda t: -.878 + .150 * fr(t) ** .45; q = np.array([0, .25, .5, .72, .9, 1.]); yf = lambda t, y: y0 + (yb(t) - y0) * (y0 - y) / (y0 + .878)
    def off(t, y): yy = yf(t, y); return rnd(t % 4, .068, .7) + fr(t) ** .42 * np.interp(yy, [-.878, -.79, -.73, -.67, -.60], [.23, .20, .145, .07, 0])
    sheet(M, up, .5, .5, LT, [y0 - k * (y0 + .878) for k in q], off, y0, gain=.7, line=2, yf=yf, th=.04, kv=27 / ((y0 + .878) * 64)); so = lambda t, o: rnd(t, o, .8) + .335 * fr(t) ** .30 * (o > .02); G = []
    for y, o in ((-.862, .080), (-.872, .096), (-.925, .100), (-.934, .086), (-.990, .092), (-1.010, .074)): x, z = outline(LT, .5, .5, so(LT, o)); G.append(np.stack([x, 0 * x + y, z], 1))
    v = np.array([.3, .9, 4.0, 4.6, 10.0, 10.8]); face(M, G, sole.uv(LT * U, 0)[0], sole.uv(0, v)[1], 'c'); soleflat(M, G[-1], trd, -1); e = G[0]; c_ = e.mean(0) * [0, 1, 0]; X, Y = sole.uv(np.stack([LT * U, LT * U]), np.stack([0 * LT + .4, 0 * LT + .7])); face(M, [e, np.repeat(c_[None], len(e), 0)], X, Y, (0, 1, 0))
