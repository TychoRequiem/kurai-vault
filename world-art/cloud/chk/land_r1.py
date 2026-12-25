"""Everything of Cloud that follows the plan: rock pillars and terraces, stairs, spirals, red bridges, paving, parapets, cliffs, sea of clouds.
python land.py -> exp/land.glb (+json) and exp/rock.glb (+json, copies). Village coordinates (x east, y up from the lake, z south). Material col = invisible convex body."""
import json, math, random, sys
import numpy as np
import q as Q, plan as P, stackrock as S
from q import M, T
pi = math.pi; R = random.Random(21); L0 = P.L0
def V(*a): return np.array(a, float)
ITEMS = json.load(open(P.D + '/plan.json'))['items']; FOOTC = [(i['y'], P.corners(i)) for i in ITEMS if i['m'] in P.FOOT]
def shade(x, z, y):
    d = min([9] + [max(0, -P.sd((x, z), c)) for h, c in FOOTC if abs(h - y) < 2 and abs(c[0][0] - x) < 70 and abs(c[0][1] - z) < 70]); return (.62 + .30 * P.smooth(d / 5)) * (.92 + .16 * P.noise(x, z, .05))
# where a rim must stay open: (x, z, y, half width)
OPEN = []
for n, w in P.WAYS.items():
    for p in (w['P'][0], w['P'][-1]): OPEN.append((p[0], p[2], p[1], w['w'] / 2 + 1.2))
OPEN += [(202, 70, 36, 6.5), (202, -62, 36, 6.5), (12, -221, 44, 11.5), (-257, -58, 28, 7.5)]
def pathlen(L): s = [0]; [s.append(s[-1] + math.dist(a, b)) for a, b in zip(L, L[1:])]; return s
def along(L, step):
    """points every step studs on a polyline, with direction"""
    s = pathlen(L); n = max(1, round(s[-1] / step)); o = []
    for i in range(n + 1):
        t = s[-1] * i / n; k = min(len(L) - 2, max(0, int(np.searchsorted(s, t, 'right')) - 1)); f = (t - s[k]) / max(1e-9, s[k + 1] - s[k]); a, b = np.array(L[k], float), np.array(L[k + 1], float); o.append((a + (b - a) * f, (b - a) / max(1e-9, np.linalg.norm(b - a))))
    return o
def sweep(k, mat, L, prof, closed=False, cap=True, c=None):
    """profile [(outwards, up)] along points [(x,y,z,nx,nz)]; n = outward direction"""
    N = len(L); s = 0; c = c or [1] * len(prof); t = T[mat]; pr = [0]; [pr.append(pr[-1] + math.dist(a, b)) for a, b in zip(prof, prof[1:])]; g = lambda i, j: (L[i][0] + L[i][3] * prof[j][0], L[i][1] + prof[j][1], L[i][2] + L[i][4] * prof[j][0])
    for i in range(N if closed else N - 1):
        i2 = (i + 1) % N; l = math.dist(L[i][:3], L[i2][:3])
        for j in range(len(prof) - 1): k.quad(mat, [g(i, j), g(i, j + 1), g(i2, j + 1), g(i2, j)], [(s / t, pr[j] / t), (s / t, pr[j + 1] / t), ((s + l) / t, pr[j + 1] / t), ((s + l) / t, pr[j] / t)], (c[j], c[j + 1], c[j + 1], c[j]))
        s += l
    if cap and not closed:
        for i, sg in ((0, 1), (N - 1, -1)):
            F = [g(i, j) for j in range(len(prof))]
            for a in range(1, len(F) - 1): k.tri(mat, (F[0], F[a], F[a + 1]) if sg > 0 else (F[0], F[a + 1], F[a]), ((0, 0), (.1, 0), (.1, .1)), .85)
def offs(P_, d):
    """mitred outward offset of a convex polygon (any order)"""
    A = P_ if P.area_(P_) > 0 else P_[::-1]; N = len(A); o = []
    for i in range(N):
        a, b, c = A[i - 1], A[i], A[(i + 1) % N]; e = lambda p, q: ((q[1] - p[1]) / math.dist(p, q), -(q[0] - p[0]) / math.dist(p, q)); u, v = e(a, b), e(b, c); m = (u[0] + v[0], u[1] + v[1]); l = math.hypot(*m) or 1; f = 1 / max(.5, math.sqrt(max(.01, (1 + u[0] * v[0] + u[1] * v[1]) / 2))); o.append((b[0] + m[0] / l * f * d, b[1] + m[1] / l * f * d, m[0] / l, m[1] / l))
    return o
P.area_ = lambda Q_: sum(Q_[i - 1][0] * Q_[i][1] - Q_[i][0] * Q_[i - 1][1] for i in range(len(Q_))) / 2
def resample(Q_, step, r=None, jit=.2):
    A = Q_ if P.area_(Q_) > 0 else Q_[::-1]; A = list(A); o = []
    for a, b in zip(A, A[1:] + A[:1]):
        n = max(1, round(math.dist(a, b) / step)); [o.append((a[0] + (b[0] - a[0]) * (i / n), a[1] + (b[1] - a[1]) * (i / n))) for i in range(n)]
    return o
