"""Kurai clothing part 6 (KuraiWomen 2026-12-23): shared tools for the village sets. Own cuts for men and women on the one R6 body.
Painted relief as in hq.py; new here: free torso shells with a waist, 3D ribbons (lapels, cords), leg cloth with a shaped hem, bows."""
import hq5; from hq5 import *
from PIL import ImageFont
SETS.clear()
LIN, INK, BRS = '#c9bfa6', '#2c2b2e', '#a98d5c'
def paint(n, s, x, y, w, h, k, seed, wrap=False, smooth=2.4, col=GREY):
    p = P[n] = Piece(s, x, y, w, h, k, seed, wrap, smooth); base(p.c, col); return p, p.c
def trim(c, pts, w, col, off=0, th=1.7, tint=0, lines=1, soft=0):
    """a band of another cloth along a line, with its stitching"""
    d, _, _ = c.dist(pts); m = sstep(w / 2 + .35, w / 2 - .35, np.abs(d + off)); c.layer(m, col, th, tint=tint, shadow=.75, sr=2.); c.hem(m, 1.3, .75)
    for i in range(lines): q = (i + 1) / (lines + 1) * w - w / 2; e = np.exp(-((d + off - q) / .42) ** 2); c.H -= .7 * e * m; c.D *= 1 - .34 * e * m
    return m
def hemband(c, y, h, col, tint=0, n=2):
    m = c.rect(-9, y, c.w + 9, y + h + 9); c.layer(m, col, 1.7, tint=tint, shadow=.75, sr=2.); c.hem(m, 1.4, .8); [c.seam([(-2, y + (i + 1) * h / (n + 1)), (c.w + 2, y + (i + 1) * h / (n + 1))], .4, .4, True, 0) for i in range(n)]
def pulls(c, x, y, n, a0, a1, L, seed, amp=2.0, w=4.4, mask=None):
    """creases that start at a pull point and die out"""
    r = np.random.default_rng(seed)
    for i in range(n): a = np.radians(lerp(a0, a1, (i + r.uniform(.2, .8)) / n)); l = L * r.uniform(.55, 1.1); c.fold((x + np.cos(a) * 4, y + np.sin(a) * 4), (x + np.cos(a) * l, y + np.sin(a) * l), bend=r.uniform(-.14, .14), w=w * r.uniform(.7, 1.3), amp=amp * r.uniform(.6, 1.2), taper=(.35, .02), mask=mask)
def finish(p, dirt=.2, wear=.9, a=1.12, b=.84, weave=.05, **k): p.done(weave=weave, dirt=dirt, wear=wear, sun=.2, shade=lerp(a, b, p.c.y / p.c.h), **k)
def bits(s, x, y, seed, cx, cy):
    """shared small cloth of a set: shoulder top, hanging strip, knot, cord, metal"""
    shoulderpiece(s, x, y, seed)
    H, c = paint('hang', s, x + 234, y, 22, 66, 5, seed + 1, smooth=1.6); c.ripple(1.4, 14, 2.4); c.ripple(.4, 4, 1.4); trimline(c, -2, 59, 24, 70); H.done(weave=.06, dirt=.25, sun=.2)
    N, c = paint('knot', s, x + 354, y, 32, 32, 4, seed + 2, smooth=1.5); c.ripple(1.3, 2.2, 7); c.H += 2.2 * np.sin(np.pi * np.clip(c.x / 32, 0, 1)) + 1.2 * np.sin(np.pi * np.clip(c.y / 32, 0, 1)); [c.fold((q, 16), (16 + (q - 16) * .2, 16 + s_ * 11), w=2.6, amp=1.6, taper=(.3, .1)) for q in (2, 30) for s_ in (1, -1)]; N.done(weave=.05, dirt=.1)
    C, c = paint('cord', s, cx, cy, 96, 8, 4, seed + 3, smooth=1., col='#9a8f7c'); c.layer(np.ones_like(c.H), '#9a8f7c', 0, tint=0); q = (c.x / 5 + c.y / 8) % 1; c.H += 1.4 * np.sin(np.pi * q) ** .7 + .9 * np.sin(np.pi * np.clip(c.y / 8, 0, 1)); c.D *= 1 - .45 * np.exp(-(np.minimum(q, 1 - q) / .09) ** 2); C.done(weave=.03, dirt=.2)
    Q = P['metal'] = Piece(s, x + 354, y + 140, 20, 20, 5, seed + 4, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), MET, 0, tint=0, metal=1); Q.done(dirt=.1)
