"""Junctions of the Mist village, second build (2026-12-24): stone ways, fork, thresholds, kerb ends, landings of the small bridges.
One post per corner, both walls run into it, deck flush on a threshold stone. Same frame and glb writer as quays.py (no Blender).
python ledges.py [name ...]  ->  ledges/ways.glb + ledges/info.json"""
import sys, os, math, json, random
import numpy as np
from scipy.spatial import ConvexHull
import quays as Q
from quays import M, P, BOT
D = os.path.dirname(os.path.abspath(__file__)); R = random.Random(11); INK = .0
HALF, CAP, WH, PH = .70, .98, 2.72, 3.30          # half wall, half coping, wall height, top of the coping
V = lambda *a: np.array(a, float)
unit = lambda v: v / (np.linalg.norm(v) or 1)
# ---------------------------------------------------------------- faces that always look outwards
def face(k, mat, p, out, uv, c=1.0):
    p = [np.array(q, float) for q in p]; n = np.cross(p[1] - p[0], p[2] - p[0]); c = c if isinstance(c, (list, tuple)) else [c] * len(p)
    if np.dot(n, out) < 0: p, uv, c = p[::-1], uv[::-1], list(c)[::-1]
    for i in range(1, len(p) - 1): k.tri(mat, tuple(tuple(p[j]) for j in (0, i, i + 1)), (uv[0], uv[i], uv[i + 1]), (c[0], c[i], c[i + 1]))
RECT = [tuple(q / 800 for q in r) for r in ((44, 120, 288, 198), (165, 220, 365, 303), (385, 220, 595, 303), (187, 327, 340, 438), (364, 327, 510, 438), (537, 327, 700, 438), (252, 462, 440, 568), (597, 462, 736, 568), (180, 592, 362, 696), (384, 592, 556, 696), (502, 720, 655, 788))]
def clean(w, h):
    """window inside one stone of the wall texture: centre u, v and scale, so that no painted joint runs over a cut stone"""
    o = [(min(1 / 18, (r[2] - r[0]) / w, (r[3] - r[1]) / h), r) for r in RECT]; m = max(q[0] for q in o); g, r = R.choice([q for q in o if q[0] > m * .93]); return (r[0] + r[2]) / 2, -(r[1] + r[3]) / 2, g
def cbox(k, mat, o, X, Y, Z, s, ch=.1, taper=1.0, col=1.0, kind='lite', dark=1.0):
    """cut stone; o centre, X Y Z unit axes (Y up), s sizes, taper scales the top. full: all edges chamfered; lite: top edges; shaft: standing edges, open ends; plain: no chamfer, no underside"""
    h = [q / 2 for q in s]; tp = lambda y: 1 + (taper - 1) * (y + h[1]) / s[1]; pos = lambda q: o + X * q[0] * tp(q[1]) + Y * q[1] + Z * q[2] * tp(q[1]); cl = lambda q: col * (dark + (1 - dark) * (q[1] + h[1]) / s[1])
    u0, v0, g = clean(max(s[0], s[2]), max(s[1], min(s[0], s[2]))); flip = s[2] > s[0]
    def f(q, n):
        a = int(np.argmax(np.abs(np.array(n) * (1, 1.01, 1)))); uv = [((v[2], v[0]) if flip else (v[0], v[2])) if a == 1 else ((v[2], v[1]) if a == 0 else (v[0], v[1])) for v in q]; face(k, mat, [pos(v) for v in q], X * n[0] + Y * n[1] + Z * n[2], [(u0 + a_ * g, v0 + b_ * g) for a_, b_ in uv], [cl(v) for v in q])
    def ringat(y, c, cut):
        x, z = h[0] - c, h[2] - c; return [(-x, y, -z), (x, y, -z), (x, y, z), (-x, y, z)] if not cut else [(-x + cut, y, -z), (x - cut, y, -z), (x, y, -z + cut), (x, y, z - cut), (x - cut, y, z), (-x + cut, y, z), (-x, y, z - cut), (-x, y, -z + cut)]
    cut = ch * 1.1 if kind in ('full', 'shaft') else 0; lv = {'full': [(-h[1], ch), (-h[1] + ch, 0), (h[1] - ch, 0), (h[1], ch)], 'lite': [(-h[1], 0), (h[1] - ch, 0), (h[1], ch)], 'shaft': [(-h[1], 0), (h[1], 0)], 'plain': [(-h[1], 0), (h[1], 0)]}[kind]; rs = [ringat(y, c, cut) for y, c in lv]
    for (y0, c0), (y1, c1), A, B in zip(lv, lv[1:], rs, rs[1:]):
        for i in range(len(A)): j = (i + 1) % len(A); m = np.mean([A[i], A[j]], 0); n = (m[0] / h[0], 0, m[2] / h[2]); n = np.array(n) * (np.abs(n) > .8) if len(A) == 4 else np.array([(1 if abs(A[i][0] - A[j][0]) < 1e-6 else 0) * np.sign(m[0]), 0, (1 if abs(A[i][2] - A[j][2]) < 1e-6 else 0) * np.sign(m[2])]); n = n if np.abs(n).sum() > 0 else np.array([np.sign(m[0]), 0, np.sign(m[2])]) * .7; f([A[i], A[j], B[j], B[i]], n + np.array([0, .9 if c1 > c0 else -.9 if c1 < c0 else 0, 0]))
    if kind != 'shaft': f(rs[-1], (0, 1, 0))
    if kind == 'full': f(rs[0], (0, -1, 0))
UP = V(0, 1, 0)
def post(k, p, y, d, low=1.4, corbel=True, col=True, h=3.95, w=2.2):
    """corner post on point p (x, z), deck height y, d = direction (x, z) of one of its sides"""
    Z = unit(V(d[0], 0, d[1])); X = np.cross(UP, Z); o = V(p[0], y, p[1]); at = lambda h_: o + UP * h_
    if corbel: cbox(k, 'stone', at(-low - .45), X, -UP, Z, (w, .9, w), 0, .55, .75, 'plain')
    m = .55 if h > 3 else .3; c = (h + m) / 2 if h > 2.6 else None
    cbox(k, 'stone', at((m - low) / 2), X, UP, Z, (w, m + low, w), .12, 1, .92, 'shaft', .82)
    for a, b in ((m, c), (c, h)) if c else ((m, h),): cbox(k, 'stone', at((a + b) / 2), X, UP, Z, (w, b - a, w), .12, 1, R.uniform(.95, 1.06), 'shaft', .9)
    cbox(k, 'stone', at(m - .24), X, UP, Z, (w + .34, .62, w + .34), .13, 1, .95, 'lite')
    cbox(k, 'stone', at(h + .24), X, UP, Z, (w + .8, .56, w + .8), .15, 1, 1.08, 'full')
    cbox(k, 'stone', at(h + .7), X, UP, Z, (w + .3, .4, w + .3), 0, .5, 1.02, 'plain')
    if col: k.hull([tuple(at(a) + X * i * (w / 2 + .1) + Z * j * (w / 2 + .1)) for a in (-1, h + 1.1) for i in (-1, 1) for j in (-1, 1)], 'col')
