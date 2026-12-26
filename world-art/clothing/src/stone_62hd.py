"""Stone 62 in HD (62-hd.png), townswoman, everything for everyone: mustard wrap tunic to mid-thigh with a sewn-on neck band and short wide sleeves; dark brown under-sleeves tied at the elbow and gathered at the wrist; maroon waist apron with a bow behind. Sheet v62 (2048 x 2048).
Parts: StoneFolkTunic (body to the hinge at y -.50, behind the band), StoneFolkTunicFront and StoneFolkTunicBack (whole panels with bones), StoneFolkSleeveR/L, StoneTieSleeveR/L, StoneWaistApron (panel with bones), StoneApronBand (band and bow, still).
The apron takes its columns, rows, weights and bone places from the front of the tunic and lies .05 further out, as LinenApron over WrapSkirtFront (moving_4344.py): both make the same movement. The back has 2 rows of bones, so three panels stay at 30.
Not here: trousers to the ankle and straw sandals are shared pieces. Tunic after stone_20hd.py, sleeves after stone_61hd.py, bow after sand_53hd.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from scipy.interpolate import PchipInterpolator
from sand_52hd import calm, softfold, dash, turned, seam_, line_, wedge
from sand_07hd import collar7
from stone_19hd import pk
S, K5 = 'v62', 4.9; SIZE = (2048, 2048); TOP = 1.02; V = lambda y: (TOP - y) * 64
YJ, YB, YA, YU = -.50, -1.52, -1.64, -.44                         # hinge, hem of the tunic, hem of the apron, still top edge of the apron
OQ = [(-.30, .048), (-.42, .052), (YJ, .062), (-.66, .112), (-1.0, .178), (YB, .240)]; O_ = lambda y: pk(OQ, y)
DP = [(1.02, .072, .108), (.72, .096, .102), (.42, .108, .098), (.10, .110, .098), (-.08, .122, .110), (-.17, .126, .114), (-.23, .100, .092), (-.28, .052, .052), (-.36, .050, .050), (-.60, .09, .09)]          # bags a little over the band (outside .14)
SQ = [(1.0, .020), (.40, .030), (-.08, .058), (-.17, .060), (-.25, .040), (-.36, .034), (YJ, .042), (-.66, .070), (-1.0, .122), (YB, .172)]; SD = lambda y: pk(SQ, y)
EF, EB = [(YJ, .50), (-.66, .55), (-.86, .68), (-1.05, .78), (-1.25, .84), (YB, .87)], [(YJ, .50), (-.85, .52), (-1.15, .57), (YB, .64)]          # edge of the side slit in front and behind (.5 = middle of the side, 1 = corner): closed at the band; the front opens more, or the full trousers cut through its side in a sprint
XA = lambda y: pk([(YU, .715), (YA, .79)], y)                     # side edge of the apron; the tunic has a column on the same line
APEX, WIDE = .64, .24; NK = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (.98 - APEX)) ** .95; NB = 10.5          # neck opening, width of the sewn-on band
FX = lambda x: 96 - 64 * np.asarray(x, float)
CX_ = PchipInterpolator([-2.2, YB, YJ, -.25, 0., .32, APEX], [.90, .885, .85, .83, .63, .33, 0.])          # edge of the upper front: diagonal to the wearer's right side, then down
JT, JS = 1.04, .235; SV = lambda y: (JT - y) * 64                  # sleeve
UT, UB, YC = .34, -.62, .115; UV_ = lambda y: (UT - y) * 64        # under-sleeve; YC = the tie
WT, WB = -.245, -.515                                             # band
FIN = dict(celshade=.26, dirt=.015, wear=.40)
# ================================================================ paint
def paint_tunic():
    """across: u = 64 * (t - .5). 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(YB); J, c = split('dtu', S, [(18, 8), (1004, 8)], 384, H, K5, 62011); c.ripple(.10, 9, 6); y_ = TOP - c.y / 64; f_ = sstep(200, 176, c.x); ed = lambda s_: [(float(FX(s_ * NK(y))), V(y)) for y in np.linspace(1.05, APEX, 9)]
    e, q = line_(c, ed(1) + [(float(FX(-.2)), V(.42))], c.x < FX(NK(np.maximum(y_, APEX)))); on_ = sstep(-.25, .25, e) * f_ * sstep(APEX - .14, APEX - .06, y_); turned(c, e, NB, q, on_, 1.7); dash(c, e - 1.8, q, on_)          # neck band of the lower front
    P_ = ed(-1) + [(float(FX(CX_(y))), V(y)) for y in np.r_[np.linspace(APEX, YJ, 40), np.linspace(-.58, -1.62, 9)][1:]]; e, q = line_(c, P_, c.x > np.where(y_ > APEX, FX(-NK(y_)), FX(CX_(np.clip(y_, -2.2, APEX))))); on_ = sstep(-.25, .25, e) * f_
    c.D *= 1 - .46 * np.exp(-(np.minimum(e, 0) / 2.4) ** 2) * (1 - on_) * f_
    c.layer(on_ * sstep(158, 128, c.x), CLO, 1.8, keep=0, shadow=.75, sr=2.8); up = sstep(-.36, -.30, y_); turned(c, e, NB, q, on_ * up, 1.7); dash(c, e - 1.8, q, on_ * up); c.D *= 1 + .06 * sstep(NB, NB - .6, e) * on_ * up; c.D *= 1 - .52 * np.exp(-((e + .3) / .55) ** 2) * f_
    for a in ((138, V(.28), 112, V(.10), 1.2), (146, V(.08), 116, V(-.02), 1.1), (230, V(.34), 262, V(.14), 1.3), (346, V(.34), 314, V(.14), 1.3), (232, V(.06), 260, V(-.05), 1.1), (344, V(.06), 316, V(-.05), 1.1)): crease(c, *a, 3.2, .11)
    for x, d, a in ((78, 6, 1.1), (104, -5, 1.0), (128, 5, 1.1), (150, -6, 1.1), (244, 6, 1.1), (272, -4, .9), (304, 4, .9), (332, -6, 1.1)): c.fold((x, V(-.23)), (x + d, V(-.06)), bend=.06, w=2.8, amp=a, taper=(.08, .03))          # bunches over the band
    for x, y0, y1, d, a in ((42, -.55, -1.42, -3, 1.1), (150, -.52, -1.42, 3, 1.2), (238, -.50, -1.45, -4, 1.4), (264, -.52, -1.40, -2, 1.1), (290, -.60, -1.45, 1, .9), (316, -.52, -1.40, 2, 1.1), (340, -.50, -1.45, 4, 1.4)): softfold(c, x, y0, y1, d, a)
    for x, d, l in ((236, -3, 26), (276, -2, 20), (308, 3, 22), (342, 3, 26)): wedge(c, x, -.52, d, l)
    seam_(c, [(192, V(.26)), (192, V(YJ))], (1.6,)); seam_(c, [(.2, V(.26)), (.2, V(YJ))], (-1.6,))
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.4 * d, -2), (x + 2.4 * d, V(.34)), (x - d, V(.26))], .5, .42); stitches(c, [(x + 4.2 * d, -2), (x + 4.2 * d, V(.34))], (0,))          # sleeve seam
    w_ = c.x % 192; w = np.minimum(w_, 192 - w_); e = w - np.where(c.x < 192, *(np.interp(c.y, [V(a) for a, _ in Q], [(b - .5) * 64 for _, b in Q]) for Q in (EF, EB))); on_ = sstep(V(YJ) - 1, V(YJ) + 3, c.y); turned(c, e, 4.6, c.y, on_); turned(c, H - c.y, 6.0, c.x); calm(c); fine(J, 1.05, .98, **FIN)
    L, c = pnt('collar', S, 18, 1530, 200, 27, 4.4, 62014, smooth=1.6); c.ripple(.12, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; dash(c, c.y - 2.4, c.x, 1.); ink(c, [(0, 24.5), (200, 24.5)], .7, .45); calm(c); fine(L, 1.08, .96)
    I, c = pnt('collarin', S, 18, 1670, 200, 20, 3.2, 62015, smooth=2, col='#b8b4aa'); seam_(c, [(0, 4.5), (200, 4.5)], (1.6,)); fine(I, 1.02, .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 18, 1870, 42, 60, 2.6, 62016, smooth=2); c.ripple(.1, 7, 6); calm(c); fine(T, 1.03, 1.03); lining(S, 160, 1870, 62017, '#7f7a72')
    h = SV(JS); A, c = split('slv', S, [(18, 850), (830, 850)], 256, h, 6.0, 62002, 2.3); c.ripple(.08, 9, 6)          # sleeve: 0-128 side and front, 128-256 side and back
    for q in ((92, 14, 70, 28, 1.1), (40, 16, 60, 32, 1.0), (166, 14, 190, 28, 1.1), (222, 18, 200, 34, 1.0)): crease(c, *q, 3.4, .10)
    for x, y0, d, a in ((20, .60, -2, 1.0), (50, .66, -3, 1.2), (86, .60, 3, 1.3), (110, .64, 2, 1.0), (172, .62, -3, 1.3), (208, .66, 3, 1.2), (238, .60, 2, 1.0)): c.fold((x, SV(y0)), (x + d, h - 5), bend=.03, w=3.2, amp=a, taper=(.05, .12))
    seamline(c, [(.2, 0), (.2, h)], (1.6,), .5, .7, .4); seamline(c, [(-2, 3.2), (258, 3.2)], (1.6,), .5, .7, .36); turned(c, h - c.y, 5.6, c.x * 253.5 / 256); calm(c); fine(A, 1.04, .97, **FIN)
    K, c = pnt('top', S, 1660, 850, 76, 76, 4.5, 62011, smooth=2.4); c.ripple(.10, 8, 7); [crease(c, *q, 3.6, .1) for q in ((8, 20, 34, 30, 1.0), (68, 24, 44, 33, .9), (10, 56, 36, 46, .9), (66, 58, 42, 47, 1.0))]; calm(c); fine(K, 1., 1., **FIN)
def paint_under():
    h = UV_(UB); A, c = split('und', S, [(18, 1225), (700, 1225)], 256, h, 5.0, 62021, 2.2); c.ripple(.10, 9, 6); yt, yw = UV_(YC), UV_(-.545); r = np.random.default_rng(62)
    for x in np.linspace(6, 250, 15): c.fold((x, yt + 3), (x + r.uniform(-4, 4), yt + 3 + r.uniform(8, 17)), w=2.2, amp=r.uniform(.8, 1.3), taper=(.45, .04), bend=.04); c.fold((x + 7, yt - 3), (x + 7 + r.uniform(-2, 2), yt - 12), w=2.0, amp=.9, taper=(.45, .1), bend=.03)
    for x in np.linspace(3, 247, 17): c.fold((x, yw - 1), (x + r.uniform(-3, 3), yw - 1 - r.uniform(6, 13)), w=2.0, amp=r.uniform(.8, 1.2), taper=(.45, .04), bend=.04)
    for q in ((96, 28, 70, 36, 1.1), (34, 30, 58, 38, 1.0), (164, 28, 190, 36, 1.1), (226, 30, 202, 38, 1.0)): crease(c, *q, 3.0, .10)
    d = np.abs(c.y - yt); k = sstep(2.5, 2.2, d); c.layer(k, CLO, 1.4, keep=.2, shadow=.7, sr=1.8); c.D *= 1 - .45 * np.exp(-((d - 2.5) / .5) ** 2)          # the tie
    c.D *= 1 - .50 * np.exp(-((c.y - yw) / .6) ** 2); [dash(c, c.y - v, c.x * 253.5 / 256, 1.) for v in (yw + 1.5, h - 1.3)]; seamline(c, [(.2, 0), (.2, h)], (1.6,), .5, .7, .4); calm(c); fine(A, 1.05, .95, **FIN)
    T, c = pnt('tie', S, 990, 1870, 24, 20, 8, 62022, smooth=1.2); c.ripple(.10, 6, 3); e = np.minimum(c.y, 20 - c.y); dash(c, e - 2.4, c.x, 1.); calm(c); fine(T, 1.05, 1.0, dirt=.015, wear=.35)
WA = .80 * 128; UA = lambda t: 64 * (np.asarray(t, float) - 1.20); VA = lambda y: (YU + .02 - np.asarray(y, float)) * 64
def paint_apron():
    H = float(VA(YA)); A, c = pnt('apr', S, 1420, 1225, WA, H, 5.6, 62031, smooth=2.4); c.ripple(.10, 9, 6); m_ = WA / 2; y = YU + .02 - c.y / 64; ed = 64 * np.interp(-y, [-YU, -YA], [XA(YU), XA(YA)]); e = ed - np.abs(c.x - m_)
    def fold_(x, y0, y1, d, a, w=3.2): q = S01((c.y - VA(y0)) / (VA(y1) - VA(y0))); z = c.x - m_ - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * np.sin(np.pi * q ** .7) ** 1.2 * np.exp(-(z / w) ** 2)
    for q in ((-38, -.52, -1.50, -4, 1.3), (-20, -.52, -1.15, 4, 1.1), (6, -.60, -1.50, 2, 1.0), (24, -.52, -1.10, -3, 1.0), (37, -.52, -1.52, 4, 1.4)): fold_(*q)
    for a, d in ((-30, -5), (14, 3), (33, 6)): m = c.poly([(m_ + a - .6, VA(-.52)), (m_ + a + .6, VA(-.52)), (m_ + a + d + 2.4, H * .84), (m_ + a + d - 2.4, H * .84)], .8); c.shade(m, .90)
    turned(c, e, 3.8, c.y, 1., 1.5); turned(c, H - c.y, 6.0, c.x); c.D *= 1 - .30 * sstep(VA(-.60), VA(-.52), c.y); calm(c, .2); fine(A, 1.05, .97, celshade=.28, dirt=.015, wear=.40)
    h = (WT - WB) * 64; B, c = pnt('bnd', S, 18, 1760, 384, h, 4.6, 62032, True, 1.6); c.ripple(.20, 2.5, 11); c.H += .8 * np.sin(np.pi * S01(c.y / h)) ** .5; [stitches(c, [(-2, q), (386, q)], (0,)) for q in (2.2, h - 2.2)]
    for x, y0, d, a in ((70, 7, 30, .35), (118, 11, 26, .3), (262, 6, -22, .35), (314, 11, 24, .35), (200, 7, 26, .3)): c.fold((x, y0), (x + d, y0 + 1.5), w=2.6, amp=a, taper=(.2, .1))
    calm(c, .3); fine(B, 1.06, .96, dirt=.015, wear=.35)
    Q, c = pnt('knot', S, 280, 1870, 32, 32, 4.6, 62033, smooth=1.5); c.ripple(.3, 3, 8); c.H += 1.5 * np.sin(np.pi * S01(c.x / 32)) + 1.0 * np.sin(np.pi * S01(c.y / 32)); [c.fold((q, 16), (16 + (q - 16) * .1, 16 + s_ * 9), w=2.3, amp=1.1, taper=(.3, .1)) for q in (2, 30) for s_ in (1, -1)]; e = np.minimum(c.y, 32 - c.y); dash(c, e - 3.2, c.x, 1.); calm(c, .3); fine(Q, 1.06, .96, dirt=.015, wear=.35)
    G, c = pnt('hang', S, 1240, 1870, 60, 22, 5.0, 62034, smooth=1.5); c.ripple(.2, 5, 9); [c.fold((-4, x), (y, x + d), w=2.2, amp=1.0, taper=(.45, .02), bend=.03) for x, d, y in ((8, -1, 34), (14, 1, 44))]; [stitches(c, [(0, x), (57, x)], (0,)) for x in (2.6, 19.4)]; stitches(c, [(57.2, 2.6), (57.2, 19.4)], (0,)); calm(c, .3); fine(G, 1.03, 1.0, dirt=.015, wear=.35)
def paint_v62(): paint_tunic(); paint_under(); paint_apron()
# ================================================================ tunic
full = surf(DP, .040); low = lambda y: float(S01((-.36 - np.mean(y)) / .12)); GN = lambda y: .85 * float(S01((np.mean(y) - YJ) / .5))
bs = lambda t, y: lerp(full(t, max(np.mean(y), -.6)), O_(y) + 0 * np.asarray(t, float), low(y))
sides = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), bs(t, y)); UF = lambda t: 64 * (np.asarray(t, float) - .5)
def edge(T, y, Q): T = np.asarray(T, float); e = pk(Q, y); return np.where(T <= .5, e, np.maximum(T, e))
def acol(T, y):
    """front columns: the one at x .74 follows the side edge of the apron"""
    T = np.asarray(T, float); x = 2 - T; k = np.abs(x); return np.where(k < .97, 2 - np.sign(x) * np.interp(k, [0, .74, .97], [0, XA(y), .97]), T)
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def join(M):
    """tunic and panels meet in one line: same points, same normals"""
    k = (O_(YJ - .12) - O_(YJ + .06)) / .18
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) < .004 and n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])]); M.N[i] = q / np.linalg.norm(q)
    return M
