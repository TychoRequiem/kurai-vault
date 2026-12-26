"""Cloud 68 in HD (68-hd.png), tea house server, townswoman, everything for everyone: straw crossover blouse with wide elbow sleeves, short crimson waistcoat (open, no collar), long charcoal pleated skirt to the ankle, white socks in plain black cloth shoes. Sheet v68 (2048 x 2048).
Parts: CloudServerBlouse (ends flat under the sash), CloudServerSleeveR/L, CloudWaistcoat, CloudPleatSkirtFront and CloudPleatSkirtBack (whole panels with bones, SPEC below; the front lies over the back and both go round the whole side, so a walk shows no legs), CloudClothShoeR/L (with the sock).
Not here: MistWaistWrap (shared). Drawn: cloud29_shirt for the blouse, leaf43_pants in the dye of the skirt under it.
After cloud_29hd.py (blouse under an open jacket), stone_24hd.py / sand_48hd.py (long panels), hd.py sandal2 (shape of a foot). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash
from mist_18hd import turned, line_, seam_
from mist_17hd import soft
from stone_19hd import same, uf_, pk
from cloud_25hd import white
from cloud_26hd import files
from cloud_29hd import shoulders
from cloud_66hd import cool
S, KB, KS, KW = 'v68', 4.7, 3.95, 4.7; SIZE = (2048, 2048); TOP = 1.02; V = lambda y: (TOP - y) * 64; F_ = lambda t: float(uf_(t))
TW = 1.055          # upper edge of the painting of the waistcoat
SOCK = same('#dedcd8')          # painted, not dyed
HB = -.40; APEX, WIDE, XV, WR = .66, .33, .74, -.16          # blouse: end under the sash, neck opening, where the band goes under the sash
JH = -.10; XE = lambda y: np.interp(y, [JH, 1.0], [.430, .365])          # waistcoat: hem, half of its opening
SH = -.04          # hem of the sleeve on the arm
YU, YJ, YB = -.40, -.47, -2.48          # skirt: still top edge under the sash, hinge, hem
# ---------------------------------------------------------------- paint
def paint_blouse():
    H = V(HB); J, c = split('blo', S, [(18, 8), (1000, 8)], 384, H, KB, 68001); c.ripple(.06, 9, 6)
    for a in ((F_(2.70), .40, F_(2.10), .16, .9), (F_(2.60), .10, F_(1.90), -.02, .8), (F_(1.40), .40, F_(1.70), .20, .7)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .08, 4.4, 1.3 * a[4])
    for x, d, a in ((72, 5, .9), (96, -4, .8), (118, 5, .9)): soft(c, (x, V(-.08)), (x + d, V(.14)), .05, 3.4, 1.1 * a)          # held in by the sash
    for pts in ([(96 + 64 * .40, V(.95)), (96, V(APEX)), (96 - 64 * XV, V(WR))], [(96 - 64 * .40, V(.95)), (96, V(APEX - .04))]): d, _, _ = c.dist(pts); c.D *= 1 - .30 * np.exp(-((np.abs(d) - 6.4) / 1.9) ** 2) * (np.abs(d) > 6.0)
    calm(c, .12); fine(J, 1.03, .97, celshade=.18, dirt=.01, wear=.30)
    T, c = pnt('should', S, 700, 1385, 42, 60, 3.4, 68002, smooth=2); calm(c, .12); fine(T, 1.04, 1.04, celshade=.16, dirt=.01); lining(S, 1060, 1385, 68003, '#8f8a80')
    L, c = pnt('lap', S, 18, 1960, 300, 13, 5.2, 68004, smooth=1.3); c.ripple(.14, 3, 9); c.H += .6 * np.sin(np.pi * S01(c.y / 13)) ** .5; [stitches(c, [(0, y_), (300, y_)], (0,)) for y_ in (2.1, 10.9)]; calm(c, .12); fine(L, 1.06, 1.02, celshade=.12, dirt=.01, wear=.35)
    h = (1.036 - SH) * 64; A, c = pnt('slv', S, 18, 1385, 128, h, 5.1, 68005, smooth=2.4); c.ripple(.08, 9, 6)
    for a in ((24, 12, 50, 26, 1.0), (104, 10, 82, 26, .9), (38, 26, 46, 64, 1.1), (88, 24, 80, 64, 1.1), (112, 24, 116, 66, .9), (62, 40, 60, 66, .8)): soft(c, (a[0], a[1]), (a[2], a[3]), .06, 4.0, 1.3 * a[4])
    m = c.poly([(74, 20), (86, h + 4), (76, h + 4)], .6); c.shade(m, .92); seam_(c, [(127.6, 0), (127.6, h)], ()); turned(c, h - c.y, 5.8, c.x); calm(c, .12); fine(A, 1.05, .97, celshade=.18, dirt=.01, wear=.30)
def paint_waistcoat():
    V = lambda y: (TW - y) * 64; H = V(JH); J, c = split('wst', S, [(18, 1030), (1000, 1030)], 384, H, KW, 68011); c.ripple(.06, 9, 6); y_ = TW - c.y / 64; f = c.x < 192
    for a in ((F_(1.05), .40, F_(1.34), .16, .9), (F_(2.95), .40, F_(2.66), .16, .9), (F_(4.08), .46, F_(4.46), .16, 1.0), (F_(5.92), .46, F_(5.54), .16, 1.0), (F_(4.10), .10, F_(4.42), -.04, .7), (F_(5.90), .10, F_(5.58), -.04, .7)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .08, 4.4, 1.3 * a[4])
    for x in (192, .2): seamline(c, [(x, V(.30)), (x, H)], (1.6,), .5, .7, .36)
    seam_(c, [(288, 0), (288, H)], (1.7,), .5, .8, .44); turned(c, np.where(f, np.abs(c.x - 96) - XE(y_) * 64, 99), 5.2, c.y, f * 1.); turned(c, H - c.y, 5.6, c.x * 382.2 / 384)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): q = [(x + 4.8 * d, -2), (x + 4.8 * d, V(.36)), (x + .8 * d, V(.25)), (x - 6 * d, V(.20))]; ink(c, q, .5, .42); c.seam(q, .6, .5, False); stitches(c, [(x + 3.0 * d, -2), (x + 3.0 * d, V(.35)), (x - .8 * d, V(.26))], (0,))          # turned armholes
    calm(c, .15); fine(J, 1.05, .98, celshade=.20, dirt=.01, wear=.35)
    T, c = pnt('jsh', S, 880, 1385, 42, 60, 3.4, 68012, smooth=2); c.ripple(.08, 7, 6); ink(c, [(35.4, -2), (35.4, 62)], .5, .40); stitches(c, [(37.2, 0), (37.2, 60)], (0,)); calm(c, .15); fine(T, 1.05, 1.05, celshade=.14, dirt=.01)
    Q, c = pnt('jlin', S, 1180, 1385, 30, 30, 3, 68013, smooth=2, col='#8a8a8a'); c.ripple(.2, 5, 5); clean(Q, 1, 1, dirt=0, pad=10)
# skirt: pleats that open towards the hem; t round the body, front .06 to 3.94, back 3.06 to 6.94
PF, PB = [.5, 1.32, 1.76, 2.24, 2.68, 3.5], [4.48, 5.0, 5.52]; TF0, TB0 = 0., 3.; VS = lambda y: (YU + .02 - np.asarray(y, float)) * 64
OPEN_ = lambda y: S01((-.60 - np.asarray(y, float)) / 1.88) ** 1.1; W_ = lambda y: .006 + .072 * OPEN_(y); D_ = lambda y: .062 * OPEN_(y)          # half width and depth of a pleat
def paint_skirt():
    H = float(VS(YB)); wd = 252
    for n, x0, t0, PL, seed in (('skf', 18, TF0, PF, 68021), ('skb', 1034, TB0, PB, 68022)):
        A, c = pnt(n, S, x0, 456, wd, H, KS, seed, smooth=2.2); c.ripple(.08, 11, 6); y = YU + .02 - c.y / 64; w = W_(y) * 64; lo = sstep(VS(-.50), VS(-.62), c.y)
        for p in PL:
            z = c.x - 64 * (p - t0); a = np.abs(z); in_ = sstep(w + .15, w - .15, a) * lo; k = OPEN_(y)
            c.H += (1.1 * np.exp(-np.maximum(a - w, 0) / 5.0) * (a >= w) + 0) * lo; c.D *= 1 - in_ * (.34 + .22 * k * (1 - a / np.maximum(w, .3))).clip(0, .62); c.D *= 1 - .50 * np.exp(-((a - w) / .42) ** 2) * lo; c.D *= 1 - .10 * np.exp(-np.maximum(a - w, 0) / 4.) * (a > w) * lo; c.D *= 1 + .06 * np.exp(-((a - w - 2.0) / 1.3) ** 2) * lo
            c.H -= 1.0 * in_; dash(c, a - w - 1.9, c.y, lo * sstep(VS(-.98), VS(-.90), c.y))          # sewn down on the hip
        for t, d, a in ((.80, 1, .7), (1.54, -1, .8), (2.0, 1, .7), (2.46, 1, .8), (3.2, -1, .7), (4.24, -1, .8), (4.74, 1, .7), (5.26, -1, .7), (5.76, 1, .8)):
            if t0 + .1 < t < t0 + 3.85: soft(c, (64 * (t - t0), VS(-.60)), (64 * (t - t0) + 3 * d, VS(-2.1)), .02, 5.0, 1.1 * a)          # one soft fold in each flat strip
        for e in (c.x - 64 * .06, 64 * 3.94 - c.x): turned(c, e, 4.2, c.y)
        turned(c, H - c.y, 6.2, c.x); c.D *= 1 - .36 * sstep(VS(-.64), VS(-.51), c.y); calm(c, .12); fine(A, 1.06, .97, celshade=.16, dirt=.01, wear=.35)
RIM = lambda x: np.interp(x, [0, 32, 60, 70, 78, 86, 96, 106, 114, 122, 132, 160, 192, 224, 256], [30, 32, 33.5, 34.6, 39.5, 43, 44, 43, 39.5, 34.6, 33.5, 32, 30, 28.5, 30])          # upper edge of the shoe: a round cut over the instep
def paint_shoe():
    A, c = pnt('sho', S, 700, 1620, 256, 54, 5.0, 68031, True, 1.7, SOCK, 0); c.Cl = 1 + 0 * c.H; c.ripple(.16, 8, 4)
    for x0, y0, x1, y1 in ((20, 14, 44, 19), (74, 17, 100, 21), (118, 24, 96, 29), (150, 15, 172, 20), (208, 18, 236, 23), (84, 26, 104, 31)): soft(c, (x0, y0), (x1, y1), .1, 1.9, .9)          # sock, a little loose
    ink(c, [(-2, 3.6), (258, 3.6)], .4, .34); stitches(c, [(-2, 2.4), (258, 2.4)], (0,)); d = c.y - RIM(c.x); m = sstep(-.2, .2, d); c.layer(m, CLO, 1.8, tint=1, shadow=.75, sr=1.9); turned(c, np.where(d > -.3, d, 99), 2.6, c.x, 1., 1.2); c.D *= 1 - .5 * np.exp(-(d / .4) ** 2)
    seam_(c, [(224, 28), (224, 56)], (1.5,), .5, .7, .42); soft(c, (80, 52), (92, 47), .1, 2.2, .7); soft(c, (112, 52), (101, 47), .1, 2.2, .7); calm(c, .2); fine(A, 1.06, .96, twill=.016, celshade=.16, dirt=.01, wear=.35)
    B, c = pnt('sol', S, 700, 1920, 256, 7, 5.0, 68032, True, .8, '#a8a8a8'); ink(c, [(-2, 1.2), (258, 1.2)], .5, .6); fine(B, 1., .85, twill=0, celshade=0, dirt=.05, rough=.85)
    Q, c = pnt('blk', S, 1440, 1385, 30, 30, 3, 68033, smooth=2, col='#8a8a8a'); clean(Q, 1, 1, dirt=.05, pad=10)
# ---------------------------------------------------------------- blouse
DP = [(1.02, .064, .066), (.72, .074, .070), (.40, .082, .076), (.10, .090, .082), (-.02, .092, .084), (-.08, .076, .072), (-.14, .058, .056), (HB, .052, .052)]; SQ = [(1.0, .016), (.40, .022), (.0, .030), (-.14, .024), (HB, .022)]
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y)); TF = np.array([.5, .97, 1.03, 1.15, 1.31, 1.48, 1.66, 1.84, 1.9999]); FX = lambda y, x1, y1: lerp(.40, x1, np.clip((.95 - y) / (.95 - y1), 0, 1) ** .96)
def band(M):
    """collar: one strip from the crossing over the wearer's right shoulder, behind the neck, down over the left one and across to the right hip; close to the neck, the waistcoat lies over it"""
    f = lambda y: -float(FX(y, -XV, WR)); dn = np.linspace(.86, WR, 10); up = np.linspace(APEX - .05, .86, 5)
    a = [on(bs, float(FX(y, .01, APEX - .05)), y, -.004) for y in up]; n = [(0, .06, -1)] * 5; o = [(.440, .985, -.590), (.530, 1.075, -.446), (.624, 1.122, -.13), (.624, 1.138, .17), (.488, 1.145, .456), (.252, 1.146, .606)]; m = [(.10, .35, -.93), (.45, .60, -.62), (.86, .40, -.35), (.97, .20, .1), (.74, .10, .66), (.35, .06, .93)]; K = lambda q: [(-x, y, z) for x, y, z in q[::-1]]
    strip3(M, 'lap', a + o + [(0, 1.146, .640)] + K(o) + [on(bs, f(y), y, .003 - .020 * float(S01((.02 - y) / .10))) for y in dn], n + m + [(0, .06, 1)] + K(m) + [(0, .06, -1)] * 10, [.195], .026)