def threshold(k, a, b, y, deep=2.3, clear=1.25, top=.09, few=3):
    """row of flush slabs from post a to post b"""
    a, b = V(a[0], y, a[1]), V(b[0], y, b[1]); X = unit(b - a); Z = np.cross(X, UP); L = np.linalg.norm(b - a) - 2 * clear; n = max(few, round(L / 3.3)); w = [R.uniform(.85, 1.15) for _ in range(n)]; f = L / sum(w); s = clear
    for q in w: q *= f; cbox(k, 'stone', a + X * (s + q / 2) + UP * (top - .3), X, UP, Z, (q - .03, .6, deep), .1, 1, R.uniform(.74, .88), 'lite'); s += q
# ---------------------------------------------------------------- walls along a line of points
class Line:
    """points (x, y, z) with outward side vectors; smooth lookup by length"""
    def __init__(s, p, e): s.p, s.e = np.array(p, float), np.array(e, float); d = np.linalg.norm(np.diff(s.p, axis=0), axis=1); s.S = np.concatenate([[0], np.cumsum(d)]); s.L = s.S[-1]
    def at(s, t): f = lambda q: np.array([np.interp(t, s.S, q[:, i]) for i in range(3)]); return f(s.p), unit(f(s.e))
def wall(k, ln, s0, s1, bottom=None, u0=0.0):
    """upper wall with single coping stones from s0 to s1; bottom: depth of the outer face under the deck"""
    cut = [s0] + [q for q in ln.S if s0 + .05 < q < s1 - .05] + [s1]; low = -.12
    for a, b in zip(cut, cut[1:]):
        (p, e), (q, f) = ln.at(a), ln.at(b)
        for sg in (-1, 1):
            g = lambda c, n, h: c + n * sg * HALF + UP * h; lo = low if sg < 0 else -1.0
            face(k, 'stone', [g(p, e, lo), g(p, e, WH), g(q, f, WH), g(q, f, lo)], e * sg, [((u0 + a) / 18, (p[1] + lo) / 18), ((u0 + a) / 18, (p[1] + WH) / 18), ((u0 + b) / 18, (q[1] + WH) / 18), ((u0 + b) / 18, (q[1] + lo) / 18)], (.8, 1, 1, .8))
    n = max(1, round((s1 - s0) / 2.9)); w = [R.uniform(.82, 1.18) for _ in range(n)]; f_ = (s1 - s0) / sum(w); s = s0
    for q in w:
        q *= f_; block(k, ln, s + .025, s + q - .025, R.uniform(.92, 1.1)); s += q
def block(k, ln, a, b, c, pr=None, ch=.09):
    """coping stone between two lengths, follows slope and bend"""
    pr = pr or [(-CAP, WH), (-CAP, PH - .12), (-CAP + .12, PH), (CAP - .12, PH), (CAP, PH - .12), (CAP, WH)]; m = (np.array(pr[0]) + np.array(pr[-1]) + np.array(pr[2]) + np.array(pr[3])) / 4; o = (R.random(), R.random())
    sec = []
    for t in ([a, b] if b - a < 1.6 or max(np.linalg.norm(ln.at((a + b) / 2)[0] - (ln.at(a)[0] + ln.at(b)[0]) / 2), 0) < .03 else [a, (a + b) / 2, b]): p, e = ln.at(t); sec.append((t, [p + e * d + UP * h for d, h in pr]))
    wd = [math.dist(pr[i], pr[(i + 1) % len(pr)]) for i in range(len(pr))]; u0, v0, g = clean(b - a, max(wd)); tm = (a + b) / 2
    for (t0, r0), (t1, r1) in zip(sec, sec[1:]):
        ct = (sum(r0) + sum(r1)) / (2 * len(pr))
        for i in range(len(pr)): j = (i + 1) % len(pr); q = wd[i] / 2 * g; f = [r0[i], r0[j], r1[j], r1[i]]; face(k, 'stone', f, sum(f) / 4 - ct, [(u0 + (t0 - tm) * g, v0 - q), (u0 + (t0 - tm) * g, v0 + q), (u0 + (t1 - tm) * g, v0 + q), (u0 + (t1 - tm) * g, v0 - q)], c * (.7 if i == len(pr) - 1 else 1))
    for (t, r), (t2, r2) in ((sec[0], sec[-1]), (sec[-1], sec[0])): face(k, 'stone', r, sum(r) / len(r) - sum(r2) / len(r2), [(u0 + (d - m[0]) * g, v0 + (h - m[1]) * g) for d, h in pr], c * .75)
def wallcol(k, ln, s0, s1, tol=.22):
    s = s0; cut = [s0] + [q for q in ln.S if s0 + .05 < q < s1 - .05] + [s1]; i = 0
    while i < len(cut) - 1:
        j = i + 1
        while j + 1 < len(cut):
            a, b = ln.at(cut[i])[0], ln.at(cut[j + 1])[0]
            if max(np.linalg.norm(ln.at(q)[0] - (a + (b - a) * (q - cut[i]) / (cut[j + 1] - cut[i]))) for q in cut[i + 1:j + 1]) > tol: break
            j += 1
        k.hull([tuple(p + e * d + UP * h) for p, e in (ln.at(cut[i]), ln.at(cut[j])) for d in (-.9, .9) for h in (-1, PH)]); i = j