MAT = dict(east='rockb', lord='rock', lordb='rock', west='rocko', isle='rock', crane='rockb', pine='rocko', moon='rock')
def mesa(name):
    m = P.MESA[name]; y = m['y']; k = M('mesa_' + name); r = random.Random(sum(map(ord, name))); mat = MAT[name]; tight = 'core' in m; base = m.get('foot', -16 if name == 'isle' else -4) - 4
    A = resample(m['P'], 6.5 if not tight else 5.5); N = len(A); B = offs(A, 0); nx = np.array([(b[2], b[3]) for b in B]); P0 = np.array(A)
    cre = np.array([r.uniform(-1, 1) for _ in range(N)]); clf = [i for i in range(N) if r.random() < .16]; cre[clf] = -2.4; lay = [y - 1.2]
    while lay[-1] > base + 7: lay.append(lay[-1] - r.uniform(7, 15))
    lay[-1] = base; O = np.zeros(N); rings = []; k_ = .35 if tight else 1.0
    for j, yy in enumerate(lay):
        jit = np.array([r.uniform(-.5, .5) for _ in range(N)]); d = O + cre * .55 * k_ + jit * .7 * k_ - .75 * k_ * (1 if not tight else 1.6); top = P0 + nx * (d - (.7 * k_ if j else 0))[:, None]; rings.append((yy + (np.array([r.uniform(-1.2, 1.2) for _ in range(N)]) if 0 < j < len(lay) - 1 else 0), P0 + nx * d[:, None], top))
        O = O + np.array([(r.uniform(.2, 1.9) if r.random() < .5 else .1) for _ in range(N)]) * k_ * (.9 if not tight else .16)
    s = pathlen([tuple(a) for a in A] + [tuple(A[0])]); t = T[mat]; cr = np.clip(1 + cre * .10, .62, 1.06); f = lambda yy: .60 + .40 * min(1, max(0, (yy - base - 2) / 14))
    for j in range(len(rings) - 1):
        y0, a, _ = rings[j]; y1, _, b = rings[j + 1]; y0 = np.broadcast_to(y0, N); y1 = np.broadcast_to(y1, N); ru = j * .37
        a2, y2 = a, y0
        for i in range(N):
            i2 = (i + 1) % N; q = [(b[i][0], y1[i], b[i][1]), (a[i][0], y0[i], a[i][1]), (a[i2][0], y0[i2], a[i2][1]), (b[i2][0], y1[i2], b[i2][1])]; k.quad(mat, q, [(s[i] / t + ru, q[0][1] / t), (s[i] / t + ru, q[1][1] / t), (s[i + 1] / t + ru, q[2][1] / t), (s[i + 1] / t + ru, q[3][1] / t)], (cr[i] * f(y1[i]) * .86, cr[i] * f(y0[i]), cr[i2] * f(y0[i2]), cr[i2] * f(y1[i2]) * .86))
            c = rings[j + 1][1]; q = [(c[i][0], y1[i], c[i][1]), (b[i][0], y1[i], b[i][1]), (b[i2][0], y1[i2], b[i2][1]), (c[i2][0], y1[i2], c[i2][1])]; k.quad(mat, q, None, (.95 * f(y1[i]), .6, .6, .95 * f(y1[i2])))
    # dressed rim: overhanging stone course and the walk along the edge
    w = m['rim']; E = [(b[0], y, b[1], b[2], b[3]) for b in B]; sweep(k, 'stone', E, [(-1.4, -1.5), (.45, -1.5), (.55, -1.3), (.55, .02), (.35, .16)], True, c=[.55, .6, .85, 1, 1]); sweep(k, 'stone', E, [(.35, .16), (-w, .16), (-w - .25, -.6)] if w > 4 else [(.35, .16), (-w, .16), (-w - .2, -.12), (-w - 5, -1.2)], True, c=[1, .95, .6] if w > 4 else [1, .95, .7, .75])
    if 'peakless' not in m: pass
    Q_ = [b[:2] for b in offs(m['P'], .1)]; k.hull([(p[0], h, p[1]) for p in Q_ for h in (base, y + .02)])
    if not tight: k.hull([(p[0], h, p[1]) for p in [b[:2] for b in offs(m['P'], 1.5)] for h in (base, base + (y - base) * .55)])
    parapet(k, name, y, offs(resample(m['P'], 2.2), -.55))
def is_open(x, z, y, m=0): return any(abs(o[2] - y) < 3 and math.hypot(o[0] - x, o[1] - z) < o[3] + 1.6 + m for o in OPEN)
def parapet(k, name, y, L):
    """low wall with pillars round every top, open where a way arrives or another top of the same height joins"""
    op = [is_open(p[0], p[1], y) or any(n != name and q['y'] >= y and P.sd(p[:2], q['P']) > -1.5 for n, q in P.MESA.items()) or P.edge(p[0], p[1]) < -14 for p in L]; st = next((i for i, o in enumerate(op) if o), None); N = len(L); run, runs = [], []
    if st is None: runs = [list(range(N)) + [0]]
    else:
        for a in range(N + 1):
            j = (st + a) % N
            if a < N and not op[j]: run.append(j)
            elif run: runs.append(run); run = []
    for run in runs:
        if len(run) < 2: continue
        X = [L[j] for j in run]; fence(k, [(p[0], y + .1, p[1], p[2], p[3]) for p in X])
