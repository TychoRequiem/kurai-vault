"""Stone 63 in HD (63-hd.png): mustard sleeveless tunic to mid-thigh under the maroon wound sash (shared); over the wearer's RIGHT shoulder and arm one big dark brown cloak to the knee, front and back, held at the left of the neck with a cord and a wooden ring, light stitching along its edges. Everything for everyone. Sheet v63.
Parts: StoneSideCloak (torso: shoulder, chest, back, side, ring), StoneSideCloakArmR (goes with the right arm, hem just under the hand), StoneSideCloakHang (moving: from y -.50 to the knee, front and back in ONE part with bones, column 1 = front, column 2 = back, closed round the outside of the leg; "Sides" of ClothMotion); StoneRoundTunic, StoneRoundTunicFront, StoneRoundTunicBack (moving, after stone_20hd.py).
The cloak is one painting: u = 0 inner edge in front, U1 where the arm starts, U1 + 64 / + 128 outer corners of the arm, U2 where the arm ends, then the back. All three parts read shape and painting at the same place. Shoulder joint after stone_20hd.py / leaf_42hd.py."""
from hd import *
from scipy.interpolate import PchipInterpolator
from sand_52hd import calm, softfold, dash, turned, seam_, line_, wedge
from mist_17hd import soft
import stone_20hd as T20
import moving_4344 as M4
S, KC = 'v63', 4.9; T20.OQ[:] = [(-.30, .056), (-.42, .078), (-.50, .098), (-.66, .118), (-1.0, .150), (T20.YB, .205)]; pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
# ================================================================ cloak: shape
TC, YJ, YH, YA = 1.06, -.50, -1.95, -1.05          # top of the painting, hinge, hem at the knee, hem of the arm part
X0 = -.44; U1 = (1 - X0) * 64; U2 = U1 + 192; WU = U2 + U1 - 4; VY = lambda y: (TC - np.asarray(y, float)) * 64
UFR = lambda x: (np.asarray(x, float) - X0) * 64; UBK = lambda x: U2 + (1 - np.asarray(x, float)) * 64
YE = lambda x, lo: 1.03 - lo * (1 - S01((np.asarray(x, float) + .40) / .82)) ** 1.25          # upper edge: from the neck down to the ring
XF = PchipInterpolator([-2.2, YH, -1.0, YJ, -.2, .1, .4, .7, .92, 1.1], [.41, .42, .44, .44, .40, .27, .06, -.19, -.37, -.40]); XB = PchipInterpolator([-2.2, YH, -1.0, YJ, -.2, .1, .4, .7, .92, 1.1], [.34, .34, .32, .30, .26, .15, -.02, -.20, -.34, -.37])
dn = lambda x, y, lo: y - (1.03 - YE(x, lo)) * float(S01((np.mean(y) - .45) / .58)) ** 1.3          # rows sink to that edge
LF, LB_ = .15, .07
hem_ = T20.C2._sm([0, 60, 78, 96, 118, 140, 164, 190, 216, 242, 262, 284, 300, 322, WU], [-.01, .0, -.035, .012, -.030, -.004, .016, -.026, .010, -.018, .012, -.030, .008, -.030, -.01])
FOLDS = [(66, 68, .055, 7), (92, 96, .055, 8), (120, 126, .050, 8), (148, 150, .030, 9), (178, 180, .038, 9), (214, 212, .030, 9), (244, 238, .055, 8), (272, 268, .050, 8), (300, 303, .060, 7), (322, 324, .03, 7)]
PT = ([YH, -1.58, -1.0, YJ, -.1, .4, .8, 1.0, 1.06], [.400, .360, .280, .212, .205, .188, .164, .126, .108]); PB = ([YH, -1.58, -1.0, YJ, -.1, .4, .8, 1.0, 1.06], [.400, .360, .280, .212, .200, .172, .160, .150, .138]); PA = ([-1.1, -.6, -.16, .1, .5, .85, 1.0, 1.06], [.345, .310, .270, .215, .135, .080, .048, .040])
SD = [(1.06, .044), (1.0, .055), (.8, .085), (.5, .105), (.05, .150), (-.1, .166), (-1.0, .166), (-1.12, .175), (-1.5, .275), (YH, .385)]          # its side under the arm
def capO(u, y):
    """distance from the box, everywhere on the cloak"""
    u = np.asarray(u, float); y = np.mean(y); a = np.interp(y, *PA); mf, mb = sstep(U1 - 8, U1 + 42, u), sstep(U2 + 8, U2 - 42, u); o = lerp(np.interp(y, *PT), a, mf) * (u < U1 + 96) + lerp(np.interp(y, *PB), a, mb) * (u >= U1 + 96); s = float(S01((.92 - y) / 1.35)) ** 1.1
    f = sum(k * np.exp(-((u - lerp(a0, a1, S01((.95 - y) / 2.2))) / w) ** 2) for a0, a1, k, w in FOLDS) - .018; c = np.exp(-((u - U1 - 64) / 7) ** 2) + np.exp(-((u - U1 - 128) / 7) ** 2); return (o + s * f) * (1 - .24 * c)