def blouse():
    M = Mesh('CloudServerBlouse', 'Torso'); p = P['blo']; vn = vneck(APEX, WIDE)
    for at, w, ys in ((lambda T: T, vn, 0), (lambda T: 4 - T, vn, 0), (lambda T: 3 + T, None, 1), (lambda T: 7 - T, None, 1)): sheet(M, p, 1, .5, TF, [1.02, .92, .80, APEX, .46, .26, .08, -.02, -.08, -.14, HB] if not ys else [1.02, .60, .10, -.02, -.14, HB], bs, TOP, lambda T_, y, at=at, w=w: at(w(T_, y) if w else T_), lambda y: .8 if y > -.05 else .3, .034, tuck=(1, 0), uf=uf_, med=MED(p), mod=neckmod(1.0, 1.0, .36))
    shoulders(M, P['should'], .36, lambda x: float(bs(np.array([2 - x]), 1.0)[0]), lambda x: float(bs(np.array([5 + x]), 1.0)[0])); band(M); return M.finish(56)
TS = [.02, .5, .97, 1.03, 1.35, 1.66, 1.97, 2.03, 2.5, 2.97, 3.03, 3.34, 3.65, 3.97, 4.02]
def sleeve(M):
    p = Half(P['slv']); G = sheet(M, p, .5, .5, TS, [1.036, .95, .80, .62, .44, .28, .12, SH + .02, SH], limb_off([(1.036, .034), (.90, .056), (.65, .096), (.40, .142), (.15, .192), (SH, .232)], .16), 1.036, gain=lambda y: .8 * float(S01((1.036 - y) / .14)), line=5, th=.034, lp=P['lin']); r = G[0]; flat(M, [r, r * [.95, 1, .95] + [0, .022, 0], r * [.80, 1, .80] + [0, .034, 0], r * [.45, 1, .45] + [0, .040, 0], r * [0, 1, 0] + [0, .041, 0]], p, (0, 1, 0))
