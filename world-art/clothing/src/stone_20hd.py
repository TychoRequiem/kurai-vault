"""Stone 20 in HD (20-hd.png): short maroon shoulder cape with a hood lying on the back, closed at the neck with a cord and a wooden toggle; mustard sleeveless wrap tunic to mid-thigh with a standing collar, split at the sides. Everything for everyone. Sheet v20.
Parts: StoneCape (torso: cape body, hood, closing), StoneCapeArmR/L (go with the arms); StoneWrapTunic (body to the hinge at y -.50, just under the sash), StoneWrapTunicFront and StoneWrapTunicBack (whole panels, moved by bones: skirt_20.py). Shared: MistWaistWrap, NightSleeve (v09), SandGatherHip, SandGatherLegShort, SandShinWrap, MistCuffSandal, SandFoot.
Cape after leaf_42hd / leaf_45hd: torso part and arm parts read shape and painting at the same place, each ends in a closed round shoulder inside the other, so nothing opens when an arm swings. u = 0 middle of the front, 64 where the arm starts, 128 / 192 outer corners of the arm, 256 end of the arm, 320 middle of the back.
Hood after sand_48hd, its ends run on to the closing. Tunic after mist_15hd: body and panels read ONE painting in two strips (front, back)."""
from hd import *
from scipy.interpolate import PchipInterpolator
from sand_52hd import calm, softfold, dash, turned, seam_, line_, wedge
from sand_07hd import collar7
from sand_48hd import HK as HK48
import leaf_42hd as C2
S, K5, KC = 'v20', 4.9, 5.9; pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
# ================================================================ cape: shape
TC, YH = 1.06, -.12; VY = lambda y: (TC - np.asarray(y, float)) * 64
hem_ = C2._sm([0, 20, 44, 64, 92, 116, 140, 164, 196, 224, 246, 264, 292, 320], [.000, -.020, -.030, .000, .012, -.030, -.004, .014, -.028, .012, -.016, .010, -.012, -.028])
bl = lambda y: float(S01((1.0 - y) / (1.0 - YH)))          # how far a row follows the hem
XQ = ([YH, .30, .60, .80, .92, 1.03], [.500, .420, .325, .260, .215, .190]); xe = lambda y: float(np.interp(np.mean(y), *XQ))          # front edge: closed at the neck, open below, so the wrap shows
FOLDS = [(40, 38, .030, 9), (58, 62, .036, 9), (82, 92, .050, 9), (108, 118, .030, 9), (144, 148, .030, 10), (174, 178, .030, 10), (212, 204, .034, 9), (244, 232, .050, 9), (270, 274, .034, 10), (300, 304, .026, 11)]
PT = ([-.16, .35, .80, 1.0, 1.06], [.215, .205, .176, .126, .108]); PB = ([-.16, .35, .80, 1.0, 1.06], [.240, .194, .174, .156, .138]); PA = ([-.16, .1, .5, .85, 1.0, 1.06], [.300, .225, .135, .080, .048, .040])
def capO(u, y):
    """distance from the box, everywhere on the cape"""
    u = np.asarray(u, float); y = np.mean(y); a = np.interp(y, *PA); mf, mb = sstep(56, 104, u), sstep(264, 216, u); o = lerp(np.interp(y, *PT), a, mf) * (u < 160) + lerp(np.interp(y, *PB), a, mb) * (u >= 160); s = float(S01((.92 - y) / .96)) ** 1.15
    f = sum(k * np.exp(-((u - lerp(a0, a1, S01((.95 - y) / 1.0))) / w) ** 2) for a0, a1, k, w in FOLDS) - .016; c = np.exp(-((u - 128) / 7) ** 2) + np.exp(-((u - 192) / 7) ** 2); return (o + s * f) * (1 - .24 * c)