wave = lambda u, y: hem_(u) * float(S01((YJ - np.mean(y)) / (YJ - YH)))          # the hem waves, the join is a straight line
# ================================================================ cloak: paint
THR = '#54463c'
def light(c, d, q, m):
    """light stitches: thread of its own colour"""
    thread(c, np.exp(-(d / .44) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m, THR, .80)
def edgeline(X, lo, UX):
    y = np.r_[np.linspace(.92, YJ, 40), np.linspace(-.56, YH - .1, 24)]; y = y[(y <= .92)]; return [(float(UX(X(q))), float(VY(dn(X(q), q, lo)))) for q in y]
def paint_cloak():
    H = float(VY(YH)); A, c = pnt('cape', S, 18, 10, WU, H, KC, 6301, smooth=2.6); c.ripple(.12, 12, 8); vh = VY(YH + hem_(c.x)); va = VY(YA + .6 * hem_(c.x)); y_ = TC - c.y / 64; arm = sstep(U1 - 1, U1 + 1, c.x) * sstep(U2 + 1, U2 - 1, c.x)
    for a0, a1, k, w in FOLDS:          # painted folds follow the shape
        lo = -1.0 if U1 + 4 < a1 < U2 - 4 else YH
        for d in (1, -1): x = lambda y: lerp(a0, a1, S01((.95 - y) / 2.2)); c.fold((x(.45) + d * 4, float(VY(.45))), (x(lo) + d * 6.5, float(VY(lo)) + 6), bend=.02 * d, w=2.7, amp=17 * k, taper=(.0, .30))
    for a0, a1, w, y0, y1 in ((72, 77, 6, .10, YH), (126, 132, 7, .30, YA), (184, 187, 7, .20, YA), (238, 231, 7, .30, YA), (309, 312, 6, .10, YH)):          # crisp shadow beside the big folds, as drawn
        d = np.sign(a1 - a0) or 1; v0, v1 = float(VY(y0)), float(VY(y1)) + 6; m = c.poly([(a0, v0), (lerp(a0, a1, .55) + .8, lerp(v0, v1, .5)), (a1 + 1, v1), (a1 + d * w, v1), (lerp(a0, a1, .55) + d * w * .55, lerp(v0, v1, .48))], .5); c.shade(m, .82)
    # drawn together towards the ring: soft folds from there over chest and back
    for X, lo, UX in ((XF, LF, UFR), (XB, LB_, UBK)):
        for x0, y0, x1, y1, a in ((-.26, .84, .30, .50, 1.4), (-.18, .88, .52, .74, 1.2), (-.16, .70, .22, .28, 1.2)): soft(c, (float(UX(x0)), float(VY(y0))), (float(UX(x1)), float(VY(y1))), .10 if X is XF else -.10, 3.4, 1.15 * a)
    for X, lo, UX, side in ((XF, LF, UFR, c.x < U1), (XB, LB_, UBK, c.x > U2)):
        L = edgeline(X, lo, UX); e, q = line_(c, L, np.where(side, (c.x > np.interp(y_, [b for b in np.linspace(YH - .1, .93, 60)], [UX(X(b)) for b in np.linspace(YH - .1, .93, 60)])) == (X is XF), True)); e = np.where(side, np.abs(e), 20.)
        top = [(float(UX(x)), float(VY(YE(x, lo)))) for x in np.linspace(X(.92), .60, 20)]; t, qt = line_(c, top, True); t = np.where(side, t, 20.); fd = 1.; zn = sstep(.52, .40, (c.x / 64 + X0) if X is XF else (1 - (c.x - U2) / 64))
        turned(c, e, 5.6, q, fd); turned(c, t, 5.0, qt, zn); light(c, e - 4.1, q, sstep(3.6, 5.0, t)); light(c, t - 3.6, qt, sstep(3.6, 5.0, e) * zn)
        if X is XF: ef = e
        else: eb = e
    e = np.minimum(ef, eb); h = np.where(c.y < va + 2, 20., np.abs(vh - c.y)); turned(c, h, 6.2, c.x); light(c, h - 4.7, c.x, sstep(4, 6, e))
    h = np.where(arm > .5, np.abs(va - c.y), 20.); turned(c, h, 6.2, c.x); light(c, h - 4.7, c.x, 1.)
    m = c.rect(U1 + 32 - .3, float(VY(-1.08)), U1 + 32 + .3, H + 4); c.shade(m, .8); calm(c, .35); fine(A, 1.05, .97, celshade=.26, wear=.35, dirt=.015)
    D, c = pnt('ctop', S, 18, 1786, 42, 70, 3.4, 6303, smooth=2.2); c.ripple(.12, 12, 10); turned(c, c.x - 5.0, 3.4, c.y); light(c, c.x - 7.3, c.y, 1.); calm(c); fine(D, 1.04, 1.04, celshade=0, wear=.2, dirt=0)
    L, c = pnt('clin', S, 190, 1786, 60, 60, 3.6, 6304, smooth=2., col='#9a9a96'); c.ripple(.4, 5, 5); fine(L, .90, .60, twill=.02, dirt=0)
    W, c = pnt('wod', S, 440, 1786, 16, 20, 8, 6305, smooth=.8, col='#80603a', tint=0); c.H += .3 * c.noise(4, .5); W.done(rough=.92, dirt=.1)
    W, c = pnt('cord', S, 620, 1786, 20, 30, 6, 6306, smooth=.8, col='#38302d', tint=0); q = ((c.x + c.y * 1.8) / 10.0) % 1; c.H += .9 * np.sin(np.pi * q) ** .7; c.D *= 1 - .4 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); c.Cl = 1; W.done(rough=.9, dirt=.05)
