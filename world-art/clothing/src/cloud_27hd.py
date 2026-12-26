"""Cloud 27 in HD (27-hd.png): cropped black jacket, open in front, stand-up collar, elbow sleeves, thin ochre edge; under it a long white sleeveless tunic to the middle of the thigh with side slits; broad black waist wrap with two light grey stripes. Everything for everyone. Sheet v27 (2048 x 2048).
Parts: CloudCropJacket, CloudCropSleeveR/L, CloudLongTunic (still, down to the hinge under the wrap), CloudLongTunicFront and CloudLongTunicBack (whole panels with bones, SPEC below), CloudStripeWrap.
Not here: straight trousers, shin wraps, sandals (shared). Drawn: cloud26_shirt (cloud_26hd.py cloth).
After stone_21hd.py (panels, sleeve), stone_22hd.py (jacket, collar), cloud_26hd.py (white, files). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash
from mist_18hd import turned, line_, seam_
from mist_17hd import soft
from stone_19hd import same, uf_, pk
from cloud_25hd import white
from cloud_26hd import shoulders, files
S, KT, KJ = 'v27', 4.5, 4.7; TOP = 1.02; V = lambda y: (TOP - y) * 64; F_ = lambda t: float(uf_(t))
OCHRE, GREY_ = same('#a08a55'), same('#9a9b9b')          # painted, not dyed: thin edge of the jacket, stripes of the wrap
YJ, YB = -.50, -1.36          # hinge of the panels, just inside the lower edge of the wrap; hem
JH, SH = -.10, .06          # hem of the jacket, of the sleeve
XE = lambda y: np.interp(y, [JH, 1.0], [.430, .335])          # half of the opening of the jacket
NK, NW = .835, .43; NE = lambda x: NK + (1.0 - NK) * np.clip(np.abs(np.asarray(x, float)) / NW, 0, 1) ** 2.6          # round neckline of the tunic in front
EQ = [(YJ, .465), (-.60, .47), (-.68, .56), (-.80, .68), (-1.0, .77), (YB, .87)]; E_ = lambda y: pk(EQ, y)          # edge of the side slit along the outline: .5 = middle of the side, 1 = corner
ED = 3.0          # width of the ochre edge
# ---------------------------------------------------------------- paint
def edge_(c, e, q, m=1.):
    """narrow binding of another colour along an edge; the dye stops there"""
    k = sstep(ED + .25, ED - .25, e) * m; c.layer(k, OCHRE, .9, tint=0, keep=.6, shadow=.5, sr=1.5); c.Cl = np.maximum(getattr(c, 'Cl', 0), np.clip(k * 1.5, 0, 1)); c.D *= 1 - .45 * np.exp(-((e - ED - .1) / .45) ** 2) * m; dash(c, e - ED - 1.9, q, m)
def paint_tunic():
    H = V(YB); J, c = split('tun', S, [(18, 8), (1044, 8)], 384, H, KT, 27001); c.ripple(.06, 9, 6)
    for a in ((F_(1.10), .34, F_(1.60), .14, .7), (F_(2.90), .34, F_(2.40), .14, .7), (F_(4.10), .40, F_(4.50), .12, .8), (F_(5.90), .40, F_(5.50), .12, .8), (F_(2.62), -.44, F_(1.92), -.92, 1.0), (F_(1.30), -.44, F_(1.62), -.72, .7), (F_(4.40), -.44, F_(4.86), -.76, .8), (F_(5.62), -.44, F_(5.30), -.70, .7)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .08, 4.4, 1.4 * a[4])
    for t, y0, y1, d in ((1.22, -.56, -1.34, -2), (2.80, -.60, -1.34, 2), (1.70, -.85, -1.34, -1), (4.22, -.56, -1.34, -2), (5.78, -.56, -1.34, 2), (5.10, -.80, -1.34, 1)): soft(c, (F_(t), V(y0)), (F_(t) + d, V(y1)), .02, 4.6, 1.3)
    for x in (192, .2): seamline(c, [(x, V(.30)), (x, V(-.60))], (1.6,), .5, .7, .34)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): q = [(x + 3.0 * d, -2), (x + 3.0 * d, V(.34)), (x - d, V(.24))]; ink(c, q, .5, .36); c.seam(q, .6, .5, False); stitches(c, [(x + 1.3 * d, -2), (x + 1.3 * d, V(.33))], (0,))
    x = np.linspace(-NW - .02, NW + .02, 60); e, q = line_(c, [(96 - 64 * a, V(float(NE(a)))) for a in x], c.y > V(NE((96 - c.x) / 64))); f = (np.abs(c.x - 96) < NW * 64 + 2) * 1.; turned(c, e, 4.0, q, f);
    w = c.x % 192; w = np.minimum(w, 192 - w); e = w - np.interp(c.y, [V(a) for a, _ in EQ], [(b - .5) * 64 for _, b in EQ]); turned(c, e, 4.4, c.y, sstep(V(-.62), V(-.70), c.y)); turned(c, H - c.y, 6.2, c.x * 382.2 / 384)
    c.D *= 1 - .30 * sstep(V(-.62), V(-.51), c.y) * (c.y > V(-.50))          # shade of the wrap
    calm(c, .12); fine(J, 1.03, .98, celshade=.16, dirt=.01, wear=.30)
    T, c = pnt('should', S, 660, 1510, 42, 60, 3.4, 27002, smooth=2); c.ripple(.08, 7, 6); ink(c, [(36.4, 0), (36.4, 60)], .45, .36); stitches(c, [(38.4, 0), (38.4, 60)], (0,)); calm(c, .12); fine(T, 1.04, 1.04, celshade=.16, dirt=.01); lining(S, 1060, 1510, 27003, '#a5a29c')
def paint_jacket():
    H = V(JH); J, c = split('jkt', S, [(18, 730), (1044, 730)], 384, H, KJ, 27011); c.ripple(.08, 9, 6); y_ = TOP - c.y / 64
    for a in ((F_(1.05), .46, F_(1.36), .20, .9), (F_(2.95), .46, F_(2.64), .20, .9), (F_(4.08), .50, F_(4.44), .14, 1.0), (F_(5.92), .50, F_(5.56), .14, 1.0), (F_(4.10), .16, F_(4.42), -.06, .7), (F_(5.90), .16, F_(5.58), -.06, .7)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .08, 4.0, 1.5 * a[4])
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    seam_(c, [(288, 0), (288, H)], (1.7,)); f = c.x < 192; edge_(c, np.where(f, np.abs(c.x - 96) - XE(y_) * 64, 99), c.y, f * 1.); edge_(c, H - c.y, c.x * 382.2 / 384)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.6 * d, -2), (x + 2.6 * d, V(.34)), (x - d, V(.24))], .5, .44)          # seam of the sleeve
    calm(c, .2); fine(J, 1.06, .98, celshade=.22, dirt=.01, wear=.40)
    L, c = pnt('collar', S, 660, 1260, 200, 27, 4.2, 27012, smooth=1.6); c.ripple(.08, 4, 9); c.H += .7 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); edge_(c, e, np.where(e >= c.y - .01, c.x, c.y)); seamline(c, [(0, 23.6), (200, 23.6)], (-1.8,), .6); calm(c, .2); fine(L, 1.08, .98, celshade=.16, dirt=.01, wear=.4)
    I, c = pnt('collarin', S, 660, 1400, 200, 20, 3.4, 27013, smooth=2, col='#b8b8b8'); c.ripple(.2, 3, 7); calm(c); fine(I, 1., .70, twill=.01, celshade=.1)
    T, c = pnt('jsh', S, 860, 1510, 42, 60, 3.4, 27014, smooth=2); c.ripple(.08, 7, 6); ink(c, [(39.0, -2), (39.0, 62)], .5, .42); calm(c, .2); fine(T, 1.06, 1.06, celshade=.14, dirt=.01)
    Q, c = pnt('jlin', S, 1200, 1510, 30, 30, 3, 27015, smooth=2, col='#8a8a8a'); c.ripple(.2, 5, 5); clean(Q, 1, 1, dirt=0, pad=10)
    h = (1.004 - SH) * 64; A, c = pnt('slv', S, 18, 1260, 128, h, KJ, 27016, smooth=2.4); c.ripple(.10, 9, 6)
    for a in ((24, 14, 50, 26, 1.1), (104, 12, 82, 26, 1.0), (40, 28, 46, 56, 1.0), (86, 26, 82, 56, 1.0), (110, 30, 112, 56, .8)): soft(c, (a[0], a[1]), (a[2], a[3]), .08, 3.8, 1.4 * a[4])
    seam_(c, [(127.6, 0), (127.6, h)], ()); edge_(c, h - c.y, c.x); calm(c, .2); fine(A, 1.06, .98, celshade=.22, dirt=.01, wear=.40)
WT, WB = -.055, -.518; WH = (WT - WB) * 64
def paint_wrap():
    U_, c = pnt('wrp', S, 40, 1120, 384, WH, 3.8, 27021, True, 1.6); c.ripple(.10, 3, 12); c.H += .5 * np.sin(np.pi * S01(c.y / WH)) ** .4
    for y in (.41, .60):          # sewn-on stripes
        d = np.abs(c.y - WH * y); m = sstep(1.75, 1.35, d); c.layer(m, GREY_, .7, tint=0, keep=.6, shadow=.5, sr=1.3); c.Cl = np.maximum(getattr(c, 'Cl', 0), np.clip(m * 1.5, 0, 1)); c.D *= 1 - .4 * np.exp(-((d - 1.85) / .4) ** 2)
    for y in (2.0, WH - 2.0): stitches(c, [(-2, y), (386, y)], (0,))
    for x0, y0, x1, y1 in ((70, 5, 116, 7), (150, 25, 186, 23), (262, 24, 306, 26), (330, 5, 372, 6)): soft(c, (x0, y0), (x1, y1), .05, 1.8, .8)
    seam_(c, [(30, 0), (30, WH)], (1.6,)); calm(c, .2); fine(U_, 1.08, .96, celshade=.16, dirt=.01, wear=.4)
# ---------------------------------------------------------------- tunic
DP = [(1.02, .066, .068), (.72, .074, .070), (.40, .080, .074), (.10, .084, .078), (-.02, .078, .072), (-.10, .058, .056), (-.42, .066, .064), (YJ, .084, .084)]; SQ = [(1.0, .016), (.40, .024), (.0, .026), (-.42, .034), (YJ, .050)]
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y))
OF = lambda y: pk([(YJ, .084), (-.62, .112), (-1.0, .158), (YB, .200)], y); OS = lambda y: pk([(YJ, .050), (-.62, .078), (-1.0, .126), (YB, .165)], y)
TF = [.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.85, 2.0, 2.15, 2.30, 2.48, 2.66, 2.83, 2.97, 3.03, 3.4999]
def tunic():
    M = Mesh('CloudLongTunic', 'Torso'); p = P['tun']; ys = [1.02, .93, .82, .66, .44, .22, .02, -.10, -.28, YJ]
    def yf(t, y): x = 2 - np.asarray(t, float); n = np.where(np.abs(x) < NW, NE(x), TOP); return np.where(y > .5, .5 + (y - .5) * (n - .5) / (TOP - .5), y) + 0 * x          # the upper rows follow the round neckline
    sheet(M, p, 1, .5, TF, ys, bs, TOP, None, .8, .034, tuck=(1, 0), uf=uf_, med=MED(p), yf=yf)
    sheet(M, p, 1, .5, 3 + np.array(TF), ys, bs, TOP, None, .8, .034, tuck=(1, 0), uf=uf_, med=MED(p), mod=neckmod(1.0, 1.0, .36))
    shoulders(M, P['should'], .40, lambda x: float(bs(np.array([2 - x]), 1.0)[0]), lambda x: float(bs(np.array([5 + x]), 1.0)[0]))
    for v in M.v[-2:]: v[:, 1] = np.where(v[:, 1] > 1.0, 1.0 + (v[:, 1] - 1.0) * .35, v[:, 1])          # flat: the jacket lies over it
    return M.finish(56)
TP = np.array([.44, .72, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.28, 3.56])
def panel_(name, back):
    """front or back, 12 columns by 9 rows, one closed skin: outside, turned edges, lining"""
    M = Mesh(name, 'Torso'); p = P['tun']; r = lambda T, y: np.where(T < .97, .97 - (.97 - T) / (.97 - TP[0]) * (.97 - E_(y)), T); wp = lambda T, y: np.where(T <= 2, r(T, y), 4 - r(4 - T, y)) + 3 * back
    off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), OS(y) - .014 * back, OF(y)); sheet(M, p, 1, .5, TP, np.linspace(YJ, YB, 10), off, TOP, wp, lambda y: .60 * float(S01((YJ - np.mean(y)) / .40)), .028, 10, ends=(1, 1), uf=uf_, med=MED(p), lp=P['lin']); return M.finish(56)
# ---------------------------------------------------------------- jacket
JP = [(1.02, .112, .112), (.72, .126, .120), (.40, .136, .130), (.10, .150, .144), (JH, .166, .158)]; JP_ = [(a, f) for a, f, _ in JP]; JQ = [(1.0, .046), (.40, .056), (.0, .092), (JH, .118)]; jf = surf(JP, .040); jb = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(JQ, y), np.maximum(jf(t, y), pk(JP_, y) * (.86 if np.mean(np.asarray(t, float) % 6) < 3.5 else .82) * float(S01((.30 - np.mean(y)) / .25))))          # hem: just as far out at the corners, the wrap lies under it
def jacket():
    M = Mesh('CloudCropJacket', 'Torso'); p = P['jkt']; ys = [1.02, .945, .84, .70, .52, .34, .16, .02, JH + .012, JH]; T = np.array([.5, .97, 1.03, 1.18, 1.36, 1.52, 1.66]); w = lambda T, y: np.where(T > 1.03, 1.03 + (T - 1.03) / .63 * (.97 - float(XE(np.mean(y)))), T); k = dict(uf=uf_, med=MED(p), lp=P['jlin'], tuck=(1, 0))
    L = 4 - T[::-1]; L[-1] = 3.4999
    sheet(M, p, 1, .5, T, ys, jb, TOP, w, .8, .036, 9, ends=(0, 1), **k); sheet(M, p, 1, .5, L, ys, jb, TOP, lambda T_, y: 4 - w(4 - T_, y), .8, .036, 9, ends=(1, 0), **k)
    sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.27, 4.51, 4.75, 5.0, 5.25, 5.49, 5.73, 5.97, 6.03, 6.4999], ys, jb, TOP, None, .8, .036, 4, mod=neckmod(1.0, 1.0, .36), **k)
    shoulders(M, P['jsh'], .345, lambda x: float(jb(np.array([2 - x]), 1.0)[0]), lambda x: float(jb(np.array([5 + x]), 1.0)[0])); stand(M, 1.300, 1.225, (.604, .648), (.690, .706), 147, 21, 1.0, .036); return M.finish(56)
TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def sleeve(M):
    p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [1.004, .93, .80, .62, .44, .27, .14, SH + .02, SH], limb_off([(1.0, .036), (.86, .064), (.55, .098), (.25, .142), (SH, .180)], .18), 1.004, gain=lambda y: .8 * float(S01((1.0 - y) / .14)), line=5, th=.034, lp=P['jlin']); r = G[0]; flat(M, [r, r * [.95, 1, .95] + [0, .028, 0], r * [.80, 1, .80] + [0, .042, 0], r * [.45, 1, .45] + [0, .048, 0], r * [0, 1, 0] + [0, .049, 0]], p, (0, 1, 0))
def wrap():
    M = Mesh('CloudStripeWrap', 'Torso'); p = P['wrp']; T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]; WP = [(WT, .092), (WT - .018, .108), (-.20, .114), (-.40, .118), (WB + .018, .116), (WB, .098)]
    sheet(M, p, 1, .5, T, [WT, WT - .018, -.17, -.29, -.41, WB + .018, WB], lambda t, y: pk(WP, y) - .022 * side6(np.asarray(t, float) % 6) + .010 * np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2), WT, gain=.8, tuck=(1, 1)); return M.finish(56)
SPEC = dict(CloudLongTunicFront=dict(pre='CTF', x=(.5, 0., -.5), hinge=YJ, step=.30, rows=3, hem=YB, back=0), CloudLongTunicBack=dict(pre='CTB', x=(.5, 0., -.5), hinge=YJ, step=.30, rows=3, hem=YB, back=1)); TUNE = dict(CloudLongTunicFront=dict(Edge=.15), CloudLongTunicBack=dict(Edge=.15, Air=.95))
B27 = dict(CloudCropJacket=(jacket, S), **two(S, 'CloudCropSleeve', 'Arm', sleeve), CloudLongTunic=(tunic, S), CloudLongTunicFront=(lambda: panel_('CloudLongTunicFront', 0), S), CloudLongTunicBack=(lambda: panel_('CloudLongTunicBack', 1), S), CloudStripeWrap=(wrap, S))
def grey_():
    """the painted stripes of the wrap lose the warm cast too: they must be grey next to the white"""
    f = f'{R}/models/hq_{S}_color_game.png'; a = np.array(Image.open(f)).astype(float); q = a[1112:1248, 24:1514]; m = 1 - q[..., 3:] / 255; l = q[..., :3].max(-1, keepdims=True) * .97; q[..., :3] = q[..., :3] * (1 - .8 * m) + l * .8 * m; Image.fromarray(np.clip(a + .5, 0, 255).astype('u1'), 'RGBA').save(f)
if __name__ == '__main__':
    ms = run('cloud27', {S: (2048, 2048)}, [paint_tunic, paint_jacket, paint_wrap], B27, []); 'paint' in sys.argv and (white(S), grey_()); files(ms, 27, SPEC, {n: OF for n in SPEC}, (2048, 2048))
