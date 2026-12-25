"""Sand 9 in HD (9-hd.png): quilted vest with a closed stand-up collar and a covered closing, black long sleeves, long black skirt split in the middle in front and behind. Everything for everyone. One sheet: v09 (free: the strip below y 1520, for shoulder plates, headband and head cloth).
Parts: QuiltVest, NightSleeveR/L, SkirtBand (still top of the skirt), SplitSkirtFront and SplitSkirtBack (each two loose halves, moved by bones: skirt_09.py). Reused: SandHip (v07), BaggyLegR/L (l43), OpenSandalR/L + BareToesR/L (l4), drawn shirt and trousers of 43.
Follows CLOTHING-STANDARD.md, not the drawing, where they differ: no bulky padding, the quilting is paint and .014 of relief."""
from hd import *
S = 'v09'; TOP = 1.02; V = lambda y: (TOP - y) * 64; HEMV = -.44; QH = -.362          # vest: hem, top of its hem band
SEAMS = [.66, .40, .14, -.12]          # quilting rows of the front (the back starts with a yoke)
TS, YJ, YB = -.33, -.62, -2.12; VS = lambda y: (TS - y) * 64; WB = -.545          # skirt: top (under the vest), hinge of the moving panels, hem, lower edge of the waistband
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(TS, .042), (-.44, .056), (-.52, .082), (YJ, .098), (-.82, .108), (-1.0, .124), (-1.4, .172), (YB, .262)]; O_ = lambda y: pk(OQ, y)          # distance of the skirt from the body
OS = OQ[:4] + [(-.82, .120), (-1.0, .150), (-1.4, .225), (YB, .350)]; OT = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(OS, y), O_(y))          # wider at the sides: room for a leg that also goes outwards
WQ = [(YJ, .003), (-.94, .003), (-1.0, .010), (-1.5, .110), (YB, .225)]; W_ = lambda y: pk(WQ, y)          # half the opening in the middle
# ---------------------------------------------------------------- paint
def dash(c, d, q, m):
    """row of stitches where d = 0, along q"""
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def softfold(c, x, y0, y1, d, a):
    q = S01((c.y - VS(y0)) / (VS(y1) - VS(y0))); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / 3.0) ** 2)