# ---------------------------------------------------------------- waistcoat
JP = [(1.02, .128, .128), (.72, .142, .134), (.40, .152, .144), (.10, .168, .160), (JH, .186, .178)]; JQ = [(1.0, .046), (.40, .056), (.0, .094), (JH, .132)]; jf0 = surf(JP, .040); jf = lambda t, y: np.maximum(jf0(t, y), np.maximum(full(t, y) + .036, pk([(.30, .06), (JH, .150)], y))); jb = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(JQ, y), jf(t, y))
def waistcoat():
    M = Mesh('CloudWaistcoat', 'Torso'); p = P['wst']; ys = [1.045, .955, .84, .70, .52, .34, .16, .02, JH + .012, JH]; T = np.array([.5, .97, 1.03, 1.18, 1.34, 1.48, 1.62]); w = lambda T, y: np.where(T > 1.03, 1.03 + (T - 1.03) / .59 * (.97 - float(XE(np.mean(y)))), T); k = dict(uf=uf_, med=MED(p), lp=P['jlin'], tuck=(1, 0))
    L = 4 - T[::-1]; L[-1] = 3.4999
    sheet(M, p, 1, .5, T, ys, jb, TW, w, .8, .036, 9, ends=(0, 1), **k); sheet(M, p, 1, .5, L, ys, jb, TW, lambda T_, y: 4 - w(4 - T_, y), .8, .036, 9, ends=(1, 0), **k)
    sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.27, 4.51, 4.75, 5.0, 5.25, 5.49, 5.73, 5.97, 6.03, 6.4999], ys, jb, TW, None, .8, .036, 4, mod=neckmod(1.045, 1.045, .36), **k)
    x = np.linspace(-.40, .40, 9); z = np.array([.5 + float(jb(np.array([5 + v]), 1.0)[0]) for v in x]); N_ = np.stack([np.stack([x, 0 * x + y, q], 1) for y, q in ((1.066, 0 * z + .30), (1.074, z - .16), (1.076, z - .070), (1.058, z - .014), (1.020, z - .004))]); a, b = P['jsh'].uv(np.repeat(np.linspace(6, 32, 9)[None], 5, 0), np.repeat(np.array([[30.], [36], [50], [54], [57]]), 9, 1)); face(M, N_, a, b, (0, 1, .4))          # behind the neck
    shoulders(M, P['jsh'], .372, lambda x: float(jb(np.array([2 - x]), 1.0)[0]), lambda x: float(jb(np.array([5 + x]), 1.0)[0]), .034); return M.finish(56)