YS = [1.03, .96, .83, .64, .42, .18, -.02, YH]
CAPH = ([0, .4, .78, .94, 1], [1.084, 1.084, 1.080, 1.068, 1.03]); lift = lambda x: .035 * S01((1 - np.asarray(x, float)) / .6)
RISE = .62; FS = [0, .08, .15, .20, .22]; feps = lambda s: np.interp(s, FS, [0, -.008, -.035, -.080, -.110]); frise = lambda s: RISE * (1 - np.sqrt(1 - np.clip(np.asarray(s) / .2205, 0, 1) ** 2))          # frise: the lower corner of the body part is a quarter round
aeps = lambda s: np.interp(s, [0, .05, .10, .16, .22], [-.026, -.026, -.023, -.012, 0]); yf_ = lambda f: (lambda t, y: y + hem_(f(t)) * bl(y))
# ================================================================ paint
HW, HH = 116, 67          # hood: half, 0 = middle of the back; down = neck, over the crest, rim, lower edge
def light(c, d, q, m):
    """the light stitches of the cape: thread of its own colour over the row that turned() made"""
    thread(c, np.exp(-(d / .42) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m, '#523840', .75)
def paint_cape():
    A, c = pnt('cape', S, 18, 1084, 322, 80, KC, 2001, smooth=2.4); c.ripple(.16, 12, 8); vh = VY(YH + hem_(c.x)); r = np.random.default_rng(20)
    for a0, a1, k, w in FOLDS:          # painted folds follow the shape
        for d in (1, -1): c.fold((a0 + d * 5, VY(.62) + r.uniform(-5, 5)), (a1 + d * 7, 82), bend=.03 * d, w=2.7, amp=20 * k, taper=(.0, .42))
    for a0, a1, w in ((86, 95, 7), (60, 65, 6), (238, 226, 7), (270, 276, 6)):          # crisp shadow beside the big folds, as drawn
        d = np.sign(a1 - a0) or 1; m = c.poly([(a0, VY(.58)), (lerp(a0, a1, .55) + 1, VY(.26)), (a1 + 1, 84), (a1 + d * w, 84), (lerp(a0, a1, .55) + d * w * .55, VY(.24))], .45); c.shade(m, .82)
    e = c.x - 64 * np.interp(TC - c.y / 64, *XQ); h = vh - c.y; turned(c, e, 6.0, c.y); turned(c, h, 6.0, c.x); light(c, e - 4.5, c.y, sstep(4, 6, h)); light(c, h - 4.5, c.x, sstep(4, 6, e)); calm(c); fine(A, 1.05, .98, celshade=.26, wear=.35, dirt=.015)
    A, c = pnt('hod', S, 18, 1574, HW, HH, 5.4, 2002, smooth=2.0); c.ripple(.12, 9, 7); w = np.exp(-(c.x / 62) ** 2)
    for y0, a in ((33.5, 1.7), (41, 1.6), (49, 1.1)): d = c.y - (y0 + 2.5 * w * np.cos(c.x / 30)); c.H += a * np.exp(-(d / 2.6) ** 2) * sstep(74, 46, c.x); c.D *= 1 - .12 * np.exp(-((d - 3.4) / 1.8) ** 2) * sstep(74, 46, c.x)          # soft rings of cloth on the back
    crease(c, 74, 40, 56, 52, 1.0, 2.6, .1); crease(c, 100, 30, 84, 44, .9, 2.4, .1); c.D *= 1 - .22 * sstep(9, 2, c.y); turned(c, 61.5 - c.y, 5.0, c.x); light(c, 58 - c.y, c.x, 1); seamline(c, [(.3, 9), (.3, 62)], (1.7,), .5, .7, .40); calm(c); fine(A, 1.05, 1.0, dirt=.015, wear=.35, celshade=.26)
    D, c = pnt('ctop', S, 680, 1574, 42, 70, 4.6, 2003, smooth=2.2); c.ripple(.12, 12, 10); calm(c); fine(D, 1.04, 1.04, celshade=0, wear=.2, dirt=0)
    L, c = pnt('clin', S, 900, 1574, 60, 60, 4, 2004, smooth=2., col='#9a9a96'); c.ripple(.4, 5, 5); fine(L, .90, .58, twill=.02, dirt=0)
    W, c = pnt('wod', S, 1180, 1574, 8, 20, 8, 2005, smooth=.8, col='#664a30', tint=0); c.H += .3 * c.noise(4, .5); m = c.rect(-1, 8.4, 10, 11.6); c.layer(m, '#2e2522', .6, tint=0); W.done(rough=.92, dirt=.1)
    W, c = pnt('cord', S, 1290, 1574, 20, 30, 7, 2006, smooth=.8, col='#38302d', tint=0); q = ((c.x + c.y * 1.8) / 10.0) % 1; c.H += .9 * np.sin(np.pi * q) ** .7; c.D *= 1 - .4 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); W.done(rough=.9, dirt=.05)