def band(k, ln, s0, s1):
    """string course at deck height on the outer side"""
    cut = [s0] + [q for q in ln.S if s0 + .05 < q < s1 - .05] + [s1]; pr = [(HALF, -1.05), (HALF + .26, -.92), (HALF + .26, -.38), (HALF, -.2)]
    for a, b in zip(cut, cut[1:]):
        (p, e), (q, f) = ln.at(a), ln.at(b)
        for (d0, h0), (d1, h1) in zip(pr, pr[1:]): face(k, 'stone', [p + e * d0 + UP * h0, p + e * d1 + UP * h1, q + f * d1 + UP * h1, q + f * d0 + UP * h0], e + UP * (h1 > -.3) - UP * (h0 < -1), [(a / 18, d0 / 18), (a / 18, d1 / 18 + .03), (b / 18, d1 / 18 + .03), (b / 18, d0 / 18)], (.7 if h0 < -1 else 1.05))
def run(k, ln, posts, first=True, last=True, w=2.2):
    """wall between posts; posts = lengths; the first and last post may belong to a neighbour"""
    for a, b in zip(posts, posts[1:]): wall(k, ln, a + w / 2 - .14, b - w / 2 + .14); band(k, ln, a + w / 2 - .1, b - w / 2 + .1)
    wallcol(k, ln, posts[0], posts[-1])
# ---------------------------------------------------------------- the ways
A_ = 83.1; FC = (-4.0, -118.0)
MOUTH = dict(north=((-4.0, -104.0), (0, 1), 20), up=((-14.4, -125.8), (-.8, -.6), 16), isle=((6.4, -125.8), (.8, -.6), 14))     # centre, direction outwards, width
hw = lambda W: W / 2 - .525
mc = {n: [(c[0] - d[1] * s * hw(W), c[1] + d[0] * s * hw(W)) for s in (-1, 1)] for n, (c, d, W) in MOUTH.items()}
W2 = dict(
    south=dict(W=22, a='oct', b='foot', p=[(0, A_, 18), (0, 91, 18), (0.5, 101, 17.7), (8, 123, 14.4), (17, 149, 8.8), (19, 171, 6)]),
    west=dict(W=20, a='oct', b='foot', taper=1.3, p=[(-A_, 0, 18), (-91, 0, 18), (-100, -1.5, 17.5), (-121, -11, 12.9), (-143, -19, 8.2), (-156, -22, 6)]),
    north=dict(W=20, a='oct', b='mouth', p=[(0, -A_, 18), (-.4, -88.5, 18), (-3.6, -98.5, 18), (-4, -104, 18)]),
    east=dict(W=22, a='oct', b='foot', p=[(A_, 0, 18), (91, 0, 18), (101, 2.2, 17.6), (124, 14, 12.6), (146, 27, 8), (158, 33, 6)]),
    up=dict(W=16, a='mouth', b='edge', p=[(-14.4, -125.8, 18), (-19.2, -129.4, 18.4), (-30, -138, 19.6), (-49, -153, 21.7), (-59, -163, 22)], rise='line'),
    isle=dict(W=14, a='mouth', b='foot', p=[(6.4, -125.8, 18), (11.2, -129.4, 17.3), (24, -138, 15.0), (42, -153, 10.8), (57, -174, 6.6), (62, -183, 6)]),
    training=dict(W=12, a='edge', b='edge', rise=2.5), field=dict(W=11, a='edge', b='edge', rise=2.1), smith=dict(W=12, a='edge', b='edge', rise=2.3),
    brs=dict(W=12, a='edge', b='edge', rise=3.4, step=1.1, ring=True, p=[(-237.41 + 22 * .99756, -16.59 + 22 * .06976, 6), (-237.41, -16.59, 6), (-237.41 - 22 * .99756, -16.59 - 22 * .06976, 6)]),
    ferry=dict(W=11, a='edge', b='edge', rise=3.2), gate=dict(W=18, a='edge', b='land', rise=2.1), shore=dict(W=12, a='edge', b='land', rise=2.2))
ENDS = {}                                                # way -> [(side, post left, post right, y, kind)]
def curves(n):
    w = W2[n]; pts = w.get('p') or P.WAYS[n]['p']; C = np.array([c[:3] for c in P.spline(pts, .5)], float); xz = C[:, :2]; t = np.gradient(xz, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; S = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(xz, axis=0), axis=1))]); h = np.full(len(C), hw(w['W']))
    if w['a'] == 'oct': h = 13.6 + (h - 13.6) * np.array([P.smooth((s - .5) / 12) for s in S])
    if w.get('taper'): h = h - w['taper'] * np.array([P.smooth((s - S[-1] + 26) / 18) for s in S])      # room for the outside stair of the house beside the foot
    nrm = np.stack([-t[:, 1], t[:, 0]], 1); out = []
    for sg in (-1, 1):
        L = xz + nrm * (sg * h)[:, None]; i0, i1 = 0, len(L) - 1
        if w['a'] == 'mouth': L = L + np.array([(mc[n][0] if np.dot(np.subtract(mc[n][0], L[0]), np.subtract(mc[n][0], L[0])) < np.dot(np.subtract(mc[n][1], L[0]), np.subtract(mc[n][1], L[0])) else mc[n][1]) - L[0]]) * np.array([1 - P.smooth(s / 9) for s in S])[:, None]
        if w['a'] == 'oct': u = unit(xz[0]); q = u * A_ + np.array([-u[1], u[0]]) * (sg * 13.6 * np.sign(np.dot(np.array([-u[1], u[0]]), nrm[0]))); L = L + np.array([q - L[0]]) * np.array([1 - P.smooth(s / 9) for s in S])[:, None]
        if w['b'] == 'mouth': m = min(mc[n], key=lambda q: math.dist(q, L[-1])); L = L + np.array([np.array(m) - L[-1]]) * np.array([1 - P.smooth((S[-1] - s) / 9) for s in S])[:, None]
        L = [tuple(q) for q in L]
        def cutat(L, rev):
            """first point, seen from the middle, that lies .9 inside a quay"""
            c = len(L) // 2; rg = range(c, -1, -1) if rev else range(c, len(L)); pr = None
            for i in rg:
                d = max(P.sd(L[i], q[1]) for q in P.QUAY.values())
                if d >= .9: f = (.9 - pr) / (d - pr); j = i + (1 if rev else -1); return i, tuple(np.array(L[j]) * (1 - f) + np.array(L[i]) * f)
                pr = d
            raise SystemExit('no edge ' + n)
        if w['a'] == 'edge': i, q = cutat(L, True); L = [q] + L[i + 1:]; i0 = i
        if w['b'] == 'edge': i, q = cutat(L, False); L = L[:i] + [q]
        out.append(np.array(L))
    m = max(8, round(np.mean([np.linalg.norm(np.diff(L, axis=0), axis=1)  .sum() for L in out]) / w.get('step', 1.9))); res = []
    for L in out: s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); u = np.linspace(0, s[-1], m + 1); res.append(np.stack([np.interp(u, s, L[:, 0]), np.interp(u, s, L[:, 1])], 1))
    mid = (res[0] + res[1]) / 2; u = np.linspace(0, 1, m + 1); r = w.get('rise')
    if r == 'line': y = 18 + 4.02 * np.array([.35 * q + .65 * P.smooth(q) for q in u])
    elif r: y = 6.02 + r * (1 - np.cos(2 * np.pi * u)) / 2 + (LANDY.get(n, 6.0) - 6.0) * np.array([P.smooth(q) for q in u])
    else:
        y = np.array([C[np.argmin(((xz - q) ** 2).sum(1)), 2] for q in mid]); y = np.convolve(np.concatenate([[y[0]] * 2, y, [y[-1]] * 2]), [.1, .2, .4, .2, .1], 'valid'); y[0] = 18; y[-1] = 18 if w['b'] == 'mouth' else 6
        if w['b'] == 'mouth': y[:] = 18
        y = np.maximum(y, 6) + (0.02 if w['b'] != 'mouth' else .02)
    return res[0], res[1], y