def fence(k, E, mat='plaster'):
    """white wall with blue coping and stone pillars; E = (x, y, z, nx, nz)"""
    H = 2.7; keep = [E[0]]
    for a, b, c in zip(E, E[1:], E[2:]):
        u, v = (b[0] - a[0], b[1] - a[1], b[2] - a[2]), (c[0] - keep[-1][0], c[1] - keep[-1][1], c[2] - keep[-1][2]); w = (b[0] - keep[-1][0], b[1] - keep[-1][1], b[2] - keep[-1][2]); lv = math.sqrt(sum(q * q for q in v)) or 1; dd = math.sqrt(max(0, sum(q * q for q in w) - (sum(p * q for p, q in zip(v, w)) / lv) ** 2))
        if dd > .22 or math.dist(keep[-1][:3], c[:3]) > 14: keep.append(b)
    keep.append(E[-1]); sweep(k, mat, keep, [(.42, -.4), (.42, H), (-.42, H), (-.42, -.4)], c=[.7, 1, 1, .7]); sweep(k, 'blue', keep, [(.7, H), (.7, H + .35), (-.7, H + .35), (-.7, H), (.7, H)], c=[.8, 1, 1, .8, .7])
    s = pathlen([e[:3] for e in E]); m = max(1, round(s[-1] / 13))
    for i in range(m + 1):
        t = s[-1] * i / m; j = min(range(len(E)), key=lambda a: abs(s[a] - t)); x, y, z, nx, nz = E[j]; yaw = math.degrees(math.atan2(nx, nz)); k.box('stone', (x, y + 1.55, z), (1.7, 3.9, 1.7), yaw, .95); k.box('stone', (x, y + 3.62, z), (2.2, .4, 2.2), yaw)
    for a, b in zip(keep, keep[1:]):
        k.hull([(q[0] + q[3] * o, q[1] + h, q[2] + q[4] * o) for q in (a, b) for o in (-.6, .6) for h in (-.4, 4.4)])
def tread(k, a, b, n, w0, w1, y0, y1, mat='stone', c=1.0):
    """steps between two cross sections: a, b centre points, n = side direction per end; w0 inner, w1 outer offsets"""
    m = max(1, round(abs(y1 - y0) / .78)); at = lambda t, o: (a[0] + (b[0] - a[0]) * t + (n[0][0] + (n[1][0] - n[0][0]) * t) * o, a[2] + (b[2] - a[2]) * t + (n[0][1] + (n[1][1] - n[0][1]) * t) * o); W = abs(w1 - w0)
    for i in range(m):
        t0, t1 = i / m, (i + 1) / m; yy = y0 + (y1 - y0) * (i + (1 if y1 > y0 else 0)) / m; yl = y0 + (y1 - y0) * (i + (0 if y1 > y0 else 1)) / m; p = [at(t0, w0), at(t1, w0), at(t1, w1), at(t0, w1)]; cc = c * R.uniform(.9, 1.04); u = i * .31; d = math.dist(p[0], p[1])
        q = [(v[0], yy, v[1]) for v in p]; k.quad(mat, q if P.area_(p) < 0 else [q[0], q[3], q[2], q[1]], [(u, 0), (u + d / 14, 0), (u + d / 14, W / 14), (u, W / 14)] if P.area_(p) < 0 else [(u, 0), (u, W / 14), (u + d / 14, W / 14), (u + d / 14, 0)], cc)
        e = (p[0], p[3]) if y1 > y0 else (p[2], p[1]); f = [(e[0][0], yl, e[0][1]), (e[1][0], yl, e[1][1]), (e[1][0], yy, e[1][1]), (e[0][0], yy, e[0][1])]; k.quad(mat, f, None, cc * .72); k.quad(mat, f[::-1], None, cc * .72)
def side(a, b): d = (b[0] - a[0], b[2] - a[2]); l = math.hypot(*d) or 1; return (-d[1] / l, d[0] / l)
def stair(name, w):
    k = M('way_' + name); L = w['P']; W = w['w']; n = side(L[0], L[-1]); lo = L[0][1] - 5
    for a, b in zip(L, L[1:]):
        if abs(b[1] - a[1]) > .5: tread(k, a, b, (n, n), -W / 2, W / 2, a[1], b[1])
        else: q = [(p[0] + n[0] * o, p[1] + .04, p[2] + n[1] * o) for p, o in ((a, -W / 2), (b, -W / 2), (b, W / 2), (a, W / 2))]; q = q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0 else q[::-1]; k.quad('stone', q, None, .95)
        k.hull([(p[0] + n[0] * o, h, p[2] + n[1] * o) for p in (a, b) for o in (-W / 2 - .6, W / 2 + .6) for h in (lo, p[1])])
    for s in (-1, 1):                                # solid cheek walls with a coping, pillars at every landing
        o = s * (W / 2 + .75); E = [(p[0] + n[0] * o, p[1], p[2] + n[1] * o, n[0] * s, n[1] * s) for p in L]
        for a, b in zip(E, E[1:]):
            if max(a[1], b[1]) > P.L0 + .5 and not any(q['y'] >= max(a[1], b[1]) - .2 and P.sd(((a[0] + b[0]) / 2, (a[2] + b[2]) / 2), q['P']) > 0 for q in P.MESA.values()) or abs(a[1] - b[1]) > .5:
                for sg in (1, -1):
                    f = lambda p, h: (p[0] + p[3] * .75 * sg, h, p[2] + p[4] * .75 * sg); F = [f(a, lo), f(b, lo), f(b, b[1] + 2.6), f(a, a[1] + 2.6)]; nn = np.cross(np.subtract(F[1], F[0]), np.subtract(F[2], F[0])); F = F if nn[0] * a[3] * sg + nn[2] * a[4] * sg > 0 else F[::-1]; k.quad('stone', F, None, .92)
                sweep(k, 'blue', [a, b], [(1.05, 2.55), (1.05, 2.95), (-1.05, 2.95), (-1.05, 2.55), (1.05, 2.55)], c=[.8, 1, 1, .8, .7]); k.hull([(p[0] + p[3] * q, h, p[2] + p[4] * q) for p in (a, b) for q in (-.8, .8) for h in (p[1] - 1.5, p[1] + 4.4)])
                yw = math.degrees(math.atan2(a[3], a[4])); [(k.box('stone', (p[0], (lo + p[1] + 3.7) / 2, p[2]), (2.3, p[1] + 3.7 - lo, 2.3), yw, .97), k.box('stone', (p[0], p[1] + 3.9, p[2]), (2.9, .5, 2.9), yw)) for p in (a, b)]
    if 'land' in w:
        x0, z, x1, q = w['land']; y = L[-1][1]; x0 = L[-1][0] - W / 2 - 1.4; x1 = 206; c = ((x0 + x1) / 2, (z)); k.box('stone', (c[0], y - 1.0, z), (x1 - x0, 2.0, q), 0, 1); k.hbox((c[0], y - .97, z), (x1 - x0, 2.0, q))
        ar = 5; [k.box('stone', (x, (y - 2 + lo) / 2, z + s * (q / 2 - 1.2)), (2.4, y - 2 - lo, 2.4), 0, .85) for x in (x0 + 1.4, x0 + 13) for s in (-1, 1)]
        far = 1 if L[-1][2] > L[0][2] else -1; ze = z + far * (q / 2 - .6); fence(k, [(x0 + .8, y, z - far * 1.0, -1, 0), (x0 + .8, y, ze, -1, 0)]); fence(k, [(x0 + .8, y, ze, 0, far), (201.5, y, ze, 0, far)]); zi = z - far * (q / 2 - .6); fence(k, [(L[-1][0] + W / 2 + 1.2, y, zi, 0, -far), (201.5, y, zi, 0, -far)])