def tunic():
    M = Mesh('StoneFolkTunic', 'Torso'); p = P['dtu']; ys = [1.02, .93, .80, APEX, .46, .28, .10, -.06, -.16, -.22, -.28, -.40, YJ]; vn = vneck(APEX, WIDE, .98); idt = lambda T, y: T
    for at, w in ((lambda T: T, vn), (lambda T: 4 - T, vn), (lambda T: 3 + T, idt), (lambda T: 7 - T, idt)):
        sheet(M, p, 1, .5, TF, ys, sides, TOP, lambda T, y, at=at, w=w: at(w(T, y)), GN, .030, 2, tuck=(1, 0), ends=(0, 0), lp=P['lin'], uf=UF, med=MED(p))
    X0 = .235; X = np.array([X0, X0 + .025, .42, .60, .80, .94, 1.000, 1.014]); H_ = np.array([-.03, 0, .006, .009, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.028, -f + .065), (1.034, 0), (1.028, b - .065), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat(((X - X0) / (1.014 - X0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    b = float(full(np.array([5.1]), 1.0)[0]) + .5; Z = np.array([(1.036, .30), (1.030, b - .065), (1.016, b - .020), (.975, b - .050)]); xs = np.array([-.27, 0, .27]); face(M, np.array([[(x, y, z) for x in xs] for y, z in Z]), *s_.uv(np.repeat((21 + xs * 40)[None], 4, 0), np.repeat(np.array([[36], [52], [55], [59.]]), 3, 1)), (0, 1, 0))
    collar7(M, back=1.225, front=1.150, r0=(.590, .592), r1=(.645, .640), base=.950, half=(156.5, 162.))
    for b in (0, 1): sheet(M, p, 1, .5, np.linspace(1.05, 2.95, 9) + 3 * b, [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: 0 * np.asarray(t, float) + O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.026, .014, .028, .042])), TOP, gain=0, uf=UF)
    return join(M.finish(56))
TP = np.array([.5, .97, 1.03, 1.26, 1.63, 2.0, 2.37, 2.74, 2.97, 3.03, 3.5]); PY = [YJ, -.60, -.72, -.86, -1.0, -1.12, -1.25, -1.38, YB + .02, YB]
RL = lambda y: .62 * float(S01((YJ - np.mean(y)) / .45))          # relief of the panels
def panel_(name, back):
    M = Mesh(name, 'Torso'); p = P['dtu']; Q = EB if back else EF; ew = lambda T, y: np.where(T <= 2, edge(T, y, Q), 4 - edge(4 - T, y, Q)); wp = (lambda T, y: ew(T, y) + 3) if back else (lambda T, y: acol(ew(T, y), y)); off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), O_(y))
    sheet(M, p, 1, .5, TP, PY, off, TOP, wp, RL, .030, 10, ends=(1, 1), uf=UF, med=MED(p), lp=P['lin']); return join(M.finish(56))