LANDY = dict(gate=6.0, shore=6.0)
def way(n):
    w = W2[n]; k = M('way_' + n); A, B, y = curves(n); N = len(y); mid = (A + B) / 2; S = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(mid, axis=0), axis=1))]); C = [(mid[i][0], mid[i][1], y[i]) for i in range(N)]
    e = np.array([unit(B[i] - A[i]) for i in range(N)]); wd = np.linalg.norm(B - A, axis=1)
    at = lambda i, sg, d, h: ((A, B)[sg > 0][i][0] + e[i][0] * sg * d, h, (A, B)[sg > 0][i][1] + e[i][1] * sg * d)
    # underside with arches, as in quays.way
    wet = [P.quay_at(c[:2]) is None and P.inside(c[:2], FORK) is False and math.hypot(*c[:2]) > 91 and P.ground(*c[:2]) < -3 for c in C]; bot = []
    for q, c in zip(wet, C): a = P.quay_at(c[:2]); bot.append(BOT if a in (None, 'fork') else min(18.0 if a == 'high' else 4.0, c[2] - 1.3))
    i = 0
    while i < N:
        if not wet[i]: i += 1; continue
        j = i
        while j < N and wet[j]: j += 1
        L = S[j - 1] - S[i]; m = max(1, round(L / 21)); pw = 2.6
        for q in range(m):
            a, b = S[i] + L * q / m + pw, S[i] + L * (q + 1) / m - pw
            if b - a < 5: continue
            for x in range(i, j):
                if a <= S[x] <= b: g = (S[x] - (a + b) / 2) / ((b - a) / 2); top = min(C[x][2] - 2.4, -3 + (b - a) * .62); bot[x] = max(BOT, -3 + (top + 3) * math.sqrt(max(0, 1 - g * g))) if abs(g) < .999 else BOT
        i = j
    AL = np.concatenate([[0], np.cumsum([math.hypot(S[i + 1] - S[i], bot[i + 1] - bot[i]) for i in range(N - 1)])])
    for i in range(N - 1):
        g = .84 + .1 * P.noise(C[i][0], C[i][1], .08); s0, s1 = S[i] / 16, S[i + 1] / 16; h0, h1 = wd[i] / 32, wd[i + 1] / 32
        face(k, 'flag', [at(i, -1, 0, y[i]), at(i, 1, 0, y[i]), at(i + 1, 1, 0, y[i + 1]), at(i + 1, -1, 0, y[i + 1])], UP, [(-h0, s0), (h0, s0), (h1, s1), (-h1, s1)], g)
        for sg in (-1, 1): face(k, 'stone', [at(i, sg, HALF, bot[i]), at(i, sg, HALF, y[i]), at(i + 1, sg, HALF, y[i + 1]), at(i + 1, sg, HALF, bot[i + 1])], V(e[i][0], 0, e[i][1]) * sg, [(S[i] / 18, bot[i] / 18), (S[i] / 18, y[i] / 18), (S[i + 1] / 18, y[i + 1] / 18), (S[i + 1] / 18, bot[i + 1] / 18)], [.55 if v < 1 else .95 for v in (bot[i], y[i], y[i + 1], bot[i + 1])])
        if bot[i] > BOT + .1 or bot[i + 1] > BOT + .1: b0, b1 = bot[i], bot[i + 1]; dn = np.cross(np.subtract(at(i, 1, HALF, b0), at(i, -1, HALF, b0)), np.subtract(at(i + 1, -1, HALF, b1), at(i, -1, HALF, b0))); dn = dn if dn[1] < 0 else -dn; face(k, 'stone', [at(i, -1, HALF, b0), at(i, 1, HALF, b0), at(i + 1, 1, HALF, b1), at(i + 1, -1, HALF, b1)], dn, [(AL[i] / 18, -h0), (AL[i] / 18, h0), (AL[i + 1] / 18, h1), (AL[i + 1] / 18, -h1)], .5)
    for i, sg in ((0, -1), (N - 1, 1)): t = V(mid[-1][0] - mid[-2][0], 0, mid[-1][1] - mid[-2][1]) if sg > 0 else V(mid[0][0] - mid[1][0], 0, mid[0][1] - mid[1][1]); q = [at(i, -1, HALF, bot[i]), at(i, -1, HALF, y[i]), at(i, 1, HALF, y[i]), at(i, 1, HALF, bot[i])]; face(k, 'stone', q, t, [(0, v[1] / 18) if j < 2 else (wd[i] / 18, v[1] / 18) for j, v in enumerate(q)], .8)
    if w.get('ring'):
        for sg in (-1, 1):
            for i in range(N - 1):
                if bot[i] <= BOT + .1 and bot[i + 1] <= BOT + .1: continue
                a, b = [np.array(at(q, sg, HALF + .02, max(bot[q], -2.5))) for q in (i, i + 1)]; d = b - a; L = np.linalg.norm(d); d /= L; e_ = V(e[i][0], 0, e[i][1]) * sg; n_ = np.cross(d, e_); n_ = n_ if n_[1] > 0 else -n_
                for q in range(max(1, round(L / 1.3))): m_ = max(1, round(L / 1.3)); cbox(k, 'stone', a + d * L * (q + .5) / m_ + n_ * .45, d, n_, e_, (L / m_ - .05, 1.3, .5), .08, 1, R.uniform(.9, 1.08), 'lite')
    # walls and posts
    own = (w['a'] not in ('oct', 'mouth'), w['b'] != 'mouth')
    for sg, X in ((-1, A), (1, B)):
        ln = Line([(X[i][0], y[i], X[i][1]) for i in range(N)], [(e[i][0] * sg, 0, e[i][1] * sg) for i in range(N)]); m = max(1, round(ln.L / 16)); ps = [ln.L * q / m for q in range(m + 1)]; run(k, ln, ps)
        for q, s in enumerate(ps):
            if q == 0 and not own[0] or q == m and not own[1]: continue
            p, n_ = ln.at(s); end = q in (0, m); d = (n_[0], n_[2])
            if end: j = 0 if q == 0 else N - 1; d = unit(B[j] - A[j])
            else: a, b = ln.at(s - 1)[0], ln.at(s + 1)[0]; d = (b[0] - a[0], b[2] - a[2])
            post(k, (p[0], p[2]), p[1], d, corbel=not end, col=end, low=1.4 if not end else 2.2)
    for j in (0, N - 1): threshold(k, A[j], B[j], y[j] - .02)
    ENDS[n] = [[*map(float, A[j]), *map(float, B[j]), float(y[j]), w['ab'[j > 0]]] for j in (0, N - 1)]
    # collision of the deck
    i = 0; WD = []
    def lat(i, f): p = A[i] + (B[i] - A[i]) * f; return (p[0], y[i], p[1])
    def poke(j):
        T = np.array([lat(q, f) for q in range(i, j + 1) for f in (0, 1)]); eq = ConvexHull(np.vstack([T, T - (0, 2, 0)]), qhull_options='QJ').equations; eq = eq[eq[:, 1] > 1e-3]; m = 0
        for q in range(i, j):
            for u in (0, .5, 1):
                for f in np.linspace(0, 1, 7): p = np.array(lat(q, f)) * (1 - u) + np.array(lat(q + 1, f)) * u; m = max(m, np.min(-(eq[:, 0] * p[0] + eq[:, 2] * p[2] + eq[:, 3]) / eq[:, 1]) - p[1])
        return m
    while i < N - 1:
        j = i + 1; v = poke(j)
        while j < N - 1 and S[j + 1] - S[i] < 30 and poke(j + 1) < .11: j += 1; v = poke(j)
        WD.append(v); k.hull([(p[0], p[1] + h, p[2]) for q in range(i, j + 1) for f in (0, 1) for p in [lat(q, f)] for h in (-.03 - v, -1.8)], 'body'); i = j
    i = 0
    while i < N:
        if bot[i] > BOT + .1 or y[i] - bot[i] < 3: i += 1; continue
        j = i
        while j < N - 1 and bot[j + 1] <= BOT + .1 and j - i < 12: j += 1
        if j > i: k.hull([(lat(q, f)[0], h, lat(q, f)[2]) for q in (i, j) for f in (0, 1) for h in (BOT, min(y[q], y[i], y[j]) - 1.8)], 'body')
        i = j + 1
    print(n, 'studs', round(S[-1], 1), 'steepest', round(max(abs(np.diff(y) / np.diff(S))), 2), 'deck col low', round(max(WD), 2), 'ends', [[round(v, 1) if not isinstance(v, str) else v for v in q] for q in ENDS[n]])