# ================================================================ tunic
TOP = 1.02; V = lambda y: (TOP - y) * 64; YB = -1.58; SLIT = -.36; YJ = -.50          # hem, top of the slits (under the sash), hinge of the moving panels (under the sash)
OQ = [(-.30, .056), (-.42, .078), (YJ, .098), (-.66, .126), (-1.0, .176), (YB, .262)]; O_ = lambda y: pk(OQ, y)          # distance from the body in front and behind, from the waist down: it flares
DP = [(1.02, .068, .118), (.72, .094, .104), (.42, .118, .098), (.18, .112, .094), (.02, .070, .066), (-.10, .046, .044), (-.24, .046, .046), (-.36, .066, .066), (-.60, .11, .11)]
SQ = [(1.0, .026), (.40, .028), (.0, .028), (-.36, .032), (YJ, .046), (-1.0, .098), (YB, .165)]; SD = lambda y: pk(SQ, y)          # the sides, beside the arms
EQ = [(SLIT, .50), (-.41, .64), (-.45, .73), (YJ, .80), (-1.0, .86), (YB, .905)]; E_ = lambda y: pk(EQ, y)          # edge of the slit along the outline: .5 = middle of the side, 1 = corner
APEX, WIDE = .64, .24; NK = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (.98 - APEX)) ** .95          # neck opening
FX = lambda x: 96 - 64 * np.asarray(x, float); BX = lambda x: 288 + 64 * np.asarray(x, float)          # x on the body -> across the painting, front and back
CX_ = PchipInterpolator([-2.2, YB, YJ, -.10, .14, .40, APEX], [.30, .36, .54, .60, .47, .23, 0.])          # edge of the upper front: the diagonal, then down to the hem, a little back to the middle
def paint_tunic():
    """across: u = 64 * (t - .5). 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(YB); J, c = split('dtu', S, [(18, 8), (1004, 8)], 384, H, K5, 2011); c.ripple(.10, 9, 6); y_ = TOP - c.y / 64; f_ = sstep(200, 176, c.x); ed = lambda s_: [(float(FX(s_ * NK(y))), V(y)) for y in np.linspace(1.05, APEX, 9)]
    e, q = line_(c, ed(1) + [(float(FX(-.2)), V(.42))], c.x < FX(NK(np.maximum(y_, APEX)))); on_ = sstep(-.25, .25, e) * f_ * sstep(APEX - .06, APEX, y_); turned(c, e, 6.6, q, on_, 1.7)          # turned edge of the lower front
    P_ = ed(-1) + [(float(FX(CX_(y))), V(y)) for y in np.r_[np.linspace(APEX, YJ, 40), np.linspace(-.58, -1.66, 9)][1:]]; e, q = line_(c, P_, c.x > np.where(y_ > APEX, FX(-NK(y_)), FX(CX_(np.clip(y_, -2.2, APEX))))); on_ = sstep(-.25, .25, e) * f_
    c.D *= 1 - .46 * np.exp(-(np.minimum(e, 0) / 2.4) ** 2) * (1 - on_) * f_          # its shadow on the lower front
    c.layer(on_ * sstep(150, 118, c.x), CLO, 1.8, keep=0, shadow=.75, sr=2.8); turned(c, e, 6.6, q, on_, 1.7); c.D *= 1 + .08 * sstep(6.6, 6.0, e) * on_; c.D *= 1 - .52 * np.exp(-((e + .3) / .55) ** 2) * f_
    for a in ((140, V(.30), 110, V(.10), 1.4), (146, V(.12), 112, V(.02), 1.2), (40, V(.26), 56, V(.08), 1.1), (230, V(.20), 262, V(.02), 1.3), (346, V(.20), 314, V(.02), 1.3)): crease(c, *a, 3.2, .11)          # drawn together by the sash, few and broad
    for x, y0, y1, d, a in ((78, -.46, -1.45, -3, 1.3), (116, -.52, -1.50, 2, 1.1), (146, -.42, -1.40, 4, 1.4), (240, -.42, -1.45, -4, 1.4), (268, -.52, -1.50, -2, 1.1), (312, -.52, -1.50, 2, 1.1), (336, -.42, -1.45, 4, 1.4)): softfold(c, x, y0, y1, d, a)
    for x, d, l in ((52, -3, 24), (124, 4, 28), (150, 4, 22), (236, -3, 26), (276, -2, 20), (340, 3, 26)): wedge(c, x, -.50, d, l)
    seam_(c, [(192, V(.26)), (192, V(SLIT))], (1.6,)); seam_(c, [(.2, V(.26)), (.2, V(SLIT))], (-1.6,))
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): a = c.poly([(x - d, -4), (x + 3.8 * d, -4), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .25); c.layer(a, CLO, .8, keep=.7, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.8 * d, 0), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .4, .40); stitches(c, [(x + 2.4 * d, 0), (x + 2.4 * d, V(.36))], (0,))
    w_ = c.x % 192; w = np.minimum(w_, 192 - w_); e = w - np.interp(c.y, [V(a) for a, _ in EQ], [(b - .5) * 64 for _, b in EQ]); on_ = sstep(V(SLIT) - 1, V(SLIT) + 3, c.y); turned(c, e, 5.0, c.y, on_); turned(c, H - c.y, 6.0, c.x); calm(c); fine(J, 1.05, .98, celshade=.34, dirt=.015, wear=.55)
    L, c = pnt('collar', S, 18, 850, 200, 27, 4.4, 2014, smooth=1.6); c.ripple(.18, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); turned(c, e, 5.0, np.where(c.y < np.minimum(c.x, 200 - c.x), c.x, c.y)); ink(c, [(0, 24.5), (200, 24.5)], .7, .45); calm(c); fine(L, 1.08, .96)
    I, c = pnt('collarin', S, 930, 850, 200, 20, 3.2, 2015, smooth=2, col='#b8b8bc'); c.ripple(.4, 3, 7); seam_(c, [(0, 4.5), (200, 4.5)], (1.6,)); fine(I, 1.02, .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 1600, 850, 42, 60, 3.6, 2016, smooth=2); c.ripple(.2, 7, 6); calm(c); fine(T, 1.05, 1.05); lining(S, 1790, 850, 2017, '#7c7c82')
def paint_v20(): paint_tunic(); paint_cape()
# ================================================================ cape: mesh
def flap(M):
    """the body part runs on over the arm and ends softly under the arm's cloth"""
    p, l = P['cape'], P['clin']; md = MED(p); n = len(YS); S_ = np.array(FS); E = feps(S_); X = 1 + S_
    for sg, U_ in ((-1, X * 64), (1, 320 - X * 64)):
        G, I, Y = [], [], []
        for y in YS: yy = y + hem_(U_) * bl(y); yy = 1.03 - (1.03 - yy) * (1 - frise(S_) / (1.03 - YH)); v = (TC - yy) * U; o = np.maximum(capO(U_, y) + .8 * (p.rel(U_, v) - md) + E, .012); G.append(np.stack([X, yy, sg * (.5 + o)], 1)); I.append(np.stack([X, yy, sg * (.5 + np.maximum(o - .035, .01))], 1)); Y.append(p.uv(U_, v)[1])
        G, I, Y = map(np.array, (G, I, Y)); ux = p.uv(U_, 0)[0]; k = 2; face(M, G, ux, Y, (0, 0, sg)); face(M, I[k:], l.uv(4 + S_ * 60, 0)[0], l.uv(0, np.linspace(3, 57, n - k))[1], (0, 0, -sg)); face(M, [G[-1], I[-1]], ux, np.array([Y[-1], Y[-1] - 3 * p.c.k]), (0, -1, 0)); face(M, np.stack([G[:, -1], I[:, -1]], 1), np.stack([ux[-1:], ux[-1:] - 2 * p.c.k], 1) * np.ones((n, 1)), Y[:, [-1, -1]], (1, 0, 0))
    q = P['ctop']; K = np.array([-1, -.94, -.78, 0, .78, .94, 1.]); H = np.interp(np.abs(K), *CAPH)
    Z = np.array([[(x, h + e - .045 * (abs(k) == 1), k * (.5 - .012 * (abs(k) == 1) + e + float(capO(np.array([x * 64 if k < 0 else 320 - x * 64]), 1.03)[0]))) for x, e in zip(X, E)] for k, h in zip(K, H)]); ux, uy = q.uv(2 + (Z[..., 0] - .36) * 40, 35 + Z[..., 2] * 52); face(M, Z, ux, uy, (0, 1, 0)); L = Z - [0, .035, 0]; face(M, np.stack([Z[:, -1], L[:, -1]], 1), ux[:, [-1, -1]], uy[:, [-1, -1]], (1, 0, 0))