# ================================================================ sleeves
def armshell(M, p, prof, ys, inner, line, gain, th=.034):
    """sleeve open at the bottom, with a dark ring inside so nobody looks up into it"""
    off = limb_off(prof, inner); G = limb2(M, p, LT2, ys, off, ys[0], gain=gain, line=line, lp=P['lin'], th=th); T = np.array(LT2 + [4.02]); yb = ys[-1]; o = np.maximum(off(T, yb) - .045, .012); a, b = outline(T, .5, .5, o), outline(T, .5, .5, 0 * T + .004)
    r = [np.stack([w[0], 0 * T + yb + .04 + d, w[1]], 1) for w, d in ((a, 0), (b, .02))]; face(M, r, P['lin'].uv(15 + 12 * np.sin(np.linspace(0, 6, len(T))), 0)[0], P['lin'].uv(0, np.array([6, 24]))[1], (0, -1, 0)); return G, off
SLP = [(JT, .036), (.90, .056), (.70, .080), (.48, .116), (.32, .152), (JS + .05, .180), (JS + .012, .183), (JS, .172)]
def sleeve(M):
    G, _ = armshell(M, P['slv'], SLP, [JT, .95, .80, .62, .44, .29, JS + .012, JS], .30, 3, lambda y: .85 * float(S01((JT - y) / .14)))
    q = np.array([G[0], G[0] * [.92, 1, .92] + [0, .022, 0], G[0] * [.5, 1, .5] + [0, .030, 0], G[0] * [.002, 1, .002] + [0, .030, 0]]); face(M, q, *P['top'].uv(38 + q[..., 0] * 62, 38 + q[..., 2] * 62), (0, 1, 0))
