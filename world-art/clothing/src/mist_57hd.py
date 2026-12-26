"""Mist 57 in HD (57-hd.png): pale blue-grey top with a loose, wide funnel collar that is folded over, short straight sleeves to the elbow and a hem at the top of the thigh; narrow teal sash with a knot and two short ends at the wearer's left; straight dark trousers to just below the knee. Sheet v57.
Parts: FunnelTop (body to the hinge at y -.62, collar), FunnelTopFront and FunnelTopBack (the lower part, round to the middle of the side, moved by bones: skirt_57.py), FunnelSleeveR/L, KnotSash (belt slot), StraightHip, StraightShortR/L. Striped sleeves and shins and the sandals are shared (mistshared, sandshared).
Body and panels after mist_16hd.py, sleeves and trousers after sand_51hd.py (its shorts without the stripe, a little longer and straighter)."""
from hd import *
from draft import _limb
S, KV = 'v57', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
YJ, HEM = -.62, -1.26          # hinge, hem (top of the thigh)
JT, JS = 1.04, .0; SV = lambda y: (JT - y) * 64          # sleeve: top, end (elbow)
WT, WB, KX = -.10, -.30, -.50          # sash; its knot
HT, RH = -.42, .552; HEML, RISE = -.12, .030; HA = np.radians([8, 20, 34, 50])          # trousers: top, round shell under the hip joint; hem, how much higher it is between the legs
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(-.55, .135), (YJ, .136), (-.95, .162), (HEM, .188)]; O_ = lambda y: pk(OQ, y)          # distance from the body in front and behind, from the hip down
SQ = [(1.0, .052), (.62, .062), (.0, .064), (-.40, .064), (YJ, .072), (HEM, .142)]; SD = lambda y: pk(SQ, y)          # the same at the sides
DP = [(1.02, .146, .124), (.60, .148, .132), (.0, .148, .136), (-.20, .136, .126), (-.36, .138, .132), (YJ, .136, .136)]          # nearly straight: right without the sash too
EQ = [(YJ, .5), (-.74, .5), (HEM, .57)]; E_ = lambda y: pk(EQ, y)          # edge of the small slit along the outline: .5 = middle of the side
inner = lambda t: 1 - sstep(0, .50, np.where(np.asarray(t, float) % 4 < 1, 9., np.maximum(np.maximum(2 - np.asarray(t, float) % 4, np.asarray(t, float) % 4 - 3), 0)))          # 1 between the legs, 0 further out
# ---------------------------------------------------------------- paint
def calm(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def dash(c, d, q, m=1.):
    """row of stitches where d = 0, along q, in the colour of the cloth"""
    g = np.exp(-(d / .36) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def hem_(c, d, q, w=5.4, m=1.):
    """turned hem: d = distance from the edge; a groove with stitches just under it, no band of another tone"""
    c.H += .7 * sstep(w + .3, w - .3, d) * m; c.D *= 1 - .36 * np.exp(-((d - w - .1) / .45) ** 2) * m; dash(c, d - w + 1.5, q, m)
def softfold(c, x, y0, y1, d, a, w=3.6):
    q = S01((c.y - V(y0)) / (V(y1) - V(y0))); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / w) ** 2)
def bow(c, x0, y0, x1, y1, amp, w=4.4):
    """broad soft fold that fades out at both ends (crease() begins with a sharp nick, which shows on pale cloth)"""
    L = np.hypot(x1 - x0, y1 - y0); ax, ay = (x1 - x0) / L, (y1 - y0) / L; s = ((c.x - x0) * ax + (c.y - y0) * ay) / L; d = -(c.x - x0) * ay + (c.y - y0) * ax - .10 * L * np.sin(np.pi * S01(s)); c.H += amp * np.sin(np.pi * S01(s)) ** 1.5 * np.exp(-(d / w) ** 2)