def ballend(M, G, z, d=.60, F=None, B_=None, rad=.69, x0=.5, sd=1, A=(0, 22, 55, 89), pw=.8):
    """round closed shoulder at the joint; shrinks towards the turning point (y .5)"""
    p = P['cape']; F, B_ = (np.concatenate([G[::-1, i], z[1:, i]]) for i in (-1, 0)) if F is None else (F, B_); A = np.radians(A); c0 = A3(0, .5, 0)
    rnd_ = lambda V_: V_ * (rad / np.linalg.norm(V_, axis=-1, keepdims=True)); ring_ = lambda Q, a: (lambda V_: lerp(V_, rnd_(V_), np.sin(a) ** pw))((Q - c0) * [0, 1, 1]) * np.cos(a) + c0 - [x0 + sd * d * np.sin(a), 0, 0]
    for Q, u0, sg in ((F, 64, -1), (B_, 256, 1)): R_ = np.array([ring_(Q, a) for a in A]); u = u0 + sg * np.sin(A) * 30; X = np.repeat(p.uv(u, 0)[0][:, None], len(Q), 1); Y = p.uv(0, np.minimum(np.clip((TC - Q[:, 1]) * U, 1, 68)[None], lerp(68, 58, S01(np.sin(A) * 5))[:, None]))[1]; face(M, R_, X, Y, (-sd, 0, 0))
    k = np.linspace(0, 1, 4); H = np.array([ring_(np.array([lerp(F[0], B_[0], q) for q in k]), a) for a in A]); t = P['ctop']; face(M, H, *t.uv(4 + np.repeat(np.sin(A)[:, None], 4, 1) * 30, 35 + H[..., 2] * 38), (0, -1, 0))