# ---------------------------------------------------------------- skirt
OQ = [(YU, .064), (YJ, .078), (-.62, .112), (-1.0, .164), (-1.5, .222), (-2.0, .274), (YB, .322)]; O_ = lambda y: pk(OQ, y); OS = lambda y: pk([(YU, .046), (YJ, .056), (-.62, .086), (-1.0, .140), (-1.5, .206), (-2.0, .264), (YB, .318)], y)
YP = [YU, YJ, -.58, -.76, -1.0, -1.28, -1.58, -1.88, -2.18, YB]
cols = lambda L, PL: [(q, 0, 0) if q not in PL else (q, s, 1) for q in L for s in ((0,) if q not in PL else (-1, 0, 1))]
CF_, CB_ = cols([.06, .5, .97, 1.03, 1.32, 1.54, 1.76, 2.0, 2.24, 2.46, 2.68, 2.97, 3.03, 3.5, 3.94], PF), cols([3.06, 3.5, 3.97, 4.03, 4.48, 4.74, 5.0, 5.26, 5.52, 5.97, 6.03, 6.5, 6.94], PB)
def panel_(name, back):
    """front or back: round both sides too, one closed skin (outside, turned edges, lining); the pleats are real steps in the hem"""
    M = Mesh(name, 'Torso'); p = P['skb' if back else 'skf']; C, PL, t0 = (CB_, PB, TB0) if back else (CF_, PF, TF0); q, s = np.array([a for a, _, _ in C]), np.array([b for _, b, _ in C], float)
    def off(t, y):
        t = np.asarray(t, float); d = np.min([np.abs(t - a) for a in PL], 0); o = np.where(side6(t % 6), OS(y) - (.056 if back else 0), O_(y)); return o - float(D_(np.mean(y))) * np.where(side6(t % 6), .4, 1.) * np.clip(1 - d / float(W_(np.mean(y))), 0, 1)
    c_, up = (5, .30) if back else (2, .22); yf = lambda t, y: y + up * float(S01((YJ - y) / (YJ - YB))) ** 2 * S01((np.abs(np.asarray(t, float) - c_) - 1.45) / .49) ** 1.5          # hem rises towards the hidden side edge: that corner sinks when a leg swings
    sheet(M, p, 1, .5, q + s * .001, YP, off, YU + .02, lambda T, y: q + s * float(W_(np.mean(y))), lambda y: .45 * float(S01((YJ - np.mean(y)) / .40)), .024, 10, ends=(1, 1), uf=lambda t: 64 * (np.asarray(t, float) - t0), med=MED(p), lp=P['jlin'], yf=yf); return M.finish(50)
