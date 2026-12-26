"""Cloud 26 in HD (26-hd.png): white sleeveless crossover top with a crimson collar band (left side over right), a very thick double rope as belt, knotted in front, its two ends hang down. Everything for everyone. Sheet v26 (2048 x 1024).
Parts: CloudWrapTop (hem y -.50, under the rope), CloudRopeBelt (two turns and the knot, still), CloudRopeEnds (the two loose ends, moved by bones, SPEC below).
Not here: pleated trousers with their own bones, striped forearms, sandals (helper-cloud-shared). Drawn: cloud26_shirt (white, V in front; also for 27): "python cloud_26hd.py cloth".
After stone_22hd.py (paint, files), sand_49hd.py (crossover, collar band). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from scipy.interpolate import PchipInterpolator
from mist_13hd import calm, dash, edgeband
from mist_18hd import turned, seam_
from mist_17hd import soft
from stone_19hd import same, uf_, pk
from cloud_25hd import white
S, KV = 'v26', 4.8; SIZE = (2048, 1024); TOP, HEM = 1.02, -.50; V = lambda y: (TOP - y) * 64
RED = same('#5f3944')          # painted, not dyed
APEX, WIDE = .50, .40; XV, WR, YR = .56, -.17, .36          # neck opening; where the upper band goes under the rope; where its crimson part ends
F_ = lambda t: float(uf_(t))
# ---------------------------------------------------------------- paint
def paint_top():
    H = V(HEM); J, c = split('top', S, [(18, 8), (1044, 8)], 384, H, KV, 26001); c.ripple(.06, 9, 6)
    for a in ((F_(1.06), .42, F_(1.44), .22, .8), (F_(2.94), .42, F_(2.46), .20, .9), (F_(4.10), .44, F_(4.50), .12, 1.0), (F_(5.90), .44, F_(5.50), .12, 1.0)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .10, 4.4, 1.4 * a[4])
    for x, d, l, a in ((120, 10, .34, .8), (144, -6, .24, .6), (262, 7, .34, .6), (316, -7, .34, .6)): soft(c, (x, V(-.16)), (x + d, V(-.16 + l)), .05, 4.2, 1.1 * a)          # held in by the rope
    a, b = [(96 + 64 * .40, V(.95)), (96, V(.50)), (96 - 64 * XV, V(WR))], [(96 - 64 * .40, V(.95)), (96, V(.46))]          # soft shadow beside the bands
    for pts in (a, b): d, _, _ = c.dist(pts); c.D *= 1 - .26 * np.exp(-((np.abs(d) - 6.3) / 1.9) ** 2) * (np.abs(d) > 5.8)
    for x in (192, .2): seamline(c, [(x, V(.40)), (x, H)], (1.6,), .5, .7, .36)
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): q = [(x + 3.0 * d, -2), (x + 3.0 * d, V(.36)), (x - d, V(.27))]; ink(c, q, .5, .40); c.seam(q, .6, .5, False); stitches(c, [(x + 1.3 * d, -2), (x + 1.3 * d, V(.35))], (0,))          # turned armholes
    calm(c, .12); fine(J, 1.03, .97, celshade=.15, dirt=.01, wear=.30)
    for n, y, w, col, tint in (('lapr', 730, 250, RED, 0), ('lapw', 830, 90, CLO, 1)):
        L, c = pnt(n, S, 18, y, w, 13, 5.2, 26002 + tint, smooth=1.3, col=col, tint=tint); c.Cl = 1 + 0 * c.H; c.ripple(.14, 3, 9); c.H += .6 * np.sin(np.pi * S01(c.y / 13)) ** .5; [stitches(c, [(0, y_), (w, y_)], (0,)) for y_ in (2.1, 10.9)]; calm(c, .12); fine(L, 1.08, 1.04, celshade=.12, dirt=.01, wear=.35)
    T, c = pnt('should', S, 1080, 500, 42, 60, 3.6, 26004, smooth=2); c.ripple(.08, 7, 6); ink(c, [(36.4, 0), (36.4, 60)], .45, .40); stitches(c, [(38.4, 0), (38.4, 60)], (0,)); calm(c, .12); fine(T, 1.04, 1.04, celshade=.16, dirt=.01); lining(S, 1270, 500, 26005, '#a5a29c')
N_, PS = 11, 18.6; RR = .098; HR = 2 * np.pi * RR * 64          # strands on the painted piece, their length along the rope, thickness, way round
def paint_rope():
    R_, c = pnt('rope', S, 32, 500, N_ * PS, HR, 5.0, 26006, True, 1.5); q = (3 * c.y / HR - c.x / PS) % 1; e = np.minimum(q, 1 - q); c.H += 2.4 * np.sin(np.pi * q) ** .55
    z = (q - .5) * 5.2 + .16 * np.sin(c.x * .33 + c.y * .2); g = z % 1; c.H += .42 * np.sin(np.pi * g) ** .6; c.D *= 1 - .20 * np.exp(-(np.minimum(g, 1 - g) / .10) ** 2)          # the yarns of a strand
    c.D *= 1 - .62 * np.exp(-(e / .050) ** 2) - .26 * np.exp(-(e / .16) ** 2); calm(c, .2); fine(R_, 1.06, 1.06, twill=.008, celshade=.12, dirt=.02, wear=.4)
    K, c = pnt('cap', S, 1400, 500, 32, 12, 6.0, 26007, True, 1.2); c.H += .8 * np.sin(np.pi * S01(c.y / 12)) ** .4; [ink(c, [(-2, y), (34, y)], .5, .55) for y in (1.0, 11.0)]; stitches(c, [(-2, 2.8), (34, 2.8)], (0,)); calm(c, .2); fine(K, 1.05, 1.0, celshade=.1, dirt=.02)
# ---------------------------------------------------------------- top
DP = [(1.02, .112, .134), (.72, .122, .122), (.42, .128, .110), (.14, .132, .114), (.02, .144, .130), (-.06, .134, .122), (-.13, .090, .084), (-.22, .060, .058), (HEM, .054, .054)]
full = surf(DP, .042); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), np.interp(-np.mean(y), [-1.02, -.44, -.36, -.04, .10, .5], [.018, .018, .050, .062, .046, .046]), full(t, y))
TF = np.array([.5, .97, 1.03, 1.15, 1.31, 1.48, 1.66, 1.84, 1.9999])
def shoulders(M, s_, x0, f_, b_):
    X = np.array([x0, x0 + .016, .50, .62, .75, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .007, .010, .008, .002, -.008, -.036]); W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): a = .5 + f_(min(x, .97)); z = .5 + b_(min(x, .97)); G.append([((x - .09 * (x < x0 + .02) * (i > 3)) * q, y + (h if 0 < i < 6 else min(h, 0) * .4), v) for i, (y, v) in enumerate(((.975, -a + .050), (1.016, -a + .020), (1.030, -a + .075), (1.038, 0), (1.030, z - .075), (1.016, z - .020), (.975, z - .050)))])
        u, v = s_.uv(np.repeat(((X - x0) / (1.014 - x0) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, np.array(G), u, v, (0, 1, 0))
FX = lambda y, x1, y1: lerp(.40, x1, np.clip((.95 - y) / (.95 - y1), 0, 1) ** .96)
def bands(M):
    """collar: one crimson strip from the crossing over the wearer's right shoulder, behind the neck and down over the left one; from there a white strip runs on to the rope"""
    lift = lambda y: .034 * float(S01((y - .50) / .3)); f = lambda y: -float(FX(y, -XV, WR)); dn = np.linspace(.86, YR, 6); up = np.linspace(APEX - .07, .86, 6)
    a = [on(bs, float(FX(y, 0., APEX - .08)), y, -.004 + lift(y)) for y in up]; n = [(0, .06, -1)] * 6; o = [(.422, .930, -.662), (.446, .990, -.684), (.500, 1.092, -.625), (.560, 1.100, -.430), (.630, 1.090, -.13), (.630, 1.085, .17), (.480, 1.068, .495), (.245, 1.056, .652)]; m = [(0, .06, -1), (.02, .16, -.98), (.14, .62, -.76), (.30, .86, -.40), (.82, .50, -.35), (.95, .28, .1), (.72, .10, .66), (.35, .08, .93)]; K = lambda q: [(-x, y, z) for x, y, z in q[::-1]]
    strip3(M, 'lapr', a + o + [(0, 1.054, .686)] + K(o) + [on(bs, f(y), y, .005 + lift(y)) for y in dn], n + m + [(0, .08, 1)] + K(m) + n, [.20], .032)
    dn = np.linspace(YR + .06, WR, 5); strip3(M, 'lapw', [on(bs, f(y), y, .003) for y in dn], [(0, .06, -1)] * 5, [.192], .027)