def bodyball(M):
    """the same round shoulder on the body part: sits inside the arm, shows when a clip pulls the arm away"""
    Y = YS[::-1]; f = lambda u, sg: np.array([(0, y + hem_(np.array([u]))[0] * bl(y) + .02, sg * (.44 + float(capO(np.array([u]), y)[0]))) for y in Y] + [(0, np.interp(k, *CAPH) - .055, sg * k * (.44 + float(capO(np.array([u]), 1.03)[0]))) for k in (.94, .78, 0)]); ballend(M, None, None, .48, f(64., -1), f(256., 1), .60, -1.040, -1)
def capehalf(M):
    p = P['cape']; uf_, ub_ = (lambda t: (8 - np.asarray(t, float)) * 64), (lambda t: 320 - (np.asarray(t, float) - 5) * 64); kw = dict(top=TC, gain=.8, th=.035, line=6, lp=P['clin'], tuck=(1, 0), med=MED(p), mod=neckmod(1.0, 1.0))
    wp = lambda T, y: 7 + (T - 7) * (1 - xe(y)); sheet(M, p, 1, .5, 7 + np.array([0, .13, .28, .44, .60, .78, .92, 1.]), YS, lambda t, y: capO(uf_(t), y), warp=wp, yf=yf_(uf_), uf=uf_, ends=(0, 1), **kw)
    kw['line'] = 3; sheet(M, p, 1, .5, 5 + np.array([0, .12, .26, .40, .56, .70, .85, .9999]), YS, lambda t, y: capO(ub_(t), y), yf=yf_(ub_), uf=ub_, **kw); bodyball(M); flap(M)
    X = np.array([.36, .68, .86, 1.0]); K = np.array([-1, -.94, -.78, 0, .78, .94, 1.]); H = np.interp(np.abs(K), *CAPH); q = P['ctop']
    G = np.array([[(x, h + float(lift(x)) * (abs(k) < 1) - (.045 if abs(k) == 1 else 0), k * (.5 - .012 * (abs(k) == 1) + float(capO(np.array([x * 64 if k < 0 else 320 - x * 64]), 1.03)[0]))) for x in X] for k, h in zip(K, H)]); face(M, G, *q.uv(2 + (G[..., 0] - .36) * 60, 35 + G[..., 2] * 52), (0, 1, 0))
