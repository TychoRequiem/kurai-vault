"""Stone 61 in HD (61-hd.png): maroon shirt with a round neck and short sleeves; over it a brown leather chest guard: a plate in front and one behind, two broad shoulder straps sewn on top, laced at both sides with thongs; narrow dark belt. Everything for everyone. Sheet v61 (2048 x 2048).
Parts: StoneShortTee (hem y -.45 under the belt), StoneShortTeeSleeveR/L (end y .14), StoneLaceGuard (separate item), StoneFlatBelt (belt slot). Nothing moves, no bones.
Not here: forearm wraps, balloon trousers, shin wraps and sandals are shared pieces.
Shirt after stone_60hd.py and sand_53hd.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash, edgeband
from mist_18hd import turned
from sand_53hd import shoulders, flip_, leather, worn
from stone_19hd import same, pk, uf_
S = 'v61'; SIZE = (2048, 2048); TOP = 1.02; V = lambda y: (TOP - y) * 64
HEM = -.45; JT, JS = 1.04, .14; SV = lambda y: (JT - y) * 64          # shirt; sleeve
PT, PB, PX = .72, -.17, .90; PW, PH = PX * 128, (PT - PB) * 64; PV = lambda y: (PT - y) * 64          # plates
EX = [(PT, .79), (.695, .85), (.64, .89), (.45, .90), (0, .885), (-.10, .87), (-.145, .84), (PB, .78)]; XE = lambda y: pk(EX, y)
EY = (.455, .315, .175, .035, -.10); XO = .775                          # eyelets: heights, distance from the middle
SX = (.50, .79)                                                       # shoulder straps: inner and outer edge
BT, BB = -.27, -.475                                                  # belt
CORD, THR = same('#64503e'), same('#86735a')                                                # painted, not dyed
# ---------------------------------------------------------------- paint
FIN = dict(celshade=.24, dirt=.015, wear=.35)
def paint_tee():
    H = V(HEM); J, c = split('jkt', S, [(18, 8), (1004, 8)], 384, H, 4.9, 61001); c.ripple(.08, 9, 6)
    for q in ((37, V(.40), 60, V(.22), 1.1), (155, V(.40), 130, V(.22), 1.1), (229, V(.42), 262, V(.22), 1.1), (347, V(.42), 314, V(.22), 1.1), (120, V(.80), 100, V(.70), .7), (264, V(.80), 290, V(.72), .7)): crease(c, *q, 3.6, .11)
    for x, d, e, a in ((62, -14, .16, 1.2), (84, 5, .20, 1.0), (108, -5, .22, 1.1), (130, 14, .16, 1.2), (152, -8, .20, 1.0), (40, 8, .20, 1.0), (236, 16, .16, 1.2), (262, -6, .22, 1.0), (290, 4, .20, 1.0), (316, 6, .22, 1.0), (340, -16, .16, 1.2), (12, 4, .20, .9), (204, -4, .20, .9)): c.fold((x, V(-.25)), (x + d, V(-.25 + e)), bend=.06, w=3.0, amp=a, taper=(.05, .03))          # bunches over the belt
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.4 * d, -2), (x + 2.4 * d, V(.36)), (x - d, V(.26))], .5, .44); stitches(c, [(x + 4.2 * d, -2), (x + 4.2 * d, V(.34))], (0,))
    edgeband(c, H - c.y, 4.6); dash(c, H - c.y - 3.4, c.x * 382.2 / 384); calm(c); fine(J, 1.03, .97, **FIN)
    L, c = pnt('collar', S, 18, 1660, 200, 12, 4.6, 61007, smooth=1.4); c.H += .7 * np.sin(np.pi * S01(c.y / 12)) ** .8; stitches(c, [(-2, 9.0), (202, 9.0)], (0,)); ink(c, [(-2, 11.2), (202, 11.2)], .6, .45); calm(c); fine(L, 1.05, .97, dirt=.015, wear=.35)
    I, c = pnt('collarin', S, 18, 1745, 200, 12, 3.4, 61008, smooth=2, col='#b4b0a8'); calm(c); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 18, 1815, 42, 60, 3.6, 61009, smooth=2); c.ripple(.08, 7, 6); ink(c, [(38.4, -2), (38.4, 62)], .5, .40); stitches(c, [(36.6, -2), (36.6, 62)], (0,)); calm(c); fine(T, 1.02, 1.02); lining(S, 200, 1815, 61010, '#7d7974')
    h = SV(JS); A, c = split('slv', S, [(18, 1000), (840, 1000)], 256, h, 6.0, 61002, 2.3); c.ripple(.08, 9, 6)          # sleeve: 0-128 side and front, 128-256 side and back
    for q in ((92, 14, 70, 30, 1.1), (40, 18, 60, 34, 1.0), (166, 14, 190, 30, 1.1), (222, 20, 200, 36, 1.0), (14, 24, 24, 42, .8)): crease(c, *q, 3.4, .10)
    for x, y0, d, a in ((52, .62, -2, .9), (84, .55, 3, 1.0), (176, .58, -3, 1.0), (206, .62, 2, .9)): c.fold((x, SV(y0)), (x + d, h - 5), bend=.03, w=3.2, amp=a, taper=(.05, .10))
    seamline(c, [(.2, 0), (.2, h)], (1.6,), .5, .7, .4); seamline(c, [(-2, 3.2), (258, 3.2)], (1.6,), .5, .7, .36); edgeband(c, h - c.y, 5.2); dash(c, h - c.y - 3.9, c.x * 253.5 / 256); calm(c); fine(A, 1.04, .97, **FIN)
    K, c = pnt('top', S, 1680, 1680, 76, 76, 4.5, 61011, smooth=2.4); c.ripple(.10, 8, 7); [crease(c, *q, 3.6, .1) for q in ((8, 20, 34, 30, 1.0), (68, 24, 44, 33, .9), (10, 56, 36, 46, .9), (66, 58, 42, 47, 1.0))]; calm(c); fine(K, 1., 1., **FIN)
def paint_guard():
    for n, x0, back, seed in (('plf', 18, 0, 61021), ('plb', 980, 1, 61022)):
        A, c = pnt(n, S, x0, 500, PW, PH, 8.0, seed, smooth=2.2); c.ripple(.10, 14, 9); m_ = PW / 2; ys = np.linspace(PT, PB, 40)
        for q in ((-46, .20, -22, .10, .8), (44, .12, 20, .02, .8), (-34, -.10, -10, -.13, .7), (36, -.08, 12, -.12, .7), (-14, .62, 12, .60, .5)): crease(c, m_ + q[0], PV(q[1]), m_ + q[2], PV(q[3]), q[4], 3.6, .10)          # soft bends of thick leather
        R_ = [(m_ + 64 * XE(y), PV(y)) for y in ys]; L_ = [(PW - x, y) for x, y in R_]; edge = R_ + L_[::-1] + [R_[0]]
        d, t, l = c.dist(edge); e = np.abs(d); stitches(c, edge, (3.0, -3.0), 3.0, 1.6, col=THR); c.H -= .5 * np.exp(-((e - 4.6) / .6) ** 2); c.D *= 1 - .20 * np.exp(-((e - 4.6) / .5) ** 2)          # pressed line next to the stitching
        for y in EY:
            for s_ in (1, -1):
                r = np.hypot(c.x - m_ - s_ * 64 * XO, c.y - PV(y)); c.D *= 1 - .22 * np.exp(-(r / 3.4) ** 4); k = sstep(1.95, 1.7, r); c.layer(k, '#6f6a62', .8, tint=0, shadow=.5, sr=1.0, metal=1); c.D *= 1 - .75 * sstep(1.15, .9, r)
        c.D *= 1 - .16 * np.exp(-((c.y - PV(PB)) / 5) ** 2); calm(c, .45); worn(c, e, seed); leather(A, 1.06, .95)
    L = float(LEN); B, c = pnt('str', S, 18, 1420, L, 19.2, 5.6, 61023, smooth=1.4); c.ripple(.12, 9, 6); c.H += .5 * np.sin(np.pi * S01(c.y / 19.2)) ** .5; [stitches(c, [(-1, y), (L + 1, y)], (0,), 3.0, 1.6, col=THR) for y in (2.6, 16.6)]
    for a, b in ((2.4, 14.4), (L - 14.4, L - 2.4)): [stitches(c, q, (0,), 2.4, 1.3, col=THR) for q in ([(a, 2.6), (a, 16.6)], [(b, 2.6), (b, 16.6)], [(a, 2.6), (b, 16.6)], [(a, 16.6), (b, 2.6)])]
    calm(c, .45); worn(c, np.minimum(np.minimum(c.y, 19.2 - c.y), np.minimum(c.x, L - c.x)), 3); leather(B, 1.05, 1.05)
    B, c = pnt('blt', S, 18, 1560, 384, (BT - BB) * 64, 4.6, 61024, True, 1.4); h = (BT - BB) * 64; c.ripple(.15, 3, 11); y = h * .50 + .5 * np.sin(c.x / 61.1); c.H += .8 * np.sin(np.pi * S01(c.y / y * .999)) ** .5 * (c.y < y) + .8 * np.sin(np.pi * S01((c.y - y) / (h - y))) ** .5 * (c.y >= y); c.D *= 1 - .55 * np.exp(-((c.y - y) / .5) ** 2) - .14 * np.exp(-((c.y - y - 1.5) / 1.2) ** 2) * (c.y > y)          # two turns
    dash(c, c.y - 1.7, c.x * 382.2 / 384, 1.); dash(c, h - 1.7 - c.y, c.x * 382.2 / 384, 1.); m = c.rect(203, -2, 206, 20, .3); c.D *= 1 - .4 * np.exp(-((c.x - 206) / .6) ** 2) * (c.y < y); calm(c, .45); worn(c, np.minimum(c.y, h - c.y), 4); leather(B, 1.08, .96)          # end tucked in on the left side
    C, c = pnt('crd', S, 1500, 1700, 20, 34, 6, 61025, smooth=.8, col=CORD, tint=0); c.ripple(.12, 4, 6); c.D *= 1 - .25 * np.exp(-((c.x - 1) / 1.2) ** 2) - .25 * np.exp(-((c.x - 19) / 1.2) ** 2); C.done(rough=.68, dirt=.06)
# ---------------------------------------------------------------- shirt
DP = [(1.02, .074, .072), (.72, .086, .080), (.40, .090, .084), (.0, .092, .086), (-.14, .104, .098), (-.22, .116, .108), (-.265, .100, .094), (-.31, .062, .060), (HEM, .060, .060)]          # bags over the belt (outside .098), flat under it
SQ = [(1.0, .018), (.42, .030), (0, .050), (-.20, .072), (-.265, .064), (-.31, .048), (HEM, .048)]
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y)); GN = lambda y: (.80 if np.mean(y) > -.27 else .35) * float(S01((1.0 - np.mean(y)) / .10))
def tee():
    M = Mesh('StoneShortTee', 'Torso'); p = P['jkt']; ys = [1.02, .985, .93, .82, .68, .50, .30, .10, -.06, -.16, -.22, -.265, -.31, HEM + .012, HEM]; k = dict(tuck=(1, 0), uf=uf_, med=MED(p), lp=P['lin'])
    sheet(M, p, 1, .5, [.5, .97, 1.03, 1.27, 1.51, 1.75, 2.0, 2.25, 2.49, 2.73, 2.97, 3.03, 3.5], ys, bs, TOP, None, GN, .030, 3, **k)
    sheet(M, p, 1, .5, [3.5, 3.97, 4.03, 4.27, 4.51, 4.75, 5.0, 5.25, 5.49, 5.73, 5.97, 6.03, 6.4999], ys, bs, TOP, None, GN, .030, 3, **k)
    F_, B_ = (float(full(np.array([q]), 1.0)[0]) for q in (2.0, 5.0)); shoulders(M, P['should'], -.02, lambda x: float(full(np.array([2 - x]), 1.0)[0]), lambda x: float(full(np.array([5 + x]), 1.0)[0]), .990); flip_(M, len(M.v) - 1)
    c, ci = P['collar'], P['collarin']; n = 25; q = np.array([0, .16, .60, 1.]); cu = np.linspace(.5, 199.5, n)
    def ring(k, d, dy=0):          # narrow band round the neck, on the flat of chest and back where the circle would stand out
        w = np.linspace(-np.pi, np.pi, n); g = (1 - np.cos(w)) / 2; return np.stack([np.sin(w) * (lerp(.645, .620, k) - d), lerp(1.100 - .022 * g + dy, 1.012, k), np.clip(np.cos(w) * (lerp(.645, .620, k) - d), -.5 - F_ - .004 + d, .5 + B_ + .004 - d)], 1)
    O = [ring(k, .006 * (k == 0)) for k in q]; I = [ring(k, .034) for k in q]; X = c.uv(cu, 0)[0]; face(M, O, X, c.uv(0, q * 12)[1], 'c'); face(M, [O[0], ring(0, .020, .010), I[0]], X, c.uv(0, np.array([0, .8, 1.6]))[1], (0, 1, 0)); face(M, I[::-1], ci.uv(cu, 0)[0], ci.uv(0, 1 + q[::-1] * 10)[1], 'c')
    M.f[-1] = M.f[-1][:, ::-1]          # the inside looks inwards
    return M.finish(56)
SLP = [(JT, .040), (.90, .058), (.70, .072), (.48, .092), (.30, .112), (JS + .05, .130), (JS + .012, .132), (JS, .122)]
def teesleeve(M):
    p, off = P['slv'], limb_off(SLP, .30); G = limb2(M, p, LT2, [JT, .95, .80, .62, .44, .28, JS + .012, JS], off, JT, gain=lambda y: .85 * float(S01((JT - y) / .14)), line=3, lp=P['lin'], th=.034)
    q = np.array([G[0], G[0] * [.92, 1, .92] + [0, .022, 0], G[0] * [.5, 1, .5] + [0, .030, 0], G[0] * [.002, 1, .002] + [0, .030, 0]]); face(M, q, *P['top'].uv(38 + q[..., 0] * 62, 38 + q[..., 2] * 62), (0, 1, 0))
    o = np.maximum(off(np.array(LT2 + [4.02]), JS) - .045, .012); T = np.array(LT2 + [4.02]); a, b = outline(T, .5, .5, o), outline(T, .5, .5, 0 * T + .004); r = [np.stack([w[0], 0 * T + JS + .05 + d, w[1]], 1) for w, d in ((a, 0), (b, .02))]; face(M, r, P['lin'].uv(15 + 12 * np.sin(np.linspace(0, 6, len(T))), 0)[0], P['lin'].uv(0, np.array([6, 24]))[1], (0, -1, 0))
# ---------------------------------------------------------------- guard
PF, PK = [(PT, .130), (.3, .138), (PB, .146)], [(PT, .122), (.3, .130), (PB, .138)]; TH = .040
def strappath():
    """lower side of a strap, from the front plate over the shoulder to the back plate: (y, z)"""
    f = lambda y: float(full(np.array([1.3]), y)[0]); b = lambda y: float(full(np.array([5.7]), y)[0]); q = [(y, -.5 - pk(PF, y) - .004) for y in (.545, .63, .715)] + [(.80, -.5 - f(.80) - .030), (.92, -.5 - f(.92) - .020), (1.010, -.5 - f(1.) - .012), (1.052, -.5 - f(1.) + .045), (1.058, -.22), (1.058, .22)]
    return np.array(q + [(1.052, .5 + b(1.) - .045), (1.010, .5 + b(1.) + .012), (.92, .5 + b(.92) + .020), (.80, .5 + b(.80) + .030)] + [(y, .5 + pk(PK, y) + .004) for y in (.715, .63, .545)])
SP = strappath(); SL = np.r_[0, np.cumsum(np.hypot(*np.diff(SP, axis=0).T))] * 64; LEN = SL[-1]
def norm2(Q):
    """outward direction along a path of (y, z)"""
    d = np.gradient(Q, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; return np.stack([d[:, 1], -d[:, 0]], 1)
def lace(M, pts, out, r=.021):
    """cord on a surface: two sloping faces, no underside"""
    pts, out = np.array(pts, float), np.array(out, float); out /= np.linalg.norm(out, axis=1)[:, None]; d = np.gradient(pts, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; sd = np.cross(d, out); sd /= np.linalg.norm(sd, axis=1)[:, None]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))] * 64; p = P['crd']
    G = np.stack([pts - sd * r - out * r * .5, pts + out * r, pts + sd * r - out * r * .5], 1); face(M, G, p.uv(np.array([1., 5., 9.]), 0)[0], p.uv(0, 1 + 32 * L / max(L[-1], 34))[1], out.mean(0))
def guard():
    M = Mesh('StoneLaceGuard', 'Torso'); ys = [PT, .695, .64, .45, .24, .03, -.10, -.145, PB]
    for n, t0, pr in (('plf', 2, PF), ('plb', 5, PK)):
        p = P[n]; sheet(M, p, 1, .5, t0 + np.array([-1, -.94, -.62, -.3, 0, .3, .62, .94, 1]) * PX, ys, lambda t, y, pr=pr: 0 * np.asarray(t, float) + pk(pr, y) - .012 * (np.abs(np.asarray(t) - t0) > XE(y) - .01), PT, lambda T, y, t0=t0: t0 + (np.asarray(T) - t0) * XE(y) / PX, .5, TH, len(ys), tuck=(1, 0), ends=(1, 1), uf=lambda t, t0=t0: 64 * (np.asarray(t, float) - t0 + PX), med=MED(p), lp=P['lin'])
    p = P['str']; N = norm2(SP); w = np.array([0, .10, .5, .90, 1.]); h = np.array([-.006, .034, .038, .034, -.006]); R_ = []; U_ = []
    for i in [0, *range(len(SP)), len(SP) - 1]: e = i in (0, len(SP) - 1) and len(U_) in (0, len(SP) + 1); q = SP[i] + 0; R_.append([(lerp(*SX, a) + .150 * float(S01((q[0] - .60) / .40)), q[0] + N[i, 0] * (b if not e else -.006), q[1] + N[i, 1] * (b if not e else -.006)) for a, b in zip(w, h)]); U_.append(SL[i])
    R_ = np.array(R_); R_[1, :, 0:2] += 0; R_[0, :, 1] -= .010; R_[-1, :, 1] -= .010; X, Y = p.uv(np.repeat(np.array(U_)[:, None], 5, 1), np.repeat((w * 19.2)[None], len(R_), 0)); G = R_
    g = np.cross(G[1:, :-1] - G[:-1, :-1], G[:-1, 1:] - G[:-1, :-1]); up = (g[len(g) // 2] @ [0, 1, 0]).sum() > 0; M.grid(G, X, Y, flip=False); a = len(M.v) - 1
    v = M.v[a]; f = M.f[a]; k = f.min(); m = np.cross(v[f[:, 1] - k] - v[f[:, 0] - k], v[f[:, 2] - k] - v[f[:, 0] - k]); c_ = v[f - k].mean(1); s = (m[:, 1] * (c_[:, 1] > 1.0)).sum(); M.f[a] = f if s > 0 else f[:, ::-1]; flip_(M, a)
    zf, zb = lambda y: -.5 - pk(PF, y) - .012, lambda y: .5 + pk(PK, y) + .012
    a = len(M.v)
    def cross(y0, y1, u):          # from an eyelet in front round the side to one behind; u lifts the upper of two crossing thongs
        q = [(XO, 0, zf(y0)), (.955, 0, -.612), (1.062 + u, 0, -.47), (1.070 + u, 0, 0), (1.062 + u, 0, .47), (.955, 0, .604), (XO, 0, zb(y1))]; q = np.array(q); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; q[:, 1] = y0 + (y1 - y0) * L / L[-1]; lace(M, q, [(0, 0, -1), (.35, 0, -1), (1, 0, -.4), (1, 0, 0), (1, 0, .4), (.35, 0, 1), (0, 0, 1)])
    cross(EY[0], EY[0], 0); [(cross(EY[i], EY[i + 1], .012), cross(EY[i + 1], EY[i], 0)) for i in range(4)]
    y = EY[-1]; z = zf(y) - .010; c = A3(XO + .03, y - .01, z)          # tied off in front: knot, two loops, two ends
    dome(M, P['crd'], c, .036, .048, (0, 0, -1)); o4 = [(0, 0, -1)] * 5
    for s_ in (1, -1): lace(M, [c + A3(s_ * a_, b_, d_) for a_, b_, d_ in ((0, 0, -.004), (.050, .040, -.018), (.092, .010, -.022), (.070, -.040, -.018), (.006, -.012, -.004))], o4, .017); lace(M, [c + A3(s_ * a_, b_, d_) for a_, b_, d_ in ((0, 0, 0), (.024, -.07, -.012), (.030 + .01 * s_, -.15, -.006), (.026, -.215 - .02 * s_, .004))], o4[:4], .017)
    for i in range(a, len(M.v)): flip_one(M, i)
    return M.finish(56)
def flip_one(M, i): v, u, f = M.v[i] * [-1, 1, 1], M.uv[i], M.f[i]; k = f.min(); M.add(v, u, (f - k)[:, ::-1])
# ---------------------------------------------------------------- belt
def belt():
    M = Mesh('StoneFlatBelt', 'Torso'); p = P['blt']; T = [.02, .5, .97, 1.03, 1.35, 1.68, 2.0, 2.32, 2.65, 2.97, 3.03, 3.5, 3.97, 4.03, 4.35, 4.68, 5.0, 5.32, 5.65, 5.97, 6.02]; q = [(BT, .080), (BT - .012, .098), (-.36, .104), (-.372, .092), (-.385, .104), (BB + .012, .100), (BB, .084)]
    sheet(M, p, 1, .5, T, [y for y, _ in q], lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(q, y) - .020, pk(q, y)), BT, None, .35, .03, 0, tuck=(1, 1)); return M.finish(56)
B61 = dict(StoneShortTee=(tee, S), **two(S, 'StoneShortTeeSleeve', 'Arm', teesleeve), StoneLaceGuard=(guard, S), StoneFlatBelt=(belt, S))
if __name__ == '__main__':
    ms = run('stone61', {S: SIZE}, [paint_tee, paint_guard], B61, [])
    import geo; geo.glb(list(ms.values()), f'{R}/models/hq_{S}.glb', atlas=np.array(SIZE, float)); print({n: len(m.F) for n, m in ms.items()}, sum(len(m.F) for m in ms.values()))