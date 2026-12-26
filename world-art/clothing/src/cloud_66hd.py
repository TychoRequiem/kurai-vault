"""Cloud 66 in HD (66-hd.png): sleeveless white top with a hood lying on the back; the front closes diagonally (the wearer's LEFT front lies on top, its edge runs down on the RIGHT) with three black cloth knots; thin ochre edge on front, armholes and hem. Nothing moves, hem y -.74. Everything for everyone. Sheet v66 (2048 x 1024).
Parts: CloudHoodVest. All else is shared: CloudStripeSleeve, WideShort + WideHip (leaf46hd), MistPlainShin, CloudShinGuard, MistCuffSandal. Drawn: cloud26_shirt.
After stone_19hd.py (body in two fronts), stone_20hd.py (hood), cloud_27hd.py (ochre edge), cloud_25hd.py (white). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from scipy.interpolate import PchipInterpolator
from mist_13hd import calm, dash
from mist_18hd import turned, line_, seam_
from mist_17hd import soft
from stone_19hd import same, uf_, pk
from stone_20hd import HK as HK20
from cloud_25hd import white
from cloud_26hd import shoulders
S, KV = 'v66', 4.8; SIZE = (2048, 1024); TOP, HEM = 1.02, -.74; V = lambda y: (TOP - y) * 64; F_ = lambda t: float(uf_(t)); FX = lambda x: 96 - 64 * np.asarray(x, float)
OCHRE, BLACK = same('#a08a55'), same('#2b2b2e')          # painted, not dyed
ED = 3.7          # width of the ochre edge
APEX, WIDE, SLIT = .80, .30, -.34          # neck opening; below SLIT the two fronts part
EX_ = PchipInterpolator([-.9, HEM, -.40, -.05, .20, .42, .60, .72, APEX], [.02, .06, .19, .305, .345, .325, .245, .13, .0])          # edge of the upper front, x to the wearer's right
NK = lambda y: WIDE * float(S01((y - APEX) / (.98 - APEX))) ** .95; GAP = lambda y: .15 * float(S01((SLIT - y) / (SLIT - HEM))) ** 1.1
EX = lambda y: -NK(y) if y > APEX else float(EX_(y))          # upper front: starts here
ER = lambda y: NK(y) if y > APEX else float(EX_(y)) - .055 * float(S01((APEX - y) / .1)) * float(S01((y - SLIT) / .08)) + GAP(y)          # lower front: ends here, a little under the upper one
# ---------------------------------------------------------------- paint
def edge_(c, e, q, m=1.):
    """narrow binding of another colour along an edge; the dye stops there"""
    k = sstep(ED + .25, ED - .25, e) * m; c.layer(k, OCHRE, .9, tint=0, keep=.6, shadow=.5, sr=1.5); c.Cl = np.maximum(getattr(c, 'Cl', 0), np.clip(k * 1.5, 0, 1)); c.D *= 1 - .42 * np.exp(-((e - ED - .1) / .45) ** 2) * m; dash(c, e - ED - 1.9, q, m)
def paint_body():
    H = V(HEM); J, c = split('jkt', S, [(18, 8), (984, 8)], 384, H, KV, 66001); c.ripple(.06, 9, 6); y_ = TOP - c.y / 64; f = (c.x > 6) & (c.x < 186)
    for a in ((F_(1.06), .42, F_(1.36), .22, .9), (F_(2.94), .40, F_(2.52), .20, 1.0), (F_(4.10), .44, F_(4.50), .16, 1.0), (F_(5.90), .44, F_(5.50), .16, 1.0), (F_(2.95), .04, F_(2.62), -.16, .8), (F_(1.06), .02, F_(1.32), -.14, .7), (F_(4.08), .06, F_(4.46), -.12, .8), (F_(5.92), .04, F_(5.52), -.14, .8), (F_(1.78), .18, F_(2.14), .04, .7), (F_(1.80), -.06, F_(2.20), -.20, .6)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .07, 5.2, 1.15 * a[4])
    for t, y0, d in ((1.22, -.24, -2), (2.74, -.26, 2), (2.36, -.36, 2), (4.24, -.24, -2), (4.70, -.34, -1), (5.34, -.34, 1), (5.78, -.24, 2)): soft(c, (F_(t), V(y0)), (F_(t) + d, H - 7), .02, 5.0, 1.0)          # the skirt of the top falls out
    for x in (192, .2): seamline(c, [(x, V(.20)), (x, H)], (1.6,), .5, .7, .34)
    seam_(c, [(288, 0), (288, H)], (1.7, -1.7), .5, .7, .36)
    ys = np.linspace(1.05, HEM - .05, 70); e, q = line_(c, [(float(FX(EX(y))), V(y)) for y in ys], c.x > np.interp(c.y, V(ys), [float(FX(EX(y))) for y in ys])); low_ = sstep(V(SLIT) + 5, V(SLIT) - 2, c.y)
    c.D *= 1 - .44 * np.exp(-(np.minimum(e, 0) / 2.6) ** 2) * (e < 0) * f * low_          # shade on the front underneath
    edge_(c, np.where(f & (e > -.4), np.maximum(e, 0), 99), q, f * 1.); e2 = np.interp(c.y, V(ys), [float(FX(EX(y) + GAP(y))) for y in ys]) - c.x; e2 = np.abs(e2) + ED * (1 - np.interp(c.y, V(ys), [float(S01(GAP(y) / .07)) for y in ys])); edge_(c, np.where(f & (e < 0), e2, 99), c.y, f * sstep(V(SLIT) - 1, V(SLIT) + 3, c.y) * (e < 0))
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)):          # armholes: bound with ochre, on under the arm
        g, q = line_(c, [(x + (ED + .4) * d, -4), (x + (ED + .4) * d, V(.42)), (x + (ED - 1.0) * d, V(.33)), (x - 4 * d, V(.275)), (x - 14 * d, V(.25)), (x - 36 * d, V(.25))], c.y < -99); g = np.abs(g + 0.); w = ED / 2; near = (np.abs(c.x - x) < 34) * 1.
        if x == 352: near = near * (c.x > 316)
        k = sstep(w + .25, w - .25, g) * near; c.layer(k, OCHRE, .9, tint=0, keep=.6, shadow=.5, sr=1.5); c.Cl = np.maximum(getattr(c, 'Cl', 0), np.clip(k * 1.5, 0, 1)); c.D *= 1 - .40 * np.exp(-((g - w - .1) / .45) ** 2) * near
    edge_(c, H - c.y, c.x * 382.2 / 384); z = np.clip(c.y - V(.30 + .10 * np.cos((c.x - 288) / 64 * 1.3)), 0, None); c.D *= 1 - .20 * np.exp(-(z / 5.) ** 2) * (np.abs(c.x - 288) < 50) * (z > 0)          # soft shade under the hood
    calm(c, .12); fine(J, 1.03, .97, celshade=.15, dirt=.01, wear=.30)
HW, HH = 126, 67          # hood: half way round, 0 = middle of the back; down = neck, over the crest, rim, lower edge
def paint_hood():
    A, c = pnt('hod', S, 18, 590, HW, HH, 5.2, 66002, smooth=2.0); c.ripple(.10, 9, 7); w = np.exp(-(c.x / 62) ** 2)
    for y0, a in ((34.5, 1.5), (43, 1.5), (51, 1.0)): d = c.y - (y0 + 2.5 * w * np.cos(c.x / 30)); c.H += a * np.exp(-(d / 2.8) ** 2) * sstep(74, 40, c.x); c.D *= 1 - .10 * np.exp(-((d - 3.4) / 1.8) ** 2) * sstep(74, 40, c.x)
    soft(c, (78, 44), (58, 54), .1, 3.2, 1.4); soft(c, (112, 30), (92, 46), .1, 3.0, 1.2); soft(c, (122, 20), (104, 30), .1, 2.8, .9); c.D *= 1 - .20 * sstep(9, 2, c.y); turned(c, 61.5 - c.y, 5.0, c.x); dash(c, c.y - 13.5, c.x, 1.); seamline(c, [(.3, 9), (.3, 62)], (1.7,), .5, .7, .36); calm(c, .12); fine(A, 1.04, .99, celshade=.16, dirt=.01, wear=.30)
    T, c = pnt('should', S, 720, 590, 42, 60, 3.6, 66003, smooth=2); c.ripple(.08, 7, 6); edge_(c, 41.0 - c.x, c.y); calm(c, .12); fine(T, 1.04, 1.04, celshade=.16, dirt=.01); lining(S, 910, 590, 66004, '#a5a29c')
    K, c = pnt('knt', S, 1040, 590, 30, 20, 7, 66005, smooth=1.0, col=BLACK, tint=0); c.Cl = 1 + 0 * c.H; c.ripple(.16, 3, 4)
    for x0, y0, x1, y1 in ((1, 9, 20, 5), (1, 11, 22, 11), (1, 12, 19, 16)): soft(c, (x0, y0), (x1, y1), .05, 1.3, 1.5)
    calm(c, .3); fine(K, 1.12, 1.0, twill=.02, celshade=.24, dirt=.0, wear=.5)
# ---------------------------------------------------------------- body
DP = [(1.02, .104, .104), (.72, .122, .112), (.42, .122, .106), (.14, .104, .094), (-.10, .086, .080), (-.32, .088, .086), (-.56, .108, .108), (HEM, .126, .126)]
SQ = [(1.0, .018), (.42, .022), (.20, .040), (-.10, .050), (-.32, .060), (-.56, .092), (HEM, .112)]; FL = [(-.10, 0.), (-.34, .016), (-.60, .050), (HEM, .062)]          # corners stand off as far as the middle at the hem
full = surf(DP, .040); bul_ = lambda t: np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2).clip(0) ** .5
bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y) + pk(FL, y) * (1 - bul_(t)))
YS = [1.02, .945, .87, APEX, .70, .58, .44, .30, .15, .0, -.16, SLIT, -.48, -.62, HEM + .012, HEM]
yh = lambda t, y: y - .035 * float(S01((-.45 - y) / .25)) * bul_(t) * (np.asarray(t, float) % 6 < 3.5)          # the front is a little longer in the middle
def body(M):
    p = P['jkt']; k = dict(uf=uf_, med=MED(p), lp=P['lin'], tuck=(1, 0), yf=yh)
    R_ = np.array([.5, .97, 1.03, 1.18, 1.36, 1.56, 1.78, 2.0]); wr = lambda T, y: np.where(T > 1.03, 1.03 + (T - 1.03) / .97 * (2 - ER(y) - 1.03), T)
    L_ = np.array([2.0, 2.14, 2.28, 2.42, 2.58, 2.76, 2.97, 3.03, 3.4999]); wl = lambda T, y: np.where(T < 2.97, 2.97 - (2.97 - T) / .97 * (2.97 - (2 - EX(y))), T)
    up = lambda t, y: bs(t, y) + .020 * S01((2.9 - np.asarray(t, float)) / .5) * float(S01((APEX + .1 - y) / .12))          # the upper front lies on the other one
    sheet(M, p, 1, .5, R_, YS, bs, TOP, wr, .75, .032, 6, ends=(0, 1), **k); sheet(M, p, 1, .5, L_, YS, up, TOP, wl, .75, .032, 6, ends=(1, 0), **k)
    sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.27, 4.51, 4.75, 5.0, 5.25, 5.49, 5.73, 5.97, 6.03, 6.4999], [y for y in YS if y not in (.945, .70, .15)], bs, TOP, None, .75, .032, 6, mod=neckmod(1.0, 1.0, .36), **k)
    shoulders(M, P['should'], .30, lambda x: float(bs(np.array([2 - x]), 1.0)[0]), lambda x: float(bs(np.array([5 + x]), 1.0)[0]))
# ---------------------------------------------------------------- hood
AK = [0, 25, 50, 75, 80, 86, 100, 113, 118.5, 125, 150, 166, 179]; AC = [0, 12.5, 25, 37.5, 50, 63, 75, 86, 100, 113, 125, 138, 150, 160, 170, 179]; HV = [1, 4, 10, 17, 29.6, 30.6, 45, 61.4, 66]; HE = [0, 0, .05, .055, .055, .050, .036, .012, -.03]
HK = [r + [e] for r, e in zip(HK20, [(.006, .800, -.620), (.006, .835, -.630), (.006, .880, -.690), (.006, .870, -.735), (.006, .800, -.750), (.006, .797, -.750), (.006, .725, -.740), (.006, .655, -.715), (.006, .665, -.640)])]
def hood(M):
    """hood lying on the back, one closed shape: round the neck, over the shoulders; its two ends meet at the point of the V"""
    p = P['hod']; a = np.r_[-np.array(AC[:0:-1]), AC]; n = len(a); k = np.r_[-np.array(AK[:0:-1]), AK]; G = []; md = MED(p); c1 = float(bs(np.array([1.6]), 1.0)[0]); lim_ = lambda x, y, b: float(bs(np.array([(5 if b else 2) - x]), min(y, 1.0))[0])
    for r, row in enumerate(HK):
        q = np.array(row, float); q = np.r_[q[:0:-1] * [-1, 1, 1], q]; g = PchipInterpolator(k, q)(a)
        if r > 3:          # never inside the body: over the shoulder on top, on chest and back in front of it
            for v in g:
                x = min(abs(v[0]), .97); dy, dz = 1.046 + HE[r] - v[1], .5 + lim_(x, v[1], v[2] > 0) + .02 + HE[r] - abs(v[2])
                if dy > 0 and dz > 0: (v.__setitem__(1, v[1] + dy) if dy < dz else v.__setitem__(2, v[2] + dz * np.sign(v[2])))
        e = S01((-a - 158) / 21); g[:, 0] += .050 * e; g[:, 2] -= .016 * e * (r > 0); G.append(g)          # the left end lies over the right one
    G = np.array(G); u = np.abs(a) / 179 * HW; G[6] += np.stack([0 * a, 0 * a, np.cos(np.radians(a))], 1) * (.7 * (p.rel(u, np.full(n, HV[6])) - md))[:, None]
    X, Y = p.uv(np.repeat(np.clip(u, .4, HW - .4)[None], len(HV), 0), np.repeat(np.array(HV)[:, None], n, 1)); face(M, G[1:], X[1:], Y[1:], 'c'); lx, ly = P['lin'].uv(np.stack([15 + 12 * np.sin(np.radians(a) * 3)] * 2), np.stack([0 * a + 5, 0 * a + 25])); M.grid(G[:2], lx, ly, flip=True)
    for j, s_ in ((-1, -1), (0, 1)): o = G[1:, j]; m = len(o); b = np.linspace(o[0], o[-1], m); face(M, np.stack([o, b], 1), np.stack([X[1:, j], X[1:, j] - 14], 1), np.stack([Y[1:, j]] * 2, 1), A3(s_, 0, 0))
# ---------------------------------------------------------------- knots
def knot(M, y, tilt=-6):
    """black cloth knot over the edge: two soft lobes, a tight middle"""
    p = P['knt']; x = EX(y) - .010; z = on(bs, x, y, .024)[2]; R_ = rot_z(tilt); at = A3(x, y, z); an = np.linspace(0, 2 * np.pi, 8)
    for s in (1, -1):
        G = []
        for d, h, t, dy in ((.012, .026, .020, 0), (.040, .036, .032, 0), (.090, .058, .036, .004), (.140, .062, .030, .003), (.172, .040, .018, -.002)): G.append([at + R_ @ A3(s * (d + .012 * (abs(np.sin(b)) > .7) * (d > .16)), dy + h * np.sin(b), -(.016 + t * .8 + t * np.cos(b))) for b in an])
        G.append([np.mean(G[-1][:-1], 0)] * 8); G = np.array(G); u = np.array([1, 5, 13, 21, 27, 29.]); v = 10 + 8.5 * np.sin(an); X, Y = p.uv(np.repeat(u[:, None], 8, 1), np.repeat(v[None], 6, 0)); fl = np.cross(G[2, 1] - G[1, 1], G[1, 2] - G[1, 1]) @ (G[1, 1] - G[1, :-1].mean(0)) < 0; M.grid(G, X, Y, flip=fl)
    r = .034; G = np.array([[at + R_ @ A3(q * r * np.cos(b), q * r * 1.35 * np.sin(b), -h) for b in an] for q, h in ((1., .0), (1.08, .062), (.8, .088), (.02, .094))]); X, Y = p.uv(np.repeat((4 + 10 * (1 + np.cos(an)) / 2)[None], 4, 0), np.repeat(np.array([2., 8, 12, 15])[:, None], 8, 1)); fl = np.cross(G[1, 1] - G[0, 1], G[0, 2] - G[0, 1]) @ (G[0, 1] - at) < 0; M.grid(G, X, Y, flip=fl)
def vest(): M = Mesh('CloudHoodVest', 'Torso'); body(M); hood(M); [knot(M, y, t) for y, t in ((.565, -14), (.325, -4), (.085, 2))]; return M.finish(56)
B66 = dict(CloudHoodVest=(vest, S))
def cool(s, y1=None):
    """white() for what is painted, not dyed: the ochre and the black lose the same warm cast as the cloth beside them"""
    f = f'{R}/models/hq_{s}_color_game.png'; a = np.array(Image.open(f)).astype(float); m = 1 - a[..., 3:] / 255; a[..., :3] *= 1 + m * (np.array([.985, 1.02, 1.095]) - 1); Image.fromarray(np.clip(a + .5, 0, 255).astype('u1'), 'RGBA').save(f)
if __name__ == '__main__':
    ms = run('cloud66', {S: SIZE}, [paint_body, paint_hood], B66, []); import geo; geo.glb(list(ms.values()), f'{R}/models/hq_{S}.glb', atlas=np.array(SIZE, float)); 'paint' in sys.argv and (white(S), cool(S)); print('sum', sum(len(m.F) for m in ms.values()))