def order(p): c = np.mean(p, 0); return sorted(p, key=lambda q: math.atan2(q[1] - c[1], q[0] - c[0]))
FORK = order([q for n in ('north', 'up', 'isle') for q in mc[n]])
def fork():
    k = M('quay_fork'); F = FORK; n = len(F); isM = lambda a, b: any({a, b} == set(q) for q in mc.values()); c = np.mean(F, 0)
    nr = []
    for i in range(n): a, b = np.array(F[i]), np.array(F[(i + 1) % n]); v = unit(np.array([b[1] - a[1], a[0] - b[0]])); nr.append(v if np.dot(v, (a + b) / 2 - c) > 0 else -v)
    def off(i, d): u, v = nr[i - 1], nr[i]; m = u + v; return np.array(F[i]) + m * d / (1 + np.dot(u, v))
    prof = [(BOT, 3.0, .45), (-1.0, 2.5, .5), (1.2, 2.4, .7), (7.6, 1.8, .85), (7.6, 2.25, .75), (8.6, 2.25, 1.0), (8.6, 1.6, .9), (18, HALF, 1.0)]; s = 0
    for i in range(n):
        L = math.dist(F[i], F[(i + 1) % n])
        for (y0, d0, c0), (y1, d1, c1) in zip(prof, prof[1:]): a, b, e, f = off(i, d0), off((i + 1) % n, d0), off((i + 1) % n, d1), off(i, d1); face(k, 'stone', [(a[0], y0, a[1]), (f[0], y1, f[1]), (e[0], y1, e[1]), (b[0], y0, b[1])], V(nr[i][0], (d0 - d1) if y1 != y0 else (1 if d1 < d0 else -1) * 9, nr[i][1]), [(s / 18, (y0 - d0) / 18), (s / 18, (y1 - d1) / 18), ((s + L) / 18, (y1 - d1) / 18), ((s + L) / 18, (y0 - d0) / 18)], (c0, c1, c1, c0))
        a, b = off(i, 2.62), off((i + 1) % n, 2.62); face(k, 'moss', [(a[0], -2.4, a[1]), (a[0], .9, a[1]), (b[0], 1.0, b[1]), (b[0], -2.4, b[1])], V(nr[i][0], 0, nr[i][1]), [(s / 14, -.17), (s / 14, .06), ((s + L) / 14, .07), ((s + L) / 14, -.17)], (.42, .75, .75, .42)); s += L
        if not isM(F[i], F[(i + 1) % n]):
            p, q = F[i], F[(i + 1) % n]; m = 8; ln = Line([(p[0] + (q[0] - p[0]) * t / m, 18, p[1] + (q[1] - p[1]) * t / m) for t in range(m + 1)], [(nr[i][0], 0, nr[i][1])] * (m + 1)); run(k, ln, [0, ln.L])
    pts = [tuple(c)] + [tuple(p) for p in F]; sh = lambda p: .9 * (.9 + .22 * P.noise(p[0], p[1], .05))
    for i in range(n): t = [c, F[i], F[(i + 1) % n]]; face(k, 'flag', [(p[0], 18, p[1]) for p in t], UP, [(p[0] / 16, p[1] / 16) for p in t], [sh(p) for p in t])
    for i in range(n):
        d = nr[i] if isM(F[i], F[(i + 1) % n]) else nr[i - 1]; post(k, F[i], 18, d, low=2.2)
    k.hull([(p[0], h, p[1]) for p in F for h in (BOT, 17.98)], 'body')