# ================================================================ tunic: paint
TOP = T20.TOP; V = T20.V; YB = T20.YB; FX, BX = T20.FX, T20.BX
def paint_tunic():
    """across: u = 64 * (t - .5). 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(YB); J, c = split('dtu', S, [(18, 980), (1004, 980)], 384, H, 4.7, 6311); c.ripple(.10, 9, 6)
    for a in ((38, V(.40), 62, V(.24), 1.1), (154, V(.42), 124, V(.26), 1.2), (150, V(.16), 118, V(.02), 1.3), (44, V(.14), 74, V(.02), 1.1), (232, V(.36), 262, V(.20), 1.0), (344, V(.36), 314, V(.20), 1.0), (230, V(.14), 262, V(.02), 1.2), (346, V(.14), 314, V(.02), 1.2)): soft(c, a[:2], a[2:4], .11 * np.sign(a[2] - a[0]), 4.4, 1.1 * a[4])
    for x, d, l in ((70, 5, 12), (100, 2, 9), (136, -4, 13), (250, 5, 12), (290, -2, 9), (328, -4, 13)): softfold(c, x, -.02, .02 + l / 40, d, .9, 3.4)
    for x, y0, y1, d, a in ((52, -.46, -1.40, -4, 1.4), (84, -.50, -1.30, -2, 1.1), (116, -.52, -1.50, 2, 1.1), (142, -.42, -1.45, 4, 1.5), (240, -.42, -1.45, -4, 1.4), (268, -.52, -1.50, -2, 1.1), (312, -.52, -1.40, 2, 1.1), (336, -.42, -1.45, 4, 1.4)): softfold(c, x, y0, y1, d, a)
    for x, d, l in ((52, -3, 24), (126, 4, 30), (150, 4, 22), (236, -3, 26), (276, -2, 20), (340, 3, 26)): wedge(c, x, -.50, d, l)
    m = c.poly([(132, V(-.95)), (139, V(YB) + 3), (128, V(YB) + 3)], .6); c.shade(m, .86)
    seam_(c, [(192, V(.26)), (192, V(T20.SLIT))], (1.6,)); seam_(c, [(.2, V(.26)), (.2, V(T20.SLIT))], (-1.6,))
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): a = c.poly([(x - d, -4), (x + 3.8 * d, -4), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .25); c.layer(a, CLO, .8, keep=.7, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.8 * d, 0), (x + 3.8 * d, V(.34)), (x - d, V(.26))], .4, .40); stitches(c, [(x + 2.4 * d, 0), (x + 2.4 * d, V(.36))], (0,))
    c.D *= 1 - .18 * np.exp(-((c.y - V(.94)) / 4) ** 2) * (np.abs(c.x % 192 - 96) < 46)          # shade under the neck band
    w_ = c.x % 192; w = np.minimum(w_, 192 - w_); e = w - np.interp(c.y, [V(a) for a, _ in T20.EQ], [(b - .5) * 64 for _, b in T20.EQ]); on_ = sstep(V(T20.SLIT) - 1, V(T20.SLIT) + 3, c.y); turned(c, e, 5.0, c.y, on_); turned(c, H - c.y, 6.0, c.x); calm(c); fine(J, 1.05, .98, celshade=.34, dirt=.015, wear=.55)
    N, c = pnt('nek', S, 770, 1786, 128, 14, 4.6, 6312, smooth=1.6); c.ripple(.12, 3, 9); c.H += .9 * np.sin(np.pi * S01(c.y / 14)) ** .7; dash(c, c.y - 11.2, c.x, 1.); dash(c, c.y - 3.2, c.x, .8); calm(c); fine(N, 1.07, .94, celshade=.15)
    T, c = pnt('should', S, 1400, 1786, 42, 60, 3.6, 6313, smooth=2); c.ripple(.2, 7, 6); calm(c); fine(T, 1.05, 1.05); lining(S, 1590, 1786, 6314, '#7c7c82')
# ================================================================ cloak: mesh
SF = np.array([1., .8, .6, .4, .2, 0.])          # inner edge .. joint with the arm
HF = [('F', s) for s in SF] + [('C', -1), ('S', -.46), ('S', 0.)]; HB = [('S', 0.), ('S', .46), ('C', 1)] + [('B', s) for s in SF[::-1]]
def place(col, y, th=0., g=0.):
    """point of the cloak round the body (joint x = 1) and its u in the painting; th = that much further in"""
    k, s = col; p = P['cape']; sd = pk(SD, y); md = MED(p) if g else 0
    if k in 'FB':
        X, lo, UX, sg = (XF, LF, UFR, -1) if k == 'F' else (XB, LB_, UBK, 1); x = lerp(.985, float(X(y)), s); u = float(UX(x)); yy = float(dn(x, y, lo)) + float(wave(u, y)); o = float(capO(np.array([u]), y)[0]) + (g * (float(p.rel(np.array([u]), np.array([float(VY(yy))]))[0]) - md) if g else 0); return (x, yy, sg * (.5 + o - th)), u
    sg = -1 if s < 0 else 1
    if k == 'C': u = (U1 if s < 0 else U2) + (-2.5 if s < 0 else 2.5); o = float(capO(np.array([U1 if s < 0 else U2]), y)[0]); return (1 + .66 * sd - .7 * th, y + float(wave(u, y)), sg * (.5 + .66 * o - .7 * th)), u
    return (1 + sd - th, y + float(wave(U1 + 32 if s <= 0 else U2 - 32, y)), s), None
def half_(M, cols, ys, inside=0, front=1, th=.034, gain=.0):
    p, l = P['cape'], P['clin']; n = len(cols); G, I, X, Y = [], [], [], []
    for y in ys:
        g = gain * float(S01(abs(np.mean(y) - YJ) / .3)); a = [place(c, y, 0, g) for c in cols]; b = [place(c, y, th, g) for c in cols]; u = np.array([q[1] if q[1] is not None else ((U1 - 5 - (c[1] + .46) * 44) if front else (U2 + 5 + (.46 - c[1]) * 44)) for q, c in zip(a, cols)])
        q = np.array([q[0] for q in a]); G.append(q); I.append([q[0] for q in b]); ux, vy = p.uv(u, VY(q[:, 1])); X.append(ux); Y.append(vy)
    G, I, X, Y = map(np.array, (G, I, X, Y)); face(M, G, X, Y, (1, 0, -1 if front else 1)); e = 0 if front else -1; m = len(ys)
    face(M, np.stack([G[:, e], I[:, e]], 1), np.stack([X[:, e], X[:, e] + (3 if front else -3) * p.c.k], 1), Y[:, [e, e]], (-1, 0, 0))
    if inside: w = np.linspace(4, 56, n); face(M, I, l.uv(w, 0)[0], l.uv(0, np.linspace(3, 57, m))[1], (-1, 0, 1 if front else -1)); face(M, [G[-1], I[-1]], X[[-1, -1]], np.array([Y[-1], Y[-1] - 3 * p.c.k]), (0, -1, 0))
    return G, I, X, Y
YT = [1.03, .96, .86, .73, .56, .36, .14, -.10, -.30, YJ]; YL = [YJ, -.60, -.74, -.90, -1.06, -1.22, -1.40, -1.58, -1.77, YH]
CAPH = ([0, .4, .78, .94, 1], [1.090, 1.090, 1.084, 1.070, 1.03]); YS = [1.03, .96, .83, .64, .42, .18, -.02, -.12]
RISE = .62; FS = [0, .08, .15, .20, .22]; feps = lambda s: np.interp(s, FS, [0, -.008, -.035, -.080, -.110]); frise = lambda s: RISE * (1 - np.sqrt(1 - np.clip(np.asarray(s) / .2205, 0, 1) ** 2)); aeps = lambda s: np.interp(s, [0, .05, .10, .16, .22], [-.026, -.026, -.023, -.012, 0])
def flap(M):
    """the body part runs on over the arm and ends softly under the arm's cloth (stone_20hd.py)"""
    p, l = P['cape'], P['clin']; n = len(YS); S_ = np.array(FS); E = feps(S_); X = 1 + S_
    for sg, U_ in ((-1, U1 + S_ * 64), (1, U2 - S_ * 64)):
        G, I, Y = [], [], []
        for y in YS: yy = 1.03 - (1.03 - y) * (1 - frise(S_) / 1.15); v = (TC - yy) * U; o = np.maximum(capO(U_, y) + E, .012); G.append(np.stack([X, yy, sg * (.5 + o)], 1)); I.append(np.stack([X, yy, sg * (.5 + np.maximum(o - .035, .01))], 1)); Y.append(p.uv(U_, v)[1])
        G, I, Y = map(np.array, (G, I, Y)); ux = p.uv(U_, 0)[0]; face(M, G, ux, Y, (0, 0, sg)); face(M, [G[-1], I[-1]], ux, np.array([Y[-1], Y[-1] - 3 * p.c.k]), (0, -1, 0)); face(M, np.stack([G[:, -1], I[:, -1]], 1), np.stack([ux[-1:], ux[-1:] - 2 * p.c.k], 1) * np.ones((n, 1)), Y[:, [-1, -1]], (1, 0, 0))
        k = 3; face(M, I[k:], l.uv(4 + S_ * 60, 0)[0], l.uv(0, np.linspace(3, 57, n - k))[1], (0, 0, -sg))