AK = [0, 25, 50, 75, 80, 86, 100, 113, 118.5, 125, 150, 166]          # degrees round the neck, 0 = back; hood of Sand 48 with one column more: the end at the closing
HK = [r + [e] for r, e in zip(HK48, [(.19, .87, -.62), (.195, .92, -.635), (.205, .985, -.70), (.225, .975, -.735), (.245, .915, -.745), (.247, .912, -.745), (.268, .850, -.738), (.285, .785, -.72), (.275, .795, -.64)])]
HK[6][9:11] = [(.755, 1.0, -.67), (.49, .885, -.71)]; HK[7][9:11] = [(.77, .94, -.685), (.525, .815, -.70)]; HK[8][9:11] = [(.755, .945, -.615), (.52, .82, -.62)]          # a narrow roll in front
HV = [1, 4, 10, 17, 29.6, 30.6, 45, 61.4, 66]; HE = [0, 0, .06, .065, .065, .060, .042, .014, -.03]; AC = [0, 12.5, 25, 37.5, 50, 63, 75, 80, 86, 100, 113, 118.5, 125, 138, 150, 166]
def hood20(M):
    """hood lying on the back, one closed shape: round the neck, over the shoulders, its two ends meet the closing"""
    p = P['hod']; a = np.r_[-np.array(AC[:0:-1]), AC]; n = len(a); k = np.r_[-np.array(AK[:0:-1]), AK]; G = []; md = MED(p)
    for r, row in enumerate(HK):
        q = np.array(row, float); q = np.r_[q[:0:-1] * [-1, 1, 1], q]; g = PchipInterpolator(k, q)(a)
        if r > 3:          # never inside the cape: over the shoulder it stays on top, on chest and back in front of it
            for v in g:
                x = min(abs(v[0]), .99); zl = .5 + float(capO(np.array([x * 64 if v[2] < 0 else 320 - x * 64]), min(v[1], 1.03))[0]) + HE[r]; yl = float(np.interp(abs(v[2]) / (.5 + float(capO(np.array([x * 64 if v[2] < 0 else 320 - x * 64]), 1.03)[0])), *CAPH)) + float(lift(x)) + HE[r]; dy, dz = yl - v[1], zl - abs(v[2])
                if dy > 0 and dz > 0: (v.__setitem__(1, v[1] + dy) if dy < dz else v.__setitem__(2, v[2] + dz * np.sign(v[2])))
        G.append(g)
    G = np.array(G); u = np.abs(a) / 166 * HW
    for r in (6,): G[r] += np.stack([0 * a, 0 * a, np.cos(np.radians(a))], 1) * (.7 * (p.rel(u, np.full(n, HV[r])) - md))[:, None]
    X, Y = p.uv(np.repeat(np.clip(u, .4, HW - .4)[None], len(HV), 0), np.repeat(np.array(HV)[:, None], n, 1)); face(M, G[1:], X[1:], Y[1:], 'c'); lx, ly = P['clin'].uv(np.stack([30 + 24 * np.sin(np.radians(a) * 3)] * 2), np.stack([0 * a + 8, 0 * a + 40])); M.grid(G[:2], lx, ly, flip=True)
    for j, s_ in ((-1, 1), (0, -1)): o = G[1:, j]; m = len(o); b = np.linspace(o[0], o[-1], m); w = np.radians(166); face(M, np.stack([o, b], 1), np.stack([X[1:, j], X[1:, j] - 14], 1), np.stack([Y[1:, j]] * 2, 1), A3(np.cos(w) * s_, 0, -np.sin(w)))
    return G
