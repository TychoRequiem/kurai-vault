"""Leaf 6 in HD (6-hd.png): long open coat with cream bands, ribbed shirt with one long sleeve, braided belt, strapped sandals. Sheet c6 (coat, tails, sleeve, belt). Shafts of the sandals and the bandage lie on l5 (leaf_5hd), trousers = Bloom of l5, soles and toes = l4.
Parts: LongCoat, LongTailR/L, CoatHem (short version), RibSleeveR, RibNeck, BraidBelt. Drawn: leaf6_shirt (left arm bare). Arm band and ear piece are accessories."""
from hd import *
S, K6_ = 'c6', 6.2; CREAM = '#c6b99c'
VC = lambda y: (1.02 - y) * 64
OPEN = [(1.02, .36), (.80, .30), (.45, .235), (.0, .22), (-.45, .24), (-1.0, .32), (-1.94, .60)]          # half the opening, height on the torso (legs: y - 2)
SKO = [(1.02, .080), (.62, .122), (.15, .128), (-.25, .112), (-.42, .094), (-.52, .094), (-.75, .134), (-1.0, .172), (-1.94, .290)]
pick = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q])); W_ = lambda y: pick(OPEN, y); O_ = lambda y: pick(SKO, y)
def braid(c, col=None):
    """plait: strands that cross over each other, lying along x"""
    h = c.h; q = c.x / (h * .80); v = (c.y / h - .5) * 2
    for s in (1, -1):
        f = (q + (.5 if s < 0 else 0) + v * s * .42) % 1; m = sstep(.05, -.05, -v * s - .06) if s > 0 else sstep(.05, -.05, v - .06); top = np.sin(np.pi * f) ** .6; c.H += 1.5 * top * m; e = np.minimum(f, 1 - f); c.D *= 1 - .62 * np.exp(-(e / .075) ** 2) * m; c.H += .16 * np.sin(2 * np.pi * (f * 4)) * m; c.D *= 1 + .08 * np.sin(2 * np.pi * f * 4) * m
    c.H += 1.5 * np.sqrt(np.clip(1 - v ** 2, 0, 1)); c.D *= 1 - .5 * sstep(.72, 1., np.abs(v))