def rimlen(n):
    F = P.QUAY[n][1]; S = [0]; [S.append(S[-1] + math.dist(F[i], F[(i + 1) % len(F)])) for i in range(len(F))]; return F, S
def onrim(n, p):
    F, S = rimlen(n); o = min((P.segd(p, F[i], F[(i + 1) % len(F)]) + (i,) for i in range(len(F))), key=lambda q: q[0]); return S[o[2]] + o[1] * (S[o[2] + 1] - S[o[2]])
def rimat(n, s, d=0):
    """point at length s along the rim, d studs inside, with inward direction and tangent"""
    F, S = rimlen(n); s %= S[-1]; i = next(i for i in range(len(F)) if S[i + 1] >= s); a, b = F[i], F[(i + 1) % len(F)]; t = unit(np.subtract(b, a)); q = np.array([-t[1], t[0]]); p = np.array(a) + t * (s - S[i]); q = q if P.inside(tuple(p + q * .3), F) else -q; return p + q * d, q, t
def kerbrun(k, n, s0, s1):
    """kerb along the rim from length s0 to s1 (either way round), same section as the old kerb"""
    F, S = rimlen(n); y = P.QUAY[n][0]; T = S[-1]; d = (s1 - s0 + T / 2) % T - T / 2; s0, s1 = (s0, s0 + d) if d > 0 else (s0 + d, s0)
    if s1 - s0 < .1: return
    cut = [s0] + sorted(q for i in S[:-1] for q in (i, i + T, i - T) if s0 + .02 < q < s1 - .02) + [s1]; pr = [(-.05, -.02), (-.05, .62), (.12, .78), (1.62, .78), (1.8, .62), (1.8, -.02)]; pts = []
    for q in cut:
        p, a, _ = rimat(n, q + .001 if q == s0 else q - .001); _, b, _ = rimat(n, q + .002); m = (a + b) / (1 + np.dot(a, b)) if q not in (s0, s1) else a; pts.append((q, p, m))
    for (a, p, m), (b, q, w) in zip(pts, pts[1:]):
        c = np.array([*(p + q) / 2]) + (m + w) / 2 * .9; c = V(c[0], y + .3, c[1])
        for (d0, h0), (d1, h1) in zip(pr, pr[1:]): e = math.dist((d0, h0), (d1, h1)); f = [V(p[0] + m[0] * d0, y + h0, p[1] + m[1] * d0), V(p[0] + m[0] * d1, y + h1, p[1] + m[1] * d1), V(q[0] + w[0] * d1, y + h1, q[1] + w[1] * d1), V(q[0] + w[0] * d0, y + h0, q[1] + w[1] * d0)]; face(k, 'stone', f, sum(f) / 4 - c, [(a / 9, d0 / 9), (a / 9, (d0 + e) / 9), (b / 9, (d0 + e) / 9), (b / 9, d0 / 9)], 1.0 if h0 == h1 else .85)
def endstone(k, n, s, long=1.9):
    """low corner stone that a kerb runs into"""
    p, q, t = rimat(n, s, .88); y = P.QUAY[n][0]; X, Z = V(t[0], 0, t[1]), V(q[0], 0, q[1]); o = V(p[0], y, p[1]); cbox(k, 'stone', o + UP * .56, X, UP, Z, (long, 1.2, 2.25), .13, 1, R.uniform(.96, 1.08), 'lite'); cbox(k, 'stone', o + UP * 1.27, X, UP, Z, (long - .35, .26, 1.9), 0, .7, 1.04, 'plain'); return p