def redrail(k, E, h=3.7, posts=1, big=4, mat='red'):
    """lacquered railing along (x, y, z, nx, nz)"""
    for hh, t in ((h, .5), (h * .52, .26), (.55, .3)):
        for a, b in zip(E, E[1:]): k.beam(mat, (a[0], a[1] + hh, a[2]), (b[0], b[1] + hh, b[2]), t, t, 1.0 if hh == h else .85)
    for i, e in enumerate(E):
        b = i % big == 0 or i == len(E) - 1; t = .75 if b else .32; k.box(mat, (e[0], e[1] + (h + (.5 if b else -.1)) / 2 - .2, e[2]), (t, h + (.9 if b else .1), t), math.degrees(math.atan2(e[3], e[4])), .95)
        if b: k.box('gold', (e[0], e[1] + h + .55, e[2]), (.95, .32, .95), math.degrees(math.atan2(e[3], e[4])))
def spiral(name, w):
    k = M('way_' + name); c = w['c']; L = w['P']; W = w['w']; N = len(L); nd = [((p[0] - c[0]) / math.hypot(p[0] - c[0], p[2] - c[1]), (p[2] - c[1]) / math.hypot(p[0] - c[0], p[2] - c[1])) for p in L]; r = math.hypot(L[0][0] - c[0], L[0][2] - c[1]); wi = w['core'] - 1.6 - r; wo = W / 2
    at = lambda i, o, h: (L[i][0] + nd[i][0] * o, L[i][1] + h, L[i][2] + nd[i][1] * o); up = lambda q: q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0 else q[::-1]
    for i in range(N - 1):
        if abs(L[i + 1][1] - L[i][1]) > .2: tread(k, L[i], L[i + 1], (nd[i], nd[i + 1]), wi, wo, L[i][1], L[i + 1][1], 'stone')
        else: k.quad('stone', up([at(i, wi, .03), at(i + 1, wi, .03), at(i + 1, wo, .03), at(i, wo, .03)]), None, .95)
        q = up([at(i, wi, -1.7), at(i + 1, wi, -1.7), at(i + 1, wo, -1.7), at(i, wo, -1.7)])[::-1]; k.quad('timber', q, None, .55); F = [at(i, wo, -1.7), at(i + 1, wo, -1.7), at(i + 1, wo, .25), at(i, wo, .25)]; nn = np.cross(np.subtract(F[1], F[0]), np.subtract(F[2], F[0])); k.quad('stone', F if nn[0] * nd[i][0] + nn[2] * nd[i][1] > 0 else F[::-1], None, .85)
        if i % 2 == 0 and L[i][1] - L[0][1] > 7 or i == N - 2: a = at(i, w['core'] - r - .8, -9.5); b = at(i, wo - .8, -1.8); k.beam('timber', a, b, .8, .9, .8); k.beam('timber', at(i, w['core'] - r - .8, -2.0), at(i, wo - .2, -2.0), .8, .9, .8)
    for i, fl in ((0, 1), (N - 1, -1)): F = [at(i, wi, -1.7), at(i, wo, -1.7), at(i, wo, .05), at(i, wi, .05)]; k.quad('stone', F, None, .8); k.quad('stone', F[::-1], None, .8)
    step = 2
    for i in range(0, N - 1, step): J = range(i, min(N, i + step + 1)); k.hull([at(j, o, h) for j in J for o in (wi, wo) for h in (-1.6, .02)])
    E = [(*at(i, wo - .45, 0), *nd[i]) for i in range(N)]; a, b = 1 if name == 'moon' else 2, N
    e_ = 3 if name in ('peak',) else 0; E = E[a:b - e_] if e_ else E[a:]; redrail(k, E)
    for i in range(0, len(E) - 1, step): J = E[i:i + step + 1]; k.hull([(p[0] + p[3] * o, p[1] + h, p[2] + p[4] * o) for p in J for o in (-.35, .4) for h in (0, 4.6)])
