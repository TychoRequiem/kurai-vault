"""Mist 55 in HD (55-hd.png): sleeveless slate top with a close, straight high neck and a yoke over the shoulders; pale half skirt over the right leg only, front and back, open at the left. Everything for everyone. Sheet v55.
Parts: SlateTop (body, shoulders, collar), HalfSkirtBand (waistband all round, the still top of the skirt, a lip behind the hinge), HalfSkirtFront and HalfSkirtBack (whole panels, both round the right side, moved by bones: skirt_55.py).
Shared or already in the game: MistWaistWrap, SandGatherHip, SandGatherLegShort, SandShinWrap, MistCuffSandal, SandFoot, LongGlove (Leaf 3, sheet d3).
Top: painting round the body, 0 right side, 64 front, 192 left side, 256 back, 384. Skirt: band and panels read ONE painting in two strips (front, back). Follows CLOTHING-STANDARD.md."""
from hd import *
from mist_17hd import calm, soft, shoulder_
from mist_18hd import turned, seam_
S, KD, KS = 'v55', 5.2, 6.6; TOP = 1.045; V = lambda y: (TOP - y) * 64; YE = -.50
YT, YH, YJ, YB = -.335, -.455, -.50, -1.84          # skirt: top and bottom of the waistband, hinge just under the waist wrap, hem at the knee
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(-.33, .068), (-.44, .078), (YJ, .084), (-.75, .104), (-1.0, .130), (-1.4, .172), (YB, .218)]; O_ = lambda y: pk(OQ, y)          # distance from the body, front and back
SQ = [(-.33, .050), (-.44, .066), (YJ, .080), (-.75, .102), (-1.0, .134), (-1.4, .196), (YB, .268)]; SD = lambda y: pk(SQ, y)          # the right side
EX = lambda y: np.interp(-np.asarray(y, float), [.42, .70, 1.0, -YB], [-.14, -.03, .025, .050])          # x of the open edge: past the middle only at the waist; lower down it stays off the left leg, or that leg cuts through the corner in a walk (dry test)
FA, BA = .40, 4.76; UF = lambda t: 64 * (np.asarray(t, float) - FA); UK = lambda t: 64 * (np.asarray(t, float) - BA); YS = -.42; Y2 = lambda y: (YS - np.asarray(y, float)) * 64          # t -> across the two strips; y -> down them
# ---------------------------------------------------------------- paint
ARM = [(71.5, -6), (71.2, V(.70)), (69.6, V(.42)), (64, V(.20)), (50, V(.085)), (32, V(.055))]          # sewn edge of the armhole, front half: wider than on 17, a binding round it
def paint_top():
    T_, c = pnt('top', S, 18, 10, 384, V(YE), KD, 55001, True, 2.6); c.ripple(.05, 12, 8)
    g = lambda x0, y0, x1, y1, bend, w, amp: soft(c, (x0, V(y0)), (x1, V(y1)), bend, w, amp)
    for a in ((62, .40, 100, .12, .10, 3.6, 2.2), (158, .12, 195, .42, .10, 3.6, 2.2), (64, .12, 108, -.04, .08, 4.2, 1.8), (138, -.05, 197, .19, .08, 4.6, 2.2), (104, .02, 148, -.05, -.05, 3.4, 1.4)): g(*a)
    for a in ((254, .40, 294, .12, .10, 3.6, 2.2), (347, .12, 387, .42, .10, 3.6, 2.2), (254, .14, 312, -.05, .08, 4.4, 2.0), (330, -.04, 388, .10, .08, 4.2, 2.0)): g(*a)
    r = np.random.default_rng(55)
    for x in np.arange(6, 384, 27.4) + r.uniform(-6, 6, 14): soft(c, (x, V(-.36)), (x + r.uniform(-4, 4), V(-.02)), r.uniform(-.05, .05), r.uniform(2.4, 3.2), r.uniform(.45, .8))          # long and faint: they show when the wrap is off
    # yoke: one piece from the back over the shoulders to a slanting seam on the chest
    for q in ([(56, V(.33)), (70, V(.44)), (82, V(.62)), (92, V(.83)), (100, V(1.06)), (56, V(1.06))], [(200, V(.33)), (186, V(.44)), (174, V(.62)), (164, V(.83)), (156, V(1.06)), (200, V(1.06))],
              [(246, V(.585)), (270, V(.545)), (296, V(.515)), (320, V(.505)), (344, V(.515)), (370, V(.545)), (394, V(.585)), (394, V(1.08)), (246, V(1.08))]):
        q = np.array(q); n = len(q) - (2 if len(q) > 6 else 1); from scipy.interpolate import PchipInterpolator as Pc; s = np.r_[0, np.cumsum(np.hypot(*np.diff(q[:n], axis=0).T))]; ss = np.linspace(0, s[-1], 30); L = np.stack([Pc(s, q[:n, k])(ss) for k in (0, 1)], 1)
        m = c.poly(L.tolist() + q[n:].tolist(), .25); c.layer(m, CLO, .9, keep=1, shadow=.55, sr=1.8); c.D *= 1 - .035 * m; ink(c, L.tolist(), .5, .48); d, _, _ = c.dist(L.tolist()); k = 1 if np.median(d[(m > .5) & (np.abs(d) < 3)]) > 0 else -1; stitches(c, L.tolist(), (1.7 * k, 3.3 * k))
    # armholes: a double binding with a row of stitches on both sides; under the arm the cloth lies in shadow
    for o in (0, 192):
        L = [(x + o, y) for x, y in ARM]; R = [(64 - x + o, y) for x, y in ARM[::-1]]; q = np.array(L + R[1:]); q = np.array([np.convolve(np.pad(q[:, i], 1, mode='edge'), [.2, .6, .2], 'valid') for i in (0, 1)]).T.tolist()
        m = c.poly(q, .25); c.layer(m, CLO, 1.3, keep=.45, shadow=.6, sr=2.0); c.hem(m, 1.4, .8); ink(c, q, .5, .50); d, t, n = c.dist(q); k = 1 if d[(m > .5) & (np.abs(d) < 3)].mean() > 0 else -1; ins = np.abs(d) * (m > .5); stitches(c, q, (1.5 * k, 5.4 * k)); c.D *= 1 - .20 * sstep(6.6, 7.6, ins) * (m > .5)
        seam_(c, [(32 + o, V(.05)), (32 + o, V(YE))], (1.7,))
    c.H = c.blur(c.H, .12); calm(c); fine(T_, 1.06, .95, twill=.022, celshade=.24, dirt=.02, wear=.38)
    # straight high neck: a double band, stitched along the top, sewn on at its foot
    C, c = pnt('collar', S, 18, 560, 200, 24, KD, 55002, True, 1.8); c.H += .7 * np.sin(np.pi * S01(c.y / 19)) ** .7 * (c.y < 19)
    for x0, y0, x1, y1, b, a in ((82, 6, 112, 13, .08, .9), (124, 9, 98, 15, .06, .7), (22, 6, 44, 12, .07, .6), (176, 5, 154, 11, .07, .6)): c.fold((x0, y0), (x1, y1), bend=b, w=2.1, amp=a, taper=(0, 0), skew=2.2)
    ink(c, [(-2, 19), (202, 19)], .55, .55); c.D *= 1 - .20 * sstep(-.1, .5, c.y - 19) * sstep(5, 1, c.y - 19); [stitches(c, [(-2, y), (202, y)], (0,)) for y in (3.4, 17.3)]; seam_(c, [(100, .8), (100, 18.6)], (), .5, .5, .26); calm(c); fine(C, 1.07, .97, twill=.022, celshade=.18, dirt=.015, wear=.3)
    I, c = pnt('collarin', S, 18, 715, 200, 20, 3.4, 55003, True, 2, '#b4b4b4'); c.ripple(.08, 4, 9); calm(c); fine(I, 1., .66, twill=.01, celshade=.1, dirt=.02)
    # over the shoulder: the yoke runs on, only the binding of the armhole
    H_, c = pnt('sho', S, 1110, 560, 42, 60, KD, 55004, smooth=2.2); c.D *= .965; c.ripple(.06, 8, 8); m = c.rect(35.4, -4, 50, 64); c.layer(m, CLO, 1.1, keep=.6, shadow=.5); c.hem(m, 1.2, .7); ink(c, [(35.4, -2), (35.4, 62)], .5, .46); stitches(c, [(37.0, -2), (37.0, 62)], (0,)); calm(c); fine(H_, 1.06, 1.06, twill=.026, celshade=.16, dirt=.01, wear=.3)