JUNC = []
def kerbs():
    """every end of a kerb: into a post or wall of a way, or into a corner stone with a flush sill between the two"""
    wl = {n: curves(n)[:2] for n in W2}; own = {0: 'south', 1: 'west', 3: 'east', 4: 'up', 6: 'isle', 8: 'training', 9: 'training', 10: 'field', 11: 'field', 12: 'smith', 13: 'smith', 14: 'gate', 15: 'shore', 16: 'ferry', 17: 'ferry', 18: 'brs', 19: 'brs'}
    WOOD = {20: ((-216.5625, -98.6875), (.91355, .40674), 5.1), 21: ((-216.5625, -98.6875), (.91355, .40674), 5.1), 22: ((-230.6875, 44.84375), (.9703, -.24192), 6.2), 23: ((-230.6875, 44.84375), (.9703, -.24192), 6.2), 24: ((214, 106.5), (.06976, -.99756), 6.2), 25: ((214, 106.5), (.06976, -.99756), 6.2)}
    for n, (y, F) in P.QUAY.items():
        if n == 'fork': continue
        k = M('kerbs_' + n); ci = P.rim(n, 1.0); op = [P.is_open(x, z, n) or any(m != n and P.sd((x, z), q[1]) > -1.2 for m, q in P.QUAY.items()) for x, z, *_ in ci]; N = len(ci); st = next(i for i, o in enumerate(op) if o); runs = []; run = []
        for i in range(N + 1):
            j = (st + i) % N
            if i < N and not op[j]: run.append(j)
            elif run: runs.append(run); run = []
        T = rimlen(n)[1][-1]; runs = [r for r in runs if len(r) >= 3]; sl = [(onrim(n, ci[r[0]][:2]), onrim(n, ci[r[-1]][:2])) for r in runs]; fw = ((onrim(n, ci[1][:2]) - onrim(n, ci[0][:2])) % T) < T / 2; assert fw, n
        for a in range(len(runs)):                    # the gap between run a and the next one
            s0, s1 = sl[a][1], sl[(a + 1) % len(runs)][0]; L = (s1 - s0) % T; mid = [i for i, o in enumerate(P.OPEN) if o[3] == n and 0 <= (onrim(n, o[:2]) - s0) % T <= L]; mid.sort(key=lambda i: (onrim(n, P.OPEN[i][:2]) - s0) % T); cur = s0
            def reachwall(i, side):
                """rim length where the kerb meets the wall (or the side of the timber deck) of opening i"""
                b = []
                if i in own:
                    for X in wl[own[i]]:
                        for u, v in zip(X, X[1:]):
                            e0, e1 = P.sd(tuple(u), F), P.sd(tuple(v), F)
                            if (e0 - .9) * (e1 - .9) <= 0 and abs(e0 - e1) > 1e-9: b.append(onrim(n, tuple(u + (v - u) * (.9 - e0) / (e1 - e0))))
                    if len(b) < 2: b = [onrim(n, tuple(min((X[0], X[-1]), key=lambda q: math.dist(q, P.OPEN[i][:2])))) for X in wl[own[i]]]
                else:
                    c, l, w = WOOD[i]; X = np.array([-l[1], l[0]]); Z = np.array(l); q = [(np.array(c) + X * w * sg + Z * z) for sg in (-1, 1) for z in np.arange(-24, 24, .25)]
                    for sg in (0, 1): W_ = q[sg * 192:(sg + 1) * 192]; W_ = [v for v in W_ if math.dist(v, P.OPEN[i][:2]) < 16]; b.append(onrim(n, tuple(min(W_, key=lambda v: abs(P.sd(tuple(v), F) - .9)))))
                b.sort(key=lambda s: (s - s0) % T); return b[0] if side < 0 else b[-1]
            for i in mid:
                r = P.OPEN[i][2]; o = onrim(n, P.OPEN[i][:2]); m = P.OPEN[i][:2]
                if i in own or i in WOOD:
                    b0, b1 = reachwall(i, -1), reachwall(i, 1); g = (b0 - cur) % T; w = 'way ' + own[i] if i in own else 'timber bridge'
                    if g < T / 2: kerbrun(k, n, cur, b0)
                    if i in WOOD: endstone(k, n, b0 - .6, 1.5); endstone(k, n, b1 + .6, 1.5)
                    cur = b1; JUNC.append((n, w, m[0], m[1], y))
                elif i in (26, 27): cur = o + r if i == 27 else o; JUNC.append((n, 'big stair', m[0], m[1], y))
                else:
                    small = r < 2; h = r + (.1 if small else .45); a0, a1 = o - h, o + h
                    if (a0 - cur) % T < T / 2: kerbrun(k, n, cur, a0)
                    endstone(k, n, a0, 1.1 if small else 1.9); endstone(k, n, a1, 1.1 if small else 1.9); cur = a1
                    if not small:
                        m0 = 3; q = [rimat(n, a0 + (a1 - a0) * j / m0, .9)[0] for j in range(m0 + 1)]; bend = max(abs(P.segd(tuple(p), tuple(q[0]), tuple(q[-1]))[0]) for p in q)
                        if bend < .25: threshold(k, q[0], q[-1], y, 1.75, 1.0)
                        else:
                            for u, v in zip(q, q[1:]): threshold(k, u, v, y, 1.75, .02 if u is not q[0] and v is not q[-1] else .4, .07, 1)
                    JUNC.append((n, 'ladder' if small else 'pier' if i == 28 else 'water stair or jetty', m[0], m[1], y))
            if (s1 - cur) % T < T / 2 and not any(i in (26, 27) for i in mid): kerbrun(k, n, cur, s1)
    # terrace edge beside the big stair had no kerb at all
    k = M.all['kerbs_high']; o = onrim('high', (P.STAIR['x'], P.STAIR['z'])); e1, e2 = onrim('high', (-94.8, -110.9)), onrim('high', (-153.1, -183.1))
    for e in (e1, e2): T = rimlen('high')[1][-1]; sg = 1 if ((e - o) % T) < T / 2 else -1; kerbrun(k, 'high', o + sg * 8.75, e)
def landings():
    """stone sill and feet where the timber bridges come down on the paving"""
    k = M('landings')
    for nm, (px, pz), (lx, lz), z0, z1, w, pl in (('wood', (-216.5625, -98.6875), (.91355, .40674), -17.45, 21.45, 4.35, 0), ('roof', (-230.6875, 44.84375), (.9703, -.24192), -21.7, 15.7, 5.5, 1), ('roof', (214, 106.5), (.06976, -.99756), -14.95, 14.95, 5.5, 1)):
        Z, X = np.array([-lx, -lz]), np.array([-lz, lx]); at = lambda x, z: np.array([px, pz]) + X * x + Z * z
        for z, sg in ((z0, -1), (z1, 1)):
            threshold(k, at(-w - .9, z + sg * .8), at(w + .9, z + sg * .8), 6.0, 1.6, .02, .13); JUNC.append(('bridge', nm + ' landing', *at(0, z), 6.0))
            for x in (-w, w):
                p = at(x, z - sg * (.95 if pl else .1))
                if pl: cbox(k, 'stone', V(p[0], 6.55, p[1]), V(X[0], 0, X[1]), UP, V(Z[0], 0, Z[1]), (1.7, 1.5, 1.7), .16, .9, 1.02, 'lite')
                else: post(k, p, 6.0, tuple(Z), low=.3, corbel=False, col=False, h=3.2, w=1.5)