# ---------------------------------------------------------------- meshes
TT = [.02, .5, .97, 1.03, 1.2, 1.4, 1.62, 1.82, 2.0, 2.18, 2.38, 2.6, 2.8, 2.97, 3.03, 3.5, 3.97, 4.03, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 5.97, 6.02]
def surf(prof, side=.045):
    """offset from the body box: prof = [(y, front, back)] ; fuller in the middle of each side"""
    Y = np.array([q[0] for q in prof][::-1]); Fr = np.array([q[1] for q in prof][::-1]); Bk = np.array([q[2] for q in prof][::-1])
    def f(t, y):
        t = np.asarray(t, float); q = t % 6; y = np.mean(y); fr, bk = np.interp(y, Y, Fr), np.interp(y, Y, Bk); sd = side + .4 * (np.interp(y, Y, (Fr + Bk) / 2) - .08)
        b = np.sin(np.pi * np.clip(q - 1, 0, 2) / 2).clip(0) ** .5; d = np.sin(np.pi * np.clip(q - 4, 0, 2) / 2).clip(0) ** .5
        return np.where(side6(t), sd, np.where(q < 3.5, lerp(.050, fr, b), lerp(.050, bk, d)))
    return f
WAIST = [(1.02, .080, .080), (.70, .125, .095), (.35, .150, .095), (.0, .100, .075), (-.38, .060, .060), (-.70, .085, .095), (-1.1, .120, .130)]      # women: chest, narrow waist, hip
PLAIN = [(1.02, .085, .085), (.4, .115, .100), (-.4, .105, .095), (-1.1, .115, .110)]
def body3(M, pc, prof, py, gap=None, neck=(.93, .985), arm=31, T=None, vt=1.02, gain=.9, mod2=None, cut=None):
    p = P[pc]; bs = surf(prof); T = np.array(sorted(set(T or TT) | set(gap or ()))); ys = [vt - y / U for y in py]; g = int(np.where(T == gap[0])[0][0]) if gap else -9
    def mod(Q, y, t):
        k = np.abs(Q[:, 0]) < .42; Q[k, 1] = np.minimum(Q[k, 1], np.where(Q[k, 2] < 0, neck[0], neck[1])); return mod2(Q, y, t) if mod2 else Q
    G = skin(M, p, 1, .5, T, ys, vt, bs, gain, .025, (0, 1), mid=MED(p), mod=mod, skip=lambda j, i: (ys[min(j + 1, len(ys) - 1)] > vt - arm / U and side6(T[i]) and side6(T[i + 1])) or (gap is not None and i == g) or (cut is not None and cut((T[i] + T[i + 1]) / 2 % 6, (py[min(j, len(py) - 1)] + py[min(j + 1, len(py) - 1)]) / 2)))
    if gap:
        for k, fl in ((g, True), (g + 1, False)): e = G[:len(ys), k]; i = e.copy(); i[:, 2] = -.503; x = T[k] * U; M.grid(np.stack([e, i], 1), p.uv(np.array([x, x + (-5 if fl else 5)]), 0)[0], p.uv(0, np.array(py))[1], flip=fl)
    return bs
def tops(M, qs=(1, -1), x0=.385, x1=1.045, lift=0., z=.60):
    s = P['should']
    for q in qs:
        X = np.array([x0, x0 + .025, .55, .75, .95, x1 - .015, x1]) * q; E = np.array([0, .03, .045, .048, .045, .025, -.02]) + lift; Z = np.array([-z, -z + .06, -.3, 0, .3, z - .06, z]); B = np.array([.965, 1.01, 1.015, 1.015, 1.015, 1.01, .965]); K = np.zeros((7, 7, 3)); K[..., 0] = X[:, None]; K[..., 2] = Z; K[..., 1] = B + E[:, None] * (np.abs(Z) < z - .02)
        x_, y_ = s.uv((np.abs(X) - x0) / (x1 - x0) * 42, (Z + z) / 2 / z * 60); M.grid(K.transpose(1, 0, 2), x_, y_, flip=q < 0)
def on(bs, x, y, up=.0, back=False, vt=1.02):
    """point on the torso surface (front or back)"""
    t = (5 + x) if back else (2 - x); o = float(bs(np.array([t]), y)[0]) + up; return (x, y, (.5 + o) * (1 if back else -1))