def paint_skirt():
    H = float(Y2(YB))
    def fold_(c, x, y0, y1, d, a, w=3.0): q = S01((c.y - Y2(y0)) / (Y2(y1) - Y2(y0))); z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * np.sin(np.pi * q ** .7) ** 1.2 * np.exp(-(z / w) ** 2)
    def pleat(c, x, l, d=0., w=3.4): m = c.poly([(x, Y2(YH)), (x + d + w / 2, Y2(YH) + l), (x + d - w / 2, Y2(YH) + l)], .6); c.shade(m * sstep(Y2(YH) + l + 1, Y2(YH) + l * .4, c.y), .80); c.fold((x - 1, Y2(YH) - 1), (x + d - 2, Y2(YH) + l * 1.1), bend=.03, w=2.2, amp=1.5, taper=(.5, .02))
    for n, x0, back, seed in (('skf', 18, 0, 55011), ('skb', 800, 1, 55012)):
        A, c = pnt(n, S, x0, 860, 116, H, KS, seed, smooth=2.4); c.ripple(.08, 9, 6); y = YS - c.y / 64; below = sstep(Y2(YJ) - 2, Y2(YJ) + 2, c.y); s = -1 if back else 1; W0 = float(UK(6.60)) if back else 0.          # s: which way the side lies
        ed = (UK(5 + EX(y)) if back else UF(2 - EX(y))); e = (c.x - ed) if back else (ed - c.x); sd = (W0 - c.x) if back else c.x; X = lambda a: float(UK(5 + a)) if back else float(UF(2 - a))          # X: x on the body -> across the strip
        turned(c, H - c.y, 6.4, c.x); turned(c, e, 4.6, c.y); turned(c, sd, 4.4, c.y, below)
        for a, l, d in ((.92, 17, 3 * s), (.62, 11, 2 * s), (.30, 15, -1 * s), (.05, 21, -4 * s)): pleat(c, X(a), l, d)          # small pleats where it is sewn to the band
        for a, y0, y1, d, k in ((.86, -.50, -1.72, -5 * s, 1.5), (.46, -.62, -1.60, -3 * s, 1.0), (.14, -.55, -1.55, 4 * s, 1.2), (1.20, -.55, -1.70, -4 * s, 1.2)): fold_(c, X(a), y0, y1, d, k)
        m = c.poly([(X(-.12), Y2(-.52)), (X(.40), Y2(-.92)), (X(.36), Y2(-.94))], .7); c.shade(m, .66)          # the flat fold that runs from the open edge towards the side, as drawn
        for a, y0, k in ((.74, -1.22, 1), (.24, -1.34, -1)): m = c.poly([(X(a), Y2(y0)), (X(a) + 6 * k * s, H + 4), (X(a) - 2 * k * s, H + 4)], .6); c.shade(m, .90)
        c.H = c.blur(c.H, .12); calm(c, .2); fine(A, 1.05, .97, celshade=.30, dirt=.015, wear=.40)
    B, c = pnt('bnd', S, 18, 1500, 384, (YT - YH) * 64, KD, 55013, True, 1.4); h = (YT - YH) * 64; c.ripple(.06, 3, 10); c.H += .5 * np.sin(np.pi * S01(c.y / h)) ** .8; [stitches(c, [(-2, a), (386, a)], (0,)) for a in (1.5, h - 1.5)]
    m = c.rect(168, -4, 197, h + 4); c.layer(m, CLO, 1.2, keep=.6, shadow=.6); ink(c, [(168, -1), (168, h + 1)], .5, .55); stitches(c, [(169.6, -1), (169.6, h + 1)], (0,)); c.D *= 1 - .10 * np.exp(-((c.x - 176) / 2.2) ** 2); calm(c, .3); fine(B, 1.05, .98, celshade=.2, dirt=.02, wear=.4)          # the loose end lies over at the left hip and is tucked in
    lining(S, 1330, 560, 55014, '#8a8a8c')