SPEC = dict(CloudPleatSkirtFront=dict(pre='PSF', x=(.55, 0., -.55), hinge=YJ, step=.50, rows=4, hem=YB, back=0), CloudPleatSkirtBack=dict(pre='PSB', x=(.55, 0., -.55), hinge=YJ, step=.50, rows=4, hem=YB, back=1)); TUNE = dict(CloudPleatSkirtFront=dict(Edge=.05), CloudPleatSkirtBack=dict(Edge=.05, Air=.95))
# ---------------------------------------------------------------- shoe with sock
RS = [(-.20, .026, 0, .2), (-.212, .040, 0, 1), (-.36, .040, 0, 10), (-.52, .042, 0, 20), (-.62, .046, .0, 26.5), (-.70, .054, .035, 32), (-.755, .060, .105, 37), (-.805, .066, .190, 42), (-.855, .070, .270, 47), (-.900, .072, .322, 51), (-.935, .066, .335, 53.6)]          # y, distance, how far the toe stands out, place in the painting
TL_ = [.02, .35, .75, .97, 1.03, 1.16, 1.32, 1.5, 1.68, 1.84, 1.97, 2.03, 2.4, 2.8, 2.97, 3.03, 3.3, 3.5, 3.7, 3.97, 4.02]
def shoe(M):
    p, b, T = P['sho'], P['sol'], np.array(TL_); fr = np.where((T % 4 > 1) & (T % 4 < 2), np.sin(np.pi * np.clip(T % 4 - 1, 0, 1)), 0.); ring_ = lambda y, o, e: (lambda q: np.stack([q[0], 0 * T + y, q[1]], 1))(outline(T, .5, .5, rnd(T, o, .8) + e * fr ** .34))
    G = np.array([ring_(y, o + .35 * 0, e) for y, o, e, _ in RS]); g = np.array([p.rel(T * 64, np.full(len(T), v)) for *_, v in RS]) - MED(p); d = G * [1, 0, 1]; G = G + d / np.linalg.norm(d, axis=-1, keepdims=True) * (.45 * g * (np.arange(len(RS)) > 0)[:, None])[..., None]
    face(M, G, p.uv(T * 64, 0)[0], p.uv(0, np.array([v for *_, v in RS]))[1], 'c'); e = G[0]; face(M, [e * [.9, 1, .9] - [0, .01, 0], e], p.uv(T * 64, 0)[0], p.uv(0, np.array([1.6, .3]))[1], (0, 1, 0))
    L = [ring_(y, o, e) for y, o, e in ((-.930, .072, .340), (-.940, .088, .356), (-.992, .088, .356), (-1.006, .070, .340))]; face(M, L, b.uv(T * 64, 0)[0], b.uv(0, np.array([.3, 1.2, 5.6, 6.7]))[1], 'c'); q = P['blk']
    f = L[-1]; uv = lambda r: q.uv(15 + r[..., 0] * 18, 15 + r[..., 2] * 14); B_ = np.array([f, f * [0, 1, 0]]); face(M, B_, *uv(B_), (0, -1, 0)); B_ = np.array([L[0], L[0] * [.6, 1, .6]]); face(M, B_, *uv(B_), (0, 1, 0))
B68 = dict(CloudServerBlouse=(blouse, S), **two(S, 'CloudServerSleeve', 'Arm', sleeve), CloudWaistcoat=(waistcoat, S), CloudPleatSkirtFront=(lambda: panel_('CloudPleatSkirtFront', 0), S), CloudPleatSkirtBack=(lambda: panel_('CloudPleatSkirtBack', 1), S), **two(S, 'CloudClothShoe', 'Leg', shoe, cr=56))
if __name__ == '__main__':
    ms = run('cloud68', {S: SIZE}, [paint_blouse, paint_waistcoat, paint_skirt, paint_shoe], B68, []); 'paint' in sys.argv and (white(S), cool(S)); files(ms, 68, SPEC, {n: O_ for n in SPEC}, SIZE)