def paint_c6():
    J, c = split('coat', S, [(18, 8), (700, 8), (1382, 8)], 384, 191, 5.1, 6101)          # body and tails in one painting: no step at the hip
    c.ripple(.38, 9, 6); yb = VC(-.47)
    for x, d in ((64, 1), (192, -1)): crease(c, x + 3 * d, 40, x + 22 * d, 60, 2.0, 2.4, .12 * d); crease(c, x + 3 * d, 52, x + 16 * d, 78, 1.6, 2.3, .14 * d); crease(c, x + 8 * d, yb - 3, x + 26 * d, 78, 1.8, 2.3, .1 * d); crease(c, x + 26 * d, yb - 2, x + 34 * d, 82, 1.4, 2.0)
    for x, d in ((256, 1), (384, -1)): crease(c, x + 4 * d, 44, x + 30 * d, 60, 2.0, 2.5, .12 * d); crease(c, x + 4 * d, 58, x + 20 * d, 80, 1.6, 2.3, .1 * d); crease(c, x + 14 * d, yb - 3, x + 40 * d, 82, 1.7, 2.3, .08 * d)
    r = np.random.default_rng(6)          # the belt pulls the cloth in: small gathers above, long folds below
    for x in np.linspace(6, 384, 27, endpoint=False) + r.uniform(-4, 4, 27): c.fold((x, yb - 1), (x + r.uniform(-4, 4), yb - r.uniform(7, 15)), w=2.0, amp=1.0 * r.uniform(.5, 1.2), taper=(.45, .05)); c.fold((x + 5, yb + 5), (x + 5 + r.uniform(-4, 4), yb + r.uniform(16, 34)), w=2.2, amp=1.1 * r.uniform(.5, 1.2), taper=(.40, .05))
    for x, y0, y1, d, a in ((18, 14, 88, -4, 1.7), (44, 24, 92, 3, 1.5), (62, 10, 90, 2, 1.7), (84, 20, 92, 6, 1.8), (102, 34, 90, 8, 1.4), (154, 34, 90, -8, 1.4), (172, 20, 92, -6, 1.8), (194, 10, 90, -2, 1.7), (212, 24, 92, -3, 1.5), (238, 14, 88, 4, 1.7), (262, 12, 90, 2, 1.8), (284, 26, 92, -4, 1.5), (304, 16, 90, -3, 1.8), (338, 16, 90, 3, 1.8), (356, 26, 92, 4, 1.5), (378, 12, 90, -2, 1.8)): c.fold((x, yb + y0), (x + d, yb + y1), bend=.03, w=2.7, amp=a, taper=(.10, .12))          # from the belt to the hem
    c.D *= 1 - .30 * np.exp(-((c.y - yb - 6) / 5) ** 2)
    yk = VC(.62); m = c.rect(253, -4, 387, yk); c.layer(m, CLO, 1.1, keep=1, shadow=.7, sr=2.1); c.hem(m, 1.1, .6); ink(c, [(254, yk), (386, yk)], .6, .5); stitches(c, [(254, yk), (386, yk)], (-1.8,)); seamline(c, [(320, yk), (320, 191)], (1.6,), .5, .8, .45)
    for x in (32, 224): seamline(c, [(x, 0), (x, 191)], (1.6,))
    fine(J, 1.05, .93)
    R_, c = pnt('rib', S, 18, 1010, 128, 119, 5.6, 6103, smooth=2.2); c.ripple(.3, 9, 6)
    for x, y, x1, y1, a in ((20, 14, 44, 30, 1.6), (70, 20, 96, 34, 1.6), (30, 50, 62, 58, 1.4), (66, 60, 100, 52, 1.4), (24, 66, 58, 70, 1.6), (74, 74, 104, 68, 1.5), (40, 92, 70, 98, 1.2), (84, 100, 108, 94, 1.1)): crease(c, x, y, x1, y1, a, 2.6, .12)
    q = (c.x / 4.27) % 1; g = np.exp(-((q - .5) / .16) ** 2); c.H -= .55 * g; c.D *= 1 - .30 * g; y = 108.5; m = c.rect(-9, y, 140, 125); c.layer(m, CLO, 1.0, keep=.8, shadow=.7, sr=1.9); c.hem(m, 1.1, .7); ink(c, [(-2, y), (130, y)], .5, .5); fine(R_, 1.05, .94, twill=0)
    N, c = pnt('nek', S, 1040, 1200, 128, 16, 3.3, 6104, smooth=1.6); q = (c.x / 4.27) % 1; g = np.exp(-((q - .5) / .18) ** 2); c.H -= .5 * g; c.D *= 1 - .28 * g; c.H += 1.2 * np.sin(np.pi * S01(c.y / 16)) ** .6; fine(N, 1.05, .85, twill=0)
    G, c = pnt('bnd', S, 760, 1010, 120, 11, 6.6, 6105, smooth=1.2, col=CREAM, tint=0); c.ripple(.35, 2, 7); c.H += 1.0 * np.sin(np.pi * S01(c.y / 11)) ** .5; stitches(c, [(0, 2), (120, 2)], (0,)); stitches(c, [(0, 9), (120, 9)], (0,)); fine(G, 1.04, .98, twill=.03, wear=.4)
    B_, c = pnt('brd', S, 760, 1100, 96, 11, 7, 6106, smooth=1.1); braid(c); fine(B_, 1.08, .92, twill=0, celshade=0, wear=.5)
    D, c = pnt('should', S, 764, 1200, 42, 60, 6.0, 6107, smooth=2); c.ripple(.3, 7, 6); fine(D, 1.05, 1.05); lining(S, 1220, 1290, 6108, '#5a5a5e')
    Q, c = pnt('knt', S, 1040, 1290, 30, 30, 5, 6109, smooth=1.6); c.H += 2.0 * np.sin(np.pi * S01(c.x / 30)) + 1.0 * np.sin(np.pi * S01(c.y / 30))
    for y in (4, 13, 22): d = (c.y - y - 8 * np.sin(np.pi * c.x / 30)); c.D *= 1 - .55 * np.exp(-(d / .9) ** 2); c.H -= .9 * np.exp(-(d / 1.) ** 2)
    fine(Q, 1.06, .92, twill=0, celshade=0)