SUP = [(UT, .070), (.20, .060), (YC + .035, .042), (YC, .048), (YC - .035, .042), (.01, .074), (-.20, .102), (-.40, .108), (-.50, .080), (-.545, .050), (-.60, .056), (UB, .046)]
def ribbon(M, p, C, side, out, w, th=.016):
    """flat band of cloth along the points C, closed all round"""
    C, side, out = np.array(C, float), np.asarray(side, float), np.asarray(out, float); n = len(C); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; w = np.broadcast_to(w, n)[:, None]; G = np.stack([C + side * w * a + out * th * b for a, b in ((-.5, 0), (-.46, 1), (.46, 1), (.5, 0), (-.5, 0))], 1); a_, b_ = p.w * .96, p.h
    M.grid(G, p.uv(np.repeat((p.w * .02 + a_ * L / L[-1])[:, None], 5, 1), 0)[0], p.uv(0, np.repeat((b_ * np.array([.06, .10, .90, .94, .06]))[None], n, 0))[1], flip=False); v, f = M.v[-1], M.f[-1]; k = f.min(); g = np.cross(v[f[:, 1] - k] - v[f[:, 0] - k], v[f[:, 2] - k] - v[f[:, 0] - k])
    face_ = (np.linalg.norm(g, axis=1)[:, None] * 0 + g) @ out; t = np.abs(v[f - k].mean(1) @ out - (v @ out).mean()); up = (v[f - k] - C.mean(0)) @ out; top = np.array([len({int(i - k) % 5 for i in r} & {1, 2}) == 2 and not {int(i - k) % 5 for i in r} & {0, 3, 4} for r in f]); M.f[-1] = f if face_[top].sum() > 0 else f[:, ::-1]
    e = G[-1]; face(M, [[e[1], e[2]], [e[0], e[3]]], *p.uv(np.full((2, 2), p.w * .97), np.array([[.1, .9], [.06, .94]]) * p.h), C[-1] - C[-2])