ZK = np.array([-1, -.94, -.78, 0, .78, .94, 1.]); ZO = lambda x, k: .5 - .012 * (abs(k) == 1) + float(capO(np.array([UFR(x) if k < 0 else UBK(x)]) if x <= 1 else np.array([U1 + (x - 1) * 64 if k < 0 else U2 - (x - 1) * 64]), 1.03)[0])
def ring_(M, c, r, t, n=12, m=5, nr=(0, 0, -1), tilt=0):
    p = P['wod']; a, b = np.linspace(0, 2 * np.pi, n + 1), np.linspace(0, 2 * np.pi, m + 1); R_ = rot_y(tilt); G = np.array([[np.array([np.cos(q) * (r + t * np.cos(w)), np.sin(q) * (r + t * np.cos(w)), t * np.sin(w)]) @ R_.T + c for w in b] for q in a]); X, Y = p.uv(np.repeat(np.linspace(1, 15, m + 1)[None], n + 1, 0), np.repeat(np.linspace(1, 19, n + 1)[:, None], m + 1, 1))
    f = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]) @ (G[0, 0] - np.array([r, 0, 0]) @ R_.T - c); M.grid(G, X, Y, flip=f < 0)
def rope(M, pts, r=.030, m=5):
    p = P['cord']; A = np.array(pts, float); s = np.linspace(0, 1, len(A)); q = np.linspace(0, 1, 2 * len(A) - 1); A = np.stack([PchipInterpolator(s, A[:, i])(q) for i in range(3)], 1); t = np.gradient(A, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); o = np.cross(t, [.3, .2, 1.]); o /= np.linalg.norm(o, axis=1, keepdims=True); w = np.cross(t, o); a = np.linspace(0, 2 * np.pi, m + 1); G = np.stack([A + (np.cos(b) * o + np.sin(b) * w) * r for b in a], 1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))] * 64
    f = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]) @ (G[0, 0] - A[0]); v = 28 - np.abs(L % 54 - 27); M.grid(G, p.uv(np.linspace(0, 20, m + 1), 0)[0][None] + 0 * v[:, None], np.repeat(p.uv(0, v)[1][:, None], m + 1, 1), flip=f < 0)
