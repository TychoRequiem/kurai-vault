"""Mist 16 in HD (16-hd.png): sleeveless grey long vest, straight and roomy, high wide standing collar that folds open in front, closed off-centre with three wooden toggles, small slits at the side. Rank vest of Mist (old id flak). Sheet v16 (the lower half is free).
Parts: HighVest (body to the hinge at y -.62, collar, toggles), HighVestFront and HighVestBack (the lower part, round to the middle of the side, moved by bones: skirt_16.py). Everything else is shared (sandshared, mistshared).
Construction after sand_10hd.py and sand_52hd.py. The wearer's left front lies on top."""
from hd import *
from scipy.interpolate import PchipInterpolator
S, KV = 'v16', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
YJ, HEM = -.62, -1.32          # hinge, hem (top third of the thigh)
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(-.55, .135), (YJ, .136), (-.95, .158), (HEM, .184)]; O_ = lambda y: pk(OQ, y)          # distance from the body in front and behind, from the hip down
SQ = [(1.0, .052), (.62, .062), (.0, .062), (-.40, .064), (YJ, .070), (HEM, .122)]; SD = lambda y: pk(SQ, y)          # the same at the sides
DP = [(1.02, .146, .124), (.60, .148, .132), (.0, .142, .130), (-.30, .138, .132), (YJ, .136, .136)]          # straight: no waist
EQ = [(YJ, .5), (-.70, .5), (HEM, .63)]; E_ = lambda y: pk(EQ, y)          # edge of the slit along the outline: .5 = middle of the side, 1 = corner
FX = lambda x: 96 - 64 * np.asarray(x, float); BX = lambda x: 288 + 64 * np.asarray(x, float)          # x on the body -> across the painting, front and back
CX_ = PchipInterpolator([-1.40, HEM, YJ, 0., .55, .72, .82, .90, 1.06], [.405, .40, .39, .38, .365, .33, .27, .19, 0.])          # edge of the upper front, from the collar to the hem
TY = (.62, .16, -.30)          # toggles
# ---------------------------------------------------------------- paint
def calm(c, k=.30):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def dash(c, d, q, m):
    """row of stitches where d = 0, along q, in the colour of the cloth"""
    g = np.exp(-(d / .36) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def turned(c, e, w, q, m=1., st=1.5):
    """turned edge: e = distance from the edge, w = its width, stitches st inside its inner line"""
    k = sstep(w + .2, w - .2, e) * m; c.layer(k, CLO, 1.1, keep=.55, shadow=.62, sr=1.9); c.D *= 1 - .46 * np.exp(-((e - w - .1) / .5) ** 2) * m; dash(c, e - w + st, q, m)
def seam_(c, pts, offs=(1.6,), w=.55, depth=.9, a=.50):
    c.seam(pts, depth, w, False); ink(c, pts, w * .9, a); stitches(c, pts, offs) if offs else None
def line_(c, pts, plus):
    """distance from a line (plus where the mask says so) and the place along it"""
    from scipy.spatial import cKDTree
    A = np.array(pts, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(A, axis=0).T))]; s = np.arange(0, L[-1], .12); d, i = cKDTree(np.stack([np.interp(s, L, A[:, k]) for k in (0, 1)], 1)).query(np.stack([c.x.ravel(), c.y.ravel()], 1), distance_upper_bound=20); d = np.minimum(d, 20).reshape(c.x.shape); return np.where(plus, d, -d), s[np.minimum(i, len(s) - 1)].reshape(c.x.shape)
def cord2d(c, pts, w=.75, col='#343a4a'):
    d, _, _ = c.dist(pts); m = sstep(w + .2, w - .15, np.abs(d)); c.layer(m, col, 1.0, tint=0, shadow=.7, sr=1.0); c.H += .5 * np.clip(1 - (d / w) ** 2, 0, 1)
def softfold(c, x, y0, y1, d, a, w=3.6):
    q = S01((c.y - V(y0)) / (V(y1) - V(y0))); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
