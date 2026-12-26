"""Cloud 30 in HD (30-hd.png): long black sleeveless coat to the middle of the shin, tall stand collar, thin crimson edge, open in front, split at the back; flat black belt with a thin crimson cord tied in front. Everything for everyone. Sheet v30 (2048 x 2048, free from y 1700 down).
Parts: CloudLongCoat (body to the hinge at y -.42, under the belt; collar), CloudLongCoatFront (two loose halves, one part) and CloudLongCoatBack (one cloth, split from y -.95 down), both moved by bones; CloudFlatBelt.
Not here: grey shirt (StoneHighNeck, PlainSleeve), pleated trousers with their own bones, gloves, sandals (shared or existing).
After stone_23hd.py (open vest in one painting, halves, columns, weights) and cloud_29hd.py (edge, collar, shoulders). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash
from mist_18hd import turned, seam_
from mist_17hd import soft as fold_
from stone_19hd import same, pk
from cloud_29hd import shoulders, files
S, K8 = 'v30', 4.7; TOP = 1.02; V = lambda y: (TOP - y) * 64
YJ, YB, YS = -.42, -2.02, -.95          # hinge under the belt, hem, top of the split in the back
RED = same('#7f363d')          # painted, not dyed: #5f3944 hardly reads as red next to black
TA, TB = .40, 3.40; WS = 3.2 * 64; ED = 3.4          # each strip runs .1 past the middle of both sides; width of the edge
FX = lambda x: 64 * (2 - np.asarray(x, float) - TA); BX = lambda x: 64 * (5 + np.asarray(x, float) - TB)          # x on the body -> across the painting
XQ = [(1.02, .375), (.90, .360), (.60, .345), (.10, .335), (YJ, .320), (-.70, .355), (-1.2, .455), (YB, .640)]; XO = lambda y: np.interp(-np.asarray(y, float), [-a for a, _ in XQ], [b for _, b in XQ])          # half the opening in front
GP = lambda y: .400 * S01((YS - np.asarray(y, float)) / (YS - YB))          # half the split in the back
OQ = [(YJ, .080), (-.52, .100), (-.75, .130), (-1.0, .164), (-1.3, .204), (-1.6, .242), (YB, .296)]; O_ = lambda y: pk(OQ, y)          # front and back; the trousers under it: .085 at y -1, .21 at -2.05
SQ = [(1.0, .050), (.60, .056), (.20, .060), (.04, .076), (-.04, .070), (-.10, .050), (YJ, .054), (-.75, .092), (-1.0, .126), (-1.3, .186), (-1.6, .246), (YB, .340)]; SD = lambda y: pk(SQ, y)
DP = [(1.02, .150, .152), (.72, .140, .134), (.40, .136, .126), (.14, .138, .130), (.03, .144, .136), (-.04, .130, .124), (-.10, .084, .082), (YJ, .080, .080)]          # bags over the belt, flat under it
# ---------------------------------------------------------------- paint
def edge_(c, e, q, m=1.):
    """narrow crimson binding along an edge; the dye stops there"""
    k = sstep(ED + .25, ED - .25, e) * m; c.layer(k, RED, .9, tint=0, keep=.6, shadow=.5, sr=1.5); c.Cl = np.maximum(getattr(c, 'Cl', 0), np.clip(k * 1.5, 0, 1)); c.D *= 1 - .40 * np.exp(-((e - ED - .1) / .45) ** 2) * m; dash(c, e - ED - 1.9, q, m)
def soft(c, x, y0, y1, d, a, w=3.2): q = S01((c.y - V(y0)) / (V(y1) - V(y0))); z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * np.sin(np.pi * q ** .75) ** 1.2 * np.exp(-(z / w) ** 2)
def paint_coat():
    H = V(YB); y_ = lambda c: TOP - c.y / 64
    def common(c):
        seam_(c, [(6.6, V(.24)), (6.6, H)], (-1.6,)); seam_(c, [(WS - 6.6, V(.24)), (WS - 6.6, H)], (1.6,))
        for x, d in ((38.4, 1), (166.4, -1)): ink(c, [(x + 2.4 * d, -2), (x + 2.4 * d, V(.36)), (x - d, V(.26))], .5, .44); stitches(c, [(x + 4.6 * d, -2), (x + 4.6 * d, V(.34)), (x + 1.2 * d, V(.24))], (0,))          # armhole
        c.D *= 1 - .30 * sstep(V(-.36), V(-.45), c.y) * sstep(V(-.58), V(-.45), c.y)          # shade of the belt
    F, c = pnt('cfr', S, 18, 8, WS, H, K8, 30001, smooth=2.4); c.ripple(.08, 9, 6); common(c); X = 1.6 - c.x / 64; e = (np.abs(X) - XO(y_(c))) * 64
    for s_ in (1, -1):
        x_ = lambda x: float(FX(s_ * x)); fold_(c, (x_(.94), V(.42)), (x_(.62), V(.22)), .08 * s_, 3.8, 1.3); fold_(c, (x_(.92), V(.18)), (x_(.66), V(.02)), .08 * s_, 3.4, 1.0)
        for x, d, k, a in ((.95, .16, .34, 1.0), (.78, .05, .26, .8), (.60, -.02, .30, .8)): soft(c, x_(x - d), k, -.06, -64 * s_ * d, a, 2.4)          # it bags over the belt
        for x, y0, y1, d, a in ((.93, -.44, -1.60, .08, 1.5), (.74, -.44, -1.25, .03, 1.2), (.56, -.44, -1.80, .10, 1.2), (1.16, -.46, -1.95, .04, 1.1), (.90, -1.20, -2.0, .02, 1.2), (.74, -1.45, -2.0, .02, .9)): soft(c, x_(x), y0, y1, -64 * s_ * d, a, 3.6)
        seam_(c, [(x_(.70), V(.96)), (x_(.76), V(.35)), (x_(.70), V(-.25)), (x_(.84), H)], (1.6,), .45, .6, .34)          # long seam, as on the garment drawing
    edge_(c, H - c.y, c.x, (e > -1) * 1.); edge_(c, e, c.y); calm(c); fine(F, 1.05, .97, celshade=.26, dirt=.01, wear=.40)
    B, c = pnt('cbk', S, 1036, 8, WS, H, K8, 30002, smooth=2.4); c.ripple(.08, 9, 6); common(c); y = y_(c); X = c.x / 64 - 1.6; x_ = lambda x: float(BX(x)); low = sstep(V(YS) - .5, V(YS) + 1., c.y)
    for s_ in (1, -1):
        fold_(c, (x_(.94 * s_), V(.46)), (x_(.52 * s_), V(.22)), -.08 * s_, 3.8, 1.3)
        for x, d, k, a in ((.95, .20, .40, 1.0), (.72, .08, .30, .8), (.42, .03, .36, .8)): soft(c, x_((x - d) * s_), k, -.06, 64 * s_ * d, a, 2.4)
        for x, y0, y1, d, a in ((.92, -.44, -1.60, .08, 1.5), (.66, -.44, -1.30, .04, 1.2), (.34, -.44, -1.20, .06, 1.2), (.60, -1.10, -2.0, .06, 1.3), (1.16, -.46, -1.95, .04, 1.1), (.90, -1.30, -2.0, .03, 1.1)): soft(c, x_(x * s_), y0, y1, 64 * s_ * d, a, 3.6)
        seam_(c, [(x_(.72 * s_), V(.96)), (x_(.76 * s_), V(.35)), (x_(.66 * s_), V(-.25)), (x_(.82 * s_), H)], (1.6 * s_,), .45, .6, .34)
    seam_(c, [(x_(0), 0), (x_(0), V(YS))], (1.7, -1.7), .6, .95, .55); e = (np.abs(X) - GP(y)) * 64; e = np.where(low > .01, e, 99.); edge_(c, H - c.y, c.x, (e > -1) * 1.); edge_(c, e, c.y, low)
    calm(c); fine(B, 1.05, .97, celshade=.26, dirt=.01, wear=.40)
    L, c = pnt('collar', S, 18, 1010, 200, 27, 4.2, 30004, smooth=1.6); c.ripple(.08, 4, 9); c.H += .7 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); edge_(c, e, np.where(e >= c.y - .01, c.x, c.y)); seamline(c, [(0, 24.2), (200, 24.2)], (-1.8,), .6); calm(c); fine(L, 1.06, .98, celshade=.16, dirt=.01, wear=.4)
    I, c = pnt('collarin', S, 18, 1160, 200, 20, 3.4, 30005, smooth=2, col='#b8b8b8'); c.ripple(.2, 3, 7); calm(c); fine(I, 1., .72, twill=.01, celshade=.1)
    T, c = pnt('jsh', S, 900, 1010, 42, 60, 3.6, 30006, smooth=2); c.ripple(.08, 7, 6); ink(c, [(38.4, -2), (38.4, 62)], .5, .40); stitches(c, [(36.4, -2), (36.4, 62)], (0,)); calm(c); fine(T, 1.05, 1.05, celshade=.14, dirt=.01); lining(S, 1090, 1010, 30007, '#8a8784')
WT, WB = -.050, -.480; WH = (WT - WB) * 64
def paint_belt():
    U_, c = pnt('blt', S, 40, 1300, 384, WH, 3.8, 30021, True, 1.6); c.ripple(.08, 3, 12); c.H += .5 * np.sin(np.pi * S01(c.y / WH)) ** .4; [stitches(c, [(-2, y), (386, y)], (0,)) for y in (2.0, WH - 2.0)]
    d = np.abs(c.y - WH * .5); m = sstep(1.55, 1.2, d); c.layer(m, RED, 1.0, tint=0, keep=.3, shadow=.6, sr=1.5); c.Cl = np.maximum(getattr(c, 'Cl', 0), np.clip(m * 1.5, 0, 1)); c.H += .8 * np.sqrt(np.clip(1 - (d / 1.5) ** 2, 0, 1)); c.D *= 1 - .45 * np.exp(-((d - 1.7) / .45) ** 2)
    seam_(c, [(288, 0), (288, WH * .4)], (1.6,)); seam_(c, [(288, WH * .6), (288, WH)], (1.6,)); calm(c, .2); fine(U_, 1.06, .98, celshade=.14, dirt=.01, wear=.35)
    C, c = pnt('crd', S, 1240, 1010, 42, 5, 6, 30022, smooth=.8, col=RED, tint=0); c.Cl = 1 + 0 * c.H; c.H += .8 * np.sin(np.pi * S01(c.y / 5)) ** .6; C.done(rough=.86, dirt=.03)
    K, c = pnt('knt', S, 1240, 1080, 24, 24, 5, 30023, smooth=1.0, col=RED, tint=0); c.Cl = 1 + 0 * c.H; c.ripple(.2, 4, 4); K.done(rough=.86, dirt=.03)
# ---------------------------------------------------------------- coat
full = surf(DP, .040); low = lambda y: float(S01((-.20 - np.mean(y)) / .20)); GN = lambda y: .80 * float(S01((np.mean(y) - YJ) / .35)) * float(np.interp(np.mean(y), [-.10, .0], [.45, 1.]))
def sides(t, y): t = np.asarray(t, float); return np.where(side6(t % 6), SD(y), lerp(full(t, max(np.mean(y), YJ)), O_(y) + 0 * t, low(y)))
UF = lambda t: 64 * (np.asarray(t, float) - TA); UBK = lambda t: 64 * (np.asarray(t, float) - TB)
open_ = lambda T, y: np.where(np.asarray(T) > 1.03, 1.03 + (np.asarray(T, float) - 1.03) * (.97 - float(XO(np.mean(y)))) / .97, T)          # T 1.03 .. 2 -> from the corner to the front edge
def join(M):
    """body and panels meet in one line: same points, same normals (stone_23hd.py)"""
    k, ks = [(f(YJ - .12) - f(YJ + .06)) / .18 for f in (O_, SD)]
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .55: continue
        if n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])])
        elif abs(v[0]) > 1 + SD(YJ) - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([np.sign(v[0]), ks, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
def coat():
    M = Mesh('CloudLongCoat', 'Torso'); f, b = P['cfr'], P['cbk']; ys = [1.045, .945, .84, .68, .50, .32, .16, .04, -.04, -.10, -.26, YJ]; id_ = lambda T, y: T; TF = np.array([.5, .97, 1.03, 1.22, 1.42, 1.62, 1.82, 2.0]); TQ = np.array([.5, .97, 1.03, 1.22, 1.45, 1.70, 1.9999])
    for at, p, uf, wp, T, o in ((lambda T: T, f, UF, open_, TF, sides), (lambda T: 4 - T, f, UF, open_, TF, sides), (lambda T: 3 + T, b, UBK, id_, TQ, sides), (lambda T: 7 - T, b, UBK, id_, TQ, sides)):
        sheet(M, p, 1, .5, T, ys, o, TOP, lambda T, y, at=at, wp=wp: at(wp(T, y)), GN, .040 if p is f else .034, 12 if p is f else 0, tuck=(1, 0), ends=(0, 1 if p is f else 0), uf=uf, med=MED(p), lp=P['lin'] if p is f else None)
    x = np.linspace(-.33, .33, 7); z = np.array([.5 + float(sides(np.array([5 + v]), 1.0)[0]) for v in x]); N_ = np.stack([np.stack([x, 0 * x + y, q], 1) for y, q in ((1.066, z - .30), (1.066, z - .075), (1.054, z - .016), (1.020, z - .004))]); u, v = P['jsh'].uv(np.repeat(np.linspace(6, 32, 7)[None], 4, 0), np.repeat(np.array([[36.], [50], [54], [57]]), 7, 1)); face(M, N_, u, v, (0, 1, .4))          # closes the back of the neck under the collar
    shoulders(M, P['jsh'], .378, lambda x: float(sides(np.array([2 - x]), 1.0)[0]), lambda x: float(sides(np.array([5 + x]), 1.0)[0]), .034); stand(M, 1.450, 1.400, (.655, .640), (.735, .760), 146, 21, .985, .034)
    for p, uf, T in ((f, UF, np.array([.5, .97, 1.03, 1.35, 1.68])), (f, UF, np.array([2.32, 2.65, 2.97, 3.03, 3.5])), (b, UBK, np.array([3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.03, 6.5]))): sheet(M, p, 1, .5, T, [YJ + .03, YJ - .03, YJ - .07], lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(YJ), O_(YJ)) - float(np.interp(-np.mean(y), [-YJ - .03, -YJ + .03, -YJ + .07], [.034, .034, .044])), TOP, gain=0, uf=uf)          # lip behind the top of each panel
    return join(M.finish(56))
# ---------------------------------------------------------------- panels
YP = [YJ, -.54, -.68, -.82, YS, -1.10, -1.27, -1.46, -1.65, -1.84, YB]
def off_(back):
    mid = .5 + 3 * back
    def f(t, y): t = np.asarray(t, float); past = np.maximum(mid + .06 - t, t - (mid + 3 - .06)).clip(0) / .16; g = float(S01((YJ - np.mean(y)) / .30)); return np.where(side6(t % 6), SD(y) + (-.034 - .012 * g if back else .020 * g) * past.clip(0, 1), O_(y))
    return f
def panel_(name, back):
    """two halves in one part, each a closed skin (outside, turned edges, lining), from .1 past the middle of the side to the opening. In the back they overlap a hair in the middle and move as one above the split"""
    M = Mesh(name, 'Torso'); p = P['cbk' if back else 'cfr']; g = off_(back); kw = dict(gain=lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), th=.028, line=len(YP), ends=(1, 1), uf=UBK if back else UF, med=MED(p), lp=P['lin']); T = np.array([.40, .70, .97, 1.03, 1.34, 1.67, 2.0])
    if back:
        for s_ in (1, -1):
            def w(T, y, s_=s_): m = np.mean(y); e = 2 - float(GP(m)) + (.012 if m >= YS - .01 else 0); q = np.where(T > 1.03, 1.03 + (T - 1.03) * (e - 1.03) / .97, T); return 5 - s_ * (2 - q)
            sheet(M, p, 1, .5, T, YP, lambda t, y, s_=s_: g(t, y) - (.004 if s_ < 0 else 0), TOP, w, **kw)
    else: [sheet(M, p, 1, .5, T, YP, g, TOP, (lambda T, y: open_(T, y)) if s_ > 0 else (lambda T, y: 4 - open_(T, y)), **kw) for s_ in (1, -1)]
    return join(M.finish(56))
SPEC = dict(CloudLongCoatFront=dict(pre='LCF', x=(.90, .45, -.45, -.90), hinge=YJ, step=.50, rows=3, hem=YB, back=0), CloudLongCoatBack=dict(pre='LCB', x=(.90, .35, -.35, -.90), hinge=YJ, step=.50, rows=3, hem=YB, back=1)); MARGIN = .30
def weights(s, V):
    """as stone_23hd.py: columns c1 c2 = right leg, c3 c4 = left leg; front halves never share a bone, back halves only above the split; round the corner the hold lets go more slowly"""
    n, X = s['rows'], np.array(s['x']); d = 1 if s['back'] else -1; q = np.clip((s['hinge'] - V[:, 1]) / s['step'], 0, None); K = np.zeros((len(V), n + 1)); a = np.clip(q + .5, 0, n - 1e-6); i = a.astype(int); f = a - i; top = q < .5; f[top] = q[top] * 2; i[top] = 0
    for k in range(len(V)): K[k, i[k]] += 1 - f[k]; K[k, min(i[k] + 1, n)] += f[k]
    c = np.clip((.50 - d * V[:, 2]) / .5, 0, 1.2) * (np.abs(V[:, 0]) > 1.02); h = np.clip(1 - q / (.5 + .5 * c), 0, 1); more = np.maximum(h - K[:, 0], 0); rest = 1 - K[:, 0]; g = np.where(rest > 1e-9, (1 - np.maximum(h, K[:, 0])) / np.maximum(rest, 1e-9), 0); K[:, 1:] *= g[:, None]; K[:, 0] += more
    r = V[:, 0] > 0; g = np.clip((np.abs(V[:, 0]) - X[1]) / (X[0] - X[1]), 0, 1); g = g * g * (3 - 2 * g); u = S01((V[:, 1] - YS + .12) / .12) * s['back']; m = (.5 - .5 * np.clip(np.abs(V[:, 0]) / X[1], 0, 1)) * u; m = np.where(np.abs(V[:, 0]) < .02, .5 * u, m)
    H = np.stack([r * g, np.where(r, 1 - g - m, m), np.where(r, m, 1 - g - m), ~r * g], 1); return np.concatenate([K[:, :1]] + [K[:, 1:] * H[:, [c]] for c in range(4)], 1)
# ---------------------------------------------------------------- belt
def ribbon(M, pts, n, w):
    a = np.array(pts); p = P['crd']; u = p.uv(np.linspace(2, 40, len(a)), 0)[0]; d = np.gradient(a, axis=0); s = np.cross(d, n); s /= np.linalg.norm(s, axis=1, keepdims=True); g = np.stack([a - s * w / 2, a + s * w / 2]); v = p.uv(0, np.array([.4, 4.6]))[1]; face(M, g + n * .016, u, v, tuple(n)); face(M, g, u, v, tuple(-n))
def belt():
    M = Mesh('CloudFlatBelt', 'Torso'); p = P['blt']; T = [.02, .5, .97, 1.03, 1.3, 1.6, 2.0, 2.4, 2.7, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]; WP = [(WT, .102), (WT - .018, .120), (-.20, .126), (-.35, .126), (WB + .018, .122), (WB, .104)]; m = (WT + WB) / 2
    off = lambda t, y: pk(WP, y) - .030 * side6(np.asarray(t, float) % 6) + .010 * np.sin(np.pi * np.clip(np.asarray(t, float) % 3 - 1, 0, 2) / 2); sheet(M, p, 1, .5, T, [WT, WT - .018, m + .026, m, m - .026, WB + .018, WB], off, WT, gain=.8, tuck=(1, 1))
    at = np.array([.02, m, -.5 - .140]); n = np.array([0, 0, -1.]); q = lambda a, b, c: tuple(at + np.array([a, b, 0]) + n * c)
    for s_ in (1, -1):
        ribbon(M, [q(0, 0, .012), q(s_ * .090, .044, .044), q(s_ * .170, -.004, .034), q(s_ * .085, -.036, .014)], n, .040); ribbon(M, [q(s_ * .010, -.004, .026), q(s_ * .044, -.13, .026), q(s_ * .052, -.27, .010), q(s_ * .055, -.46 if s_ > 0 else -.41, -.002)], n, .042)
    r = .036; g = np.array([[q(r * a * j, r * b * j, c) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1), (1, 1))] for j, c in ((1.1, .0), (1., .046), (.05, .058))]); p = P['knt']; f = np.cross(g[1, 0] - g[0, 0], g[0, 1] - g[0, 0]) @ (g[0, 0] + g[0, 1] - 2 * at) > 0; M.grid(g, p.uv(np.linspace(1, 23, 5), 0)[0], p.uv(0, np.array([1., 12, 22]))[1], flip=not f); return M.finish(56)
B30 = dict(CloudLongCoat=(coat, S), CloudLongCoatFront=(lambda: panel_('CloudLongCoatFront', 0), S), CloudLongCoatBack=(lambda: panel_('CloudLongCoatBack', 1), S), CloudFlatBelt=(belt, S))
if __name__ == '__main__':
    import moving_4344 as M4; M4.weights = weights; ms = run('cloud30', {S: (2048, 2048)}, [paint_coat, paint_belt], B30, []); files(ms, 30, SPEC, {n: O_ for n in SPEC}, (2048, 2048))