def sidecloak():
    M = Mesh('StoneSideCloak', 'Torso'); a = half_(M, HF, YT, 0, 1, gain=.5); b = half_(M, HB, YT, 0, 0, gain=.5); flap(M); q = P['ctop']
    for G, I, X, Y, sg, L in ((*a, -1, slice(0, 6)), (*b, 1, slice(-6, None))):          # upper edge at the neck: folded in
        e, i = G[0, L], I[0, L]; lo = i - [0, .05, 0]; face(M, [lo, e], X[[0, 0], L], np.array([Y[0, L] + 12, Y[0, L]]), (0, 1, -.3 * sg))
    x = np.array([.44, .60, .80, .94, 1.0]); Z = np.array([[(v, np.interp(abs(k), *CAPH) - (.045 if abs(k) == 1 else 0) - .02 * (i == 0), k * ZO(v, k)) for i, v in enumerate(x)] for k in ZK]); face(M, Z, *q.uv(2 + (Z[..., 0] - .36) * 40, 35 + Z[..., 2] * 52), (0, 1, 0)); w = Z[:, 0]; face(M, np.stack([w - [-.02, .06, 0], w], 1), q.uv(np.array([3., 1.]), 0)[0], q.uv(0, 35 + w[:, 2] * 52)[1], (-1, .3, 0))
    X = 1 + np.array(FS); E = feps(np.array(FS)); Z = np.array([[(v, np.interp(abs(k), *CAPH) + e - .045 * (abs(k) == 1), np.sign(k) * abs(k) * (ZO(v, k if k else 1) + e)) for v, e in zip(X, E)] for k in ZK]); face(M, Z, *q.uv(2 + (Z[..., 0] - .36) * 40, 35 + Z[..., 2] * 52), (0, 1, 0)); L = Z - [0, .035, 0]; face(M, np.stack([Z[:, -1], L[:, -1]], 1), q.uv(np.array([36., 38.]), 0)[0], q.uv(0, 35 + Z[:, -1, 2] * 52)[1], (1, 0, 0))
    f, k = np.array(place(('F', 1.), .92)[0]), np.array(place(('B', 1.), .92)[0]); c = f + [-.045, -.020, -.040]; ring_(M, c, .090, .025, tilt=8)
    rope(M, [c + [-.055, .045, .012], (-.545, 1.045, -.585), (-.655, 1.085, -.36), (-.690, 1.095, 0), (-.655, 1.085, .36), (-.53, 1.045, .60), k + [.03, -.015, .012]]); rod(M, P['cord'], tuple(c + [.05, -.02, -.005]), tuple(f + [.10, -.06, .010]), .034, 6, None, 0, 1)
    return joinN(M.finish(56))