def calm(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def paint_vest():
    """across: u = 64 * (t - .5). 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(HEMV); J, c = split('vst', S, [(18, 600), (1010, 600)], 384, H, 5.0, 9001); c.ripple(.10, 9, 6); r = np.random.default_rng(9); fr = (c.x < 192) * 1.
    for m, E in ((fr, [1.04] + SEAMS + [QH]), (1 - fr, [.56] + SEAMS[1:] + [QH])):
        for a, b in zip(E[:-1], E[1:]): f = (c.y - V(a)) / (V(b) - V(a)); c.H += 1.5 * np.sin(np.pi * S01(f)) ** .55 * m
    for i, y in enumerate(SEAMS):
        x0 = -2 if i else 34; x1 = 386 if i else 158; seamline(c, [(x0, V(y)), (x1, V(y))], (1.6,), .55, .8, .42)
        for x in np.arange(x0 + 8, x1 - 4, 17) + r.uniform(-5, 5, len(np.arange(x0 + 8, x1 - 4, 17))): s = r.choice([-1, 1]); crease(c, x, V(y) + s * .6, x + r.uniform(-2, 2), V(y) + s * r.uniform(4, 6.5), .30, 1.5, .05)          # the thread pulls the cloth a little
    q = [(224, V(.60)), (258, V(.575)), (288, V(.50)), (318, V(.575)), (352, V(.60))]; m = c.poly([(222, -4)] + [(222, V(.60))] + q + [(354, V(.60)), (354, -4)], .3); c.layer(m, CLO, 1.1, keep=.6, shadow=.6, sr=2.0); c.hem(m, 1.1, .6); ink(c, q, .5, .45); stitches(c, q, (-1.7,))
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): a = c.poly([(x - d, -4), (x + 3.6 * d, -4), (x + 3.6 * d, H + 9), (x - d, H + 9)], .2); c.layer(a, CLO, .8, keep=.55, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.6 * d, 0), (x + 3.6 * d, H)], .4, .34); stitches(c, [(x + 2.3 * d, 0), (x + 2.3 * d, H)], (0,))          # bound edge beside the arm
    y = V(QH); m = c.rect(-9, y, 393, H + 9); c.layer(m, CLO, 1.0, keep=.4, shadow=.6, sr=1.8); c.hem(m, 1.1, .6); ink(c, [(-2, y), (386, y)], .5, .45); stitches(c, [(-2, y), (386, y)], (1.7,)); calm(c); fine(J, 1.03, .97, celshade=.22, dirt=.015, wear=.35)
    L, c = pnt('collar', S, 1030, 1100, 264, 27, 3.6, 9003, smooth=1.6); c.ripple(.25, 4, 9); c.H += 1.3 * np.sin(np.pi * S01((c.y - 4) / 23)) ** .7; m = c.rect(-3, -3, 280, 4.4); c.layer(m, CLO, .8, keep=.6, shadow=.5); c.hem(m, 1.0, .7); ink(c, [(0, 4.4), (264, 4.4)], .5, .4); stitches(c, [(0, 2.6), (264, 2.6)], (0,)); calm(c); fine(L, 1.05, .96, dirt=.015, wear=.35)
    I, c = pnt('collarin', S, 1030, 1220, 264, 20, 3.0, 9004, smooth=2, col='#b4b0a8'); c.ripple(.4, 3, 7); seamline(c, [(0, 15), (264, 15)], (1.5,), .5); calm(c); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 1030, 1320, 42, 60, 3.0, 9005, smooth=2); c.ripple(.2, 7, 6); stitches(c, [(39.4, 0), (39.4, 60)], (0,)); ink(c, [(37.6, 0), (37.6, 60)], .45, .34); calm(c); fine(T, 1.05, 1.05, dirt=.015)
    Q, c = pnt('plk', S, 1200, 1320, 112, 13, 7.0, 9006, smooth=1.3); c.ripple(.12, 6, 5); [stitches(c, [(0, q), (112, q)], (0,)) for q in (2.1, 10.9)]; calm(c); fine(Q, 1.05, 1.0, twill=.02, celshade=.2, dirt=.015, wear=.35)
def paint_dark():
    """skirt: front strip 0..192, back strip 192..384, middles 96 and 288; sleeves"""
    H = VS(YB); J, c = split('skr', S, [(18, 8), (1010, 8)], 384, H, 5.0, 9011); c.ripple(.22, 9, 6)
    for x, y0, y1, d, a in ((20, -.62, -1.9, -4, 1.6), (52, -.75, -2.0, -4, 1.5), (72, -.60, -1.6, 3, 1.3), (124, -.60, -1.7, -3, 1.3), (142, -.80, -2.0, 4, 1.5), (172, -.62, -1.9, 4, 1.6), (212, -.62, -1.9, -4, 1.6), (246, -.75, -2.0, -4, 1.5), (268, -.6, -1.6, 3, 1.3), (312, -.65, -1.7, -3, 1.3), (334, -.80, -2.0, 4, 1.5), (366, -.62, -1.9, 4, 1.6)): softfold(c, x, y0, y1, d, a)
    for x, y0, d in ((44, -.62, -1), (148, -.62, 1), (236, -.62, -1), (340, -.62, 1)): m = c.poly([(x, VS(y0)), (x + 9 * d, H + 4), (x - 1 * d, H + 4)], .5); c.shade(m, .82)          # the long pleat of the drawing, as one flat shadow
    for q in ((82, -.62, 60, -.80), (110, -.62, 132, -.80), (274, -.62, 252, -.80), (302, -.62, 324, -.80)): crease(c, q[0], VS(q[1]), q[2], VS(q[3]), 1.1, 2.8, .10)
    x = np.minimum(np.abs(c.x - 96), np.abs(c.x - 288)); e = x - np.interp(c.y, [VS(a) for a, _ in WQ], [b * 64 for _, b in WQ]); on_ = sstep(VS(-.90), VS(-1.0), c.y); lo = sstep(VS(WB), VS(WB) + 1, c.y)
    c.D *= 1 - .50 * np.exp(-(e / .55) ** 2) * lo; m = sstep(6.0, 5.6, e) * on_; c.layer(m, CLO, .9, keep=.7, shadow=.55, sr=1.7); c.D *= 1 - .36 * np.exp(-((e - 6.1) / .45) ** 2) * on_; dash(c, e - 4.6, c.y, on_); dash(c, e - 1.8, c.y, lo * (1 - on_))          # seam above, turned edges at the slit
    q = c.x % 192; s = np.minimum(q, 192 - q); dash(c, s - 4.0, c.y, sstep(VS(YJ) + 1, VS(YJ) + 5, c.y))          # outer edges
    h = H - c.y; m = sstep(6.4, 6.0, h); c.layer(m, CLO, 1.0, keep=.6, shadow=.58, sr=1.8); c.D *= 1 - .38 * np.exp(-((h - 6.5) / .45) ** 2); dash(c, h - 5.0, c.x, 1.)
    y = VS(WB); m = c.rect(-9, -9, 393, y); c.layer(m, CLO, 1.2, keep=.25, shadow=.65, sr=1.8); c.hem(m, 1.2, .7); ink(c, [(-2, y), (386, y)], .5, .5); stitches(c, [(-2, y), (386, y)], (-1.7,)); fine(J, 1.05, .95, celshade=.30, dirt=.03, wear=.45)
    A, c = split('slv', S, [(18, 1100), (524, 1100)], 256, 109, 3.7, 9012, 2.2); c.ripple(.28, 8, 6)
    for q in ((20, 14, 42, 30, 1.5), (76, 12, 94, 30, 1.6), (112, 12, 122, 34, 1.5), (134, 14, 152, 32, 1.5), (202, 12, 216, 34, 1.5), (236, 14, 246, 36, 1.5), (14, 58, 44, 50, 1.7), (22, 66, 52, 60, 1.5), (70, 52, 98, 60, 1.6), (84, 64, 116, 57, 1.5), (142, 52, 170, 60, 1.6), (150, 66, 180, 60, 1.4), (204, 52, 232, 60, 1.6), (216, 66, 244, 59, 1.4), (30, 84, 48, 78, 1.0), (104, 86, 122, 80, 1.0), (190, 84, 210, 79, 1.0)): crease(c, *q, 2.5, .12)
    seamline(c, [(160, 0), (160, 109)], (1.6,)); y = 101.5; m = c.rect(-9, y, 270, 125); c.layer(m, CLO, .9, keep=.5, shadow=.6); c.hem(m, 1.1, .7); ink(c, [(-2, y), (258, y)], .5, .5); stitches(c, [(-2, y), (258, y)], (1.6,)); fine(A, 1.05, .95, dirt=.03); lining(S, 1700, 1430, 9013, '#6b6b6e')
# ---------------------------------------------------------------- vest
VP = [(1.02, .122, .120), (.72, .124, .112), (.42, .128, .098), (.05, .108, .092), (-.25, .100, .092), (QH, .100, .096), (HEMV, .108, .104)]
VE = [(1.02, .060), (.85, .080), (-.24, .080), (HEMV, .092)]          # thickness at the corner beside the arm: the edge lies over the sleeve
VD = [(1.02, .052), (.62, .060), (.40, .058), (0, .048), (-.25, .052), (QH, .076), (HEMV, .092)]          # side, inside the arm
def flat_(t, y):
    """the vest without its quilting"""
    t = np.asarray(t, float); q = t % 6; y = float(np.mean(y)); g = lambda A, k=1: float(np.interp(-y, [-a[0] for a in A], [a[k] for a in A])); b = np.sin(np.pi * np.clip(q - 1, 0, 2) / 2).clip(0) ** .5; d = np.sin(np.pi * np.clip(q - 4, 0, 2) / 2).clip(0) ** .5
    return np.where(side6(q), g(VD), np.where(q < 3.5, lerp(g(VE), g(VP, 1), b), lerp(g(VE), g(VP, 2), d)))
def quilt(t, y):
    y = float(np.mean(y)); q = np.asarray(t, float) % 6; E = SEAMS + [QH]; k = 0.
    for a, b in zip(E[:-1], E[1:]): k += np.sin(np.pi * S01((a - y) / (a - b))) ** .7
    top = np.sin(np.pi * S01((.98 - y) / (.98 - SEAMS[0]))) ** .7; return flat_(t, y) + np.where(side6(q), 0, .014 * (k + np.where(q < 3.5, top, 0)))
def quiltvest():
    M = Mesh('QuiltVest', 'Torso'); p = P['vst']; ys = [1.02, .945, .82, .73]
    for a, b in zip(SEAMS, SEAMS[1:] + [QH]): ys += [a, a - (a - b) * .28, a - (a - b) * .72]
    ys += [QH, QH - .012, HEMV + .010, HEMV]; F = [.5, .97, 1.03, 1.22, 1.48, 1.74, 2.0, 2.26, 2.52, 2.78, 2.97, 3.03, 3.5]; gain = lambda y: .75 * float(S01((1.0 - y) / .2))
    for T in (F, [t + 3 for t in F]): sheet(M, p, 1, .5, T, ys, quilt, TOP, None, gain, .040, 3, tuck=(1, 0), uf=lambda t: 64 * (np.asarray(t, float) - .5), med=MED(p))
    X = np.array([.150, .175, .36, .54, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder: one smooth piece from front to back
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(flat_(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat(((X - .15) / .864 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    collar9(M); up = lambda y: .012 + .004 * (y > QH); pl = [HEMV + .003, -.40, QH, -.28, -.12, .02, .14, .28, .40, .54, .66, .80, .92]; r9 = lambda y: lerp(R0, R1, S01((FRONT - y) / (FRONT - .90)) ** .8)
    pts = [on(flat_, 0, y, up(y)) for y in pl] + [(0, y, -(r9(y) + .006)) for y in (1.06, 1.10, 1.15, FRONT + .004)]; strip3(M, 'plk', pts, [(0, 0, -1)] * len(pts), .185, .026, sub=0); return M.finish(52)
R0, R1, FRONT, BACK = .668, .585, 1.190, 1.270          # collar: radius at the top and at the foot, height in front and behind
def collar9(M, n=21, base=.90, th=.040):
    """closed stand-up collar; the covered closing runs on over its seam"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .10, .35, .65, 1.]); cu = np.linspace(1, 263, n); a = np.linspace(-np.pi, np.pi, n); rl = lambda k: c.rel(cu, np.full(n, k * 27)) * .7 - MED(c) * .7; top = BACK - (BACK - FRONT) * ((1 - np.cos(a)) / 2) ** 1.3
    ring_ = lambda k, d, dy=0: np.stack([np.sin(a) * (lerp(R0, R1, k ** .8) - d), lerp(top + dy, base, k), np.cos(a) * (lerp(R0, R1, k ** .8) - d)], 1)
    O = [ring_(k, -rl(k)) for k in q]; I = [ring_(k, th) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], ring_(0, th * .5, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
TL = [.02, .5, .97, 1.03, 1.35, 1.68, 1.97, 2.03, 2.5, 2.97, 3.03, 3.35, 3.7, 3.97]
def nightsleeve(M):
    G = sleeve2(M, P['slv'], [(1.0, .024), (.90, .044), (.60, .054), (.35, .058), (.18, .064), (.05, .060), (-.25, .044), (-.58, .034), (-.61, .042), (-.69, .042), (-.70, .034)], [1.0, .93, .78, .58, .38, .24, .12, 0, -.20, -.42, -.585, -.61, -.70], T=TL, cap=False); r = G[0]; flat(M, [r, r * [.90, 1, .90] + [0, .030, 0], r * [0, 1, 0] + [0, .042, 0]], P['slv'], (0, 1, 0))          # closed to the very middle
# ---------------------------------------------------------------- skirt
uf9 = lambda t: 64 * (np.asarray(t, float) - .5)
def join(M):
    """band and panels meet in one line at y YJ: same points, same normals"""
    k, ks = ((pk(q, YJ - .12) - pk(q, YJ + .06)) / .18 for q in (OQ, OS)); o = O_(YJ) - .012
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004: continue
        if n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + o: q = np.array([0, k, np.sign(v[2])]); M.N[i] = q / np.linalg.norm(q)
        elif n[0] * v[0] > 0 and abs(n[0]) > .5 and abs(v[0]) > 1 + o: q = np.array([np.sign(v[0]), ks, 0]); M.N[i] = q / np.linalg.norm(q)
    return M
def skirtband():
    M = Mesh('SkirtBand', 'Torso'); p = P['skr']; F = np.array([.5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5])
    for b in (0, 3):
        sheet(M, p, 1, .5, F + b, [TS, -.44, -.50, WB + .008, WB - .006, YJ], lambda t, y: 0 * np.asarray(t, float) + O_(y), TS, gain=lambda y: .5 * float(S01((np.mean(y) - YJ) / .06)), tuck=(1, 0), uf=uf9, med=MED(p))
        sheet(M, p, 1, .5, F + b, [YJ + .03, YJ - .02, YJ - .07, YJ - .12], lambda t, y: 0 * np.asarray(t, float) + O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .07, -YJ + .12], [.030, .018, .036, .054])), TS, gain=0, uf=uf9)          # a lip of the same cloth behind the hinge
    return join(M.finish(56))