def strip3(M, pc, pts, nrm, wd, th=.045, v0=0, v1=None, ends=True, sub=4, rep=None):
    """flat band of cloth with thickness along 3D points; the piece runs along its width"""
    p = P[pc]; pts = np.asarray(pts, float); nrm = np.asarray(nrm, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; n = max(len(pts), int(L[-1] / .16) + 1) if sub else len(pts); s = np.linspace(0, L[-1], n)
    def smooth(A):
        B = np.stack([np.interp(s, L, A[:, i]) for i in range(3)], 1)
        for _ in range(sub): B[1:-1] = (B[:-2] + 2 * B[1:-1] + B[2:]) / 4
        return B
    q = smooth(pts); m = smooth(nrm); m /= np.linalg.norm(m, axis=1, keepdims=True); d = np.gradient(q, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); a = np.cross(d, m); a /= np.linalg.norm(a, axis=1, keepdims=True); wd = np.interp(s / L[-1], np.linspace(0, 1, len(np.atleast_1d(wd))), np.atleast_1d(wd))[:, None]
    v1 = p.h if v1 is None else v1; vv = np.array([v0 + .3, v0 + .10 * (v1 - v0), (v0 + v1) / 2, v1 - .10 * (v1 - v0), v1 - .3]); u = np.clip(s * U * (p.w / (rep or max(p.w, L[-1] * U))), .4, p.w - .4) if rep is None else np.abs((s * U / rep + 1) % 2 - 1) * (p.w - 2) + 1
    R_ = [q + a * wd * .5 - m * .012, q + a * wd * .42 + m * th, q + m * th * 1.12, q - a * wd * .42 + m * th, q - a * wd * .5 - m * .012]; G = np.stack(R_, 0); X = p.uv(u, 0)[0]; Y = p.uv(0, vv)[1]; rl = np.array([p.rel(u, np.full(len(u), v)) for v in vv]) - MED(p); G = G + (rl * np.array([0, 1, 1, 1, 0])[:, None])[..., None] * m * .7
    g = np.cross(G[1, 1] - G[1, 0], G[2, 0] - G[1, 0]) if len(q) > 1 else m[0]; fl = (g @ m[0]) > 0; M.grid(G, X, Y, flip=fl)
    if ends:
        for i in (0, -1): c_ = G[:, i]; F = np.stack([c_, np.repeat((q[i] - m[i] * .012)[None], 5, 0)], 1); M.grid(F, X[[i, i]], Y, flip=(i == 0) == bool(fl)); M.grid(F, X[[i, i]], Y, flip=(i == 0) != bool(fl))
    return G
def lapel(M, bs, pc, side, x0, y1, x1, wd=.24, up=.02, th=.05, rise=.10, ybot=None):
    """collar band: from behind the neck over the shoulder, down across the front. side +1 = starts on the wearer's right"""
    f = lambda y: lerp(side * x0, x1, np.clip((.96 - y) / (.96 - y1), 0, 1) ** .94); ys = np.linspace(.90, y1, 7); r = rise
    pts = [(0, .97 + r, .60), (side * .28, .98 + r, .555), (side * .47, 1.0 + r, .36), (side * .50, 1.02 + r, .05), (side * .48, 1.02 + r * .7, -.28), (side * .43, .99 + r * .3, -.50)] + [on(bs, f(y), y, up) for y in ys]
    nr = [(0, .25, 1), (side * .3, .35, .85), (side * .45, .8, .45), (side * .35, .95, 0), (side * .2, .9, -.45), (side * .05, .5, -.85)] + [(0, .06, -1)] * len(ys)
    return strip3(M, pc, pts, nr, [wd * .9, wd, wd], th)
def ring(M, pc, y, h, prof_o, v0=0, v1=None, th=.03, T=None, lean=0):
    """band round the torso at height y (top) with height h; prof_o(t) = distance from the body"""
    p = P[pc]; v1 = p.h if v1 is None else v1; T = np.array(T or [.02, .5, .97, 1.03, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 2.97, 3.03, 3.5, 3.97, 4.03, 4.4, 4.8, 5.2, 5.6, 5.97, 6.02]); k = 384 / p.w; n = max(5, int((v1 - v0) / 4)); vv = np.linspace(v0 + .2, v1 - .2, n); K_ = h * U / (v1 - v0)
    q = type('q', (), dict(w=384, h=p.h, S=p.S, rel=lambda s, x, v: p.rel(x / k, v0 + np.asarray(v) / K_), uv=lambda s, x, v: p.uv(np.asarray(x) / k, v0 + np.asarray(v) / K_)))()
    skin(M, q, 1, .5, T, [y - (v - v0) * K_ / U for v in vv], y, lambda t, yy: prof_o(t) + 0 * t, 1., .03, (1, 1), mid=MED(p), mod=(lambda Q, yy, t: Q + np.stack([0 * t, lean * np.sin(np.pi * (t - 2) / 3), 0 * t], 1)) if lean else None)
def obi_o(k=0.): return lambda t: np.where(side6(t), .105 + k, .165 + k + .035 * bul(t))
def bow(M, x, y, z, w=.46, h=.36, sg=1, L=.75, tails=2, a=14, shut=False):
    """bow of cloth: two loops, a knot, hanging ends; sg 1 = on the back"""
    R_ = rot_y(180) if sg > 0 else np.eye(3)
    for s in (1, -1): pillow(M, P['knot'], A3(x + s * w * .52, y + .035, sg * (z + .03)), (w, h, .17), R_ @ rot_z(a * s * (1 if sg < 0 else -1)), (5, 5), 1.2, edge=.55, bend=.05); (pillow(M, P['knot'], A3(x + s * w * .52, y + .035, sg * (z + .03)), (w, h, .07), R_ @ rot_z(a * s * (1 if sg < 0 else -1)) @ rot_y(180), (5, 5), .6, edge=.55, bend=-.05) if shut else None)
    pillow(M, P['knot'], A3(x, y, sg * (z + .08)), (.20, h * .62, .20), R_, (4, 4), 1.)
    if tails: hang(M, x - .09, y - .08, L, .20, z + .02, sg, -.10); hang(M, x + .09, y - .08, L * .82, .19, z + .035, sg, .11)
LS = lambda o, a=-.505, b=-.505: np.array([(a, -.5 - o * .9), (-.3, -.5 - o), (-.08, -.5 - o * 1.05), (.15, -.5 - o), (.31, -.5 - o), (.46, -.505 - o * .85), (.505 + o * .6, -.45), (.5 + o * .8, -.2), (.5 + o * .8, .1), (.505 + o * .7, .42), (.46, .505 + o * .85), (.24, .5 + o * 1.05), (0, .5 + o * 1.1), (-.25, .5 + o * 1.05), (b, .5 + o * .95)])
def legcloth(M, s, pc, off, L, hem=lambda f: 1 + 0 * f, a=-.505, b=-.505, top=.99, rows=9, gain=.75, u0=1, u1=None, ks=None, th=.028, free=2):
    """cloth round one leg, open towards the other one. off = [(v, distance)], L = length in studs, hem(f 0..1 from the inner front edge to the inner back edge) shapes the lower edge"""
    p = P[pc]; u1 = u1 or p.w - 1; q = LS(.06, a, b); q = q if ks is None else q[ks[0]:ks[1]]; l = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; f = l / l[-1]
    if len(q) < 24: ff = np.sort(np.r_[f, (f[1:] + f[:-1])[np.diff(f) > .05] / 2]) ; ff = np.unique(np.round(ff, 4))
    else: ff = f
    X_ = u0 + ff * (u1 - u0); vv = np.r_[.4, np.linspace(.09, .93, rows - 2) * p.h, p.h - .5]; hm = hem(ff); G = []
    for v in vv:
        w = v / p.h; o = np.interp(w, [z[0] for z in off], [z[1] for z in off]); Q = LS(o, a, b); Q = Q if ks is None else Q[ks[0]:ks[1]]; Q = np.stack([np.interp(ff, f, Q[:, i]) for i in (0, 1)], 1); d = Q / np.linalg.norm(Q, axis=1, keepdims=True); e = np.clip(np.minimum(np.arange(len(ff)), np.arange(len(ff))[::-1]) / 2, .25, 1)
        Q = Q + d * (gain * (p.rel(X_, np.full(len(ff), v)) - MED(p)))[:, None] * min(1, w * 5) * e[:, None]; G.append(np.stack([Q[:, 0] * s, top - w * L * hm, Q[:, 1]], 1))
    G = np.array(G); X, Y = p.uv(X_, 0)[0], p.uv(0, vv)[1]; M.grid(G, X, Y, flip=s > 0); d = np.stack([G[..., 0], 0 * G[..., 0], G[..., 2]], -1); IN = G - d / np.linalg.norm(d, axis=-1, keepdims=True) * th; k = min(free, rows - 2); M.grid(IN[k:], X, Y[k:], flip=s < 0); M.grid([G[-1], IN[-1]], X, Y[[-1, -2]], flip=s > 0)
    for i, fl in ((0, s > 0), (-1, s < 0)): M.grid(np.stack([G[:, i], IN[:, i]], 1), X[[i, i]], Y, flip=not fl)
    return G
def leg(name, s): return Mesh(name + 'LR'[s > 0], 'Right Leg' if s > 0 else 'Left Leg')
def armcloth(name, pc, L, prof, mod=None, py=None, inner=.45, cap=True, gain=.7, top=1.0, two=None):
    """loose sleeve on the arm: prof = [(fraction of the length, distance)]; two = second shorter layer (piece, L, prof, mod)"""
    M = Mesh(name, 'Arm')
    for pc_, L_, pr, md, cp in ([(pc, L, prof, mod, cap)] + ([two + (cap,)] if two else [])):
        g = P[pc_]; K_ = L_ * U / g.h; p = type('q', (), dict(w=g.w, h=g.h, S=g.S, rel=lambda s, x, y, g=g, K_=K_: g.rel(x, np.asarray(y) / K_), uv=lambda s, x, y, g=g, K_=K_: g.uv(x, np.asarray(y) / K_)))(); fr = np.array([q[0] for q in pr]); of = np.array([q[1] for q in pr]); rows = np.r_[.6, np.linspace(.08, .94, 9) * g.h, g.h - .5]; base_ = lambda t, y, pr=pr, L_=L_, fr=fr, of=of: rnd(t, np.interp((top - np.mean(y)) / L_, fr, of), inner)
        G = skin(M, p, .5, .5, LT, [top - y * K_ / U for y in rows], top, base_, gain, .014, (0, 1), arc=.04, mid=MED(g), mod=md)
        if cp: r = G[0]; q = [r, r * [.93, 1, .93] + [0, .022, 0], r * [.62, 1, .62] + [0, .034, 0], r * [.02, 1, .02] + [0, .036, 0]]; M.grid(q[::-1], p.uv(LT * U, 0)[0], g.uv(0, np.array([24, 14, 5, .6]))[1])
    return M.finish(62)
# ---------------------------------------------------------------- the small pieces every village sheet has
def small(s, seed, lapc, edge, obic=GREY, obiedge=None, rough=None):
    """lapel band, collar, sash, cord, bits. lapc = colour of the collar band (None = cloth of the coat), edge = its rim"""
    L, c = paint('lap', s, 0, 1768, 176, 15, K6, seed, False, 1.2, D2 if lapc is None else lapc); c.layer(np.ones_like(c.H), lapc or D2, 0, tint=0 if lapc else 1); c.ripple(.35, 2, 6); m = c.rect(-9, -3, 190, 3.6); c.layer(m, edge, 1.3, tint=0, shadow=.6); c.hem(m, 1., .6); [c.seam([(0, y), (176, y)], .4, .4, True, 0) for y in (6, 13)]; L.done(weave=.05, dirt=.08, sun=.15, **({'rough': rough} if rough else {}))
    L, c = paint('collar', s, 0, 1862, 200, 27, 4.6, seed + 1, smooth=1.8, col=D2); c.ripple(.5, 3, 5); c.H += 1.6 * np.sin(np.pi * np.clip(c.y / 27, 0, 1)); m = c.rect(-3, -3, 210, 4.4); c.layer(m, edge, 1.4, tint=0, shadow=.6); c.hem(m, 1.1, .7); [c.seam([(0, y), (200, y)], .6, .5, True, 1.3, True) for y in (12, 19)]; L.done(weave=.045, dirt=.08, sun=.2, **({'rough': rough} if rough else {}))
    I, c = paint('collarin', s, 964, 1812, 200, 20, 2.8, seed + 2, smooth=2, col='#7a7a7a'); c.ripple(.9, 3, 5); I.done(weave=.04, dirt=0, shade=lerp(1., .6, c.y / c.h))
    O, c = paint('obi', s, 980, 1660, 144, 34, 3.8, seed + 3, True, 1.5, obic); drapes(c, 5, 3, 6.0, 1.6, 3.4, 1.7, .45, 144)
    if obiedge: [(c.layer(m, obiedge, 1.4, tint=0, shadow=.7), c.hem(m, 1.1, .7)) for m in (c.rect(-9, -3, 150, 3.6), c.rect(-9, 30.4, 150, 38))]
    O.done(weave=.06, dirt=.1, sun=.2); bits(s, 1562, 1660, seed + 4, 964, 1882)
def patchsq(c, x, y, w=56, h=54, col='#d2d2d2'):
    """back without a symbol (owner): a felled centre seam with soft pulls"""
    c.seam([(x, -2), (x, 112)], .8, .55, True, 1.5, True); pulls(c, x, y - 20, 5, 30, 80, 42, int(x + y), 1.3, 4.5); pulls(c, x, y - 20, 5, 100, 150, 42, int(x + y) + 1, 1.3, 4.5)
def sides(c, h, xs=(32, 224)): [c.seam([(x, 0), (x, h)], .7, .5, True, 1.3, True) for x in xs]
def coatskirt(name, s, pc, L, off, ks, hem=None, rows=9, gain=.7): M = leg(name, s); legcloth(M, s, pc, off, L, hem or (lambda f: 1 + 0 * f), rows=rows, gain=gain, ks=ks); return M.finish(60)
def legskin(name, pc, prof, arc=.045, gain=.6, rows=None):
    M = Mesh(name, 'Leg'); p = P[pc]; b = lambda t, y: rnd(t, np.interp(y, [q[0] for q in prof], [q[1] for q in prof]), .5); skin(M, p, .5, .5, LT, [1.0 - y / U for y in (rows or (.6, 10, 22, 33, 44, 54, 64, 74, 83, 91, 99, 105.4))], 1.0, b, gain, .012, (1, 1), arc=arc, mid=MED(p)); return M.finish(70)
# ---------------------------------------------------------------- look at it, write it
def show(ms, looks, out, setof, size=((620, 1010) if 'big' in sys.argv else (380, 620)), views=(20, 90, 200), cols=None):
    from preview import render, body, head_mesh; import acc_view; sk = A3(.80, .62, .49); cols = cols or 1; n = len(looks); rows = -(-n // cols); im = Image.new('RGB', (size[0] * len(views) * cols, size[1] * rows)); old = acc_view.kit()
    for i, (o, w) in enumerate(looks):
        S, PT = (np.asarray(Image.open(f'{R}/templates/{o[j]}_{q}.png').convert('RGBA')) for j, q in enumerate(('shirt', 'pants'))); q = body(S, PT, sk) + head_mesh(sk); t = []
        for name, col in w.items():
            if name in ms: m = ms[name]; st = ST[setof[name]]; tx = np.dstack([st.view(col), np.ones(st.T.shape)]); v, N, uv, f, _, l = m.preview(tx); parts = [(v, N, uv, f, tx, l)]
            else: parts = acc_view.piece(old, name, col)
            for v, N, uv, f, tx, l in parts:
                if l in ('Leg', 'Arm'):
                    d = rot_y(180 if l == 'Arm' or name in ('LongLeg', 'Trouser') else 0).T; t += [(v, N, uv, f, tx, 'Right ' + l), (v @ d, N @ d, uv, f, tx, 'Left ' + l)]
                else: t.append((v, N, uv, f, tx, l))
        for j, a in enumerate(views): im.paste(render(q, yaw=a, pitch=5, size=size, tris=t), ((i % cols * len(views) + j) * size[0], i // cols * size[1]))
    im.save(out, quality=92)
def run(tag, sets, painters, build, looks):
    """python <file> [paint] [glb] [look numbers]"""
    SETS.update({k: (int(a * SC), int(b * SC)) for k, (a, b) in sets.items()}); do = 'paint' in sys.argv or SC != 1
    for k, (w, h) in SETS.items(): PAINT[k] = do; ST[k] = Set(k, w, h); None if do else ST[k].load()
    for f in painters: f()
    if do and SC == 1: [ST[k].save() for k in SETS]
    ms = {n: f() for n, (f, s) in build.items()}; print({k: len(m.F) for k, m in ms.items()}, flush=True); setof = {n: s for n, (f, s) in build.items()}
    if 'glb' in sys.argv:
        import json
        for k in SETS: glb([m for x, m in ms.items() if setof[x] == k], f'{R}/models/hq_{k}.glb', atlas=np.array(SETS[k], float))
        json.dump({x: dict(center=m.center.tolist(), size=(m.hi - m.lo).tolist(), limb=m.limb, set=setof[x], tris=len(m.F)) for x, m in ms.items()}, open(f'{R}/models/{tag}_parts.json', 'w'))
    pick = [int(a) for a in sys.argv[1:] if a.isdigit()]
    if 'nopic' not in sys.argv: show(ms, [looks[i] for i in pick] if pick else looks, f'{R}/checks/{tag}.jpg', setof)
    return ms