CW, CH = 304, 36
def paint_v57():
    """body, across: u = 64 * (t - .5); 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(HEM); J, c = split('fun', S, [(18, 8), (1004, 8)], 384, H, KV, 57001); c.ripple(.08, 9, 6)
    for q in ((37, V(.34), 62, V(.16), 1.2), (155, V(.36), 130, V(.18), 1.2), (52, V(.66), 82, V(.58), .8), (140, V(.68), 112, V(.59), .8), (229, V(.36), 260, V(.18), 1.2), (347, V(.34), 316, V(.16), 1.2), (258, V(.72), 284, V(.66), .7), (318, V(.72), 292, V(.66), .7)): bow(c, *q[:4], q[4] * 1.1)
    for q in ((36, V(.05), 74, V(-.08), 1.3), (156, V(.02), 116, V(-.08), 1.3), (70, V(.02), 104, V(-.07), .9), (228, V(.04), 268, V(-.08), 1.3), (348, V(.03), 306, V(-.08), 1.3)): bow(c, *q[:4], q[4] * 1.2, 4.0)          # falls over the sash a little
    for x, y0, d, h in ((42, -.34, -3, 1.4), (66, -.36, 2, 1.1), (118, -.36, 2, 1.2), (148, -.34, 4, 1.4), (240, -.34, -4, 1.4), (268, -.36, -1, 1.1), (312, -.36, 2, 1.2), (338, -.34, 4, 1.4), (14, -.40, 2, 1.0), (206, -.40, -2, 1.0)): softfold(c, x, y0, HEM - .25, d, h)
    fr = np.abs(c.x % 192 - 96) / 64; ya = .87 + .17 * S01((fr - .28) / .22) ** 1.5; c.D *= 1 - .36 * sstep(V(ya) + 6.5, V(ya) - 1, c.y) * sstep(.95, .70, fr)          # under the collar
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.2 * d, -2), (x + 2.2 * d, V(.36)), (x - d, V(.28))], .5, .40); stitches(c, [(x + 3.9 * d, -2), (x + 3.9 * d, V(.35))], (0,))          # armhole
    hem_(c, H - c.y, c.x * 382.2 / 384); calm(c); fine(J, 1.04, .97, celshade=.17, dirt=.01, wear=.2)
    h = SV(JS); A, c = split('fsl', S, [(18, 745), (680, 745)], 256, h, KV, 57002, 2.3); c.ripple(.08, 9, 6)
    for q in ((76, 14, 100, 30, 1.4), (138, 17, 158, 34, 1.2), (206, 15, 222, 34, 1.3), (14, 16, 40, 30, 1.2), (238, 20, 250, 38, 1.1)): bow(c, *q[:4], q[4] * 1.1, 4.0)
    for x, y0, d, a in ((14, 30, 4, 1.3), (50, 26, -4, 1.3), (84, 36, 3, 1.4), (114, 28, -4, 1.4), (148, 33, 4, 1.2), (184, 28, -4, 1.3), (216, 33, 4, 1.4), (242, 28, -3, 1.2)): softfold(c, x, JT - (y0 - 10) / 64 - (JT - TOP), JS - .3 - (JT - TOP), d, a, 4.0)
    seamline(c, [(160, 0), (160, h)], (1.6,)); hem_(c, h - c.y, c.x * 257.4 / 256); calm(c); fine(A, 1.04, .97, celshade=.17, dirt=.01, wear=.2)
    # trousers: legs and hips
    h = (1 - HEML) * 64; A, c = split('leg', S, [(18, 1085), (680, 1085)], 256, h, KV, 57003, 2.5); c.ripple(.16, 10, 6); I_ = inner(c.x / 64); e = h - RISE * 64 * I_ - c.y
    for x, y0, y1, d, a in ((96, 6, 66, -2, 1.7), (112, 6, 58, 4, 1.3), (82, 36, 70, -2, 1.2), (212, 6, 62, 4, 1.6), (230, 26, 70, 3, 1.3), (194, 30, 70, -2, 1.2), (18, 18, 70, 3, 1.1), (46, 22, 70, -3, 1.1)): c.fold((x, y0), (x + d, y1), bend=.03, w=3.0, amp=a, taper=(.10, .05))
    for q in ((123, 8, 102, 20, 1.0), (197, 8, 218, 19, .9)): crease(c, *q, 2.5, .10)
    seamline(c, [(32, -2), (32, h)], (1.6,), .5, .7, .4); seamline(c, [(160, -2), (160, h)], (1.6,)); hem_(c, e, c.x * 257.4 / 256, 5.8)
    q = np.maximum(np.maximum(128 - c.x, c.x - 192), 0); w = lerp(.8, 5.6, S01(c.y / h) ** 1.2); c.D *= 1 - .72 * sstep(w + 1.1, w - 1.1, q); c.D *= 1 - .26 * np.exp(-(q / 9.) ** 2)          # deep shade between the legs: two legs, not a skirt
    calm(c, .3); fine(A, 1.05, .95, celshade=.28, dirt=.02, wear=.4)
    h = (HT + 1 + RH * np.sin(HA[-1])) * 64; X, c = pnt('hip', S, 18, 1462, 384, h, 3.6, 57004, True, 2.4); c.ripple(.18, 9, 6)
    for x in (128, 320): seamline(c, [(x, 0), (x, h + 3)], (1.6,), .5, .8, .5); c.D *= 1 - .45 * np.exp(-((c.x - x) / lerp(1.2, 5.0, S01((c.y - 18) / 24))) ** 2) * sstep(14, 40, c.y)
    [crease(c, *q, 1.2, 2.8, .10) for q in ((121, 26, 96, 38), (135, 26, 160, 38), (313, 26, 288, 38), (327, 26, 352, 38))]; calm(c, .3); fine(X, 1.03, .97, celshade=.24, dirt=.02, wear=.4)
    # collar: one ring, u = 0 and 304 in the middle of the front, 152 behind; v = 0 at the fold on top, 36 at the loose edge on the shoulders
    L, c = pnt('collar', S, 18, 1718, CW, CH, 4.2, 57005, True, 1.8); c.ripple(.08, 8, 9); w_ = lambda x, d: (x, d)
    for x0, y0, x1, y1, a in ((14, 12, 70, 23, 1.5), (40, 27, 104, 19, 1.2), (92, 9, 150, 17, 1.3), (128, 27, 196, 22, 1.3), (180, 11, 236, 20, 1.4), (222, 27, 288, 17, 1.4), (258, 9, 296, 12, 1.0)): bow(c, x0, y0, x1, y1, a * 1.3, 2.9)
    hem_(c, CH - c.y, c.x, 4.8); c.D *= 1 - .20 * np.exp(-(c.y / 1.3) ** 2) * 0; seamline(c, [(152, -2), (152, CH + 2)], (1.6,), .45, .6, .34); calm(c); fine(L, 1.07, .96, celshade=.20, dirt=.01, wear=.25)
    I, c = pnt('collarin', S, 18, 1890, CW, 22, 3.0, 57006, True, 2, '#c4c4c6'); c.ripple(.2, 4, 8); calm(c); fine(I, 1.0, .56, twill=0, celshade=.18)
    # sash
    h = (WT - WB) * 64; U_, c = split('sash', S, [(1004, 1890), (18, 1976)], 384, h, 4.2, 57007, 1.6); c.ripple(.10, 3, 11); r = np.random.default_rng(57)
    for x in np.linspace(8, 384, 14, endpoint=False): y = r.uniform(3, h - 3); c.fold((x, y), (x + r.uniform(20, 36), y + r.uniform(-1.4, 1.4)), w=1.4, amp=.7, taper=(.2, .1))
    k = 96 - 64 * KX; [c.fold((k + 5 * d, h * .5 + q), (k + 26 * d, h * .5 + 2.0 * q), w=1.3, amp=1.0, taper=(.3, .05)) for d in (1, -1) for q in (-2, 0, 2)]; e = np.minimum(c.y, h - c.y); dash(c, e - 1.5, c.x, .8); c.D *= 1 - .30 * np.exp(-((c.x - k) / 9.) ** 2)
    calm(c, .3); fine(U_, 1.05, .95, celshade=.26, dirt=.02, wear=.4)
    # right-hand column: tops of sleeves and legs, shoulders, small pieces
    K, c = pnt('top', S, 1348, 745, 76, 76, 4.5, 57008, smooth=2.4); c.ripple(.10, 8, 7); [bow(c, *q[:4], q[4], 4.2) for q in ((8, 20, 34, 30, 1.2), (68, 24, 44, 33, 1.1), (10, 56, 36, 46, 1.1), (66, 58, 42, 47, 1.2))]; calm(c); fine(K, 1.0, 1.0, celshade=.24, dirt=.015, wear=.35)
    T, c = pnt('should', S, 1730, 745, 42, 60, 3.6, 57009, smooth=2); c.ripple(.08, 7, 6); calm(c); fine(T, 1.03, 1.03); lining(S, 1915, 745, 57010, '#7d7f84')
    N, c = pnt('knot', S, 1348, 1130, 34, 34, KV, 57011, smooth=1.7); c.ripple(.12, 6, 5); [crease(c, *q, 1.6, 2.0, .14) for q in ((6, 5, 9, 29), (14, 4, 15, 31), (22, 4, 21, 31), (29, 6, 26, 28))]; calm(c, .3); fine(N, 1.05, .92, celshade=.28, dirt=.02)
    B, c = pnt('bnd', S, 1560, 1130, 32, 11, 7, 57012, smooth=1.3); c.ripple(.10, 8, 3); [c.fold((0, y), (r.uniform(14, 26), y + d), w=1.3, amp=.9, taper=(.3, .05)) for y, d in ((3.6, .5), (7.2, -.4))]; e = np.minimum(np.minimum(c.y, 11 - c.y), 32 - c.x); dash(c, e - 1.3, c.x, sstep(4, 7, c.x)); calm(c, .3); fine(B, 1.04, 1.0, celshade=.24, dirt=.02)
# ---------------------------------------------------------------- top
full = surf(DP, .040); low = lambda y: float(S01((-.30 - np.mean(y)) / .26)); GN = lambda y: .85 * float(S01((np.mean(y) - YJ) / .4))          # no relief at the join: there both edges are straight lines
bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), lerp(full(t, max(np.mean(y), -.6)), O_(y) + 0 * np.asarray(t, float), low(y)))
UF = lambda t: 64 * (np.asarray(t, float) - .5); ST_ = np.array([.5, .74, .97, 1.03, 1.34, 1.68, 2.0, 2.32, 2.66, 2.97, 3.03, 3.26, 3.5])
def join(M):
    """top and panels meet in one line: same points, same normals"""
    k = (O_(YJ - .12) - O_(YJ + .06)) / .18
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) < .004 and n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])]); M.N[i] = q / np.linalg.norm(q)
    return M
def funneltop():
    M = Mesh('FunnelTop', 'Torso'); p = P['fun']
    for b in (0, 1): sheet(M, p, 1, .5, ST_ + 3 * b, [1.02, .945, .80, .60, .38, .16, .02, -.10, -.26, -.42, -.54, YJ], bs, TOP, None, GN, .030, 2, tuck=(1, 0), uf=UF, med=MED(p), lp=P['lin'])
    X0 = .295; X = np.array([X0, X0 + .025, .42, .56, .72, .88, .965, 1.010, 1.024]); H_ = np.array([-.03, 0, .004, .008, .012, .014, .012, .004, -.030]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder: one smooth piece from front to back
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat(((X - X0) / (1.024 - X0) * 41)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    funnel(M)
    for b in (0, 1): sheet(M, p, 1, .5, np.linspace(1.05, 2.95, 9) + 3 * b, [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: 0 * np.asarray(t, float) + O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.030, .016, .034, .050])), TOP, gain=0, uf=UF)          # lip behind the top of each panel: no light through the join
    return join(M.finish(56))
sm = lambda x: (lambda q: q * q * (3 - 2 * q))(np.clip(np.asarray(x, float), 0, 1))
def funnel(M, n=37):
    """wide standing collar, a closed ring, folded over: the outer layer comes down from the fold on top and lies loose on shoulders and chest, with a soft roll. a = angle from the back, + = right. Leans out behind (the head tips back 30 degrees in a sprint); lower in front, chin and mouth free"""
    c, ci = P['collar'], P['collarin']; a = np.linspace(-np.pi, np.pi, n); t = np.degrees(np.abs(a)); fr = sm((t - 70) / 80); bk = sm((80 - t) / 60); cu = (a + np.pi) / 2 / np.pi * CW
    top = 1.455 - .280 * sm((t - 66) / 108) + .012 * np.sin(3 * a + .7); foot = 1.050 - .185 * sm((t - 126) / 46) - .165 * sm((54 - t) / 46)
    hd = .47 + .17 * np.sin(a + 1.0)          # second soft fold, runs slanting round the collar
    def ring_(h, d, dy=0.):
        """h = height, 0 at the loose edge, 1 at the fold; d = how far out"""
        u = np.clip(h, 0, 1); rx = .728 + .060 * u ** 1.5; rz = lerp(.718 + .062 * u, .688 + .060 * u ** 1.5, fr) + bk * .098 * u ** 1.2; o = d + (.040 * np.exp(-((h - hd) / .13) ** 2) if d > .03 else 0.); return np.stack([np.sin(a) * (rx + o), lerp(foot, top, h) + dy, np.cos(a) * (rz + o)], 1)
    hs = np.array([1., .965, .86, .74, .62, .50, .38, .27, .17, .08, .0]); ds = np.array([.046, .070, .076, .062, .050, .052, .068, .092, .114, .120, .100]); vv = (1 - hs) * CH
    rl = lambda v: (c.rel(cu, np.full(n, min(v, CH - .5))) - MED(c)) * .8; O = [ring_(h, d) for h, d in zip(hs, ds)]
    for i, v in enumerate(vv): O[i] = O[i] + np.stack([np.sin(a), 0 * a, np.cos(a)], 1) * (rl(v) * (0 < i))[:, None]
    X = c.uv(cu, 0)[0]; face(M, O, X, c.uv(0, vv)[1], 'c'); I = [ring_(1., .0, -.004), ring_(.80, -.004), ring_(.45, -.022), ring_(.05, -.050), ring_(0., -.055, -.075)]
    face(M, [I[0], ring_(1., .020, .014), O[0]], X, c.uv(0, np.array([3., 1.5, 0]))[1], (0, 1, 0)); Q = np.array(I); m = (Q[:-1, :-1] + Q[1:, 1:]) / 2; face(M, I, ci.uv(cu, 0)[0], ci.uv(0, np.array([1, 5, 11, 18, 21]))[1], -m * [1, 0, 1])
    lp = P['lin']; face(M, [O[-1], ring_(.0, .045, .012), ring_(.04, -.125, .0)], lp.uv(15 + 12 * np.sin(np.linspace(0, 6, n)), 0)[0], lp.uv(0, np.array([4, 14, 25]))[1], (0, -1, 0))          # underside of the roll
PY = [YJ, -.70, -.79, -.89, -1.0, -1.10, -1.19, HEM]
def panel_(name, back):
    """lower part of the top, from the middle of one side to the middle of the other: 12 columns by 7 rows, closed skin with folded edge and darker inside. Bones: skirt_57.py"""
    M = Mesh(name, 'Torso'); p = P['fun']; off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), O_(y))
    def wp(T, y): e = E_(y); T = T - 3 * back; r = lambda q: np.where(q < .97, e + (q - .5) / .47 * (.97 - e), q); return np.where(T < 2, r(T), 4 - r(4 - T)) + 3 * back
    sheet(M, p, 1, .5, ST_ + 3 * back, PY, off, TOP, wp, lambda y: .6 * float(S01((YJ - np.mean(y)) / .35)), .030, 8, ends=(1, 1), uf=UF, med=MED(p), lp=P['lin']); return join(M.finish(56))
def closing(M, T, y, off, k=.045):
    """dark ring between the lining and the limb: from below nobody looks up into it"""
    T = np.array(T, float); o = np.maximum(off(T, y) - k, .012); a, b = outline(T, .5, .5, o), outline(T, .5, .5, 0 * T + .004); R_ = [np.stack([q[0], 0 * T + y + d, q[1]], 1) for q, d in ((a, 0), (b, .02))]; p = P['lin']; face(M, R_, p.uv(15 + 12 * np.sin(np.linspace(0, 6, len(T))), 0)[0], p.uv(0, np.array([6, 24]))[1], (0, -1, 0))
def cap(M, r, h=.030):
    """top of a sleeve or trouser leg: its own piece of cloth at normal scale"""
    q = np.array([r, r * [.92, 1, .92] + [0, h * .75, 0], r * [.5, 1, .5] + [0, h, 0], r * [.002, 1, .002] + [0, h, 0]]); p = P['top']; face(M, q, *p.uv(38 + q[..., 0] * 62, 38 + q[..., 2] * 62), (0, 1, 0))
SLP = [(JT, .056), (.90, .076), (.70, .098), (.48, .126), (.25, .152), (JS + .05, .172), (JS + .012, .174), (JS, .162)]
def funnelsleeve(M): p, off = P['fsl'], limb_off(SLP, .42); G = limb2(M, p, LT2, [JT, .94, .78, .60, .42, .26, .12, JS + .012, JS], off, JT, gain=lambda y: .85 * float(S01((JT - y) / .14)), line=4, lp=P['lin'], th=.036); cap(M, G[0]); closing(M, LT2 + [4.02], .20, off)
# ---------------------------------------------------------------- sash
def knotsash():
    M = Mesh('KnotSash', 'Torso'); Q = [(WT, .012), (WT - .014, .036), ((WT + WB) / 2, .046), (WB + .014, .036), (WB, .012)]; o = lambda t, y: bs(t, y) + pk(Q, y) - .006 * side6(np.asarray(t, float) % 6)
    for b in (0, 1): sheet(M, P['sash'], 1, .5, ST_ + 3 * b, [WT, WT - .014, -.15, -.20, -.25, WB + .014, WB], o, WT, gain=.9, tuck=(1, 1), uf=UF, med=MED(P['sash']))
    z = lambda x, y, u: on(bs, x, y, u)[2]; f = lambda L: [(KX + x, y, z(KX + x, y, u)) for x, y, u in L]
    for L, w in ((((-.035, -.21, .060), (-.055, -.30, .074), (-.095, -.41, .050), (-.125, -.52, .042), (-.140, -.605, .044)), (.10, .155, .190)), (((.030, -.21, .056), (.045, -.29, .066), (.072, -.38, .042), (.092, -.46, .034), (.102, -.525, .036)), (.10, .145, .172))): strip3(M, 'bnd', f(L), [(0, .1, -1)] * 5, w, .024, sub=2, ends=True)
    pillow(M, P['knot'], A3(KX, -.205, z(KX, -.2, .020)), (.190, .215, .115), rot_z(-6), (5, 5), .7, edge=.5); return M.finish(56)
# ---------------------------------------------------------------- trousers
def straighthip():
    """hips that run on under the hip joint as a round shell about the axis of the legs (StripeHip of 51)"""
    M = Mesh('StraightHip', 'Torso'); p = P['hip']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]; an = lambda y: max(0., (-1.0 - y) / RH)
    off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), .040 - .024 * min(1., an(y) / .35), pk([(HT, .032), (-.70, .044), (-1.0, RH - .5)], y))
    def mod(Q, y, t):
        a = an(y)
        if a: Q = Q.copy(); Q[:, 1] = -1.0 - RH * np.sin(a); Q[:, 2] *= np.cos(a)
        return Q
    sheet(M, p, 1, .5, T, [HT, HT - .012, -.56, -.78, -1.0] + [-1.0 - RH * a for a in HA], off, HT, gain=lambda y: .35 * float(S01((y + 1.02) / .25)), tuck=(1, 0), yf=lambda t, y: np.full(len(t), -1.0 - RH * np.sin(an(y)) if y < -1 else y, float), mod=mod)
    x, z = outline(np.array(T), 1, .5, np.full(len(T), .020)); e = np.stack([x, 0 * x - 1.016, z], 1); flat(M, [e, e * [.5, 1, .5], e * [.02, 1, .02]], p, (0, -1, 0)); return M.finish(56)
SHO = [(1.0, .024), (.92, .034), (.80, .044), (.55, .060), (.30, .094), (.05, .142), (HEML + .012, .176), (HEML, .162)]
def straightshort(M):
    p, o_ = P['leg'], limb_off(SHO, .42); off = lambda t, y: o_(t, y) * np.interp(np.asarray(t, float) % 4, [0, 1.40, 1.80, 1.97, 2.0, 2.03, 2.3, 2.97, 3.03, 3.20, 3.60, 4], [1, 1, .68, .28, .32, .8, 1, .9, .36, .68, 1, 1])
    G = limb2(M, p, LT2, [1.0, .92, .76, .56, .38, .20, .06, .02, HEML + .012, HEML], off, 1.0, gain=lambda y: .95 * float(S01((.84 - y) / .22)), line=4, lp=P['lin'], th=.04, yf=lambda t, y: y + RISE * inner(t) * float(S01((.40 - y) / .47))); cap(M, G[0], .042); closing(M, LT2 + [4.02], .05, off)
B57 = dict(FunnelTop=(funneltop, S), FunnelTopFront=(lambda: panel_('FunnelTopFront', 0), S), FunnelTopBack=(lambda: panel_('FunnelTopBack', 1), S), **two(S, 'FunnelSleeve', 'Arm', funnelsleeve), KnotSash=(knotsash, S), StraightHip=(straighthip, S), **two(S, 'StraightShort', 'Leg', straightshort))
if __name__ == '__main__':
    ms = run('mist57', {S: (2048, 2048)}, [paint_v57], B57, [])
    import skirt_57; skirt_57.write(ms, S)