def tiesleeve(M):
    G, off = armshell(M, P['und'], SUP, [UT, .20, YC + .035, YC, YC - .035, .01, -.20, -.40, -.50, -.545, -.60, UB], .45, 3, .55, .028); s2 = 2 ** -.5; n, e = A3(s2, 0, -s2), A3(s2, 0, s2); c = A3(.5, YC, -.5) + n * .070          # knot on the outer front corner: to be seen from the front and from the side
    p = P['tie']; dome(M, p, c, .066, .080, n); at = lambda a, y, o: c + e * a + A3(0, y, 0) + n * o
    ribbon(M, p, [at(-.01, -.005, .022), at(-.075, -.10, .058), at(-.120, -.21, .076), at(-.135, -.32, .078)], e, n, [.060, .100, .116, .122]); ribbon(M, p, [at(.01, -.005, .028), at(.070, -.085, .064), at(.125, -.175, .082), at(.145, -.27, .084)], e, n, [.060, .100, .116, .122])
# ================================================================ apron and band
def apron():
    """same columns, rows and shape as the front of the tunic, .05 further out"""
    M = Mesh('StoneWaistApron', 'Torso'); p, d = P['apr'], P['dtu']; md = MED(d); G_ = .050
    off = lambda t, y: O_(max(y, YB - .2)) + (0 if y > YB else .0) + RL(min(y, YJ)) * (d.rel(UF(t), np.full(len(t), V(max(y, YB + .004)))) - md) + G_ if y <= YJ else 0 * np.asarray(t, float) + O_(YJ) + G_
    sheet(M, p, 1, .5, np.array([1.26, 1.63, 2.0, 2.37, 2.74]), [YU] + PY[:-2] + [YB, -1.60, YA + .015, YA], off, YU + .02, acol, 0, .018, 13, ends=(1, 1), uf=UA, med=0, lp=P['lin']); return M.finish(56)
