"""Mist 15 in HD (15-hd.png): sleeveless charcoal tunic with a low standing collar, closed on a long diagonal from the neck to the wearer's right side, two small wooden toggles at the waist, waisted, split at both sides, short hem (top third of the thigh). Everything for everyone. Sheet v15 (the lower half is free for the accessories).
Parts: DiagTunic (body to the hinge at y -.62, collar, toggles), DiagTunicFront and DiagTunicBack (whole short panels, moved by bones: skirt_15.py, 3 rows). Shared: striped sleeve, mottled trousers, dark shin piece, sandal with ankle cuff (mistshared).
Construction after sand_52hd.py: body and panels read ONE painting in two strips (front, back). The panels run a little round the corner, so the slit is a narrow V at the side."""
from hd import *
from scipy.interpolate import PchipInterpolator
from sand_52hd import calm, softfold, dash, turned, seam_, line_, wedge
from sand_07hd import collar7
S, K5 = 'v15', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
YB = -1.48; SLIT = -.44; YJ = -.62          # hem, top of the slits, hinge of the moving panels
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(-.42, .078), (-.55, .106), (YJ, .120), (-1.0, .172), (YB, .258)]; O_ = lambda y: pk(OQ, y)          # distance from the body in front and behind, from the hip down: it flares
DP = [(1.02, .118, .118), (.72, .138, .126), (.42, .166, .138), (.22, .138, .114), (.04, .066, .058), (-.08, .038, .036), (-.20, .036, .036), (-.32, .052, .052), (-.45, .082, .082), (-.60, .116, .116)]          # full at the chest, close at the waist
SQ = [(1.0, .046), (.62, .054), (.40, .054), (.04, .034), (-.16, .030), (-.42, .044), (YJ, .062), (-1.0, .098), (YB, .165)]; SD = lambda y: pk(SQ, y)          # the sides, beside the arms
EQ = [(SLIT, .50), (-.50, .63), (-.56, .73), (YJ, .80), (-1.0, .86), (YB, .905)]; E_ = lambda y: pk(EQ, y)          # edge of the slit along the outline: .5 = middle of the side, 1 = corner
APEX, WIDE = .87, .142; NK = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (.98 - APEX)) ** .95          # neck opening, under the collar
FX = lambda x: 96 - 64 * np.asarray(x, float); BX = lambda x: 288 + 64 * np.asarray(x, float)          # x on the body -> across the painting, front and back
CX_ = PchipInterpolator([-2.2, YB, -1.0, YJ, -.10, .08, .20, .34, .60, APEX], [.85, .81, .76, .705, .645, .645, .615, .52, .27, 0.])          # edge of the upper front: the diagonal, then down to the hem
TY = (.05, -.19)          # toggles
# ---------------------------------------------------------------- paint
def cord2d(c, pts, w=.75, col='#463c38'):
    d, _, _ = c.dist(pts); m = sstep(w + .2, w - .15, np.abs(d)); c.layer(m, col, 1.0, tint=0, shadow=.7, sr=1.0); c.H += .5 * np.clip(1 - (d / w) ** 2, 0, 1)