def longcoat():
    M = Mesh('LongCoat', 'Torso'); p = P['coat']; ys = [1.02, .90, .75, .60, .42, .20, .0, -.20, -.34, -.42, -.52, -.62, -.76, -.88, -1.0]; prof = [(y, o, o * (.92 if y > -.3 else 1)) for y, o in SKO[:-1]]
    def warp(T, y): v = W_(y); r = (T > 1.03) & (T <= 2); l = (T > 2) & (T < 2.97); return np.where(r, 1.03 + (T - 1.03) * (2 - v - 1.03) / .97, np.where(l, 2.97 - (2.97 - T) * (2.97 - 2 - v) / .97, T))
    full = surf(prof, .045); low = lambda y: S01((-.45 - y) / .3); bs = lambda t, y: lerp(full(t, y), O_(y) + 0 * np.asarray(t, float), low(np.mean(y))); arm = arm_side(bs); md = neckmod(1.0, .985); A = [4 - x for x in RT[:1:-1]] + [3.5, 3.97, 4.0]; A[0] = 2.0001; kw = dict(top=1.02, gain=lambda y: .85 * float(1 - .5 * low(y)), th=.040, line=3)
    sheet(M, p, 1, .5, RT, ys, arm, warp=warp, tuck=(1, 0), ends=(0, 1), mod=md, **kw); sheet(M, p, 1, .5, A, ys, arm, warp=warp, tuck=(1, 0), ends=(1, 0), mod=md, **kw)
    yk = .62; sheet(M, p, 1, .5, [4.0] + BT, [1.02, .90, .75, yk + .012, yk - .012] + ys[4:], lambda t, y: arm(t, y) + .024 * (y > yk), tuck=(1, 0), mod=md, **kw); tops(M, x0=.36, x1=1.03, lift=0, z=.566)
    for s in (1, -1):
        f = [.90, .72, .55, .36, .16, -.06, -.28, -.42, -.52, -.64, -.82, -1.0]; at = lambda y: (s * (W_(y) + .070), y, -(.5 + float(bs(np.array([2 - s * (W_(y) + .07)]), y)[0]) + .008))
        pts = [(-s * .01, 1.02, .600), (s * .22, 1.03, .595), (s * .39, 1.055, .47), (s * .455, 1.075, .18), (s * .455, 1.078, -.12), (s * .445, 1.078, -.40), (s * .435, 1.070, -.530), (s * .425, 1.010, -.592)] + [at(y) for y in f]; nr = [(0, .15, 1), (s * .15, .2, .95), (s * .5, .5, .6), (s * .5, .85, 0), (s * .4, .85, -.1), (s * .2, .95, -.2), (0, .72, -.7), (0, .2, -1)] + [(0, 0, -1)] * len(f); strip3(M, 'bnd', pts, nr, [.17, .165, .16, .16, .16], .036, sub=0, rep=116)
        q = [on(full, s * .93, y, .010) for y in (.20, .45, .70, .90)] + [(s * .94, 1.020, -.592), (s * .945, 1.072, -.530), (s * .945, 1.074, 0), (s * .945, 1.072, .530), (s * .94, 1.020, .592)] + [on(full, s * .93, y, u, back=True) for y, u in ((.90, .034), (.70, .034), (.61, .034), (.57, .012), (.45, .012), (.20, .012))]; strip3(M, 'bnd', q, [(0, 0, -1)] * 4 + [(0, .2, -1), (0, .75, -.7), (0, 1, 0), (0, .75, .7), (0, .2, 1)] + [(0, 0, 1)] * 6, .125, .030, sub=0, rep=116)
    return M.finish(54)
def coatlining():
    M = Mesh('CoatLining', 'Torso')          # a dark layer that stays with the hips: closes the view when a leg swings; only with the long version
    T2 = [2.42, 2.62, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.03, 6.5, 6.97, 7.03, 7.35, 7.58]; sheet(M, P['lin'], 1, .5, T2, [-.94, -1.12, -1.30], lambda t, y: 0 * t + O_(y) - .060, -.94, gain=0, uf=lambda t: 15 + 12 * np.sin(np.asarray(t) * 2), kv=.8); return M.finish(54)
