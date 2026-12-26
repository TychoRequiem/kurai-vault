"""Stone 23 in HD (23-hd.png): mustard sleeveless long vest, open in the middle of the front, a broad dark brown band along the neck and both front edges down to the hem; under it a plain dark shirt to the hip with a round neck. The maroon wound sash (shared) holds the vest; below it the vest hangs to mid-thigh, open in front and split in the middle of the back. Everything for everyone. Sheet v23 (free for the accessories from y 1700 down).
Parts: StoneOpenVest (body to the hinge at y -.47, under the sash; collar band), StoneOpenVestFront (two loose halves, one part) and StoneOpenVestBack (one cloth, split from y -1.05 down), both moved by bones; StoneLongShirt (body of the dark shirt, own dye, can be worn alone).
Not here: sleeves (NightSleeve), sash, trousers, shin wraps, sandals and gloves are shared or existing pieces.
After mist_18hd.py: body and panels read ONE painting in two strips, so the band is one line from the neck to the hem. Halves and columns after skirt_58.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from scipy.interpolate import PchipInterpolator
from mist_13hd import calm, dash
from mist_18hd import turned, seam_
from stone_19hd import same, pk
S, K8, KT = 'v23', 4.85, 4.2; TOP = 1.02; V = lambda y: (TOP - y) * 64
YJ, YB, YS = -.47, -1.60, -1.05                          # hinge (under the sash, which ends at -.50), hem, top of the split in the back
DARK, DARK2 = same('#463c38'), same('#332b28')           # painted, not dyed: the vest can change colour without the band
TA, TB = .40, 3.40; WS = 3.2 * 64                        # each strip runs .1 past the middle of both sides
BW = .27; BU = BW * 64
FX = lambda x: 64 * (2 - np.asarray(x, float) - TA); BX = lambda x: 64 * (5 + np.asarray(x, float) - TB)          # x on the body -> across the painting
XQ = [(1.02, .345), (.98, .335), (.86, .312), (.70, .298), (.30, .295), (YJ, .300), (-1.0, .325), (YB, .365)]; XO = lambda y: np.interp(-np.asarray(y, float), [-a for a, _ in XQ], [b for _, b in XQ])          # half the opening in front
GP = lambda y: .034 * S01((YS - np.asarray(y, float)) / (YS - YB))          # half the split in the back
OQ = [(YJ, .076), (-.56, .096), (-.75, .122), (-1.0, .152), (-1.3, .185), (YB, .216)]; O_ = lambda y: pk(OQ, y)          # distance from the body, front and back
SQ = [(1.0, .050), (.60, .056), (.20, .058), (.02, .070), (-.05, .066), (-.12, .052), (YJ, .058), (-.75, .092), (-1.0, .122), (YB, .186)]; SD = lambda y: pk(SQ, y)
DP = [(1.02, .108, .110), (.72, .124, .116), (.40, .128, .116), (.14, .130, .120), (.02, .136, .128), (-.05, .124, .116), (-.12, .080, .078), (YJ, .076, .076)]          # bags over the sash, flat under it
NW, ND = .52, .150; DIP = lambda x: .012 + ND * np.cos(np.pi / 2 * np.clip(np.abs(np.asarray(x, float)) / NW, 0, 1)) ** 2; HS = -.93          # round neck of the shirt; its hem
# ---------------------------------------------------------------- paint
def soft(c, x, y0, y1, d, a, w=3.0): q = S01((c.y - V(y0)) / (V(y1) - V(y0))); z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * np.sin(np.pi * q ** .75) ** 1.2 * np.exp(-(z / w) ** 2)
def wedge(c, x, y0, d, l, w=4.2, a=.84): m = c.poly([(x, V(y0)), (x + d + w / 2, V(y0) + l), (x + d - w / 2, V(y0) + l)], .7); c.shade(m * sstep(V(y0) + l + 1, V(y0) + l * .45, c.y), a)
def band(c, e, q):
    """the dark band along an edge: a double layer on the cloth, a row of stitches along both sides"""
    k = sstep(-.25, .25, e) * sstep(BU + .22, BU - .22, e); T0 = c.T.copy(); c.layer(k, DARK, 1.5, tint=0, keep=.30, shadow=.62, sr=2.3); c.T = lerp(T0, 0., sstep(.35, .85, e) * sstep(BU - .38, BU - .88, e)); c.Cl = np.maximum(getattr(c, 'Cl', 0), k); c.H += .45 * np.exp(-((e - BU / 2) / (BU * .42)) ** 4) * k
    c.D *= 1 - .42 * np.exp(-((e - BU - .35) / .55) ** 2); [dash(c, e - a, q, k) for a in (1.7, BU - 1.7)]
def paint_vest():
    H = V(YB); y_ = lambda c: TOP - c.y / 64
    def common(c):
        turned(c, H - c.y, 6.2, c.x); seam_(c, [(6.6, V(.24)), (6.6, H - 6)], (-1.6,)); seam_(c, [(WS - 6.6, V(.24)), (WS - 6.6, H - 6)], (1.6,))
        for x, d in ((38.4, 1), (166.4, -1)): ink(c, [(x + 2.4 * d, -2), (x + 2.4 * d, V(.36)), (x - d, V(.26))], .5, .44); stitches(c, [(x + 4.6 * d, -2), (x + 4.6 * d, V(.34)), (x + 1.2 * d, V(.24))], (0,))          # armhole
        c.D *= 1 - .30 * sstep(V(-.40), V(-.50), c.y) * sstep(V(-.62), V(-.50), c.y)          # shade of the sash
    F, c = pnt('cfr', S, 18, 8, WS, H, K8, 23001, smooth=2.4); c.ripple(.08, 9, 6); common(c); X = 1.6 - c.x / 64; e = (np.abs(X) - XO(y_(c))) * 64
    for s_ in (1, -1):
        x_ = lambda x: float(FX(s_ * x)); crease(c, x_(.93), V(.44), x_(.67), V(.30), .9, 3.6, .11 * s_)
        for x, d, k, a in ((.97, .20, .40, 1.0), (.80, .07, .30, .8), (.655, -.02, .24, .7)): soft(c, x_(x - d), k, -.10, -64 * s_ * d, a, 2.3)          # it bags over the sash
        for x, y0, y1, d, a in ((.94, -.50, -1.35, .06, 1.5), (.78, -.50, -1.15, .02, 1.1), (.67, -.62, -1.55, .03, 1.0), (1.18, -.5, -1.5, .04, 1.0)): soft(c, x_(x), y0, y1, -64 * s_ * d, a)
        wedge(c, x_(.90), -.46, -5 * s_, 34); wedge(c, x_(.74), -.46, -1.5 * s_, 21)
    band(c, e, c.y); calm(c); fine(F, 1.05, .97, celshade=.28, dirt=.015, wear=.42)
    B, c = pnt('cbk', S, 1036, 8, WS, H, K8, 23002, smooth=2.4); c.ripple(.08, 9, 6); common(c); y = y_(c); X = c.x / 64 - 1.6; x_ = lambda x: float(BX(x)); low = sstep(V(YS) - 1, V(YS) + 1.5, c.y)
    for s_ in (1, -1):
        crease(c, x_(.93 * s_), V(.46), x_(.58 * s_), V(.32), .9, 3.6, -.11 * s_)
        for x, d, k, a in ((.97, .24, .42, 1.0), (.76, .10, .30, .8), (.52, .03, .36, .8), (.24, -.03, .22, .6)): soft(c, x_((x - d) * s_), k, -.10, 64 * s_ * d, a, 2.3)
        for x, y0, y1, d, a in ((.92, -.50, -1.35, .07, 1.5), (.70, -.50, -1.2, .03, 1.1), (.44, -.58, -1.55, .04, 1.2), (1.18, -.5, -1.5, .04, 1.0)): soft(c, x_(x * s_), y0, y1, 64 * s_ * d, a)
        wedge(c, x_(.88 * s_), -.46, 5 * s_, 32); wedge(c, x_(.52 * s_), -.46, 3 * s_, 24)
    seam_(c, [(x_(0), 0), (x_(0), V(YS))], (1.7, -1.7), .6, .95, .55); e = (np.abs(X) - GP(y)) * 64; turned(c, e, 4.0, c.y, low); c.D *= 1 - .75 * np.exp(-(e / .6) ** 2) * low; m = np.exp(-((c.y - V(YS)) / .5) ** 2) * (np.abs(X) < .055); c.H += .5 * m; c.D *= 1 - .25 * m          # split, with a small bar tack on top
    calm(c); fine(B, 1.05, .97, celshade=.28, dirt=.015, wear=.42)
    L, c = pnt('collar', S, 18, 1420, 200, BU, 3.9, 23004, smooth=1.6, col=DARK, tint=0); c.Cl = 1; c.ripple(.10, 4, 9); c.H += .7 * np.sin(np.pi * S01(c.y / BU)) ** .8; [dash(c, e - 1.7, c.x, 1.) for e in (c.y, BU - c.y)]; seam_(c, [(100, 0), (100, BU)], ()); calm(c); fine(L, 1.05, .98, celshade=.18, dirt=.015, wear=.35)
    I, c = pnt('collarin', S, 18, 1530, 200, 20, 3.2, 23005, smooth=2, col=DARK2, tint=0); c.Cl = 1; c.ripple(.2, 3, 7); calm(c); fine(I, 1.0, .72, twill=0, celshade=.12)
    T, c = pnt('should', S, 860, 1420, 42, 60, 3.6, 23006, smooth=2); c.ripple(.08, 7, 6); calm(c); fine(T, 1.04, 1.04); lining(S, 1060, 1420, 23007, '#7d7974')
def paint_shirt():
    H = V(HS); A, c = split('sht', S, [(18, 850), (860, 850)], 384, H, KT, 23010); c.ripple(.10, 9, 6); f = c.x < 192; X = (96 - c.x) / 64
    for q in ((60, V(.10), 84, V(.0), 1.0), (132, V(.12), 108, V(.0), 1.0), (78, V(-.04), 86, V(.16), .9), (114, V(-.04), 104, V(.13), .8), (40, V(.4), 64, V(.24), 1.0), (152, V(.4), 128, V(.24), 1.0), (232, V(.3), 262, V(.16), 1.0), (344, V(.3), 314, V(.16), 1.0)): crease(c, *q, 3.2, .1)
    for x, d, a in ((80, -3, 1.2), (112, 4, 1.2), (97, 1, .8), (44, -3, 1.1), (148, 3, 1.1), (240, -3, 1.0), (288, 1, 1.0), (336, 3, 1.0)): soft(c, x, -.50, HS + .05, d, a)
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    turned(c, H - c.y, 5.0, c.x * 382.2 / 384); e = c.y - V(1.0) - 64 * DIP(X); dx = 64 * .9 * np.gradient(DIP(X[0]), X[0])[None]; turned(c, np.where(f, e / np.sqrt(1 + np.clip(dx / 64, -1.2, 1.2) ** 2), 99.), 4.2, c.x); turned(c, np.where(~f, c.y - V(1.0) - .8, 99.), 4.2, c.x)
    c.D *= 1 - .34 * f * sstep(.36, .30, np.abs(X)) * sstep(.20, .29, np.abs(X)) * sstep(V(1.0), V(.9), c.y)          # shade of the vest beside its edges
    calm(c); fine(A, 1.05, .97, celshade=.26, dirt=.015, wear=.35)
# ---------------------------------------------------------------- vest
full = surf(DP, .040); low = lambda y: float(S01((-.22 - np.mean(y)) / .22)); GN = lambda y: .80 * float(S01((np.mean(y) - YJ) / .4)) * float(np.interp(np.mean(y), [-.12, .0], [.45, 1.]))
def sides(t, y): t = np.asarray(t, float); return np.where(side6(t % 6), SD(y), lerp(full(t, max(np.mean(y), YJ)), O_(y) + 0 * t, low(y)))
def front(t, y): t = np.asarray(t, float); return sides(t, y) - .030 * S01(1 - (np.abs(t - 2) - float(XO(np.mean(y)))) / .24) * float(S01((np.mean(y) + .14) / .16))          # the edge lies on the chest
UF = lambda t: 64 * (np.asarray(t, float) - TA); UBK = lambda t: 64 * (np.asarray(t, float) - TB)
open_ = lambda T, y: np.where(np.asarray(T) > 1.03, 1.03 + (np.asarray(T, float) - 1.03) * (.97 - float(XO(np.mean(y)))) / .97, T)          # T 1.03 .. 2 -> from the corner to the front edge
def join(M):
    """body and panels meet in one line: same points, same normals"""
    k, ks = [(f(YJ - .12) - f(YJ + .06)) / .18 for f in (O_, SD)]
    for i, (v, n) in enumerate(zip(M.V, M.N)):
        if abs(v[1] - YJ) > .004 or abs(n[1]) > .55: continue
        if n[2] * v[2] > 0 and abs(n[2]) > .5 and abs(v[2]) > .5 + O_(YJ) - .012: q = np.array([0, k, np.sign(v[2])])
        elif abs(v[0]) > 1 + SD(YJ) - .012 and n[0] * v[0] > 0 and abs(n[0]) > .5: q = np.array([np.sign(v[0]), ks, 0])
        else: continue
        M.N[i] = q / np.linalg.norm(q)
    return M
def openvest():
    M = Mesh('StoneOpenVest', 'Torso'); f, b = P['cfr'], P['cbk']; ys = [1.02, .945, .86, .75, .60, .42, .26, .12, .02, -.05, -.12, -.30, YJ]; id_ = lambda T, y: T; TF = np.array([.5, .97, 1.03, 1.22, 1.42, 1.60, 1.80, 2.0]); TQ = np.array([.5, .97, 1.03, 1.22, 1.45, 1.70, 1.9999])
    for at, p, uf, wp, T, o in ((lambda T: T, f, UF, open_, TF, front), (lambda T: 4 - T, f, UF, open_, TF, front), (lambda T: 3 + T, b, UBK, id_, TQ, sides), (lambda T: 7 - T, b, UBK, id_, TQ, sides)):
        sheet(M, p, 1, .5, T, ys, o, TOP, lambda T, y, at=at, wp=wp: at(wp(T, y)), GN, .058 if p is f else .034, 0, tuck=(1, 0), ends=(0, 1 if p is f else 0), uf=uf, med=MED(p))
    X0 = .42; X = np.array([X0, X0 + .02, .50, .60, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder: one smooth piece from front to back
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f_, b_ = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f_ + .050), (1.016, -f_ + .020), (1.030, -f_ + .075), (1.038, 0), (1.030, b_ - .075), (1.016, b_ - .020), (.975, b_ - .050)))])
        G = np.array(G); a_, c_ = s_.uv(np.repeat(((X - X0) / (1.014 - X0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, c_, (0, 1, 0))
    collar23(M)
    for p, uf, T in ((f, UF, np.array([.5, .97, 1.03, 1.35, 1.695])), (f, UF, np.array([2.305, 2.65, 2.97, 3.03, 3.5])), (b, UBK, np.array([3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.03, 6.5]))): sheet(M, p, 1, .5, T, [YJ + .03, YJ - .03, YJ - .07], lambda t, y: np.where(side6(np.asarray(t, float) % 6), SD(YJ), O_(YJ)) - float(np.interp(-np.mean(y), [-YJ - .03, -YJ + .03, -YJ + .07], [.034, .034, .044])), TOP, gain=0, uf=uf)          # lip behind the top of each panel: no light through the join
    return join(M.finish(56))
IN_ = [(0, 1.245, .700), (.42, 1.235, .565), (.68, 1.20, .20), (.705, 1.155, -.15), (.60, 1.112, -.40), (.455, 1.072, -.555), (.352, 1.015, -.632), (.328, .945, -.624)]          # collar band: inner edge, from the middle of the back to the front
OUT = [(0, 1.020, .655), (.52, 1.030, .645), (.82, 1.048, .40), (.875, 1.050, .05), (.815, 1.046, -.30), (.700, 1.044, -.520), (.624, 1.012, -.632), (.600, .945, -.630)]          # its outer edge
def collar23(M, n=12, th=.040):
    """collar18 of mist_18hd.py with a band of .27: it lies on the shoulders and stands up behind the neck; in front it meets the painted band"""
    c, ci = P['collar'], P['collarin']; s = np.linspace(0, 1, n)
    def path(Q): Q = np.array(Q); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; return np.stack([PchipInterpolator(L / L[-1], Q[:, i])(s) for i in range(3)], 1)
    two_ = lambda A: np.vstack([A[::-1] * [-1, 1, 1], A[1:]]); a, b = two_(path(IN_)), two_(path(OUT)); m = len(a); u = np.linspace(2, 198, m); t = np.gradient(a + b, axis=0); nr = np.cross(t, b - a); nr /= np.linalg.norm(nr, axis=1, keepdims=True); nr *= np.sign(nr[m // 2] @ np.array([0, .3, 1.]))
    q = np.array([0, .12, .5, .88, 1.]); up = np.array([.0, .016, .024, .014, -.022]); O = np.stack([a + (b - a) * k + nr * h for k, h in zip(q, up)]); d = a * [1, 0, 1]; d /= np.linalg.norm(d, axis=1, keepdims=True); X = c.uv(u, 0)[0]
    face_out = lambda G, x, y, o: M.grid(G, x, y, flip=((np.cross(G[0][m // 2 + 1] - G[0][m // 2], G[1][m // 2] - G[0][m // 2]) @ o) > 0))
    face_out(O, X, c.uv(0, q * BU)[1], nr[m // 2]); I = np.stack([a - d * th + [0, -.010, 0], np.stack([(a - d * th)[:, 0], np.minimum(a[:, 1] - .02, .97), (a - d * th)[:, 2]], 1)])
    face_out(np.stack([O[0], a - d * th * .5 + [0, .008, 0], I[0]]), X, c.uv(0, np.array([0, 1.2, 2.4]))[1], np.array([0, 1., 0])); face_out(I, ci.uv(u, 0)[0], ci.uv(0, np.array([1., 18.]))[1], -d[m // 2])
# ---------------------------------------------------------------- panels
YP = [YJ, -.58, -.70, -.82, -.94, YS, -1.17, -1.30, -1.45, YB]
def off_(back):
    mid = .5 + 3 * back
    def f(t, y): t = np.asarray(t, float); past = np.maximum(mid + .06 - t, t - (mid + 3 - .06)).clip(0) / .16; g = float(S01((YJ - np.mean(y)) / .30)); return np.where(side6(t % 6), SD(y) + (-.034 - .012 * g if back else .020 * g) * past.clip(0, 1), O_(y))
    return f
def panel_(name, back):
    """two halves in one part, each a closed skin (outside, turned edges, lining), from .1 past the middle of the side to the opening. In the back they overlap a hair in the middle and move as one above the split"""
    M = Mesh(name, 'Torso'); p = P['cbk' if back else 'cfr']; g = off_(back); kw = dict(gain=lambda y: .62 * float(S01((YJ - np.mean(y)) / .45)), th=.028, line=len(YP), ends=(1, 1), uf=UBK if back else UF, med=MED(p), lp=P['lin'])
    if back:
        T = np.array([.40, .70, .97, 1.03, 1.34, 1.67, 2.0])
        for s_ in (1, -1):
            w = lambda T, y, s_=s_: (lambda q: 5 - s_ * (2 - q))(np.where(T > 1.99, 2 - float(GP(np.mean(y))) + (.012 if np.mean(y) >= YS - .01 else 0), T)); sheet(M, p, 1, .5, T, YP, lambda t, y, s_=s_: g(t, y) - (.004 if s_ < 0 else 0), TOP, w, **kw)
    else:
        T = np.array([.40, .70, .97, 1.03, 1.30, 1.62, 2.0]); [sheet(M, p, 1, .5, T, YP, g, TOP, (lambda T, y: open_(T, y)) if s_ > 0 else (lambda T, y: 4 - open_(T, y)), **kw) for s_ in (1, -1)]
    return join(M.finish(56))
SPEC = dict(StoneOpenVestFront=dict(pre='OVF', x=(.90, .40, -.40, -.90), hinge=YJ, step=.36, rows=3, hem=YB, back=0), StoneOpenVestBack=dict(pre='OVB', x=(.90, .30, -.30, -.90), hinge=YJ, step=.36, rows=3, hem=YB, back=1))
def weights(s, V):
    """points x (hold, c1 r1.., c2 r1.., ..). Columns c1 c2 = right leg, c3 c4 = left leg. Front: a half never follows a bone of the other half. Back: above the split the two inner columns run into each other, below it each half is on its own. Round the corner the hold lets go more slowly, so the side does not tear open"""
    n, X = s['rows'], np.array(s['x']); d = 1 if s['back'] else -1; q = np.clip((s['hinge'] - V[:, 1]) / s['step'], 0, None); K = np.zeros((len(V), n + 1)); a = np.clip(q + .5, 0, n - 1e-6); i = a.astype(int); f = a - i; top = q < .5; f[top] = q[top] * 2; i[top] = 0
    for k in range(len(V)): K[k, i[k]] += 1 - f[k]; K[k, min(i[k] + 1, n)] += f[k]
    c = np.clip((.50 - d * V[:, 2]) / .5, 0, 1.2) * (np.abs(V[:, 0]) > 1.02); h = np.clip(1 - q / (.5 + .5 * c), 0, 1); more = np.maximum(h - K[:, 0], 0); rest = 1 - K[:, 0]; g = np.where(rest > 1e-9, (1 - np.maximum(h, K[:, 0])) / np.maximum(rest, 1e-9), 0); K[:, 1:] *= g[:, None]; K[:, 0] += more
    r = V[:, 0] > 0; g = np.clip((np.abs(V[:, 0]) - X[1]) / (X[0] - X[1]), 0, 1); g = g * g * (3 - 2 * g); m = (.5 - .5 * np.clip(np.abs(V[:, 0]) / X[1], 0, 1)) * S01((V[:, 1] - YS + .12) / .12) * s['back']; m = np.where(np.abs(V[:, 0]) < .02, .5 * S01((V[:, 1] - YS + .12) / .12) * s['back'], m)
    H = np.stack([r * g, np.where(r, 1 - g - m, m), np.where(r, m, 1 - g - m), ~r * g], 1); return np.concatenate([K[:, :1]] + [K[:, 1:] * H[:, [c]] for c in range(4)], 1)
# ---------------------------------------------------------------- shirt
def longshirt():
    M = Mesh('StoneLongShirt', 'Torso'); p = P['sht']; ys = [1.0, .90, .78, .60, .35, .10, -.15, -.40, -.60, -.77, HS]; OS = [(1.0, .030), (.5, .034), (.05, .040), (-.40, .046), (-.60, .060), (-.77, .076), (HS, .094)]; OZ = [(1.0, .014), (.42, .016), (.0, .028), (-.47, .030), (HS, .030)]
    off = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(OZ, y), pk(OS, y)); gn = lambda y: .62 * float(S01((1.02 - np.mean(y)) / .15)); yf = lambda t, y: y - DIP(2 - np.asarray(t, float)) * float(S01((y - .60) / .40)) * ((np.asarray(t) > 1) & (np.asarray(t) < 3))
    k = dict(tuck=(1, 0), uf=lambda t: 64 * (np.asarray(t, float) - .5), med=MED(p), lp=P['lin'])
    sheet(M, p, 1, .5, [.5, .97, 1.03, 1.28, 1.48, 1.60, 1.72, 1.86, 2.0, 2.14, 2.28, 2.40, 2.52, 2.72, 2.97, 3.03, 3.5], ys, off, TOP, None, gn, .022, 2, yf=yf, **k); sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.35, 4.67, 5.0, 5.33, 5.65, 5.97, 6.03, 6.4999], ys, off, TOP, None, gn, .022, 2, **k)
    for q in (1, -1):          # tops of the shoulders, for the shirt without the vest
        X = np.array([.40, .52, .74, 1.0, 1.012]); G = np.array([[(x * q, y - (.03 if x > 1.005 else 0), z) for y, z in ((1 - float(DIP(x)), -.529), (1.004, -.47), (1.008, 0), (1.004, .47), (.999, .529))] for x in X]); a, b = p.uv(np.repeat((40 + X * 40)[:, None], 5, 1), np.repeat(np.array([[45., 49., 64., 79., 83.]]), 5, 0)); face(M, G, a, b, (0, 1, 0))
    return M.finish(56)
def shirt23():
    """drawn shirt under the shapes: round neck a little deeper than that of StoneLongShirt, long sleeves"""
    t, l = Canvas(384, 128, 5, True), Canvas(256, 128, 6, True); T_ = Template(); m = np.where((t.x < 192) & (np.abs(t.x - 128) < 64 * NW), sstep(-.3, .3, t.y - 64 * (DIP((128 - t.x) / 64) + .02)), 1.); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m)
    h = 1.66 * 64; m = l.rect(-9, -9, 270, h); l.layer(m, '#e2e2e2', 0); l.ripple(.4, 9, 6, m)
    for c in (t, l): c.light(relief=.8, wear=0, dirt=0, weave=0, brush=.01)
    im = l.image(); T_.torso(t.image()); T_.limb(im, 'R'); l.mirror(); l.light(relief=.8, wear=0, dirt=0, weave=0, brush=.01); T_.limb(l.image(), 'L'); T_.save(f'{R}/templates/stone23_shirt.png')
B23 = dict(StoneOpenVest=(openvest, S), StoneLongShirt=(longshirt, S), StoneOpenVestFront=(lambda: panel_('StoneOpenVestFront', 0), S), StoneOpenVestBack=(lambda: panel_('StoneOpenVestBack', 1), S))
if __name__ == '__main__':
    if 'cloth' in sys.argv: shirt23()
    ms = run('stone23', {S: (2048, 2048)}, [paint_vest, paint_shirt], B23, [])
    import json, geo, moving_4344 as M4; M4.weights = weights; at = np.array((2048., 2048.)); D = [M4.skinned(ms[n], s, O_, f'{R}/models/hq_{S}_{n.lower()}.glb', atlas=at) for n, s in SPEC.items()]
    for d in D: d['prefix'] = d['pre']
    json.dump(D, open(f'{R}/models/stone23_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=at); np.savez(f'{R}/models/stone23_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print({n: len(m.F) for n, m in ms.items()}, 'sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