def top_():
    M = Mesh('CloudWrapTop', 'Torso'); p = P['top']; ys = [1.02, .90, .75, .62, APEX, .38, .24, .12, .02, -.06, -.13, -.22, HEM]; vn = vneck(APEX, WIDE)
    for at, w in ((lambda T: T, vn), (lambda T: 4 - T, vn), (lambda T: 3 + T, None), (lambda T: 7 - T, None)): sheet(M, p, 1, .5, TF, ys, bs, TOP, lambda T_, y, at=at, w=w: at(w(T_, y) if w else T_), lambda y: .85 if y > -.10 else .4, .034, tuck=(1, 0), uf=uf_, med=MED(p), mod=neckmod(1.0, 1.0, .36))
    shoulders(M, P['should'], .36, lambda x: float(bs(np.array([2 - x]), 1.0)[0]), lambda x: float(bs(np.array([5 + x]), 1.0)[0]))
    bands(M); return M.finish(56)
# ---------------------------------------------------------------- rope
AMP = .115
def lay(M, C, N, B, r, n, d=1, full_=True, ph0=0., amp=AMP, fade=0):
    """rope of three strands along the points C (one row every third of a strand), N = outward, B = across; full_ = all round, else only the side that shows. d = way of the twist"""
    p = P['rope']; k = len(C); a = np.linspace(-np.pi, np.pi, n + 1) if full_ else np.linspace(-2.05, 2.05, n + 1); s = np.arange(k) / 3 + ph0; G = np.zeros((k, n + 1, 3)); r = np.broadcast_to(np.asarray(r, float), (k,))
    for i in range(k): q = r[i] * (1 + amp * np.cos(3 * a - d * 2 * np.pi * s[i])); G[i] = C[i] + q[:, None] * (np.cos(a)[:, None] * N[i] + np.sin(a)[:, None] * B[i])
    y = (d * a / (2 * np.pi) + .5) * HR; Y = p.uv(0, np.clip(y, .2, HR - .2))[1]; m = n // 2; i = 0; h = k // 2; fl = np.cross(G[h + 1, m] - G[h, m], G[h, m + 1] - G[h, m]) @ (G[h, m] - C[h]) > 0          # pieces of the painted length, one after the other
    while i < k - 1: b = (int(np.floor(s[i] / N_ + 1e-6)) + 1) * N_; j = min(k - 1, i + int(round((b - s[i]) * 3))); u = (s[i:j + 1] - (b - N_)) * PS; X = np.repeat(p.uv(u, 0)[0][:, None], n + 1, 1); M.grid(G[i:j + 1], X, np.repeat(Y[None], j - i + 1, 0), flip=not fl); i = j
    return G