# ---------------------------------------------------------------- top
SH = [(1.02, .056, .056), (.74, .068, .062), (.42, .068, .058), (.24, .068, .058), (.12, .084, .076), (.04, .102, .094), (-.02, .106, .098), (-.065, .090, .084), (-.11, .062, .058), (-.17, .046, .044), (-.40, .038, .036), (-.50, .022, .022)]; sb = surf(SH, .022); SI = [(-.50, .018), (-.40, .026), (-.14, .032), (.00, .048), (.20, .024), (1.02, .018)]
def top_(t, y):
    """distance from the body: falls back towards the arms, so nothing stands beside them; rolls over the wrap a little"""
    y = float(np.mean(y)); t = np.asarray(t, float); e = .034 + .066 * np.abs(np.sin(np.pi * (t - 1))) ** .6 + .05 * (np.abs(t % 3 - 2) < .5); return np.where(side6(t % 6), np.interp(y, *zip(*SI)), np.minimum(sb(t, y), e))
def slatetop():
    M = Mesh('SlateTop', 'Torso'); p = P['top']; T = [.02, .5, .97, 1.03, 1.13, 1.3, 1.5, 1.75, 2.0, 2.25, 2.5, 2.7, 2.87, 2.97, 3.03, 3.5, 3.97, 4.03, 4.13, 4.35, 4.65, 5.0, 5.35, 5.65, 5.87, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [1.02, .90, .74, .54, .36, .22, .11, .03, -.03, -.075, -.13, -.30, -.49], top_, TOP, None, lambda y: .75 * float(S01((np.mean(y) + .50) / .12)), tuck=(1, 0), mod=neckmod(1.012, 1.012), med=MED(p))
    X = np.array([.150, .175, .36, .54, .72, .88, .965, 1.018, 1.036]); shoulder_(M, P['sho'], top_, X, np.array([-.03, 0, .004, .008, .012, .013, .010, -.002, -.042]), 1.022, (1, -1))
    # neck: straight, closes on the chest and on the back, nothing stands off
    c, ci = P['collar'], P['collarin']; n = 25; a = np.linspace(-np.pi, np.pi, n); f = ((1 - np.cos(a)) / 2) ** 1.4; top = 1.350 - .050 * f; cu = np.linspace(0, 200, n); w = np.abs(np.cos(a)) ** 1.5          # a = 0 at the back
    def rg(y, rs, rf): r = lerp(rs, rf, w); return np.stack([np.sin(a) * r, y + 0 * a, np.cos(a) * r], 1)
    O = [rg(top - .003, .646, .640), rg(top - .018, .662, .656), rg(lerp(top, 1.07, .50), .668, .662), rg(1.075, .666, .652), rg(1.030, .660, .626), rg(.985, .640, .580), rg(.945, .615, .535)]; I = [rg(top - .006, .624, .618), rg(1.16, .618, .612), rg(1.0, .600, .560)]
    X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, np.array([.4, 1.8, 8.6, 15.4, 18.6, 21.2, 23.6]))[1]); M.grid([O[0], rg(top + .006, .635, .629), I[0]], X, c.uv(0, np.array([0, .8, 1.6]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, np.array([1, 9, 19.]))[1], flip=True); return M.finish(56)
# ---------------------------------------------------------------- half skirt
def wf(T, y): e = 2 - float(EX(np.mean(y))); T = np.asarray(T, float); return np.where(T > 1.03, 1.03 + (T - 1.03) / .97 * (e - 1.03), T)
def wb(T, y): e = 5 + float(EX(np.mean(y))); T = np.asarray(T, float); return np.where(T < 5.97, 5.97 - (5.97 - T) / .97 * (5.97 - e), T)
TF, TB = np.array([.40, .70, .97, 1.03, 1.27, 1.52, 1.76, 2.0]), np.array([5.0, 5.24, 5.48, 5.73, 5.97, 6.03, 6.30, 6.60])
base_ = lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(y), O_(y))
def join(M):
    """band and panels meet in one line: same points, same normals"""
    k, ks = [(f(YJ - .12) - f(YJ + .06)) / .18 for f in (O_, SD)]
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .55: continue
        if n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])])
        elif abs(v[0]) > 1 + SD(YJ) - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([np.sign(v[0]), ks, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
def skirtband():
    M = Mesh('HalfSkirtBand', 'Torso'); p = P['bnd']; T = [.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [YT, YT - .014, YH + .014, YH], lambda t, y: np.where(side6(np.asarray(t, float) % 6), .062, .080) + .012 * (abs(np.mean(y) - (YT + YH) / 2) < .05), YT, gain=.5, tuck=(1, 1), med=MED(p))
    f, b = P['skf'], P['skb']; F, B = TF.copy(), TB.copy(); F[0], F[1] = .50, .74; B[-1], B[-2] = 6.50, 6.26; o = lambda t, y: base_(t, y) - .014 * float(S01((np.mean(y) - YJ) / .05))          # the still top of the skirt comes out from under the band
    for q, w, T_, uf, en in ((f, wf, F, UF, (0, 1)), (b, wb, B, UK, (1, 0))):
        sheet(M, q, 1, .5, T_, [YH + .015, YJ], o, YS, w, 0, .026, 2, ends=en, uf=uf, med=MED(q), lp=P['lin'])
        sheet(M, q, 1, .5, T_, [YJ + .03, YJ - .02, YJ - .06, YJ - .09], lambda t, y: base_(t, YJ) - float(np.interp(-np.mean(y), [-YJ - .03, -YJ + .02, -YJ + .06, -YJ + .09], [.034, .032, .040, .046])), YS, lambda T, y, w=w: w(T, YJ), 0, uf=uf)          # lip behind the hinge: no light through the join
    return join(M.finish(56))
def skirtpanel(name, back):
    """one whole panel from the open edge round the right side, 7 columns by 10 rows, one closed skin: outside, turned edge, lining. The front lies over the back in the middle of the side"""
    M = Mesh(name, 'Torso'); p = P['skb' if back else 'skf']; mid = 6.5 if back else .5
    def off(t, y):
        t = np.asarray(t, float); past = ((t - (mid - .06)) if back else (mid + .06 - t)).clip(0) / .16; g = float(S01((YJ - np.mean(y)) / .30)); return np.where(side6(t % 6), SD(y) + (-.034 - .012 * g if back else .020 * g) * past.clip(0, 1), O_(y))
    sheet(M, p, 1, .5, TB if back else TF, np.linspace(YJ, YB, 11), off, YS, wb if back else wf, lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), .028, 11, ends=(1, 1), uf=UK if back else UF, med=MED(p), lp=P['lin']); return join(M.finish(56))
B55 = dict(SlateTop=(slatetop, S), HalfSkirtBand=(skirtband, S), HalfSkirtFront=(lambda: skirtpanel('HalfSkirtFront', 0), S), HalfSkirtBack=(lambda: skirtpanel('HalfSkirtBack', 1), S))
if __name__ == '__main__':
    ms = run('mist55', {S: (2048, 2048)}, [paint_top, paint_skirt], B55, [])
    import skirt_55; skirt_55.write(ms, S)