def stonecape():
    M = Mesh('StoneCape', 'Torso'); capehalf(M); Q = mirror(M, 'StoneCape', 'Torso'); M.v += Q.v; M.uv += Q.uv; M.f += [f + M.n for f in Q.f]; M.n *= 2; G = hood20(M)
    y = .865; z = -.752; a, m = A3(.262, y, z), A3(0, y - .025, z + .012)          # closing: a cord from side to side, a wooden toggle in the middle
    for s in (1, -1): rod(M, P['cord'], tuple(a * [s, 1, 1]), tuple(m + A3(s * .02, 0, 0)), .021, 6, None, 0, 1); dome(M, P['cord'], a * [s, 1, 1] + A3(0, 0, .012), .040, .026, (0, 0, -1))
    rod(M, P['wod'], tuple(m + A3(.024, .092, -.022)), tuple(m + A3(-.024, -.092, -.022)), .037, 6, None, .20, 2); return M.finish(56)
def capearm(M):
    p = P['cape']; uf_ = lambda t: 192 - np.asarray(t, float) * 64; T = np.array([-.9999, -.84, -.68, -.50, -.30, -.12, -.02, .02, .14, .32, .5, .68, .86, .98, 1.02, 1.12, 1.30, 1.50, 1.68, 1.84, 1.9999])
    G = sheet(M, p, .5, .5, T, YS, lambda t, y: capO(uf_(t), y) + aeps(np.minimum(np.abs(uf_(t) - 64), np.abs(256 - uf_(t))) / 64), TC, gain=.8, th=.035, line=4, lp=P['clin'], med=MED(p), yf=yf_(uf_), uf=uf_)
    e = G[0]; mid_ = A3(-.02, 0, 0); r = lambda k, h: (e - mid_) * [k, 1, k] + mid_ + [0, h, 0]; fix = lambda Q: np.where((np.arange(3) == 0) & np.isin(np.arange(len(Q)), (0, len(Q) - 1))[:, None], -.5, np.where(np.arange(3) == 0, np.maximum(Q, -.5), Q)); q = P['ctop']; z = np.array([e, fix(r(.94, .038)), fix(r(.78, .050)), fix((e - mid_) * [0, 1, 0] + mid_ + [0, .054, 0])]); z[1:, [0, -1], 1] -= .026
    face(M, z, *q.uv(21 + z[..., 0] * 30, 35 + z[..., 2] * 46), (0, 1, 0)); ballend(M, G, z, A=(0, 10, 45, 89), pw=.45)          # its square corner goes round at once: otherwise it pokes out of the chest when the arm swings