OF, OS, YT = .125, .050, (-.226, -.414)          # middle of the rope: distance in front and behind, at the side; heights of the two turns
def ring_(m, r=.24):
    X, Z = 1 + OS, .5 + OF; f = np.linspace(0, 2 * np.pi, 4001); c, s = np.cos(f), np.sin(f); q = np.stack([np.sign(c) * (X - r) * (np.abs(c) > 0) + r * c, np.sign(s) * (Z - r) + r * s], 1); L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; t = np.linspace(0, L[-1], m + 1); a = np.stack([np.interp(t, L, q[:, i]) for i in (0, 1)], 1); a[-1] = a[0]
    g = np.roll(a[:-1], -1, 0) - np.roll(a[:-1], 1, 0); g = np.vstack([g, g[:1]]); n = np.stack([g[:, 1], -g[:, 0]], 1); n /= np.linalg.norm(n, axis=1, keepdims=True); n *= np.sign((n * a).sum(1, keepdims=True)); return a, n
def along(pts, r, ps=PS):
    """points along a line, one every third of a strand (thinner rope: shorter strands)"""
    a = np.array(pts, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(a, axis=0), axis=1))]; h = ps / 64 / 3 * r / RR; k = max(4, int(round(L[-1] / h)) + 1); s = np.linspace(0, L[-1], k); C = np.stack([PchipInterpolator(L, a[:, i])(s) for i in range(3)], 1); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.zeros_like(C); u = A3(0, 0, -1)
    if abs(T[0] @ u) > .8: u = A3(0, 1, 0)
    for i in range(k): u = u - T[i] * (u @ T[i]); u /= np.linalg.norm(u); N[i] = u
    return C, N, np.cross(T, N), T