HEMY = .07
def tail_(M, left=False):
    """half of the skirt: from the middle of the back round the outside to the opening in front; moves with its own leg, so no leg can come through"""
    te = lambda y: 2 - W_(y - 2); T = np.array([-.9999, -.72, -.45, -.22, -.03, .03, .25, .5, .75, .97, 1.03, 1.26, 1.5]); off = lambda t, y: 0 * np.asarray(t, float) + (O_(y - 2) if y <= 1.0 else .05)
    def warp(T_, y): e = te(y); return np.where(T_ > 1.04, 1.03 + (T_ - 1.03) * (e - 1.03) / .47, T_)
    ys = [1.035, 1.0, .86, .70, .54, .38, .24, .14, HEMY]; uf = (lambda t: 256 - np.asarray(t, float) * 64) if left else (lambda t: np.asarray(t, float) * 64 + (384 if np.min(t) < 0 else 0)); p = P['coat']; k = int((T < 0).sum()); gn = lambda y: .425 + .25 * float(S01((1.0 - y) / .5))
    for T_, wp, en in ((T[:k + 1], None, (1, 0)), (T[k:], warp, (0, 1))): sheet(M, p, .5, .5, T_, ys, off, 1.0, wp, gn, .034, 9, lp=P['lin'], ends=en, uf=uf, v0=129.28, med=MED(p))          # reads the painting of the body at the same place
    b = P['bnd']; h = [HEMY + .150, HEMY + .142, HEMY + .010, HEMY - .012]; m = lambda t: 1 + np.abs(((np.asarray(t, float) + 1) * 64 / 118 + 1) % 2 - 1) * 118; sheet(M, b, .5, .5, T, h, lambda t, y: 0 * np.asarray(t, float) + O_(y - 2) + .022, h[0], warp, .5, .045, 2, uf=m, kv=11 / (.162 * 64), tuck=(1, 0), ends=(1, 1))
    y_ = [.99, .84, .68, .52, .36, .22, .13, HEMY]; strip3(M, 'bnd', [(W_(y - 2) + .070 - .5, max(y, HEMY + .012), -(.5 + O_(y - 2) + .008)) for y in y_], [(0, 0, -1)] * 8, [.16, .16, .16, .16, .16, .16, .15, .13], .036, sub=0, rep=116)
def coathem():
    """cream edge of the short version"""
    M = Mesh('CoatHem', 'Torso'); b = P['bnd']; T = np.array([2.35, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.03, 6.5, 6.97, 7.03, 7.35, 7.65]); h = [-.865, -.873, -1.005, -1.025]
    wp = lambda T_, y: np.where(T_ < 2.4, 2 + W_(y), np.where(T_ > 7.6, 8 - W_(y), T_)); m = lambda t: 1 + np.abs((np.asarray(t, float) * 64 / 118 + 1) % 2 - 1) * 118; sheet(M, b, 1, .5, T, h, lambda t, y: 0 * np.asarray(t, float) + O_(y) + .026, h[0], wp, .5, .05, 2, uf=m, kv=11 / (.16 * 64), tuck=(1, 0), ends=(1, 1)); return M.finish(56)
def ribsleeve(M):
    q = Half(P['rib']); off = limb_off([(1.0, .024), (.88, .044), (.50, .050), (.10, .054), (-.30, .046), (-.64, .044), (-.690, .042), (-.700, .062), (-.80, .064), (-.84, .056)], .55); G = sheet(M, q, .5, .5, LQ, [1.0, .92, .78, .62, .46, .28, .12, -.04, -.22, -.40, -.56, -.690, -.700, -.80, -.84], off, 1.0, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=2, th=.03); capring(M, P['should'], G[0])
def ribneck():
    M = Mesh('RibNeck', 'Torso'); p = P['nek']; n = 21; a = np.linspace(0, 2 * np.pi, n); u = 1 + np.abs((np.linspace(0, 4, n) + 1) % 2 - 1) * 126; ring_ = lambda y, rx, rz: np.stack([np.sin(a) * rx, 0 * a + y, np.cos(a) * rz], 1)
    G = [ring_(1.075, .465, .435), ring_(1.095, .490, .460), ring_(1.085, .515, .485), ring_(1.0, .520, .490), ring_(.955, .515, .485)]; X = p.uv(u, 0)[0]; face(M, G[1:], X, p.uv(0, np.array([1., 3, 11, 15.5]))[1], 'c'); face(M, G[:2], X, p.uv(0, np.array([4., 1]))[1], (0, 1, 0)); return M.finish(60)