def bigstair():
    i = P.STAIR; k = M('bigstair'); g = Q.frame(i); y0, y1 = 6, P.TER; n = 20; v0, rn = -.6, 27.6; r, q = (y1 - y0) / n, rn / n; X = V(*g(1, 0, 0)) - V(*g(0, 0, 0)); Z = V(*g(0, 0, 1)) - V(*g(0, 0, 0))
    for a in range(n - 1):
        y = y1 - r * (a + 1); w = [R.uniform(.85, 1.15) for _ in range(5)]; f = 16.0 / sum(w); s = -8
        for c in w: c *= f; cbox(k, 'stone', V(*g(s + c / 2, y - .5, v0 + q * (a + .5) + .08)), X, UP, Z, (c - .05, 1.0, q + .2), .07, 1, R.uniform(.92, 1.08), 'lite'); s += c
    for sg in (-1, 1):
        pts = [g(sg * 8.75, y1 - r * n * t / 14, v0 + rn * t / 14) for t in range(15)]; ln = Line(pts, [tuple(X * sg)] * 15); wall(k, ln, .96, ln.L - .96); band(k, ln, 1, ln.L - 1)
        for a, b in zip(pts, pts[1:]): out = X * sg * HALF; f = [V(*a) + out - UP * .9, V(*b) + out - UP * .9, V(b[0], 5.9, b[2]) + out, V(a[0], 5.9, a[2]) + out]; ta, tb = [float(np.dot(V(*p), Z)) / 18 for p in (a, b)]; face(k, 'stone', f, X * sg, [(ta, f[0][1] / 18), (tb, f[1][1] / 18), (tb, 5.9 / 18), (ta, 5.9 / 18)], (1, 1, .75, .75))
        for p in (pts[0], pts[-1]): post(k, (p[0], p[2]), p[1], (Z[0], Z[2]), low=1.4, corbel=False, col=False)
    a, b = [g(s * 8.75, 0, -1.7) for s in (-1, 1)]; threshold(k, (a[0], a[2]), (b[0], b[2]), y1, 1.9); a, b = [g(s * 8.75, 0, v0 + rn) for s in (-1, 1)]; threshold(k, (a[0], a[2]), (b[0], b[2]), y0, 1.9)
    JUNC.append(('old', 'big stair foot', i['x'], i['z'], 6.0))
def jstep():
    """one stair for all 21 jetties: x sideways, z towards the water, y 0 = water, z 0 = quay edge"""
    k = M('jstep'); X, Z = V(1, 0, 0), V(0, 0, 1)
    for a in range(5):
        y = 6 - .98 * (a + 1); w = [R.uniform(.85, 1.15) for _ in range(3)]; f = 6.6 / sum(w); s = -3.3
        for c in w: c *= f; cbox(k, 'stone', V(s + c / 2, y - .55, -.3 + 1.6 * (a + .5) + .06), X, UP, Z, (c - .05, 1.1, 1.72), .08, 1, R.uniform(.92, 1.08), 'lite'); s += c
        for sg in (-1, 1):
            z0, z1 = -.3 + 1.6 * a, -.3 + 1.6 * (a + 1); f = [(sg * 3.32, -9, z0), (sg * 3.32, y - .06, z0), (sg * 3.32, y - .06, z1), (sg * 3.32, -9, z1)]; face(k, 'stone', f, X * sg, [(p[2] / 18, p[1] / 18) for p in f], (.5, .95, .95, .5))
    f = [(-3.32, -9, 7.7), (-3.32, 1.0, 7.7), (3.32, 1.0, 7.7), (3.32, -9, 7.7)]; face(k, 'stone', f, Z, [(p[0] / 18, p[1] / 18) for p in f], (.5, .9, .9, .5))
def ledge(k):
    pr = [(83.25, 18.3), (83.55, 18.3), (84.28, 18.04), (84.28, 17.5), (83.95, 17.35)]
    for i in range(8):
        t = math.radians(45 * i); f = V(math.cos(t), 0, math.sin(t)); u = V(-math.sin(t), 0, math.cos(t)); h = 84 * math.tan(math.pi / 8) - 2.4
        for a, b in (((-h, -14.7), (14.7, h)) if i % 2 == 0 else ((-h, h),)):
            n = max(1, round((b - a) / 3.4))
            for q in range(n):
                l, r = a + (b - a) * q / n + .02, a + (b - a) * (q + 1) / n - .02; u0, v0, g = clean(r - l, .8); c = R.uniform(.88, 1.0)
                for (d0, y0), (d1, y1) in zip(pr, pr[1:]): w = math.dist((d0, y0), (d1, y1)) / 2 * g; p = [f * d0 + u * l + UP * y0, f * d1 + u * l + UP * y1, f * d1 + u * r + UP * y1, f * d0 + u * r + UP * y0]; m = (l + r) / 2; face(k, 'stone', p, f * (y0 - y1 + .01) + UP * (d1 - d0), [(u0 + (l - m) * g, v0 + w), (u0 + (l - m) * g, v0 - w), (u0 + (r - m) * g, v0 - w), (u0 + (r - m) * g, v0 + w)], c)
def octflag():
    """paving of the hall base again, with the same size of slabs as everywhere else"""
    k = M('octbase'); a = 84 / math.cos(math.pi / 8); ledge(k); r = [1, .82, .58, .3]
    p = lambda i, t: (a * t * math.cos(math.radians(45 * i + 22.5)), 18, a * t * math.sin(math.radians(45 * i + 22.5))); sh = lambda q: .97 * (.88 + .24 * P.noise(q[0], q[2], .05))
    for i in range(8):
        for t0, t1 in zip(r, r[1:]):
            for u in range(6): e = lambda t, v: tuple(np.array(p(i, t)) * (1 - v) + np.array(p(i + 1, t)) * v); q = [e(t0, u / 6), e(t0, (u + 1) / 6), e(t1, (u + 1) / 6), e(t1, u / 6)]; face(k, 'flag', q, UP, [(v[0] / 16, v[2] / 16) for v in q], [sh(v) for v in q])
if __name__ == '__main__':
    os.makedirs(D + '/ledges', exist_ok=True); octflag(); fork(); [way(n) for n in W2]; kerbs(); landings(); bigstair(); jstep()
    names = sys.argv[1:]; tr = {n: sum(len(L) for m, L in k.m.items() if m[:3] not in ('col', 'bod')) for n, k in M.all.items()}; print('triangles', tr, sum(tr.values()), 'hulls', {n: sum(m[:3] in ('col', 'bod') for m in k.m) for n, k in M.all.items()})
    if names: [M.all.pop(n) for n in list(M.all) if n not in names]
    info = Q.glb(D + '/ledges/ways.glb'); json.dump(dict(pos=info, ends=ENDS, junctions=JUNC), open(D + '/ledges/info.json', 'w')); print('meshes', len(info), 'KB', os.path.getsize(D + '/ledges/ways.glb') // 1024)