PY = [YJ, -.71, -.81, -.92, -1.04, -1.20, -1.37, -1.54, -1.73, -1.92, YB]; TH = np.array([.42, .70, .97, 1.03, 1.28, 1.53, 1.78, 2.0])          # rows; columns of one half, from its outer edge (just past the middle of the side) to the slit
def panel9(name, back):
    """front or back of the skirt: two loose halves, each closed all round (outside, thin edge, lining). At the sides the front lies over the back"""
    M = Mesh(name, 'Torso'); p = P['skr']; b = 3 * back
    warp = lambda T, y: np.where(T > 1.031, 1.03 + (T - 1.03) * (2 - W_(y) - 1.03) / .97, T); off = lambda t, y: OT(t, y) - back * (.012 + .040 * float(S01((YJ - np.mean(y)) / .18))) * S01((.80 - np.minimum(np.asarray(t, float) - b, 4 - (np.asarray(t, float) - b))) / .2)
    def uf(t): s = np.asarray(t, float) - b; e = np.minimum(s, 4 - s); u = np.where(e < 1, np.interp(e, [.42, 1], [.4, 32]), 64 * (e - .5)); return 192 * back + np.where(s <= 2, u, 192 - u)
    kw = dict(gain=lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), th=.030, line=len(PY), ends=(1, 1), uf=uf, med=MED(p), lp=P['lin']); sheet(M, p, 1, .5, TH + b, PY, off, TS, lambda T, y: b + warp(T - b, y), **kw)
    sheet(M, p, 1, .5, b + 4 - TH[::-1], PY, off, TS, lambda T, y: b + 4 - warp(4 - (T - b), y), **kw); return join(M.finish(56))
B9 = dict(QuiltVest=(quiltvest, S), **two(S, 'NightSleeve', 'Arm', nightsleeve), SkirtBand=(skirtband, S), SplitSkirtFront=(lambda: panel9('SplitSkirtFront', 0), S), SplitSkirtBack=(lambda: panel9('SplitSkirtBack', 1), S))
if __name__ == '__main__':
    ms = run('sand09', {S: (2048, 2048)}, [paint_vest, paint_dark], B9, [])
    import skirt_09; skirt_09.write(ms, S)