def braidbelt():
    M = Mesh('BraidBelt', 'Torso'); p = P['brd']; T = [.02, .5, .97, 1.03, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]; m = lambda t: 1 + np.abs((np.asarray(t, float) * 64 / 94 + 1) % 2 - 1) * 94
    for y0, o in ((-.400, .104), (-.508, .108)):
        h = .118; q = np.array([0, .08, .30, .70, .92, 1.]); f = lambda t, y, y0=y0, o=o: rnd3(t) * .012 + o + .030 + .034 * np.sqrt(max(0., 1 - ((y0 - np.mean(y)) / h * 2 - 1) ** 2)); sheet(M, p, 1, .5, T, [y0 - h * k for k in q], f, y0, gain=.5, uf=m, kv=11 / (h * 64), tuck=(1, 1))
    z = -.5 - .125; pillow(M, P['knt'], A3(.0, -.515, z), (.27, .27, .15), np.eye(3), (5, 5), 1.); pillow(M, P['knt'], A3(.0, -.515, z - .03), (.13, .30, .15), rot_z(4), (4, 5), .8)
    for x, l, a in ((.115, .40, .05), (-.125, .44, -.06)): rope_end(M, p, [(x * .7, -.60, z - .05), (x, -.72, z - .085), (x + a * .6, -.60 - l * .6, z - .095), (x + a, -.60 - l, z - .10)], .058)
    return M.finish(58)
rnd3 = lambda t: np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2)
def rope_end(M, p, pts, r):
    """hanging plait with a wrapped, frayed end"""
    pts = np.array(pts, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; s = np.linspace(0, L[-1], 6); q = np.stack([np.interp(s, L, pts[:, i]) for i in range(3)], 1); q = np.vstack([q, q[-1] + [0, -.012, 0]]); R_ = np.array([r, r, r, r, r * 1.02, r * 1.22, .004]); a = np.linspace(0, 2 * np.pi, 8); G = np.array([c + np.stack([np.cos(a) * k * 1.12, 0 * a, np.sin(a) * k * .8], 1) for c, k in zip(q, R_)])
    u = 2 + np.r_[s, s[-1] + .02] * 64; v = 5.5 + 5.2 * np.cos(a); X, Y = np.meshgrid(u, v, indexing='ij'); x, y = p.uv(X, Y); n = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); M.grid(G, x, y, flip=n @ (G[0, 0] - q[0]) < 0)
B6 = dict(LongCoat=(longcoat, S), **two(S, 'LongTail', 'Leg', tail_, lambda M: tail_(M, True)), CoatHem=(coathem, S), CoatLining=(coatlining, S), RibSleeveR=two(S, 'RibSleeve', 'Arm', ribsleeve)['RibSleeveR'], RibNeck=(ribneck, S), BraidBelt=(braidbelt, S))
def ribbed(c, m):
    q = (c.x / 4.27) % 1; g = np.exp(-((q - .5) / .18) ** 2) * m; c.H -= .5 * g; c.D *= 1 - .28 * g
def drawn6():
    """navy ribbed shirt with a high neck: long sleeve on the right arm, the left arm bare"""
    t, l, e = Canvas(384, 128, 5, True), Canvas(256, 128, 6, True), Canvas(256, 128, 6, True); T_ = Template(); m = t.rect(-9, -9, 400, 124); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m); ribbed(t, m)
    for q in ((68, 44, 92, 60, 1.6, 2.4), (188, 44, 164, 60, 1.6, 2.4), (76, 84, 104, 76, 1.4, 2.3), (180, 82, 152, 90, 1.4, 2.3), (100, 36, 128, 40, 1.2, 2.3), (156, 36, 128, 40, 1.2, 2.3)): crease(t, *q)
    m = l.rect(-9, -9, 270, 118); l.layer(m, '#e2e2e2', 0); ribbed(l, m)
    for c in (t, l, e): c.light(relief=.8, wear=0, dirt=0, weave=0, brush=.01)
    T_.torso(t.image()); T_.limb(l.image(), 'R'); T_.limb(e.image(), 'L'); T_.save(f'{R}/templates/leaf6_shirt.png')
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn6()
    run('leaf6hd', {S: (2048, 2048)}, [paint_c6], B6, [])