def ballend(M, F, B_, A=(0, 10, 45, 89), d=.60, pw=.45, rad=.69):
    """round closed shoulder of the arm part; sits inside the body part (stone_20hd.py)"""
    p, t = P['cape'], P['ctop']; A = np.radians(A); c0 = A3(0, .5, 0); rnd_ = lambda V_: V_ * (rad / np.linalg.norm(V_, axis=-1, keepdims=True)); R = lambda Q, a: (lambda V_: lerp(V_, rnd_(V_), np.sin(a) ** pw))((Q - c0) * [0, 1, 1]) * np.cos(a) + c0 - [.5 + d * np.sin(a), 0, 0]
    for Q, u0, sg in ((F, U1, -1), (B_, U2, 1)): R_ = np.array([R(Q, a) for a in A]); u = u0 + sg * np.sin(A) * 30; face(M, R_, np.repeat(p.uv(u, 0)[0][:, None], len(Q), 1), p.uv(0, np.minimum(np.clip((TC - Q[:, 1]) * U, 1, 68)[None], lerp(68, 58, S01(np.sin(A) * 5))[:, None]))[1], (-1, 0, 0))
    k = np.linspace(0, 1, 4); H = np.array([R(np.array([lerp(F[0], B_[0], q) for q in k]), a) for a in A]); face(M, H, *t.uv(11 + np.repeat(np.sin(A)[:, None], 4, 1) * 24, 35 + H[..., 2] * 38), (0, -1, 0))