def red(name, w):
    """long lacquered truss: planks, two side frames with braced posts, portals, splayed legs"""
    k = M('way_' + name); a, b = V(*w['P'][0]), V(*w['P'][-1]); W = w['w']; n = side(a, b); L = np.linalg.norm(b - a); m = max(3, round(L / 13)); at = lambda t, o, h: tuple(a + (b - a) * t + V(n[0] * o, h, n[1] * o)); H = 11.0
    np_ = int(L / 2.6)
    for i in range(np_): t0, t1 = i / np_, (i + .95) / np_; q = [at(t0, -W / 2, .05), at(t1, -W / 2, .05), at(t1, W / 2, .05), at(t0, W / 2, .05)]; q = q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0 else q[::-1]; o = R.random(); k.quad('trim', q, [(o, 0), (o, W / 8), (o + .3, W / 8), (o + .3, 0)] if q[0] == at(t0, -W / 2, .05) and False else None, R.uniform(.72, .98))
    q = [at(0, -W / 2, -.5), at(1, -W / 2, -.5), at(1, W / 2, -.5), at(0, W / 2, -.5)]; q = q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] < 0 else q[::-1]; k.quad('timber', q, None, .5); [k.beam('timber', at(t, -W / 2, -.3), at(t, W / 2, -.3), .5, .5, .8) for t in (.002, .998)]
    for s in (-1, 1):
        o = s * (W / 2 + .35); k.beam('red', at(0, o, -.35), at(1, o, -.35), 1.0, 1.5); k.beam('red', at(0, o, H), at(1, o, H), .95, 1.1); k.beam('red', at(0, o, 3.7), at(1, o, 3.7), .42, .42); k.beam('red', at(0, o, 2.0), at(1, o, 2.0), .26, .26, .85); k.box('gold', at(0, o, H), (1.3, 1.5, 1.3), math.degrees(math.atan2(n[0], n[1]))); k.box('gold', at(1, o, H), (1.3, 1.5, 1.3), math.degrees(math.atan2(n[0], n[1])))
        for i in range(m + 1):
            t = i / m; k.beam('red', at(t, o, -.9), at(t, o, H), 1.0, .9, .97, (n[0], 0, n[1]))
            for g in (-1, 1):
                if 0 <= t + g * .3 / m <= 1: k.beam('red', at(t, o, H - 3.4), at(t + g * 3.1 / L, o, H - .4), .6, .6, .9); k.beam('red', at(t, o, 2.6), at(t + g * 1.9 / L, o, .2), .5, .5, .9)
        k.hull([at(t, s * (W / 2 + .35) + q, h) for t in (0, 1) for q in (-.45, .45) for h in (-1, 4.8)])
    for i in range(0, m + 1, 2): t = i / m; k.beam('red', at(t, -W / 2 - .8, H + .5), at(t, W / 2 + .8, H + .5), .9, .8); k.beam('timber', at(t, -W / 2, -1.2), at(t, W / 2, -1.2), .8, .9, .7)
    k.hull([at(t, o, h) for t in (0, 1) for o in (-W / 2, W / 2) for h in (-1.0, .05)])
    for t in w.get('legs', []):
        c = at(t, 0, 0); g = P.ground(c[0], c[2]) - 5; d = c[1] - g; dirv = (b - a) / L
        for s in (-1, 1):
            for e in (-1, 1): p = at(t, s * (W / 2 + .2), -.8); q = (p[0] + n[0] * s * d * .06 + dirv[0] * e * d * .055, g, p[2] + n[1] * s * d * .06 + dirv[2] * e * d * .055); p2 = (p[0] + dirv[0] * e * 1.2, p[1], p[2] + dirv[2] * e * 1.2); k.beam('red', q, p2, 1.5, 1.5, .95); k.box('stone', (q[0], g + 4.6, q[2]), (4, 5, 4), 0, .85) if g > -12 else None; k.hull([(q[0] + i, h, q[2] + j) for i in (-.7, .7) for j in (-.7, .7) for h in (g,)] + [(p2[0] + i, p2[1], p2[2] + j) for i in (-.7, .7) for j in (-.7, .7)])
        lv = max(2, int(d // 24))
        for i in range(1, lv + 1):
            f = i / (lv + .4); y = -d * f; e = d * f * .06; e2 = 1.2 + d * f * .052 - .1; C = [at(t, s * (W / 2 + .2 + e), y) for s in (-1, 1)]; D_ = [(q[0] + dirv[0] * g_ * e2, q[1], q[2] + dirv[2] * g_ * e2) for q in C for g_ in (-1, 1)]
            for u, v in ((0, 1), (2, 3), (0, 2), (1, 3)): k.beam('red', D_[u], D_[v], .8, .8, .9)
def arch(name, w):
    k = M('way_' + name); L = P.spline([(p[0], p[2], p[1]) for p in w['P']], 3); L = [(p[0], p[2], p[1]) for p in L]; W = w['w']; N = len(L); n = [side(L[max(0, i - 1)], L[min(N - 1, i + 1)]) for i in range(N)]; at = lambda i, o, h: (L[i][0] + n[i][0] * o, L[i][1] + h, L[i][2] + n[i][1] * o)
    for i in range(N - 1):
        q = [at(i, -W / 2, .06), at(i + 1, -W / 2, .06), at(i + 1, W / 2, .06), at(i, W / 2, .06)]; up = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0; k.quad('trim', q if up else q[::-1], None, .85 + .1 * (i % 2)); b = [(p[0], p[1] - 1.1, p[2]) for p in q]; k.quad('timber', b[::-1] if up else b, None, .5)
        for s in (-1, 1): k.beam('red', at(i, s * W / 2, -.5), at(i + 1, s * W / 2, -.5), .9, 1.5, 1)
        k.hull([at(j, o, h) for j in (i, i + 1) for o in (-W / 2, W / 2) for h in (-1.2, .05)])
    for s in (-1, 1): E = [(*at(i, s * W / 2, 0), n[i][0] * s, n[i][1] * s) for i in range(N)]; redrail(k, E, 3.6, big=5); [k.hull([(p[0] + p[3] * o, p[1] + h, p[2] + p[4] * o) for p in E[i:i + 4] for o in (-.35, .35) for h in (0, 4.5)]) for i in range(0, N - 1, 3)]
    for i in (0, N - 1): e = 1 if i else -1; p = at(i, 0, 0); q = at(i - e * 2, 0, 0); k.box('stone', ((p[0] * .3 + q[0] * .7), L0 - 3.2, (p[2] * .3 + q[2] * .7)), (W + 3, 6.2, 4.5) if abs(n[i][0]) > .7 else (4.5, 6.2, W + 3), 0, .85)
    for i in (N // 3, N - 1 - N // 3):
        for s in (-1, 1): p = at(i, s * (W / 2 - .6), -1); k.beam('red', (p[0], -11, p[2]), p, 1.2, 1.2, .9)
def street(name, s):
    """paving that lies on the ground; one flat texture map, so pieces join without a seam"""
    L = s['S']; y = s['y'] + .2; W = s['w'] / 2; N = len(L); n = [side((L[max(0, i - 1)][0], 0, L[max(0, i - 1)][1]), (L[min(N - 1, i + 1)][0], 0, L[min(N - 1, i + 1)][1])) for i in range(N)]; part = 0; k = None; others = [(t['S'], t['w'] / 2) for m, t in STR.items() if m != name and t['y'] == s['y']]
    for i in range(N - 1):
        if i % 26 == 0: k = M(f'str_{name}{part}'); part += 1
        c = (L[i][0], L[i][1])
        if name == 'gate' and L[i][1] > 352: break
        if any(math.dist(c, d[0][:2]) < d[0][2] - 4 and math.dist(L[i + 1], d[0][:2]) < d[0][2] - 4 for d in P.DISC if d[1] == s['y']): continue
        O = [-1, -.55, 0, .55, 1]; at = lambda j, o, h=0: (L[j][0] + n[j][0] * W * o, y + h, L[j][1] + n[j][1] * W * o)
        for a, b in zip(O, O[1:]): q = [at(i, a), at(i, b), at(i + 1, b), at(i + 1, a)]; k.quad('flag', q, [(p[0] / 18, p[2] / 18) for p in q], [shade(p[0], p[2], s['y']) * (1.0 if abs(o) < .9 else .86) for p, o in zip(q, (a, b, b, a))])
        for sg in (-1, 1):
            m = at(i, sg * 1.04); m2 = at(i + 1, sg * 1.04)
            if any(P.dline(S_, *q) < w_ + .6 for S_, w_ in others for q in ((m[0], m[2]), (m2[0], m2[2]))) or any(math.dist(q, d[0][:2]) < d[0][2] + .8 for d in P.DISC if d[1] == s['y'] for q in ((m[0], m[2]), (m2[0], m2[2]))): continue
            sweep(k, 'stone', [(*at(j, sg), n[j][0] * sg, n[j][1] * sg) for j in (i, i + 1)], [(-.1, -.8), (-.1, .24), (.95, .24), (1.1, .05), (1.1, -.8)], cap=False, c=[.8, 1, 1, .9, .7])
STR = {n: s for n, s in P.STREET.items() if n in ('market', 'north', 'gate', 'top', 'topn', 'topc', 'scho', 'school', 'lms', 'lmn')}
def disc(name, x, z, r, y, ringm='stone'):
    k = M('disc_' + name); yy = y + .21; A = 40; Rr = [0, r * .3, r * .62, r - 1.2]; pt = lambda i, q: (x + q * math.cos(2 * pi * i / A), yy, z + q * math.sin(2 * pi * i / A)); S_ = [s for s in STR.values() if s['y'] == y]
    for a, b in zip(Rr, Rr[1:]):
        for i in range(A): q = [pt(i, a), pt(i + 1, a), pt(i + 1, b), pt(i, b)]; k.quad('flag', q, [(p[0] / 18, p[2] / 18) for p in q], [shade(p[0], p[2], y) for p in q]) if a else k.tri('flag', (q[0], q[2], q[3])[::1] if False else (q[0], q[1 + 1], q[3]), [(p[0] / 18, p[2] / 18) for p in (q[0], q[2], q[3])], [1, 1, 1])
    for q0, q1 in ((r * .62 - .9, r * .62 + .9), (r - 2.6, r)):        # stone rings, the outer one is the edge
        for i in range(A):
            m = pt(i + .5, r + 1); on = q1 == r and any(P.dline(s['S'], m[0], m[2]) < s['w'] / 2 for s in S_); h = .05; q = [pt(i, q0), pt(i + 1, q0), pt(i + 1, q1), pt(i, q1)]; q = [(p[0], p[1] + h, p[2]) for p in q]; k.quad('stone', q, [(i / 5, 0), ((i + 1) / 5, 0), ((i + 1) / 5, (q1 - q0) / 14), (i / 5, (q1 - q0) / 14)], .95)
            if q1 == r and not on: a, b = q[2], q[3]; k.quad('stone', [a, (a[0], a[1] - 1, a[2]), (b[0], b[1] - 1, b[2]), b][::-1], None, .8); k.quad('stone', [a, (a[0], a[1] - 1, a[2]), (b[0], b[1] - 1, b[2]), b], None, .8)
def peak():
    """the highest pillar: straight up beside the spiral, breaking into ledges above it"""
    k = M('peak'); r = random.Random(8); x, z = P.PEAK['c']; S.DIP = (0, 0); S.stack(k, r, x, z, 59.6, 59.6, 122, 0, y0=40, n=26, th=(12, 22), taper=.02, amp=.012, mat='rock', cl=4, step=.1, cap=False, mw=99); S.stack(k, r, x + 2, z - 3, 54, 52, 178, 10, y0=100, n=18, th=(12, 22), taper=.12, amp=.05, mat='rock', step=.3, mw=3); S.stack(k, r, x + 9, z - 9, 36, 34, 236, 30, y0=150, n=15, th=(12, 24), taper=.2, amp=.06, mat='rock', mw=3); S.stack(k, r, x - 15, z - 2, 18, 20, 204, 12, y0=150, n=12, th=(10, 18), taper=.18, amp=.06, mat='rock', mw=2.4)
    k.hull([(x + 29.4 * math.cos(a * pi / 12), h, z + 29.4 * math.sin(a * pi / 12)) for a in range(24) for h in (40, 124)]); k.hull([(x + 26 * math.cos(a * pi / 8), h, z + 25 * math.sin(a * pi / 8)) for a in range(16) for h in (120, 234)])
def gallery():
    """floor ring of the leader's gallery: the tower itself is a kit model with its foot at 44; this is only the landing between spiral and gallery"""
    k = M('landing'); w = P.WAYS['peak']; e = V(*w['P'][-1]); c = V(P.T0[0], P.GAL, P.T0[1]); d = c - e; L = np.linalg.norm(d); d /= L; g = c - d * 51.0; s = e - d * 2.0; n = (-d[2], d[0]); W = 9
    k.beam('stone', tuple(s + V(0, -.55, 0)), tuple(g + V(0, -.55, 0)), W, 1.3, 1.0); k.hull([tuple(p + V(n[0] * o, h, n[1] * o)) for p in (s, g) for o in (-W / 2, W / 2) for h in (-1.2, .08)])
    k.beam('timber', tuple(e + d * -4 + V(0, -14, 0)), tuple(g + V(0, -1.2, 0) - d * 1), 1.2, 1.4, .8)
def clouds():
    """sea of clouds: one low billowing sheet all round, dark hollows, bright crowns"""
    X = np.arange(-1140, 1141, 38.0); Z = np.arange(-890, 891, 35.6); g = np.meshgrid(X, Z, indexing='ij'); r = np.random.default_rng(4); jx, jz = r.uniform(-11, 11, g[0].shape), r.uniform(-11, 11, g[0].shape); jx[[0, -1]] = 0; jz[:, [0, -1]] = 0; gx, gz = g[0] + jx, g[1] + jz
    b = lambda f, o: np.abs(P.nz(gx + o, gz - o, f) * 2 - 1); h = 30 * (1 - b(.0085, 0)) + 15 * (1 - b(.02, 300)) + 26 * P.nz(gx, gz, .004); h = h - h.mean(); y = P.CLOUD + np.clip(h, -20, 26); e = P.edgev(gx, gz); y = np.where(e > -90, P.CLOUD - 14 - 10 * P.sm((e + 90) / 60), y); hid = e > -20; near = P.gapv(P.angv(gx, gz)) * P.sm((e + 200) / 120); y = y - 9 * near
    dy = np.gradient(y); c = np.clip(.86 + (y - P.CLOUD) / 26 * .14 - .10 * (np.abs(dy[0]) + np.abs(dy[1])) / 14, .62, 1.0); G = {}; nx = np.stack([-dy[0] / 38, np.ones_like(y), -dy[1] / 35.6], -1); nx /= np.linalg.norm(nx, axis=-1, keepdims=True)
    for a, (i0, i1) in enumerate(((0, 20), (20, 40), (40, 60))):
        for d_, (j0, j1) in enumerate(((0, 25), (25, 50))):
            k = M(f'cloudsea{a}{d_}')
            for i in range(i0, min(i1, len(X) - 1)):
                for j in range(j0, min(j1, len(Z) - 1)):
                    I = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
                    if all(hid[q] for q in I): continue
                    p = [(gx[q], y[q], gz[q]) for q in I]; u = [(v[0] / 200, v[2] / 200) for v in p]; cc = [float(c[q]) for q in I]
                    for t in ((0, 1, 2), (0, 2, 3)): k.m.setdefault('cloud', []).append((tuple(p[v] for v in t), tuple(u[v] for v in t), tuple(cc[v] for v in t), tuple(nx[I[t[0]]]), [tuple(nx[I[v]]) for v in t]))
def rocks():
    """copies: cliffs, far mountains, free pillars, boulders"""
    r = random.Random(5); DP = lambda a, b: setattr(S, 'DIP', (a, b))
    def cliff(n, sd, W, D_, h0, h1, mat):
        k = M(n); r = random.Random(sd); DP(r.choice((-1, 1)) * .02, .03); q = lambda **kw: dict(name=n, amp=.09, tone=r.uniform(.9, 1.04), lean=4, mat=mat, cl=4, step=.3, **kw); S.stack(k, r, 0, D_ * .2, W * 2.3, D_ * 1.5, h0 * .8, r.uniform(-3, 3), y0=-10, n=22, th=(16, 30), taper=.14, **q())
        for i in range(4): S.stack(k, r, W * (-.86 + .57 * i + r.uniform(-.1, .1)), -D_ * r.uniform(.42, .66), W * r.uniform(.44, .62), D_ * r.uniform(.6, .8), h0 * (.34, .7, .46, .6)[(i + sd) % 4] * r.uniform(.85, 1.15), r.uniform(-24, 24), y0=-10, n=13, th=(14, 26), taper=.16, **q())
        H = [h1, h1 * .68, h1 * .84, h1 * .56]; r.shuffle(H)
        for i in range(4): S.stack(k, r, W * (-.84 + .56 * i + r.uniform(-.10, .10)), D_ * r.uniform(.05, .4), W * r.uniform(.5, .7), D_ * r.uniform(.8, 1.05), H[i], r.uniform(-28, 28), y0=-10, n=13, th=(16, 32), taper=.2, **q())
    cliff('cliff_a', 21, 74, 40, 84, 150, 'rockb'); cliff('cliff_b', 22, 66, 38, 66, 104, 'rock'); cliff('cliff_c', 23, 80, 42, 104, 190, 'rock')
    for n, sd, R_, H, m, mat in (('mount_a', 31, 200, 330, 6, 'rock'), ('mount_b', 35, 150, 420, 5, 'rockb'), ('mount_c', 33, 230, 250, 7, 'rock')):
        k = M(n); r = random.Random(sd); DP(r.uniform(-.04, .04), 0)
        for i in range(m): a = r.uniform(0, 6.28); q = 0 if i == 0 else r.uniform(.4, .8); hh = H * (1 if i == 0 else r.uniform(.38, .8)); w = R_ * (.9 if i == 0 else r.uniform(.45, .75)); S.stack(k, r, math.cos(a) * q * R_, math.sin(a) * q * R_ * .7, w, w * r.uniform(.66, .9), hh, r.uniform(0, 90), y0=-40, n=14, th=(26, 48), taper=.26, tile=110, amp=.10, tone=r.uniform(.94, 1.04), mw=7, lean=18, mat=mat, cl=3)
    for n, sd, P_, mat in (('spire_a', 3, [(0, 0, 27, 24, 128, 12), (12, -9, 19, 18, 84, 38), (-13, 8, 17, 18, 50, -8)], 'rockb'), ('spire_b', 8, [(0, 0, 32, 28, 168, 8), (-17, -8, 22, 22, 112, 30), (15, 11, 20, 23, 66, -14)], 'rock'), ('spire_c', 13, [(0, 0, 18, 17, 82, 20), (-9, 6, 13, 13, 40, -10)], 'rocko')):
        k = M(n); r = random.Random(sd); DP(.02, .02)
        for x, z, w, d, h, yaw in P_: S.stack(k, r, x, z, w, d, h, yaw, y0=-16, th=(14, 26), taper=.16, name=n, amp=.08, lean=3, n=max(12, round((w + d) * 1.75 / 6)), mw=2, mat=mat, cl=4, step=.26)
        for i in range(4): a = 1.57 * i + r.uniform(0, 1); w = r.uniform(8, 13); d = P_[0][2] * .62; S.stack(k, r, math.cos(a) * d, math.sin(a) * d, w, w * .9, r.uniform(4, 15), r.uniform(0, 90), y0=-14, th=(5, 9), taper=.3, n=10, mat=mat, mw=2)
    for n, sd, w, h, m, mat in (('bould_a', 41, 8, 5.4, 3, 'rock'), ('bould_b', 42, 14, 9.8, 4, 'rockb'), ('bould_c', 43, 4.8, 2.8, 2, 'rock')):
        k = M(n); r = random.Random(sd); DP(.05, .03)
        for i in range(m): a = 2.4 * i + .7; q = w * (0 if i == 0 else .48); s = w * (1 if i == 0 else r.uniform(.5, .7)); hh = h * (1 if i == 0 else r.uniform(.36, .62)); S.stack(k, r, math.cos(a) * q, math.sin(a) * q * .8, s, s * r.uniform(.72, .92), hh, r.uniform(0, 90), y0=-h * .5, n=10, th=(hh * .4, hh * .6), taper=.28, tile=26, amp=.10, mw=1.2 if w > 9 else 99, mat=mat)
KINDS = dict(stair=stair, spiral=spiral, red=red, arch=arch)
def save(out):
    info = Q.glb(P.D + f'/exp/{out}.glb'); json.dump(dict(pos=info), open(P.D + f'/exp/{out}.json', 'w')); g = {}
    for n, v in info.items(): a, m = n.split('__'); e = g.setdefault(a, [0, 0, 0]); e[2 if m.startswith('col') else 1] += 0 if m.startswith('col') else v[6]; e[0 if m.startswith('col') else 2] += 1
    print(out, 'models', len(g), 'hulls', sum(e[0] for e in g.values()), 'meshes', sum(e[2] for e in g.values()), 'triangles', sum(e[1] for e in g.values()), 'KB', os.path.getsize(P.D + f'/exp/{out}.glb') // 1024); print(' '.join(f'{n}:{e[0]}/{e[1]}' for n, e in g.items()))
import os
if __name__ == '__main__':
    what = sys.argv[1:] or ['land', 'rock']
    if 'land' in what:
        [mesa(n) for n in P.MESA]; [KINDS[w['k']](n, w) for n, w in P.WAYS.items()]; [street(n, s) for n, s in STR.items()]
        for n, (c, y) in zip(('plaza', 'nsq', 'school', 'court', 'out'), P.DISC): disc(n, c[0], c[1], c[2], y)
        peak(); gallery(); clouds(); save('land'); M.all.clear()
    if 'rock' in what: rocks(); save('rock')