# ================================================================ tunic: mesh
full = surf(DP, .040); low = lambda y: float(S01((-.28 - np.mean(y)) / .18)); GN = lambda y: .85 * float(S01((np.mean(y) - YJ) / .5))          # no relief at the join: there both edges are straight lines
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
def wraptunic():
    M = Mesh('StoneWrapTunic', 'Torso'); p = P['dtu']; ys = [1.02, .93, .80, APEX, .48, .32, .16, .02, -.12, -.24, SLIT, -.41, -.45, YJ]; vn = vneck(APEX, WIDE, .98); fw = lambda T, y: vn(T, y) if y > 0 else edge(T, y)
    for at, w in ((lambda T: T, fw), (lambda T: 4 - T, fw), (lambda T: 3 + T, edge), (lambda T: 7 - T, edge)):          # front right, front left, back left, back right: each from the slit to the middle
        sheet(M, p, 1, .5, TF, ys, sides, TOP, lambda T, y, at=at, w=w: at(w(T, y)), GN, .030, 4, tuck=(1, 0), ends=(-1, 0), lp=P['lin'], uf=UF, med=MED(p))
    X0 = .235; X = np.array([X0, X0 + .025, .42, .60, .80, .94, 1.000, 1.014]); H_ = np.array([-.03, 0, .006, .009, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder: one smooth piece from front to back
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.028, -f + .065), (1.034, 0), (1.028, b - .065), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat(((X - X0) / (1.014 - X0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    b = float(full(np.array([5.1]), 1.0)[0]) + .5; Z = np.array([(1.036, .30), (1.030, b - .065), (1.016, b - .020), (.975, b - .050)]); xs = np.array([-.27, 0, .27]); face(M, np.array([[(x, y, z) for x in xs] for y, z in Z]), *s_.uv(np.repeat((21 + xs * 40)[None], 4, 0), np.repeat(np.array([[36], [52], [55], [59.]]), 3, 1)), (0, 1, 0))          # between the shoulders, behind the collar
    collar7(M, back=1.262, front=1.175, r0=(.590, .604), r1=(.648, .645), base=.950, half=(156.5, 162.))
    for b in (0, 1): sheet(M, p, 1, .5, np.linspace(1.05, 2.95, 9) + 3 * b, [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: 0 * np.asarray(t, float) + O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.030, .016, .034, .050])), TOP, gain=0, uf=UF)          # lip behind the top of each panel: no light through the join
    return join(M.finish(56))
TP = np.array([.5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5]); PY = np.linspace(YJ, YB, 10)
def panel_(name, back):
    """one whole panel, 10 columns by 9 rows: outside, thin folded edge and inside in the lining colour are one closed skin. Bones: skirt_20.py"""
    M = Mesh(name, 'Torso'); p = P['dtu']; wp = lambda T, y: np.where(T <= 2, edge(T, y), 4 - edge(4 - T, y)) + 3 * back; off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), O_(y))
    sheet(M, p, 1, .5, TP, PY, off, TOP, wp, lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), .030, 10, ends=(1, 1), uf=UF, med=MED(p), lp=P['lin']); return join(M.finish(56))
B20 = dict(StoneCape=(stonecape, S), **two(S, 'StoneCapeArm', 'Arm', capearm, cr=56), StoneWrapTunic=(wraptunic, S), StoneWrapTunicFront=(lambda: panel_('StoneWrapTunicFront', 0), S), StoneWrapTunicBack=(lambda: panel_('StoneWrapTunicBack', 1), S))
if __name__ == '__main__':
    ms = run('stone20', {S: (2048, 2048)}, [paint_v20], B20, [])
    import skirt_20; skirt_20.write(ms, S)