YR = [1.03, .96, .83, .64, .40, .14, -.12, -.40, -.68, -.90, YA]
def cloakarm(M):
    p, l = P['cape'], P['clin']; ua = lambda t: U1 + 128 - np.asarray(t, float) * 64; T = np.array([-.9999, -.80, -.60, -.38, -.18, -.02, .02, .22, .5, .78, .98, 1.02, 1.18, 1.38, 1.60, 1.80, 1.9999]); yf = lambda t, y: y + .6 * hem_(ua(t)) * float(S01((.2 - np.mean(y)) / 1.25))
    G = sheet(M, p, .5, .5, T, YR, lambda t, y: capO(ua(t), y) + aeps(np.minimum(np.abs(ua(t) - U1), np.abs(U2 - ua(t))) / 64) * float(S01((np.mean(y) + .9) / .7)), TC, gain=.5, th=.035, line=4, lp=l, med=MED(p), yf=yf, uf=ua)
    e = G[0]; mid_ = A3(-.02, 0, 0); r = lambda k, h: (e - mid_) * [k, 1, k] + mid_ + [0, h, 0]; fix = lambda Q: np.where((np.arange(3) == 0) & np.isin(np.arange(len(Q)), (0, len(Q) - 1))[:, None], -.5, np.where(np.arange(3) == 0, np.maximum(Q, -.5), Q)); q = P['ctop']; z = np.array([e, fix(r(.94, .040)), fix(r(.78, .054)), fix((e - mid_) * [0, 1, 0] + mid_ + [0, .060, 0])]); z[1:, [0, -1], 1] -= .026; face(M, z, *q.uv(25 + z[..., 0] * 24, 35 + z[..., 2] * 46), (0, 1, 0))
    n = YR.index(-.12) + 1; Fr, Bk = (np.concatenate([G[:n][::-1, i], z[1:, i]]) for i in (-1, 0)); ballend(M, Fr, Bk)
    k = np.linspace(0, 1, 5); W = np.array([[lerp(G[j, -1] + [0, 0, .004], G[j, 0] - [0, 0, .004], q) * [0, 1, 1] - [.506, 0, 0] for q in k] for j in range(n - 1, len(YR))]); face(M, W, l.uv(np.linspace(4, 56, 5), 0)[0], l.uv(0, np.linspace(8, 57, len(W)))[1], (-1, 0, 0))          # inner side closed with the lining, so no bare arm shows through
def joinN(M):
    """body part and moving part meet in one line: same points, same normals"""
    from scipy.spatial import cKDTree
    C = HF + HB; A = np.array([[place(c, y)[0] for c in C] for y in (YJ + .05, YJ, YJ - .05)]); du = np.gradient(A[1], axis=0); n = np.cross(du, A[2] - A[0]); n /= np.linalg.norm(n, axis=1, keepdims=True); n *= np.sign((n * [1, 0, 1] * A[1]).sum(1, keepdims=True)); D, i = cKDTree(A[1]).query(M.V)
    for j in np.where(D < .003)[0]:
        if M.N[j] @ n[i[j]] > .4: M.N[j] = n[i[j]]
    return M
def cloakhang():
    M = Mesh('StoneSideCloakHang', 'Torso'); half_(M, HF, YL, 1, 1, gain=.5); half_(M, HB, YL, 1, 0, gain=.5); return joinN(M.finish(56))
# ================================================================ tunic: mesh
def neckring(M, n=25):
    q = P['nek']; a = np.linspace(0, 2 * np.pi, n); u = 1 + np.abs((np.linspace(0, 6, n) + 1) % 2 - 1) * 126; f = (1 - np.cos(a)) / 2; R_ = lambda y, rx, rz: np.stack([np.sin(a) * rx, y - .045 * f, np.cos(a) * rz], 1)
    G = [R_(1.060, .585, .570), R_(1.098, .612, .598), R_(1.100, .634, .626), R_(1.060, .662, .656), R_(1.0, .680, .672), R_(.955, .655, .640)]; X = q.uv(u, 0)[0]; face(M, G[2:], X, q.uv(0, np.array([.6, 4, 9.5, 13.4]))[1], 'c'); face(M, G[:3], X, q.uv(0, np.array([5., 3, .6]))[1], (0, 1, 0))