def band():
    M = Mesh('StoneApronBand', 'Torso'); p = P['bnd']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]; q = [(WT, .116), (WT - .014, .134), (-.32, .140), (-.44, .142), (WB + .012, .138), (WB, .120)]
    sheet(M, p, 1, .5, T, [y for y, _ in q], lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(q, y) - .050, pk(q, y)), WT, None, .40, .03, 0, tuck=(1, 1))
    k, h = P['knot'], P['hang']; z = .5 + .146; y0 = -.365
    for s in (1, -1): pillow(M, k, A3(s * .245, y0 + .020, z), (.450, .285, .074), rot_y(180) @ rot_z(-9 * s), (5, 5), .5, edge=.55)
    pillow(M, k, A3(0, y0, z + .012), (.130, .170, .098), rot_y(180), (4, 4), .4)
    for x0, L, lean, dz in ((-.050, .50, -.110, .0), (.050, .46, .125, .006)): f = np.linspace(0, 1, 5); ribbon(M, h, np.stack([x0 + lean * f, y0 - .03 - L * f, z + .012 + dz + .050 * f], 1), (1, 0, 0), (0, 0, 1), .130 + .045 * f, .018)
    return M.finish(56)
SPEC = dict(StoneFolkTunicFront=dict(pre='FTF', x=(.5, 0., -.5), hinge=YJ, step=.36, rows=3, hem=-1.58, back=0), StoneFolkTunicBack=dict(pre='FTB', x=(.5, 0., -.5), hinge=YJ, step=.51, rows=2, hem=-1.53, back=1), StoneWaistApron=dict(pre='FAP', x=(.5, 0., -.5), hinge=YJ, step=.36, rows=3, hem=-1.58, back=0))          # apron: the places of the front, so both move as one
B62 = dict(StoneFolkTunic=(tunic, S), StoneFolkTunicFront=(lambda: panel_('StoneFolkTunicFront', 0), S), StoneFolkTunicBack=(lambda: panel_('StoneFolkTunicBack', 1), S), **two(S, 'StoneFolkSleeve', 'Arm', sleeve), **two(S, 'StoneTieSleeve', 'Arm', tiesleeve), StoneWaistApron=(apron, S), StoneApronBand=(band, S))
if __name__ == '__main__':
    ms = run('stone62', {S: SIZE}, [paint_v62], B62, [])
    import json, geo, moving_4344 as M4; at = np.array(SIZE, float); M4.SPEC.update(SPEC); D = [M4.skinned(ms[n], s, O_, f'{R}/models/hq_{S}_{n.lower()}.glb', atlas=at) for n, s in SPEC.items()]
    for d in D: d['prefix'] = d['pre']
    json.dump(D, open(f'{R}/models/stone62_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=at); np.savez(f'{R}/models/stone62_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print({n: len(m.F) for n, m in ms.items()}, 'sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))