def belt():
    M = Mesh('CloudRopeBelt', 'Torso'); m = 66; a, n = ring_(m)
    for i, (y, d) in enumerate(zip(YT, (1, -1))): w = .006 * np.sin(np.linspace(0, 6 * np.pi, m + 1) + i); C = np.stack([a[:, 0], y + w, a[:, 1]], 1); N = np.stack([n[:, 0], 0 * w, n[:, 1]], 1); lay(M, C, N, np.repeat(A3(0, 1, 0)[None], m + 1, 0), RR, 6, d, False)
    for s in (1, -1):          # the knot: two bights side by side round both turns, drawn together below
        C, N, B, _ = along([(s * .050, -.150, -.600), (s * .066, -.112, -.690), (s * .080, -.170, -.782), (s * .078, -.270, -.808), (s * .056, -.390, -.806), (s * .038, -.490, -.772), (s * .030, -.535, -.690), (s * .030, -.520, -.620)], .078); lay(M, C, N, B, .078, 7, s, True, .3)
    return M.finish(70)
YJ, YB = -.50, -1.08; EN = .072
def ends():
    M = Mesh('CloudRopeEnds', 'Torso'); c = P['cap']
    for s, l in ((1, 0.), (-1, .03)):
        C, N, B, T = along([(s * .050, -.420, -.735), (s * .085, -.520, -.745), (s * .150, -.660, -.728), (s * .225, -.820, -.722), (s * .285, -.965 + l, -.724)], EN); lay(M, C, N, B, EN, 7, -s, True, .5); e, t = C[-1], T[-1]; an = np.linspace(-np.pi, np.pi, 9)          # wound end
        G = [e + t * h + q * (np.cos(an)[:, None] * N[-1] + np.sin(an)[:, None] * B[-1]) for h, q in ((-.035, EN * .95), (-.030, EN * 1.13), (.030, EN * 1.15), (.088, EN * 1.10), (.096, EN * .96))]; X = c.uv(np.linspace(0, 32, 9), 0)[0]; Y = c.uv(0, np.array([.2, .8, 6, 11.3, 11.9]))[1]; G = np.array(G); fl = np.cross(G[2, 1] - G[1, 1], G[1, 2] - G[1, 1]) @ (G[1, 1] - e) < 0; M.grid(G, X, Y, flip=fl)
        b = G[-1]; q = P['rope']; u, v = q.uv(9 + 5 * np.cos(an), HR * .5 + 5 * np.sin(an)); m_ = q.uv(9., HR * .5); face(M, [b, np.repeat((b[:-1].mean(0) + t * .006)[None], 9, 0)], np.stack([u, 0 * u + m_[0]]), np.stack([v, 0 * v + m_[1]]), t)
    return M.finish(70)
O_ = lambda y: float(np.interp(-y, [.42, .52, .66, .82, 1.0], [.250, .262, .245, .239, .240]))
SPEC = dict(CloudRopeEnds=dict(pre='CRE', x=(.17, -.17), hinge=YJ, step=.19, rows=3, hem=YB, back=0)); TUNE = dict(CloudRopeEnds=dict(Margin=.23))
B26 = dict(CloudWrapTop=(top_, S), CloudRopeBelt=(belt, S), CloudRopeEnds=(ends, S))
def shirt26(t, l):
    """white under-shirt without sleeves, V in front as deep as the crossover"""
    m = t.rect(-9, -9, 400, 140) * (1 - t.poly([(128 - 34, -9), (128 + 34, -9), (128 + 31, 4), (128, (1 - APEX + .10) * 64), (128 - 31, 4)], .3)); t.layer(m, '#e4e4e4', 0); t.ripple(.3, 9, 6, m)
def files(ms, nr, SPEC, off, size):
    """json, skinned panels, still parts, points for the poses"""
    import json, geo, moving_4344 as M4; at = np.array(size, float); s = f'v{nr}'; D = [M4.skinned(ms[n], q, off[n], f'{R}/models/hq_{s}_{n.lower()}.glb', atlas=at) for n, q in SPEC.items()]
    for d in D: d['prefix'] = d['pre']
    json.dump(D, open(f'{R}/models/cloud{nr}_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{s}.glb', atlas=at); np.savez(f'{R}/models/cloud{nr}_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print({n: len(m.F) for n, m in ms.items()}, 'sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('cloud26', shirt26)
    ms = run('cloud26', {S: SIZE}, [paint_top, paint_rope], B26, []); 'paint' in sys.argv and white(S); files(ms, 26, SPEC, {'CloudRopeEnds': O_}, SIZE)