def roundtunic():
    M = Mesh('StoneRoundTunic', 'Torso'); p = P['dtu']; ys = [1.02, .93, .80, .64, .48, .32, .16, .02, -.12, -.24, T20.SLIT, -.41, -.45, YJ]; edge = T20.edge; fw = lambda T, y: np.asarray(T, float) if y > 0 else edge(T, y)
    for at, w in ((lambda T: T, fw), (lambda T: 4 - T, fw), (lambda T: 3 + T, edge), (lambda T: 7 - T, edge)): sheet(M, p, 1, .5, T20.TF, ys, T20.sides, TOP, lambda T, y, at=at, w=w: at(w(T, y)), T20.GN, .030, 4, tuck=(1, 0), ends=(-1, 0), lp=P['lin'], uf=T20.UF, med=MED(p))
    X = np.array([-1.014, -1.0, -.94, -.80, -.55, -.27, 0, .27, .55, .80, .94, 1.0, 1.014]); H_ = np.interp(np.abs(X), [0, .60, .80, .94, 1.0, 1.014], [0, .008, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.]); G = []          # one smooth top from side to side, the neck band lies on it
    for x, h in zip(X, H_): v = min(abs(x), .97) * np.sign(x); o = lambda y, b=0: float(T20.full(np.array([(5 + v) if b else (2 - v)]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .004), (1.016, -f + .014), (1.028, -f + .065), (1.034, 0), (1.028, b - .065), (1.016, b - .014), (.975, b - .004)))])
    G = np.array(G); face(M, G, *s_.uv(np.repeat((np.abs(X) / 1.014 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)), (0, 1, 0))
    neckring(M)
    for b in (0, 1): sheet(M, p, 1, .5, np.linspace(1.05, 2.95, 9) + 3 * b, [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: 0 * np.asarray(t, float) + T20.O_(YJ) - float(np.interp(-y, [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.030, .016, .034, .050])), TOP, gain=0, uf=T20.UF)
    return T20.join(M.finish(56))
# ================================================================ bones
O_ = T20.O_; OC = lambda y: float(np.interp(np.mean(y), *PT))
SPEC = dict(StoneRoundTunicFront=dict(pre='SMF', x=(.5, 0., -.5), hinge=YJ, step=.36, rows=3, hem=YB, back=0), StoneRoundTunicBack=dict(pre='SMB', x=(.5, 0., -.5), hinge=YJ, step=.36, rows=3, hem=YB, back=1), StoneSideCloakHang=dict(pre='SC', x=(.70, .66), hinge=YJ, step=.36, rows=3, hem=YH, back=0, both=1))
_bones, _weights = M4.bones, M4.weights
def bones(s, off):
    if not s.get('both'): return _bones(s, off)
    p = s['pre']; L = [(p + '_hold', p + '_root', (.68, s['hinge'], 0.))]
    for i, x in enumerate(s['x']):
        for r in range(s['rows']): y = s['hinge'] - s['step'] * r; L.append((f'{p}_c{i + 1}_r{r + 1}', f'{p}_c{i + 1}_r{r}' if r else p + '_hold', (x, y, (1 if i else -1) * (.5 + off(y) - .017))))
    return L
def weights(s, V):
    """both: front column in front, back column behind, over the side in between"""
    if not s.get('both'): return _weights(s, V)
    K = _weights(dict(s, x=(0.,), both=0), V * [0, 1, 1]); h = K[:, :1]; K = K[:, 1:]; a = np.interp(V[:, 2], [-.52, .52], [1., 0.])[:, None]; return np.concatenate([h, K * a, K * (1 - a)], 1)
M4.bones, M4.weights = bones, weights
two_ = two(S, 'StoneSideCloakArm', 'Arm', cloakarm, cr=56)
B63 = dict(StoneSideCloak=(sidecloak, S), StoneSideCloakArmR=two_['StoneSideCloakArmR'], StoneSideCloakHang=(cloakhang, S), StoneRoundTunic=(roundtunic, S), StoneRoundTunicFront=(lambda: T20.panel_('StoneRoundTunicFront', 0), S), StoneRoundTunicBack=(lambda: T20.panel_('StoneRoundTunicBack', 1), S))
TUNE = dict(StoneSideCloakHang=dict(Tail=.73, Margin=.27, Edge=0.), StoneRoundTunicFront=dict(Margin=.13), StoneRoundTunicBack=dict(Margin=.13, Air=.95))          # for ClothMotion.Garments, Follow = 1
def write60(nr, ms, S, SIZE, SPEC, OF):
    """panels as glb with skin, bones json, mesh npz for the poses, still parts as one glb"""
    import json, geo; at = np.array(SIZE, float); D = [M4.skinned(ms[n], s, OF[n], f'{R}/models/hq_{S}_{n.lower()}.glb', atlas=at) for n, s in SPEC.items()]
    for d in D: d['prefix'] = d['pre']; d['both'] = SPEC[d['part']].get('both', 0)
    json.dump(D, open(f'{R}/models/stone{nr}_bones.json', 'w'), indent=1); geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=at); np.savez(f'{R}/models/stone{nr}_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print({n: len(m.F) for n, m in ms.items()}, 'sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
if __name__ == '__main__':
    ms = run('stone63', {S: (2048, 2048)}, [paint_cloak, paint_tunic], B63, []); write60(63, ms, S, (2048, 2048), SPEC, dict(StoneRoundTunicFront=O_, StoneRoundTunicBack=O_, StoneSideCloakHang=OC))