def paint_v15():
    """across: u = 64 * (t - .5). 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(YB); J, c = split('dtu', S, [(18, 8), (1004, 8)], 384, H, K5, 1501); c.ripple(.10, 9, 6); y_ = TOP - c.y / 64
    # the upper front over the lower one: broad turned edge with two rows of stitches
    ed = lambda s_: [(float(FX(s_ * NK(y))), V(y)) for y in np.linspace(1.03, APEX, 9)]
    P_ = ed(-1) + [(float(FX(CX_(y))), V(y)) for y in np.r_[np.linspace(APEX, YJ, 40), np.linspace(-.70, -1.56, 9)][1:]]; e, q = line_(c, P_, c.x > np.where(y_ > APEX, FX(-NK(y_)), FX(CX_(np.clip(y_, -2.2, APEX))))); f_ = sstep(200, 176, c.x); on_ = sstep(-.25, .25, e) * f_
    c.D *= 1 - .46 * np.exp(-(np.minimum(e, 0) / 2.4) ** 2) * (1 - on_) * f_          # its shadow on the lower front
    c.layer(on_ * sstep(150, 118, c.x), CLO, 1.8, keep=0, shadow=.75, sr=2.8); turned(c, e, 7.2, q, on_, 1.7); dash(c, e - 1.7, q, on_); c.D *= 1 + .10 * sstep(7.2, 6.6, e) * on_; c.D *= 1 - .52 * np.exp(-((e + .3) / .55) ** 2) * f_
    # waist: folds that come from the sides and from the toggles
    for a in ((37, V(.44), 56, V(.30), 1.3), (156, V(.46), 130, V(.32), 1.4), (228, V(.44), 256, V(.30), .9), (348, V(.44), 320, V(.30), .9)): crease(c, *a, 2.8 if a[0] < 200 else 3.6, .11)
    for a in ((61, V(.03), 90, V(.12), 1.2), (61, V(-.21), 88, V(-.34), 1.2), (158, V(.0), 126, V(.09), 1.3), (158, V(-.17), 124, V(-.29), 1.3), (226, V(.0), 258, V(.08), 1.2), (226, V(-.17), 260, V(-.29), 1.2), (350, V(.0), 318, V(.08), 1.2), (350, V(-.17), 316, V(-.29), 1.2)): crease(c, *a, 3.6, .10)          # few and broad
    for x in (32, 160, 224, 352): c.D *= 1 - .46 * np.exp(-((y_ + .09) / .24) ** 2 - ((c.x - x) / 19) ** 2)          # drawn in at the waist
    for x, y0, y1, d, a in ((74, -.40, -1.30, -3, 1.3), (112, -.62, -1.40, 2, 1.1), (142, -.34, -1.35, 4, 1.4), (240, -.36, -1.35, -4, 1.4), (266, -.60, -1.40, -2, 1.1), (312, -.60, -1.40, 2, 1.1), (336, -.36, -1.35, 4, 1.4)): softfold(c, x, y0, y1, d, a)
    for x, d, l in ((128, 4, 30), (152, 4, 24), (236, -3, 28), (340, 3, 28)): wedge(c, x, -.36, d, l)
    SX = PchipInterpolator([-1.6, -1.0, YJ, -.12, .10, .36, .56], [.82, .76, .70, .62, .635, .76, .98])          # seams that curve in at the waist, mirrored by the closing on the right side
    for g, d in ((lambda y: FX(-SX(y)), 1), (lambda y: BX(-SX(y)), -1), (lambda y: BX(SX(y)), 1)): seamline(c, [(float(g(y)), V(y)) for y in np.linspace(.54, -1.55, 34)], (1.6 * d,), .45, .7, .36)
    # middle of the back, side seams, bound armholes
    seam_(c, [(288, 0), (288, H)]); seam_(c, [(192, V(.26)), (192, V(SLIT))], (1.6,)); seam_(c, [(.2, V(.26)), (.2, V(SLIT))], (-1.6,))
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): a = c.poly([(x - d, -4), (x + 3.8 * d, -4), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .25); c.layer(a, CLO, .8, keep=.7, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.8 * d, 0), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .4, .40); stitches(c, [(x + 2.4 * d, 0), (x + 2.4 * d, V(.36))], (0,))
    # turned edges of the slits and the hem
    w_ = c.x % 192; w = np.minimum(w_, 192 - w_); e = w - np.interp(c.y, [V(a) for a, _ in EQ], [(b - .5) * 64 for _, b in EQ]); on_ = sstep(V(SLIT) - 1, V(SLIT) + 3, c.y)
    turned(c, e, 5.0, c.y, on_); turned(c, H - c.y, 6.0, c.x)
    for y in TY:          # loops of cord on both halves; the wood itself is a shape
        v, u = V(y), float(FX(CX_(y))); [cord2d(c, [(u + s_ * 2, v - 1.4), (u + s_ * 9.6, v - 1.4), (u + s_ * 11.2, v), (u + s_ * 9.6, v + 1.4), (u + s_ * 2, v + 1.4)]) for s_ in (1, -1)]
    calm(c); fine(J, 1.05, .98, celshade=.36, dirt=.015, wear=.55)
    # collar, its inside, shoulders, lining, wood
    L, c = pnt('collar', S, 18, 850, 200, 27, 4.4, 1504, smooth=1.6); c.ripple(.18, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); turned(c, e, 5.0, np.where(c.y < np.minimum(c.x, 200 - c.x), c.x, c.y)); seam_(c, [(100, 0), (100, 27)], ()); ink(c, [(0, 24.5), (200, 24.5)], .7, .45); calm(c); fine(L, 1.10, .96)
    I, c = pnt('collarin', S, 930, 850, 200, 20, 3.2, 1505, smooth=2, col='#b8b8bc'); c.ripple(.4, 3, 7); seam_(c, [(0, 4.5), (200, 4.5)], (1.6,)); fine(I, 1.02, .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 1600, 850, 42, 60, 3.6, 1506, smooth=2); c.ripple(.2, 7, 6); calm(c); fine(T, 1.05, 1.05); lining(S, 1790, 850, 1507, '#7c7c82')
    W, c = pnt('wod', S, 1920, 850, 7, 16, 8, 1508, smooth=.8, col='#7d6a55', tint=0); c.H += .3 * c.noise(4, .5); m = c.rect(-1, 6.6, 9, 9.4); c.layer(m, '#463c38', .6, tint=0); W.done(rough=.70, dirt=.1)
# ---------------------------------------------------------------- tunic
full = surf(DP, .040); low = lambda y: float(S01((-.42 - np.mean(y)) / .18)); GN = lambda y: .85 * float(S01((np.mean(y) - YJ) / .5))          # no relief at the join: there both edges are straight lines
bs = lambda t, y: lerp(full(t, max(np.mean(y), -.6)), O_(y) + 0 * np.asarray(t, float), low(y))
sides = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), bs(t, y)); UF = lambda t: 64 * (np.asarray(t, float) - .5)
def edge(T, y, col=(.5, .97, 1.03)):
    """columns from the slit to the middle: the first one follows the edge, the corner keeps its two columns"""
    T = np.asarray(T, float); e = E_(y); return np.where(T <= col[0], e, np.maximum(T, e))
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def join(M):
    """tunic and panels meet in one line: same points, same normals"""
    k = (O_(YJ - .12) - O_(YJ + .06)) / .18
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) < .004 and n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])]); M.N[i] = q / np.linalg.norm(q)
    return M
def diagtunic():
    M = Mesh('DiagTunic', 'Torso'); p = P['dtu']; ys = [1.02, .945, APEX, .74, .58, .42, .30, .18, .06, -.06, -.18, -.32, SLIT, -.50, -.56, YJ]; vn = vneck(APEX, WIDE, .98); fw = lambda T, y: vn(T, y) if y > 0 else edge(T, y)
    for at, w in ((lambda T: T, fw), (lambda T: 4 - T, fw), (lambda T: 3 + T, edge), (lambda T: 7 - T, edge)):          # front right, front left, back left, back right: each from the slit to the middle
        sheet(M, p, 1, .5, TF, ys, sides, TOP, lambda T, y, at=at, w=w: at(w(T, y)), GN, .030, 5, tuck=(1, 0), ends=(-1, 0), lp=P['lin'], uf=UF, med=MED(p))
    X0 = .150; X = np.array([X0, X0 + .025, .36, .54, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder: one smooth piece from front to back
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat(((X - X0) / (1.014 - X0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    collar7(M, back=1.205, front=1.150, r0=(.590, .580), r1=(.650, .645), half=(172., 177.))
    for b in (0, 1): sheet(M, p, 1, .5, np.linspace(1.05, 2.95, 9) + 3 * b, [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: 0 * np.asarray(t, float) + O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.030, .016, .034, .050])), TOP, gain=0, uf=UF)          # lip behind the top of each panel: no light through the join
    for y in TY:
        x = float(CX_(y)); a, b = (A3(*on(sides, x + d, y, .034)) for d in (.125, -.125)); rod(M, P['wod'], a, b, .036, 6, None, .20, 2)
    return join(M.finish(56))
TP = np.array([.5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5]); PY = np.linspace(YJ, YB, 9)
def panel_(name, back):
    """one whole panel, 10 columns by 8 rows: outside, thin folded edge and inside in the lining colour are one closed skin. Bones: skirt_15.py"""
    M = Mesh(name, 'Torso'); p = P['dtu']; wp = lambda T, y: np.where(T <= 2, edge(T, y), 4 - edge(4 - T, y)) + 3 * back; off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), O_(y))
    sheet(M, p, 1, .5, TP, PY, off, TOP, wp, lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), .030, 9, ends=(1, 1), uf=UF, med=MED(p), lp=P['lin']); return join(M.finish(56))
B15 = dict(DiagTunic=(diagtunic, S), DiagTunicFront=(lambda: panel_('DiagTunicFront', 0), S), DiagTunicBack=(lambda: panel_('DiagTunicBack', 1), S))
if __name__ == '__main__':
    ms = run('mist15', {S: (2048, 2048)}, [paint_v15], B15, [])
    import skirt_15; skirt_15.write(ms, S)