CW, CH = 296, 38
def paint_v16():
    """across: u = 64 * (t - .5); 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(HEM); J, c = split('vst', S, [(18, 8), (1004, 8)], 384, H, KV, 16001); c.ripple(.10, 9, 6); y_ = TOP - c.y / 64
    # folds: from the armpits, at the waist beside the arms, long soft ones below
    for q in ((37, V(.20), 58, V(.08), .8), (155, V(.24), 128, V(.09), .9), (36, V(-.24), 56, V(-.10), .9), (155, V(-.24), 126, V(-.08), 1.0), (229, V(.22), 260, V(.08), .8), (347, V(.26), 316, V(.10), .8), (230, V(-.22), 260, V(-.06), .9), (346, V(-.18), 316, V(-.04), .9)): crease(c, *q, 3.6, .11)
    for x, y0, d, h in ((46, -.30, -2, 1.3), (124, -.20, 3, 1.4), (146, -.42, 4, 1.4), (76, -.62, -1, 1.0), (243, -.24, -4, 1.4), (276, -.55, -1, 1.1), (308, -.50, 1, 1.1), (334, -.22, 4, 1.4)): softfold(c, x, y0, HEM - .25, d, h)
    # the upper front with its turned edge
    ys_ = np.linspace(1.03, -1.38, 60); P_ = [(float(FX(CX_(y))), V(y)) for y in ys_]; e, q = line_(c, P_, c.x > FX(CX_(np.clip(y_, -1.4, 1.06)))); f_ = sstep(188, 170, c.x); on_ = sstep(-.25, .25, e) * f_
    c.layer(on_ * sstep(146, 112, c.x), CLO, 1.5, keep=0, shadow=.75, sr=2.6); turned(c, e, 5.6, q, on_); c.D *= 1 - .55 * np.exp(-((e + .35) / .6) ** 2) * f_
    # armholes: turned edge along the corner that runs round it under the arm
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): e = d * (c.x - x) + 26 * S01((V(.56) - c.y) / (V(.56) - V(.08))) ** 2 - .4; turned(c, e, 5.0, c.y, sstep(-3, -1, e) * sstep(V(.04), V(.16), c.y))
    # soft shadow under the collar, side seams, slits with a sewn end, hem
    fr = np.abs(c.x - 96) / 64; ya = .86 + .20 * S01((fr - .30) / .42) ** 1.5; c.D *= 1 - .34 * sstep(V(ya) + 5.5, V(ya) - 1, c.y) * (c.x < 192) * sstep(.86, .70, fr)
    w_ = c.x % 192; w = np.minimum(w_, 192 - w_); e = w - np.interp(c.y, [V(a) for a, _ in EQ], [(b - .5) * 64 for _, b in EQ]); on_ = sstep(V(-.68), V(-.72), c.y)
    seam_(c, [(192, V(.9)), (192, V(-.70))]); seam_(c, [(.2, V(.9)), (.2, V(-.70))], (-1.6,)); turned(c, e, 5.0, c.y, on_); turned(c, H - c.y, 6.0, c.x)
    m = sstep(6.4, 6.0, w) * sstep(1.3, 1.0, np.abs(c.y - V(-.685))); c.layer(m, CLO, .8, keep=1, shadow=.5, sr=1.0)
    # loops of cord and their knots; peg and knot are shapes
    for y in TY:
        v, x = V(y), float(FX(CX_(y))); [cord2d(c, [(x - 3, v + s_ * 1.3), (x + 14, v + s_ * 1.3), (x + 17.5, v)]) for s_ in (1, -1)]; c.D *= 1 - .30 * np.exp(-((c.y - v - 3.2) / 1.6) ** 2) * sstep(x - 11, x - 8, c.x) * sstep(x + 8, x + 4, c.x)
    calm(c); fine(J, 1.05, .97, celshade=.34, dirt=.015, wear=.50)
    # collar, its inside, shoulders, lining, wood, cord
    L, c = pnt('collar', S, 18, 800, CW, CH, 3.9, 16004, smooth=1.6); c.ripple(.18, 6, 9); e = np.minimum(np.minimum(c.y, c.x), CW - c.x)
    for q in ((92, 34, 108, 18, 1.1), (206, 34, 190, 18, 1.1), (44, 33, 58, 20, 1.0), (252, 33, 238, 20, 1.0)): crease(c, *q, 2.6, .10)
    turned(c, e, 5.4, np.where(c.y < np.minimum(c.x, CW - c.x), c.x, c.y)); ink(c, [(-2, CH - 3.4), (CW + 2, CH - 3.4)], .8, .5); calm(c); fine(L, 1.10, .95, celshade=.30, dirt=.015, wear=.5)
    I, c = pnt('collarin', S, 18, 985, CW, 24, 3.2, 16005, smooth=2, col='#b8b6b4'); c.ripple(.4, 3, 7); seam_(c, [(0, 5), (CW, 5)]); calm(c); fine(I, 1.02, .62, twill=0, celshade=.15)
    T, c = pnt('should', S, 1210, 800, 42, 60, 3.6, 16006, smooth=2); c.ripple(.2, 7, 6); turned(c, 41 - c.x, 4.6, c.y); calm(c); fine(T, 1.05, 1.05); lining(S, 1400, 800, 16007, '#7d7b7c')
    W, c = pnt('wod', S, 1640, 800, 7, 18, 8, 16008, smooth=.8, col='#7d6a55', tint=0); c.H += .3 * c.noise(4, .5); c.D *= 1 - .30 * sstep(2.6, 1.4, np.minimum(c.y, 18 - c.y)); [c.seam([(-1, y), (8, y)], .5, .3, False) for y in (3., 15.)]; W.done(rough=.68, dirt=.1)
    K_, c = pnt('knt', S, 1740, 800, 7, 8, 8, 16009, smooth=.8, col='#343a4a', tint=0); K_.done(rough=.8, dirt=.05)
# ---------------------------------------------------------------- shapes
full = surf(DP, .040); low = lambda y: float(S01((-.30 - np.mean(y)) / .26)); GN = lambda y: .85 * float(S01((np.mean(y) - YJ) / .4))          # no relief at the join: there both edges are straight lines
bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), lerp(full(t, max(np.mean(y), -.6)), O_(y) + 0 * np.asarray(t, float), low(y)))
UF = lambda t: 64 * (np.asarray(t, float) - .5); ST_ = np.array([.5, .74, .97, 1.03, 1.34, 1.68, 2.0, 2.32, 2.66, 2.97, 3.03, 3.26, 3.5])
def join(M):
    """vest and panels meet in one line: same points, same normals"""
    k = (O_(YJ - .12) - O_(YJ + .06)) / .18
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) < .004 and n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])]); M.N[i] = q / np.linalg.norm(q)
    return M
def highvest():
    M = Mesh('HighVest', 'Torso'); p = P['vst']
    for b in (0, 1): sheet(M, p, 1, .5, ST_ + 3 * b, [1.02, .945, .82, .62, .40, .18, -.04, -.26, -.44, -.55, YJ], bs, TOP, None, GN, .030, 2, tuck=(1, 0), uf=UF, med=MED(p), lp=P['lin'])
    X0 = .295; X = np.array([X0, X0 + .025, .42, .56, .72, .88, .965, 1.010, 1.024]); H_ = np.array([-.03, 0, .004, .008, .012, .014, .012, .004, -.030]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder: one smooth piece from front to back
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat(((X - X0) / (1.024 - X0) * 41)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    collar16(M)
    for b in (0, 1): sheet(M, p, 1, .5, np.linspace(1.05, 2.95, 9) + 3 * b, [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: 0 * np.asarray(t, float) + O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.030, .016, .034, .050])), TOP, gain=0, uf=UF)          # lip behind the top of each panel: no light through the join
    for y in TY:
        x = float(CX_(y)); z = lambda x_, u: on(bs, x_, y, u)[2]; rod(M, P['wod'], (x + .150, y, z(x + .150, .036)), (x - .120, y, z(x - .120, .038)), .050, 6, None, .16, 2); rod(M, P['knt'], (x - .285, y + .034, z(x - .285, .018)), (x - .285, y - .034, z(x - .285, .018)), .032, 6, None, .35, 2)
    return join(M.finish(56))
sm = lambda x: (lambda q: q * q * (3 - 2 * q))(np.clip(np.asarray(x, float), 0, 1))
def collar16(M, n=31, th=.038):
    """high standing collar, one band: from under the closing (wearer's right) round the neck, over the closing to the wearer's right. a = angle from the back, + = right. Room inside: .73 beside, .70 in front (face mask), leaning back behind (the head tips back 30 degrees in a sprint)"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .07, .30, .62, .90, 1.]); s = np.linspace(-1, 1, n); s = .5 + .25 * (s + np.sin(np.pi / 2 * s)); cu = 2 + s * (CW - 4); up = lambda k: 1 - min(k / .9, 1.)          # 0 at the foot, 1 at the top
    pa = lambda k: np.radians(lerp(-lerp(170., 201., k), lerp(171., 184., k), s))
    def ring_(k, d, dy=0.):
        a = pa(k); t = np.degrees(np.abs(a)); fr = sm((t - 85) / 60); bk = sm((80 - t) / 60); u = up(k); top = 1.49 - .33 * sm((t - 92) / 84) ** 1.25; foot = .990 - .155 * sm((t - 151) / 26)
        rx = .752 + .032 * u; rz = lerp(lerp(.715, .775, u), .670 + .036 * u, fr) + bk * .075 * u ** 1.2; f = .055 * u ** 2 * sm((t - 105) / 40)          # the front corners fold outwards a little
        under = .041 * sm((-np.degrees(a) - 146) / 16); o = d + f + under - (.040 + .055 * fr) * max(0., (k - .9) / .1); return np.stack([np.sin(a) * (rx + o), lerp(top + dy, foot, k), np.cos(a) * (rz + o)], 1)
    rl = lambda k: c.rel(cu, np.full(n, k * CH)) * .7 - MED(c) * .7
    O = [ring_(k, th + rl(k)) for k in q]; I = [ring_(k, 0.) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * CH)[1]); M.grid([O[0], ring_(0, th * .5, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 22)[1], flip=True)
    for i, d in ((0, -1), (-1, 1)): w = pa(.5)[i]; face(M, np.stack([[o[i] for o in O], [r[i] for r in I]], 1), c.uv(np.array([2., 5.]) if i == 0 else np.array([CW - 2., CW - 5.]), 0)[0], c.uv(0, q * CH)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
PY = [YJ, -.70, -.79, -.89, -1.0, -1.11, -1.22, HEM]
def panel_(name, back):
    """lower part of the vest, from the slit on one side to the slit on the other: 12 columns by 7 rows, closed skin with folded edge and darker inside. Bones: skirt_16.py"""
    M = Mesh(name, 'Torso'); p = P['vst']; off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), O_(y))
    def wp(T, y): e = E_(y); T = T - 3 * back; r = lambda q: np.where(q < .97, e + (q - .5) / .47 * (.97 - e), q); return np.where(T < 2, r(T), 4 - r(4 - T)) + 3 * back
    sheet(M, p, 1, .5, ST_ + 3 * back, PY, off, TOP, wp, lambda y: .6 * float(S01((YJ - np.mean(y)) / .35)), .030, 8, ends=(1, 1), uf=UF, med=MED(p), lp=P['lin']); return join(M.finish(56))
B16 = dict(HighVest=(highvest, S), HighVestFront=(lambda: panel_('HighVestFront', 0), S), HighVestBack=(lambda: panel_('HighVestBack', 1), S))
if __name__ == '__main__':
    ms = run('mist16', {S: (2048, 2048)}, [paint_v16], B16, [])
    import skirt_16; skirt_16.write(ms, S)
