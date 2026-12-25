"""Sand kit, tenth file (2026-12-23, photo round): sewn cloth for every sail and shade, cushions, coals, well water, straw dummy, shovels, rug stand, soft packs, angular rocks, great hall inside, way station.
heavy.ps1 blender sand10.py <log> prev|export <file> <names>.   Only the materials named in KEEP are written; the rest of a house stays as it is in Studio."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util, sand; _seat = sand.seat
import sand2, sand3, sand5, sand6, sand7, sand8, sand9
_sp_ = importlib.util.spec_from_file_location('sand_detail', os.path.dirname(os.path.abspath(__file__)) + '/detail.py'); detail = importlib.util.module_from_spec(_sp_); _sp_.loader.exec_module(detail)      # leaf has a detail.py too
from sand6 import *
from sand6 import mudwall, vjar
from sand5 import n3, cl
from sand import rr, loft, capf
slab = detail.slab
import bmesh
S_ = os.path.dirname(os.path.abspath(__file__)); NEWM = dict(awn='awn', kitm='kit', emb='kit', rugm='rug', wat='water'); TILE.update(awn=18, kitm=4, emb=4, rugm=9, wat=12, glow=8, iron=8, bronze=8, paper=8)
MAP = dict(cloth=0, linen=1, ochre=2, trim=3); rot = lambda x=0, y=0, z=0: Matrix.Rotation(math.radians(z), 3, 'Z') @ Matrix.Rotation(math.radians(y), 3, 'Y') @ Matrix.Rotation(math.radians(x), 3, 'X')
Q4 = dict(iron=(0, 0), burlap=(.5, 0), straw=(0, .5), ember=(.5, .5)); quv = lambda q, s, t: (Q4[q][0] + .5 * (.01 + .98 * (s % 1.0001)), Q4[q][1] + .5 * (.01 + .98 * (t % 1.0001)))
nz1 = lambda v: v.normalized() if v.length > 1e-9 else V((0, 0, 1))
face = lambda q, n: q if (q[1] - q[0]).cross(q[2] - q[0]).dot(V(n)) > 0 else q[::-1]

# ---------- cloth
def cord(k, pts, r, strip=0, col=.9, seg=5):
    """rolled hem in the colour of its own panel"""
    pts = [V(p) for p in pts]; R = []; x = None
    for i, p in enumerate(pts):
        t = nz1(pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]); x = x or (V((0, 0, 1)) if abs(t.z) < .8 else V((1, 0, 0))); x = nz1(x - t * x.dot(t)); y = t.cross(x); R.append([p + (x * math.cos(2 * pi * j / seg) + y * math.sin(2 * pi * j / seg)) * r for j in range(seg)])
    for i in range(len(pts) - 1):
        s = strip(i) if callable(strip) else strip; u = (s + .035) / 4
        for j in range(seg): J = (j + 1) % seg; k.poly('awn', [R[i][j], R[i][J], R[i + 1][J], R[i + 1][j]], [(u, i * .03), (u + .004, i * .03), (u + .004, i * .03 + .03), (u, i * .03 + .03)], col)
def cloth(k, G, panels, L, nv=12, sub=4, off=0, puff=.07, th=.1, hem=.1, low=.68):
    """sewn cloth over G(u, v): panels run along v, each a strip of the cloth texture, seams pulled in, hem all round"""
    n = len(panels) * sub; B = [[G(i / n, j / nv) for j in range(nv + 1)] for i in range(n + 1)]; NO = {}
    for i in range(n + 1):
        for j in range(nv + 1):
            q = nz1((B[min(n, i + 1)][j] - B[max(0, i - 1)][j]).cross(B[i][min(nv, j + 1)] - B[i][max(0, j - 1)])); NO[i, j] = q if q.z > -.02 else -q
    e = lambda i, j: min(1, 5 * min(i / n, 1 - i / n, j / nv, 1 - j / nv)); P = {(i, j): B[i][j] + NO[i, j] * puff * (math.sin(pi * (i % sub) / sub) - .35) * (.35 + .65 * e(i, j)) for i in range(n + 1) for j in range(nv + 1)}
    for i in range(n):
        p = panels[i // sub]; l0 = (i % sub) / sub; l1 = l0 + 1 / sub
        for j in range(nv):
            I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; uv = [((p + .008 + .984 * (l0 if a == i else l1)) / 4, b / nv * L / 18 + off) for a, b in I]; a = [P[q] + NO[q] * th / 2 for q in I]; b = [P[q] - NO[q] * th / 2 for q in I]; up = (a[1] - a[0]).cross(a[2] - a[0]).dot(NO[I[0]]) > 0; sh = [1 - .16 * (q[0] % sub == 0) for q in I]
            k.poly('awn', a if up else a[::-1], uv if up else uv[::-1], sh if up else sh[::-1]); k.poly('awn', b[::-1] if up else b, uv[::-1] if up else uv, low)
    if hem:
        E = [(i, 0) for i in range(n + 1)] + [(n, j) for j in range(1, nv + 1)] + [(i, nv) for i in range(n - 1, -1, -1)] + [(0, j) for j in range(nv - 1, -1, -1)]; cord(k, [P[q] for q in E], hem, lambda i: panels[min(len(panels) - 1, min(E[i][0], E[i + 1][0]) // sub)])
    return P
def quadG(P, sag, pull=.3, sd=0):
    """hung square: corners tight, edges curve in, folds run from the corners"""
    P = [V(p) for p in P]; ax, bx = nz1(P[1] - P[0]), nz1(P[3] - P[0]); W, L = (P[1] - P[0]).length, (P[3] - P[0]).length
    def G(u, v):
        eu, ev = 4 * u * (1 - u), 4 * v * (1 - v); p = P[0].lerp(P[1], u).lerp(P[3].lerp(P[2], u), v); p = p - ax * ((u - .5) * 2 * pull * ev) - bx * ((v - .5) * 2 * pull * eu) - UPZ * (sag * max(0, eu * ev) ** .8 + sag * .22 * (eu * (1 - ev) + ev * (1 - eu))); w = 0
        for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)): x, y = abs(u - a) * W, abs(v - b) * L; d = math.hypot(x, y); w += .10 * math.sin(math.atan2(y, x + 1e-6) * 11 + sd + a * 2 + b) * math.exp(-((d - 2.6) / 2.4) ** 2) * min(1, d)
        return p + UPZ * (w * min(1, 6 * min(eu, ev) + .15))
    return G
def panes(W, a, b, w=4.1): n = max(3, round(W / w)); n += (n % 2 == 0); return [(a, b)[i % 2] for i in range(n)]
PAL = dict(ochre=(2, 1), cloth=(0, 1), linen=(1, 0)); CUR = {}
def valance(k, G, pa, h=1.0, out=V((0, -.05, 0))):
    """scalloped front edge, one tongue per panel, hangs from v = 0"""
    N = len(pa)
    for i, p in enumerate(pa):
        S = 6; T = [G((i + a / S) / N, 0) for a in range(S + 1)]; q = [t + out - UPZ * h * (.55 + .45 * max(0, math.sin(pi * a / S)) ** .7) for a, t in enumerate(T)]; m = [t.lerp(b, .5) + V((0, -.07 * math.sin(pi * a / S), 0)) for a, (t, b) in enumerate(zip(T, q))]
        for a in range(S):
            for A, B, v0, v1 in ((T, m, 0, .5), (m, q, .5, 1)):
                f = [B[a], B[a + 1], A[a + 1], A[a]]; uv = [((p + .008 + .984 * x / S) / 4, -y * h / 18) for x, y in ((a, v1), (a + 1, v1), (a + 1, v0), (a, v0))]; k.poly('awn', f, uv, 1); k.poly('awn', [x + V((0, .05, 0)) for x in f[::-1]], uv[::-1], .7)
        cord(k, q, .055, p, .95, 4)
def newsail(k, P, mat='ochre', sag=1.4, n=6):
    P = [V(p) for p in P]; W, L = (P[1] - P[0]).length, (P[3] - P[0]).length; a, b = CUR.get('pal') or PAL[mat]; pa = panes(W, a, b); G = quadG(P, max(.55, sag), .32, W); cloth(k, G, pa, L, max(8, round(L / 1.1)), 4, W * .13)
    if CUR.get('valance'): valance(k, G, pa, CUR['valance'])
def newsheet(k, G, n, m, mat, th=.09, T=None):
    names = sorted({mat(i, j) for i in range(n) for j in range(m)}) if callable(mat) else [mat]; a, b = CUR.get('pal') or ((MAP[names[0]], MAP[names[1]]) if len(names) > 1 else PAL[names[0]]); W = sum((G(i + 1, 0) - G(i, 0)).length for i in range(n)); L = sum((G(n // 2, j + 1) - G(n // 2, j)).length for j in range(m)); pa = panes(W, a, b, CUR.get('w', 4.1))
    if m == 1: return valance(k, lambda u, v: G(0, 0).lerp(G(n, 0), u), pa, 1.0)
    cloth(k, lambda u, v: G(u * n, v * m), pa, L, max(8, round(L / 1.1)), 4, W * .13)
for M_ in (sand, sand2, sand5, sand6, sand7, sand8, sand9, detail):
    if hasattr(M_, 'sail'): M_.sail = newsail
    if hasattr(M_, 'sheet'): M_.sheet = newsheet
def with_(fn, **o):
    def f():
        CUR.clear(); CUR.update(o); r = fn(); CUR.clear(); return r
    return f
def cush(k, c, R, w, d, h, strip=0, v0=0.0, n=8):
    """stuffed cushion: pinched corners, piping, seam shade"""
    c = V(c); R = R if isinstance(R, Matrix) else rot(*R); N = n
    def P(i, j, s): x, y = 2 * i / N - 1, 2 * j / N - 1; t = (max(0, 1 - abs(x) ** 2.8) * max(0, 1 - abs(y) ** 2.8)) ** .5; return c + R @ V((x * (1 - .06 * (1 - y * y)) * w / 2, y * (1 - .06 * (1 - x * x)) * d / 2, s * h / 2 * t * (1 + .10 * n3(x * 2 + c.x, y * 2 + c.y, s))))
    for s in (1, -1):
        for i in range(N):
            for j in range(N):
                I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; p = [P(a, b, s) for a, b in I]; uv = [((strip + .01 + .98 * a / N) / 4, v0 + b / N * d / w * .25) for a, b in I]; cc = [(1 if s > 0 else .6) * (.72 + .28 * min(1, 3 * min(a, N - a, b, N - b) / N)) for a, b in I]; k.poly('awn', p if s > 0 else p[::-1], uv if s > 0 else uv[::-1], cc if s > 0 else cc[::-1])
    E = [(i, 0) for i in range(N + 1)] + [(N, j) for j in range(1, N + 1)] + [(i, N) for i in range(N - 1, -1, -1)] + [(0, j) for j in range(N - 1, -1, -1)]; cord(k, [P(a, b, 0) for a, b in E], .055, 3 if strip != 3 else 0, .8, 4)
def soft(k, mat, c, d, R=None, e=.55, wr=.05, seg=16, rows=9, col=1.0, sd=0, sag=0):
    """stuffed bag shape: rounded box with creases; true texture scale"""
    c = V(c); R = R or Matrix.Identity(3); h = V(d) / 2; T = TILE[mat]; pw = lambda v, q: math.copysign(abs(v) ** q, v)
    def P(i, j): a = 2 * pi * i / seg; b = -pi / 2 + pi * j / rows; cb = pw(math.cos(b), e); x, y, z = pw(math.cos(a), e) * cb, pw(math.sin(a), e) * cb, pw(math.sin(b), e); w = 1 + wr * (n3(x * 2.2 + sd, y * 2.2, z * 2.2) * 1.6 + math.sin(a * 5 + z * 3 + sd) * .5 * (1 - abs(z))); return c + R @ V((h.x * x * w, h.y * y * w, h.z * z * w - sag * h.z * (1 - x * x) * (z > 0) * z))
    per = 2 * (d[0] + d[1]) * .9
    for i in range(seg):
        for j in range(rows):
            I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; p = [P(*q) for q in I]; uv = [(per * a / seg / T, d[2] * 1.3 * b / rows / T) for a, b in I]; cc = [col * (.62 + .38 * min(1, b / rows * 2)) for a, b in I]
            if j == 0: p, uv, cc = p[1:], uv[1:], cc[1:]
            elif j == rows - 1: p, uv, cc = p[:3], uv[:3], cc[:3]
            k.poly(mat, p, uv, cc)
def bundle2(k, x, y, z, s=1.0, m='linen', a=0):
    """bed roll in a cloth: rolled ends, two rope turns that bite into it"""
    R = rot(0, 0, a); c = V((x, y, z + .82 * s)); L = 1.45 * s; T = TILE[m]; seg = 18; X = [-1, -.93, -.62, -.52, -.42, -.1, .1, .42, .52, .62, .93, 1]; rad = lambda t: s * (.70 if abs(t) > .99 else .80 if abs(t) > .9 else .70 if abs(abs(t) - .52) < .02 else .84 if abs(t) > .3 else .88)
    P = lambda t, i: c + R @ V((t * L, rad(t) * math.cos(2 * pi * i / seg) * 1.06, rad(t) * math.sin(2 * pi * i / seg) * .97 * (1 + .05 * math.sin(4 * pi * i / seg + t * 3))))
    for q in range(len(X) - 1):
        for i in range(seg): I = [(q, i), (q, i + 1), (q + 1, i + 1), (q + 1, i)]; p = [P(X[a], b) for a, b in I]; sh = [(.72 if abs(abs(X[a]) - .52) < .02 or abs(X[a]) > .99 else 1) * (.7 + .3 * (math.sin(2 * pi * b / seg) * .5 + .5)) for a, b in I]; k.poly(m, p, [(b / seg * 5.4 * s / T, X[a] * L / T) for a, b in I], sh)
    for e in (-1, 1):   # wound end
        for g in range(4):
            r0, r1 = .70 * s * (1 - g / 4), .70 * s * (1 - (g + 1) / 4); f = lambda r, a, o: c + R @ V((e * (L - o), r * math.cos(a) * 1.06, r * math.sin(a) * .97))
            for i in range(seg): a0, a1 = 2 * pi * i / seg, 2 * pi * (i + 1) / seg; q = face([f(r0, a0, .0), f(r0, a1, .0), f(r1 + .03, a1, .09 * s), f(r1 + .03, a0, .09 * s)], R @ V((e, 0, 0))); k.poly(m, q, [(p.y / T, p.z / T) for p in q], .55 + .1 * (g % 2) + .25 * (g == 0)); w = face([f(r1 + .03, a0, .09 * s), f(r1 + .03, a1, .09 * s), f(r1, a1, 0), f(r1, a0, 0)], R @ V((e * .3, math.cos(a0), math.sin(a0)))) if g < 3 else None; w and k.poly(m, w, [(p.y / T, p.z / T) for p in w], .45)
    for t in (-.52, .52):
        for o in (-.055, .055): k.tube('rope', [c + R @ V((t * L + o * s, .77 * s * 1.06 * math.cos(2 * pi * i / 14), .77 * s * math.sin(2 * pi * i / 14))) for i in range(15)], .065 * s, 5, 1, False, 1)
        k.tube('rope', [c + R @ V((t * L, .3 * s, .80 * s)), c + R @ V((t * L + .12 * s, 0, .95 * s)), c + R @ V((t * L, -.3 * s, .80 * s))], .06 * s, 5, 1, True, 1)
for M_ in (sand5, sand6, sand7, sand8): M_.bundle = bundle2

# ---------- small things
def blades(k, c, d, n, L, r, sd=0, spread=.5, w=.07):
    """bunch of straw: thin crossed blades out of c along d"""
    r_ = random.Random(sd); c, d = V(c), nz1(V(d)); x = nz1(d.cross(V((0, 0, 1)) if abs(d.z) < .9 else V((1, 0, 0)))); y = d.cross(x)
    for i in range(n):
        a = r_.uniform(0, 2 * pi); q = r * math.sqrt(r_.random()); o = x * math.cos(a) + y * math.sin(a); p = c + o * q; e = nz1(d + o * r_.uniform(0, spread) + V((0, 0, -.18 * r_.random()))); l = L * r_.uniform(.6, 1.1); s = nz1(e.cross(o + V((.01, .02, .03)))) * w; m = p + e * l * .55; t = p + e * l - V((0, 0, .1 * l)); u = r_.uniform(.05, .9); f = [p - s, p + s, m + s, m - s]; uv = [quv('straw', u, .1), quv('straw', u + .05, .1), quv('straw', u + .05, .55), quv('straw', u, .55)]; g = [m - s, m + s, t]; ug = [quv('straw', u, .55), quv('straw', u + .05, .55), quv('straw', u + .02, .95)]
        for P, U_ in ((f, uv), (g, ug)): k.poly('kitm', P, U_, .95); k.poly('kitm', P[::-1], U_[::-1], .8)
def lathe(k, q, prof, c, seg=18, cols=None, sd=0, wr=.05, ax=None, rep=1, el=1.0):
    """turned shape in one field of the kit texture, slightly uneven"""
    c = V(c); R = ax or Matrix.Identity(3); cols = cols or [1] * len(prof); ln = [0]
    for (a, b), (d, e) in zip(prof, prof[1:]): ln.append(ln[-1] + math.hypot(d - a, e - b))
    def P(i, j): a = 2 * pi * (i % seg) / seg; r, z = prof[j]; w = 1 + wr * (1.5 * n3(math.cos(a) * 1.3 + sd, math.sin(a) * 1.3, z * .9) + .4 * math.sin(a * 6 + z * 2 + sd)); return c + R @ V((r * w * math.cos(a), r * w * math.sin(a) * el, z))
    for j in range(len(prof) - 1):
        for i in range(seg):
            I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; p = [P(*g) for g in I]; uv = [quv(q, a / seg * rep, .02 + .96 * ln[b] / ln[-1]) for a, b in I]; cc = [cols[b] for _, b in I]
            if prof[j][0] < 1e-4: p, uv, cc = p[1:], uv[1:], cc[1:]
            elif prof[j + 1][0] < 1e-4: p, uv, cc = p[:3], uv[:3], cc[:3]
            k.poly('kitm', p, uv, cc)
def dummy():
    """practice figure: stuffed sacking on a post, stitched down the front, straw at neck, cuffs and hem, rope turns, red band"""
    k = Kit('dummy'); k.tube('timber', [V((0, 0, -1.2)), V((.03, 0, 3.4)), V((0, 0, 7.0))], [.36, .33, .26], 10, [.6, 1, 1], True, 1); k.tube('timber', [V((-2.75, .06, 4.86)), V((0, 0, 5.02)), V((2.75, -.04, 4.94))], [.2, .23, .19], 9, .95, True, 1)
    for a in (35, 125, 215, 305): t = math.radians(a); k.beam('timber', (1.7 * math.cos(t), 1.7 * math.sin(t), -.25), (.2 * math.cos(t), .2 * math.sin(t), 1.55), .26, .3, .05, .85)
    B = rot(0, 0, 90)   # texture seam (u = .5) to the front
    lathe(k, 'burlap', [(.42, 2.25), (.92, 2.32), (1.06, 2.75), (.99, 3.2), (.88, 3.52), (1.02, 3.95), (1.24, 4.5), (1.26, 4.95), (1.05, 5.35), (.62, 5.62), (.34, 5.72)], (0, 0, 0), 22, [.5, .7, .95, 1, .8, 1, 1, 1, 1, .85, .6], 3, .075, B, el=1)
    lathe(k, 'burlap', [(.30, 5.86), (.52, 5.92), (.80, 6.2), (.90, 6.62), (.86, 7.05), (.62, 7.42), (.26, 7.6), (.2, 7.68), (.36, 7.92), (.0, 7.86)], (0, 0, 0), 18, [.55, .75, 1, 1, 1, 1, .7, .7, 1, .8], 9, .06, B, el=.95)
    for s in (-1, 1): lathe(k, 'burlap', [(.50, 0), (.56, .25), (.47, .7), (.42, 1.1), (.46, 1.38), (.36, 1.42)], (s * .98, 0, 4.98), 12, [.7, .95, 1, .9, 1, .6], 5 + s, .08, rot(0, s * 91, 0)); blades(k, (s * 2.36, 0, 4.95), (s, 0, -.12), 26, .75, .3, 5 + s, .55); blades(k, (s * 1.0, 0, 5.3), (s * .7, 0, .5), 9, .5, .25, 8 + s)
    blades(k, (0, 0, 2.4), (0, 0, -1), 46, .95, .85, 1, .55); blades(k, (0, 0, 5.6), (0, 0, 1), 26, .42, .42, 2, 1.1); blades(k, (0, 0, 7.8), (0, 0, 1), 14, .5, .15, 3, .6)
    def turns(z, r, n, w=.075): k.tube('rope', [V(((r + .03) * math.cos(2 * pi * i / 20), (r + .03) * math.sin(2 * pi * i / 20), z + .15 * i / 20 + .02 * math.sin(i))) for i in range(20 * n + 1)], w, 5, 1, True, 1)
    turns(3.38, .97, 3); turns(5.70, .38, 2, .07); turns(7.58, .23, 2, .05); turns(2.36, .97, 1)
    for s in (-1, 1): k.tube('rope', [V((s * 2.25, .5 * math.cos(2 * pi * i / 14), 4.96 + .5 * math.sin(2 * pi * i / 14))) for i in range(15)], .07, 5, 1, False, 1)
    k.tube('rope', [V((-.95, -.90, 5.25)), V((-.3, -1.24, 4.6)), V((.45, -1.08, 3.95)), V((.75, -.68, 3.6))], .08, 5, 1, True, 1); k.tube('rope', [V((-.95, .90, 5.25)), V((0, 1.26, 4.5)), V((.75, .68, 3.6))], .08, 5, 1, True, 1)
    H = lambda i, z: V((1.02 * math.cos(2 * pi * i / 18) * (1 + .015 * math.sin(i * 2)), 1.01 * math.sin(2 * pi * i / 18), z + .05 * math.sin((i % 18) * 1.3)))   # red band round the head, knotted behind
    for i in range(18): q = [H(i, 6.62), H(i + 1, 6.62), H(i + 1, 6.98), H(i, 6.98)]; k.poly('awn', q, [(.06 + .12 * (i % 2 == 0), .2), (.06 + .12 * (i % 2 == 1), .2), (.06 + .12 * (i % 2 == 1), .23), (.06 + .12 * (i % 2 == 0), .23)], 1)
    for s in (-1, 1): p = [V((.05 * s, 1.03, 6.94)), V((.05 * s, 1.05, 6.62)), V((.45 * s, 1.19, 5.75)), V((.72 * s, 1.13, 5.85))]; uv = [(.07, .3), (.1, .3), (.1, .36), (.07, .36)]; k.poly('awn', p, uv, 1); k.poly('awn', p[::-1], uv[::-1], .8)
    k.cyl = []; k.bx = []; return k
def shovel(k, x):
    """forged blade: dished, rounded tip, foot treads, socket up the shaft"""
    a, b = V((x, -1.1, .4)), V((x + .1, .5, 7.2)); d = nz1(b - a); n = nz1(V((0, -1, 0)) - d * V((0, -1, 0)).dot(d)); s = d.cross(n); tip = a - d * 1.05; N, M = 6, 7
    def P(i, j, o): t = j / M; u = 2 * i / N - 1; w = .62 * (1 - .10 * t) * ((t / .32) ** .55 if t < .32 else 1); return tip + d * (1.75 * t) + s * (u * w) + n * (.17 * u * u - .16 * math.sin(pi * min(1, t * 1.1)) + .10 * t * t + o)
    for i in range(N):
        for j in range(M):
            I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            for o, sg in ((.03, 1), (-.03, -1)):
                f = [P(p, q, o) for p, q in I]; uv = [quv('iron', .1 + .8 * p / N, .02 + .9 * q / M) for p, q in I]
                if (f[1] - f[2]).cross(f[3] - f[2]).dot(n) * sg > 0: f, uv = f, uv
                else: f, uv = f[::-1], uv[::-1]
                k.poly('kitm', f[::-1], uv[::-1], 1 if sg > 0 else .85)
    for e in (-1, 1): lathe(k, 'iron', [(.0, 0), (.07, .0), (.07, .5), (0, .5)], P(3 + e * .6, M, 0), 6, None, 1, 0, Matrix((d, n * e, s * e)).transposed())
    lathe(k, 'iron', [(.17, -.25), (.24, .1), (.21, .9), (.17, 1.15)], tip + d * 1.65, 10, [1, 1, .9, 1], 1, 0, Matrix((s, n, d)).transposed() if s.cross(n).dot(d) > 0 else Matrix((n, s, d)).transposed())
def sandtools():
    """as before, with forged shovels and a real straw broom"""
    b0, r0 = Kit.box, Kit.ring; Kit.box = lambda s, mat, *a, **b: None if mat == 'iron' else b0(s, mat, *a, **b); Kit.ring = lambda s, mat, *a, **b: None if mat == 'linen' else r0(s, mat, *a, **b)
    try: k = sand2.sandtools()
    finally: Kit.box, Kit.ring = b0, r0
    [shovel(k, x) for x in (-3, .4)]; c, t = V((2.2, -1.05, .55)), V((2.3, -.75, 1.75)); d = nz1(t - c); x_ = nz1(V((0, 1, 0)).cross(d)); y_ = d.cross(x_); lathe(k, 'straw', [(.72, -.35), (.60, .2), (.34, .85), (.17, 1.35), (.2, 1.5)], c, 14, [.6, .9, 1, .8, 1], 2, .10, Matrix((x_, y_, d)).transposed(), rep=.9, el=.45); blades(k, c + d * .1, -d, 60, .75, .5, 9, .35, .05)
    for z, r in ((.55, .5), (.85, .37)): k.tube('rope', [c + d * z + x_ * r * math.cos(2 * pi * i / 12) + y_ * r * .48 * math.sin(2 * pi * i / 12) for i in range(13)], .05, 5, 1, False, 1)
    return k
def hangrug(k, x, y, z, w, h, uv0, uv1, s):
    """woven rug over a pole: thick, wavy, knotted fringe"""
    n, m = 8, 10; P = lambda a, b: V((x - w / 2 + w * a / n, y + s * (.06 + .16 * math.sin(a * 1.35 + x) * (b / m) ** 1.2), z - .05 * math.sin(pi * a / n) - h * b / m)); U_ = lambda a, b: (uv0[0] + (uv1[0] - uv0[0]) * a / n, uv1[1] - (uv1[1] - uv0[1]) * b / m); o = V((0, .05, 0))
    for a in range(n):
        for b in range(m): I = [(a, b + 1), (a + 1, b + 1), (a + 1, b), (a, b)]; q = [P(*i) for i in I]; uv = [U_(*i) for i in I]; k.poly('rugm', [p - o for p in q], uv, 1 if s < 0 else .72); k.poly('rugm', [p + o for p in q[::-1]], uv[::-1], .72 if s < 0 else 1)
    for a in range(16): p = P(n * (a + .5) / 16, m); q = [p + V((-.09, 0, 0)), p + V((-.03, s * .05, -.55)), p + V((.05, s * .05, -.5)), p + V((.09, 0, 0))]; uv = [(.545, .30), (.545, .29), (.55, .29), (.55, .30)]; k.poly('rugm', q, uv, 1); k.poly('rugm', q[::-1], uv, .8)
def rugroll(k, c, L, r, uv, a=0, seg=18):
    """rolled rug: spiral ends, cord round it"""
    R = rot(0, 0, a); c = V(c); X = [-1, -.98, -.5, .5, .98, 1]; (u0, v0), (u1, v1) = uv; rad = lambda t: r * (.94 if abs(t) == 1 else 1); T = 2.6; n = 30
    for q in range(5):
        for i in range(seg): I = [(q, i), (q, i + 1), (q + 1, i + 1), (q + 1, i)]; k.poly('rugm', [c + R @ V((X[a] * L / 2, rad(X[a]) * math.cos(2 * pi * b / seg), rad(X[a]) * math.sin(2 * pi * b / seg))) for a, b in I], [(u0 + (u1 - u0) * (X[a] * .5 + .5), v0 + (v1 - v0) * b / seg) for a, b in I], [.75 + .25 * math.sin(2 * pi * b / seg) for a, b in I])
    for e in (-1, 1):
        E = lambda rr_, an, o: c + R @ V((e * (L / 2 * .985 + o), rr_ * math.cos(an), rr_ * math.sin(an)))
        for i in range(seg): k.poly('rugm', face([E(0, 0, 0), E(.95 * r, 2 * pi * i / seg, 0), E(.95 * r, 2 * pi * (i + 1) / seg, 0)], R @ V((e, 0, 0))), [(.03, .2)] * 3, .55)
        k.tube('rope', [E(.95 * r * (1 - i / n) + .02, 2 * pi * T * i / n, .05) for i in range(n + 1)], .05, 4, .95, True, 1)
    for t in (-.28, .28): k.tube('rope', [c + R @ V((t * L, (r + .03) * math.cos(2 * pi * i / 14), (r + .03) * math.sin(2 * pi * i / 14))) for i in range(15)], .06, 5, 1, False, 1)
def rugrack():
    """rug seller's frame: three woven rugs over the pole, rolled ones on a low stand"""
    k = Kit('rugrack'); [k.beam('timber', (x, 0, -.8), (x * .98, 0, 8.6), .5, .5, .07) for x in (-8, 8)]; k.beam('timber', (-9, 0, 8.3), (9, 0, 8.3), .42, .42, .06); [k.beam('timber', (s * 7.9, 0, 5.9), (s * 5.9, 0, 8.2), .28, .28, .04) for s in (-1, 1)]
    for x, a, b, h in ((-5.1, (0, .05), (.5, .78), 6.6), (0, (.5, 0), (1, .5), 5.6), (5.1, (0, .43), (.5, 1.12), 6.2)): hangrug(k, x, -.27, 8.52, 4.4, h, a, b, -1); hangrug(k, x, .27, 8.52, 4.4, 2.5, (a[0], b[1] - .28), b, 1); k.poly('rugm', [V((x - 2.2, -.32, 8.52)), V((x + 2.2, -.32, 8.52)), V((x + 2.2, .32, 8.52)), V((x - 2.2, .32, 8.52))], [(a[0], b[1]), (b[0], b[1]), (b[0], b[1] - .03), (a[0], b[1] - .03)], 1)
    for x in (-5.0, -1.4): k.beam('timber', (x, -5.3, .42), (x, -1.7, .42), .32, .34, .05); [k.beam('timber', (x, y, -.9), (x, y, .45), .3, .3, .04, .8) for y in (-5.0, -2.0)]; [k.beam('timber', (x, y, .5), (x, y, 1.15), .2, .2, .03) for y in (-5.15, -1.85)]
    for x, y, z, r, a, uv in ((-3.2, -2.68, 1.27, .68, 0, ((0, 0), (.5, .5))), (-3.35, -4.1, 1.29, .70, 1.5, ((.5, .06), (1, .46))), (-3.1, -3.38, 2.44, .66, -2, ((0, .5), (.5, 1)))): rugroll(k, (x, y, z), 5.6, r, uv, a)
    k.cyl = []; k.bx = []; return k
def packs():
    """saddle load set down for the night: stuffed bags with flaps and straps, rolled bedding, water skins, rope"""
    k = Kit('packs'); random.seed(5)
    for x, a, m in ((-1.9, 8, 'cloth'), (1.9, -12, 'ochre')):
        R = rot(0, 0, a); c = V((x, 0, 1.0)); soft(k, m, c, (3.0, 1.9, 2.3), R, .5, .05, sd=x); soft(k, 'trim', c + R @ V((0, -.18, .62)), (3.08, 1.86, 1.2), R, .42, .02, col=.95, sd=x + 3)
        for u in (-.8, .8): k.tube('trim', [c + R @ V((u, -1.03 if q < 3 else -1.0 + (q - 3) * .5, (-.75, -.1, .55, 1.17, 1.28, 1.25, 1.1)[q])) for q in range(7)], .10, 4, .7, True, 1); k.box('bronze', c + R @ V((u, -1.16, .12)), (.36, .08, .4), R, .03)
    for z, y, m in ((.5, 1.75, 'linen'), (.5, 2.85, 'cloth'), (1.4, 2.3, 'ochre')): bundle2(k, 0, y, z - .52, .62, m, 2 * y)
    for x, y, s in ((4.2, -.4, 1), (4.9, 1.0, .85)): soft(k, 'trim', (x, y, .72 * s), (1.7 * s, 1.35 * s, 1.5 * s), None, .8, .08, 12, 8, 1, x); k.tube('trim', [V((x, y, 1.3 * s)), V((x + .12, y, 1.7 * s)), V((x + .3, y, 2.0 * s))], [.26 * s, .17 * s, .2 * s], 8, .9, True, 1); k.tube('rope', [V((x + .1 + .2 * s * math.cos(q * .6), y + .2 * s * math.sin(q * .6), 1.62 * s)) for q in range(12)], .05, 5, 1, False, 1)
    for i in range(3): k.tube('rope', [V((-4.4 + (.95 - .05 * i) * math.cos(2 * pi * j / 16), .3 + (.95 - .05 * i) * math.sin(2 * pi * j / 16), .13 + .23 * i)) for j in range(17)], .13, 6, .85 + .07 * i, False, 2)
    k.cyl = []; k.bx = []; return k
def seat2():
    """clay bench with three stuffed cushions (only the cloth is new)"""
    k = sand2.seat(); k.m.pop('cloth', 0); k.m.pop('ochre', 0); r_ = random.Random(6); [cush(k, (x, .85, 2.14), (0, 0, r_.uniform(-5, 5)), 3.1, 2.2, .72, s, x * .1) for x, s in ((-3.4, 0), (0, 2), (3.4, 3))]; [cush(k, (x, 1.95, 3.2), (68, 0, r_.uniform(-6, 6)), 2.4, 1.8, .75, s, x * .2) for x, s in ((-3.6, 1), (3.1, 0))]; return k
def winshade():
    """sewn shade over a window row; wall at y=0"""
    k = detail.winshade(); k.m.pop('cloth', 0); k.m.pop('linen', 0); w = 10.5; G = lambda u, v: V((-w / 2 + w * u, -4.02 + 3.92 * v, -1.92 + 1.95 * v - .34 * math.sin(pi * v) - .10 * math.sin(pi * u) * (1 - v))); pa = [0, 1, 0]; cloth(k, G, pa, 4.4, 7, 4, .2); valance(k, G, pa, .95); return k
def coalbed():
    """bed of coals, 3 x 1.4 x .9: broken lumps, two charred logs"""
    k = Kit('coalbed'); r_ = random.Random(3); n = 0
    def lump(c, s, sd):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); D = [nz1(V((r_.gauss(0, 1), r_.gauss(0, 1), r_.gauss(0, 1)))) for _ in range(9)]; o = sd * .37 % 1 * 6.3
        for v in bm.verts: q = v.co.normalized(); v.co = q * min([1.0] + [.72 / q.dot(d) for d in D if q.dot(d) > .72])
        bm.normal_update()
        for f in bm.faces: ax = max(range(3), key=lambda i: abs(f.normal[i])); a, b = [(1, 2), (0, 2), (0, 1)][ax]; k.poly('emb', [V(c) + V((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2])) for v in f.verts], [quv('ember', .5 + v.co[a] * .16 + .30 * math.cos(o), .5 + v.co[b] * .16 + .30 * math.sin(o)) for v in f.verts], [cl(.75, 1, .85 + .2 * v.co.z) for v in f.verts])
        bm.free()
    for z, xs, ys in ((.12, 6, 3), (.36, 5, 2), (.58, 3, 1)):
        for i in range(xs):
            for j in range(ys): n += 1; s = r_.uniform(.22, .33); lump(((i - (xs - 1) / 2) * .47 + r_.uniform(-.07, .07), (j - (ys - 1) / 2) * .42 + r_.uniform(-.06, .06), z), (s, s * r_.uniform(.8, 1.1), s * .8), n)
    for a, b, r in (((-1.0, -.35, .62), (.7, .3, .9), .13), ((1.05, -.25, .6), (-.2, .35, .95), .11)):
        a, b = V(a), V(b); d = nz1(b - a); x = nz1(d.cross(UPZ)); y = d.cross(x); f = lambda q, t: a.lerp(b, t) + (x * math.cos(2 * pi * q / 8) + y * math.sin(2 * pi * q / 8)) * r * (1 + .12 * math.sin((q % 8) * 5 + t * 9))
        for i in range(8):
            for t in (0, .25, .5, .75): k.poly('emb', face([f(i, t), f(i + 1, t), f(i + 1, t + .25), f(i, t + .25)], f(i + .5, t) - a.lerp(b, t)), [quv('ember', u, w) for u, w in ((.1 + i * .09, .1 + t * .8), (.19 + i * .09, .1 + t * .8), (.19 + i * .09, .3 + t * .8), (.1 + i * .09, .3 + t * .8))], .8)
    k.cyl = []; k.bx = []; return k
def waterdisc():
    k = Kit('waterdisc'); N = 40; P = lambda r, i: V((r * math.cos(2 * pi * i / N), r * math.sin(2 * pi * i / N), .02 * math.sin(r * 9) * (r < .98)))
    for r0, r1 in zip((0, .25, .5, .75), (.25, .5, .75, 1)):
        for i in range(N): q = [P(r0, i), P(r1, i), P(r1, i + 1), P(r0, i + 1)] if r0 else [P(0, 0), P(r1, i), P(r1, i + 1)]; k.poly('wat', [V((p.x * 5, p.y * 5, p.z)) for p in q], [(.5 + p.x * .485, .5 + p.y * .485) for p in q], 1)
    k.cyl = []; k.bx = []; return k
def watquad(k, x, y, z, w, d, n=8):
    for i in range(n): a, b = i / n, (i + 1) / n; X = lambda t: x - w / 2 + w * t; Z = lambda j: z + .012 * (j % 2); k.poly('wat', [V((X(a), y - d / 2, Z(i))), V((X(b), y - d / 2, Z(i + 1))), V((X(b), y + d / 2, Z(i + 1))), V((X(a), y + d / 2, Z(i)))], [(.08 + .84 * a, .40), (.08 + .84 * b, .40), (.08 + .84 * b, .57), (.08 + .84 * a, .57)], 1)
def waterrect(): k = Kit('waterrect'); watquad(k, 0, 0, 0, 10, 2); k.cyl = []; k.bx = []; return k
def gourd():
    """sand gourd: two bellies, cork, cord harness with a knot, woven label"""
    k = Kit('gourd'); pr = [(0, 0), (.55, 0), (.86, .16), (1.06, .5), (1.10, .86), (.98, 1.24), (.70, 1.54), (.50, 1.72), (.47, 1.84), (.56, 1.98), (.72, 2.22), (.74, 2.46), (.60, 2.72), (.34, 2.92), (.20, 3.02), (.18, 3.14), (.25, 3.2), (.25, 3.28), (.12, 3.3)]; k.ring('clayr', pr, 26, (0, 0), 1, [.5, .55, .75, .95, 1, 1, .95, .75, .72, .85, 1, 1, 1, 1, .85, .8, 1, 1, .7]); k.ring('timber', [(.15, 3.25), (.19, 3.5), (.16, 3.56), (0, 3.58)], 12, (0, 0), 1, [.8, 1, 1, 1])
    ri = lambda z: next(a + (b - a) * (z - y0) / (y1 - y0) for (a, y0), (b, y1) in zip(pr[1:], pr[2:]) if y0 <= z <= y1); C = lambda z, a, o=.05: V(((ri(z) + o) * math.cos(a), (ri(z) + o) * math.sin(a), z))
    k.tube('rope', [C(1.74 + .09 * i / 18, 2 * pi * i / 18, .06) for i in range(55)], .06, 5, 1, True, 1)
    for j in range(5): a = 2 * pi * j / 5 - .6; k.tube('rope', [C(z, a + .45 * math.sin((z - .1) * 1.6)) for z in (.12, .4, .7, 1.0, 1.3, 1.55, 1.74)], .045, 5, .95, True, 1)
    k.tube('rope', [C(.72, 2 * pi * i / 24, .07) for i in range(25)], .055, 5, 1, False, 1); k.tube('rope', [V((0, -.62, 1.8)), V((.10, -.95, 1.5)), V((.16, -1.15, 1.0)), V((.12, -1.18, .55))], .05, 5, 1, True, 1); k.tube('rope', [V((0, -.62, 1.8)), V((-.12, -.9, 1.45)), V((-.2, -1.12, .85))], .05, 5, 1, True, 1)
    P = lambda s, t: C(.42 + 1.0 * t, -pi / 2 + .75 + .42 * s, .02); [k.poly('rugm', [P(x / 4, y / 5) for x, y in I], [(.70 + .13 * x / 4, .60 + .30 * y / 5) for x, y in I], 1) for I in [((a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1)) for a in range(4) for b in range(5)]]
    k.cyl = []; k.bx = []; return k
def scarf():
    """long white scarf folded in a zigzag, one end with fringe hanging over the front, on a small wooden stand"""
    k = Kit('scarf'); T = TILE['linen']; k.box('timber', (0, .25, .09), (2.7, 1.7, .18), None, .05)
    def strip(path, w0, x=0.0):
        n = len(path); L = [0]; g = 8
        for a, b in zip(path, path[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        P = lambda i, j: V((x + (2 * j / g - 1) * w0 * (1 + .03 * math.sin(i * 1.1)), path[i][0], path[i][1] + .035 * math.sin(j * 2.2 + i * .7)))
        for i in range(n - 1):
            for j in range(g): I = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; q = [P(*a) for a in I]; uv = [(P(*a).x / T, L[a[0]] / T) for a in I]; k.poly('linen', q, uv, 1); k.poly('linen', q[::-1], uv[::-1], .86)
        return P, n, g
    r = .13; pth = [(.95, .3)]
    for lay in range(4):   # folds with round turns
        z = .30 + .27 * lay; d = -1 if lay % 2 == 0 else 1; pth += [(-d * .9 + d * 1.8 * t, z + .03 * math.sin(t * 6 + lay)) for t in (.08, .3, .5, .7, .92)] + ([(d * .9 + d * r * math.sin(a), z + r - r * math.cos(a)) for a in (.8, 1.57, 2.4)] if lay < 3 else [])
    strip(pth + [(.98, 1.12), (1.06, .9)], 1.0); P, n, g = strip([(.75, 1.20), (.2, 1.24), (-.4, 1.23), (-.78, 1.18), (-.98, 1.0), (-1.02, .7), (-1.0, .42)], .42, .25)
    for j in range(13): p = P(n - 1, 0).lerp(P(n - 1, g), j / 12); k.tube('linen', [p, p + V((.01, -.03, -.13)), p + V((.02 * math.sin(j), -.05, -.27))], [.028, .026, .012], 4, 1, False, 1)
    k.cyl = []; k.bx = []; return k
def crock(k, c, r, sd, fl=(1, 1, .8), sink=.3, T=22):
    """weathered block: flat broken faces, worn edges, level beds"""
    r_ = random.Random(sd); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4 if r > 2.6 else 3, radius=1); c = V(c); A = r_.uniform(0, pi); D = [(nz1(V((math.cos(A + q * pi / 2 + r_.uniform(-.28, .28)), math.sin(A + q * pi / 2 + r_.uniform(-.28, .28)), r_.uniform(-.12, .30)))), r_.uniform(.62, .80)) for q in range(4)] + [(nz1(V((r_.uniform(-.25, .25), r_.uniform(-.25, .25), 1))), r_.uniform(.55, .74))] + [(nz1(V((r_.gauss(0, 1), r_.gauss(0, 1), r_.uniform(.1, .9)))), r_.uniform(.76, .90)) for _ in range(5)]; beds = r_.uniform(2.2, 3.4); yaw = rot(r_.uniform(-7, 7), r_.uniform(-7, 7), 0)
    for v in bm.verts:
        q = v.co.normalized(); s = sum((d / q.dot(n)) ** -11 for n, d in D if q.dot(n) > .02); f = min(1.0, s ** (-1 / 11)) if s > 0 else 1.0; p = q * f; h = p.z * beds; e = h - math.floor(h); st = -.055 * math.exp(-((e - .5) / .13) ** 2) * (1 - abs(q.z)); o = .05 * n3(p.x * 2.4 + sd, p.y * 2.4, p.z * 2.4) + .03 * n3(p.x * 6, p.y * 6 + sd, p.z * 9); p = p * (1 + st + o); v.co = yaw @ V((p.x * fl[0], p.y * fl[1], p.z * fl[2])) * r
    lo = min(v.co.z for v in bm.verts); hi = max(v.co.z for v in bm.verts); bm.normal_update()
    for f in bm.faces:
        if f.calc_center_median().z < lo + (hi - lo) * sink * .5: continue
        n = f.normal; ax = max(range(3), key=lambda i: abs(n[i]) * (1.15 if i < 2 else 1)); a, b = [(1, 2), (0, 2), (0, 1)][ax]; k.poly('strata', [c + v.co - V((0, 0, lo + (hi - lo) * sink)) for v in f.verts], [(v.co[a] / T + sd * .17, v.co[b] / T + sd * .31) for v in f.verts], [cl(.6, 1.04, .70 + .36 * (v.co.z - lo) / (hi - lo) + (.06 if n.z > .7 else 0) - (.10 if n.z < -.1 else 0)) for v in f.verts])
    bm.free()
def scree(name, sd):
    """fallen blocks at the foot of a cliff: two big ones, middle ones leaning on them, chips"""
    k = Kit(name); r_ = random.Random(sd); P = [(-6.5, .4, 4.6), (5.4, -.6, 3.8), (-.6, 1.4, 2.7), (10.4, .8, 2.3), (-12.2, -.6, 2.2), (.6, -2.9, 1.8), (-3.4, -3.4, 1.3), (8.2, -3.8, 1.1), (13.6, -1.2, 1.0), (3.2, -4.6, .75), (-9.6, -4.2, .8), (-14.8, 1.8, 1.1)]
    if sd % 2: P = [(-x * .95, y, r * r_.uniform(.88, 1.08)) for x, y, r in P]
    for i, (x, y, r) in enumerate(P): crock(k, (x, y, 0), r, sd * 10 + i, (r_.uniform(1, 1.35), r_.uniform(.85, 1.05), r_.uniform(.72, .98)), r_.uniform(.16, .30))
    k.cyl = []; k.bx = []; return k
def rock_s():
    k = Kit('rock_s'); crock(k, (0, 0, 0), 5.2, 57, (1.12, .95, .86), .22); crock(k, (4.6, -2.2, 0), 1.9, 58, (1.1, 1, .8), .25); crock(k, (-3.6, -3.7, 0), 1.2, 59, (1, 1.1, .8), .2); k.cyl = []; k.bx = []; return k
def basin(): k = sand.basin(); k.m.pop('pane'); k.ring('adobe', [(5.9, 2.75), (5.72, 1.2), (5.3, .1)], 36, (0, 0), None, [.75, .42, .3]); return k

# ---------- tarps between the roofs
def tarp(i):
    """market shade: long sewn panels in the village colours, tied with rope to rings and posts"""
    s = {**sand3.AN['tarp'][i], 'name': 'tarp' + 'abcd'[i], 'seed': i + 11, 'patches': []}; pa = ([0, 2, 0], [1, 0, 1], [0, 1, 0], [1, 2, 1])[i]; k = sand3.tarp(s); [k.m.pop(m, 0) for m in ('cloth', 'linen', 'ochre')]; C = [sand3.wb(q['c'], s['o']) for q in s['cs']]; ax, bx = nz1(C[2] - C[0]), nz1(C[1] - C[0]); sag = s['sag']; L = (C[2] - C[0]).length; flat = lambda u, v: C[0].lerp(C[1], u).lerp(C[2].lerp(C[3], u), v); q = quadG([C[0], C[1], C[3], C[2]], 0, 0, i); ph = random.Random(s['seed']).uniform(0, 6)
    def G(u, v):
        eu, ev = 4 * v * (1 - v), 4 * u * (1 - u); w = .09 * math.sin(v * 22 + ph + math.sin(u * 5)) * ev + .06 * math.sin(v * 7 + u * 9 + ph) * eu; return flat(u, v) - bx * ((u - .5) * 1.1 * eu) - ax * ((v - .5) * .9 * ev) + UPZ * (w * min(1, 4 * min(u, 1 - u) + 4 * min(v, 1 - v)) - sag * (.45 * eu + .55 * eu * ev + .22 * ev) + (q(u, v) - flat(u, v)).z)
    cloth(k, G, pa, L, 24, 5, i * .3, .10, .11, .12); return k

# ---------- caravan rest and way station
def flatrug(k, c, w, d, a, uv, th=.10):
    """rug on the ground, long side along x, edges a little uneven, fringe on the short ends"""
    c = V(c); R = rot(0, 0, a); (u0, v0), (u1, v1) = uv; turn = (u1 - u0) == .5 and (v1 - v0) > .5; n, m = 10, 6; P = lambda i, j: c + R @ V((w * (i / n - .5) + .06 * math.sin(j * 1.9), d * (j / m - .5) + .07 * math.sin(i * 1.4), th * (.4 + .3 * n3(i * .5 + c.x, j * .5, 0)))); U_ = (lambda i, j: (u0 + (u1 - u0) * j / m, v0 + (v1 - v0) * i / n)) if turn else (lambda i, j: (u0 + (u1 - u0) * i / n, v0 + (v1 - v0) * j / m))
    for i in range(n):
        for j in range(m): I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; k.poly('rugm', [P(*q) for q in I], [U_(*q) for q in I], 1)
    E = [(i, 0) for i in range(n + 1)] + [(n, j) for j in range(1, m + 1)] + [(i, m) for i in range(n - 1, -1, -1)] + [(0, j) for j in range(m - 1, -1, -1)]
    for a_, b_ in zip(E, E[1:]): p, q = P(*a_), P(*b_); k.poly('rugm', [p - UPZ * .16, q - UPZ * .16, q, p], [(.03, .2)] * 4, .6)
    for e in (0, n):
        for j in range(18): p = P(e, m * (j + .5) / 18); s = R @ V((-1 if e == 0 else 1, 0, 0)); t = R @ V((0, .07, 0)); k.poly('rugm', face([p + t, p - t, p - t * .6 + s * .42 - UPZ * .05, p + t * .6 + s * .42 - UPZ * .05], (0, 0, 1)), [(.545, .30), (.545, .29), (.55, .29), (.55, .30)], .95)
def roofcloth(k, w, y0, L, z, drop, pa, off): G = lambda u, v: V((-w / 2 + w * u, y0 + L * v, z - drop * v - .72 * abs(math.sin(pi * 3 * cl(0, 1, (u - .032) / .936))) * max(0, math.sin(pi * v)) ** .7)); cloth(k, G, pa, L, 12, 4, off); valance(k, G, pa, 1.05)
def rest():
    """caravan resting place: worn clay walls, striped roof cloth, bench with stuffed cushions, rugs, jars, loads"""
    k = Kit('rest'); random.seed(12); mudwall(k, (-13, 7), (13, 7), 7.2, 1.9, .5, 4); mudwall(k, (-13, 7), (-13, -3.5), 5.6, 1.9, .9, 9); mudwall(k, (13, 7), (13, .5), 5.0, 1.9, 1.1, 14)
    for x in (-10.5, -3.5, 3.5, 10.5): k.ring('adobe', [(.9, -.6), (.8, .6), (.45, 1.0)], 10, (x, -5.5), None, [.6, .95, .9]); k.beam('timber', (x, -5.5, -.4), (x, -5.5, 9.4), .5, .5, .07); k.beam('timber', (x, 6.2, 6.0), (x, 6.2, 8.3), .45, .45, .06); k.beam('timber', (x, 6.6, 8.15), (x, -6.2, 9.35), .34, .34, .05)
    k.beam('timber', (-11.4, -5.5, 9.25), (11.4, -5.5, 9.25), .4, .4, .06); k.beam('timber', (-11.4, 6.2, 8.1), (11.4, 6.2, 8.1), .4, .4, .06); roofcloth(k, 22.4, -6.6, 13.2, 9.72, 1.22, [0, 1, 0, 1, 0, 1, 0], 0)
    k.box('adobe', (0, 5.0, .75), (21, 2.4, 1.9), None, .25); r_ = random.Random(5)
    for x, m, b in ((-8.4, 0, 1), (-5.3, 2, 0), (-1.6, 3, 2), (1.5, 0, 3), (5.6, 2, 1), (8.6, 0, 2)): cush(k, (x, 4.75, 2.02), (0, 0, r_.uniform(-6, 6)), 2.7, 2.2, .72, m, x * .07); cush(k, (x + r_.uniform(-.25, .25), 5.62, 3.0), (66, 0, r_.uniform(-7, 7)), 2.3, 1.9, .8, b, x * .11)
    for x, y, w, d, a, uv in ((-5.6, .2, 7.2, 5.0, 3, ((.5, 0), (1, .5))), (4.0, .4, 8.4, 4.2, -5, ((0, 0), (.5, 1)))): flatrug(k, (x, y, .2), w, d, a, uv)
    sand6.table(k, -5.6, .2, 3.6, 2.2, 3, 1.4, .24, False); [cush(k, (-5.6 + u, .2 + v, .5), (0, 0, a), 2.0, 1.8, .55, m, u) for u, v, a, m in ((-.4, 2.1, 6, 0), (.3, -2.1, -5, 3), (2.9, .1, 88, 2))]; k.ring('clayr', [(.25, 1.75), (.42, 2.0), (.30, 2.4), (.16, 2.55), (.2, 2.65), (0, 2.62)], 12, (-6.3, .3), 1); [k.ring('clayo', [(.12, 1.75), (.2, 1.98), (.15, 1.96), (0, 1.8)], 10, q, 1) for q in ((-5.2, -.2), (-4.7, .5))]
    vjar(k, 10.4, 3.4, 0, 1.15, 'clayr'); vjar(k, 11.0, 1.4, 0, .85, 'adobe'); vjar(k, -11.2, -1.6, 0, 1.0, 'clayo'); bundle2(k, 8.6, -1.6, 0, 1.1, 'linen', 20); bundle2(k, 9.3, -.2, 1.55, .85, 'cloth', -30); sand7.crate(k, 10.6, -3.3, 0, 2.4, 12); k.cyl = []; k.bx = []; return k
def waystation():
    """watering place on the road: clay back wall, striped roof on four posts, stone trough fed by a jar, hitching rail, bench. Front = -y, 26 x 13"""
    k = Kit('waystation'); random.seed(33); mudwall(k, (-12.5, 5.2), (12.5, 5.2), 6.8, 1.8, .6, 7); mudwall(k, (-12.5, 5.2), (-12.5, -1.2), 5.0, 1.7, 1.0, 12)
    for x in (-11.4, -3.8, 3.8, 11.4): k.ring('strata', [(1.0, -.7), (.95, .5), (.5, .85)], 12, (x, -5.4), None, [.6, .95, .9]); k.beam('timber', (x, -5.4, -.6), (x, -5.4, 9.5), .52, .52, .07); k.beam('timber', (x, 4.9, 5.6), (x, 4.9, 8.5), .46, .46, .06); k.beam('timber', (x, 5.5, 8.3), (x, -6.2, 9.55), .34, .36, .05); k.beam('timber', (x, -5.4, 7.6), (x, -3.6, 9.2), .24, .24, .04)
    k.beam('timber', (-12.3, -5.4, 9.4), (12.3, -5.4, 9.4), .42, .42, .06); k.beam('timber', (-12.3, 4.9, 8.3), (12.3, 4.9, 8.3), .42, .42, .06); roofcloth(k, 24.4, -6.5, 12.2, 9.92, 1.25, [2, 1, 2, 1, 2, 1, 2], .4)
    c = (4.6, -.6); r_ = random.Random(2)   # stone trough
    for s in (-1, 1):
        for i in range(5): k.box('strata', (c[0] - 4.8 + 2.4 * i + r_.uniform(-.05, .05), c[1] + s * 1.35, .85), (2.36, .72, 2.5), (r_.uniform(-1, 1), r_.uniform(-1, 1), r_.uniform(-1, 1)), .16, r_.uniform(.82, 1))
        k.box('strata', (c[0] + s * 5.85, c[1], .85), (.75, 3.4, 2.6), None, .18, .92)
    k.box('strata', (c[0], c[1], .3), (11, 2.2, 1.2), None, 0, .45); watquad(k, c[0], c[1], 1.62, 11, 2.1); k.box('strata', (8.9, 3.3, 1.7), (3.2, 2.4, 4.4), None, .3, .95); vjar(k, 8.9, 3.3, 3.9, 1.05, 'clayr'); k.tube('timber', [V((8.9, 2.3, 4.0)), V((8.9, .6, 3.0)), V((8.9, .1, 2.8))], [.26, .24, .22], 8, .9, True, 1)
    k.box('adobe', (-6.4, 3.3, .7), (9.6, 2.4, 2.0), None, .28); [cush(k, (x, 3.05, 1.98), (0, 0, a), 2.7, 2.1, .7, m, x * .1) for x, a, m in ((-9.2, 4, 0), (-6.3, -5, 3), (-3.5, 3, 2))]; [cush(k, (x, 3.95, 2.9), (66, 0, a), 2.2, 1.8, .75, m, x * .13) for x, a, m in ((-9.0, 5, 1), (-3.4, -6, 0))]; flatrug(k, (-6.6, -1.4, .2), 8.2, 4.1, 2, ((0, 0), (.5, 1)))
    for x in (13.8, 18.0, 22.2): k.tube('timber', [V((x, -3.2, -1.2)), V((x + .1, -3.2, 4.0))], [.30, .25], 9, 1, True, 1); k.tube('rope', [V((x + .05 + .27 * math.cos(t * .9), -3.2 + .30 * math.sin(t * .9), 3.12 + .035 * t)) for t in range(16)], .06, 5, 1, True, 1)
    k.tube('timber', [V((13.0, -3.2, 3.35)), V((18.0, -3.28, 3.22)), V((23.0, -3.2, 3.4))], .21, 8, 1, True, 1); k.tube('rope', [V((19.8, -3.4, 3.45)), V((19.85, -3.55, 2.6)), V((20.0, -3.6, 1.6)), V((20.3, -3.5, 1.0)), V((20.45, -3.35, 1.7)), V((20.3, -3.3, 3.45))], .07, 5, 1, True, 1)
    bundle2(k, 16.4, .4, 0, 1.1, 'cloth', 15); bundle2(k, 19.4, 1.0, 0, 1.0, 'linen', -20); bundle2(k, 18.0, .8, 1.5, .9, 'ochre', 40); sand7.crate(k, 14.6, 3.4, 0, 2.6, 9); sand7.sack(k, 17.4, 3.7, 0, 1.0); vjar(k, -10.4, -2.6, 0, 1.15, 'clayo'); vjar(k, -9.0, -3.9, 0, .8, 'adobe'); vjar(k, 1.0, 3.9, 0, 1.2, 'clayr'); lamp(k, Fr((-3.8, -5.75, 8.2), (0, -1, 0)), .3); k.cyl = []; k.bx = []; return k

# ---------- great hall inside
def plamp(k, x, y, z, s=1.0, zt=None):
    """ribbed paper lantern, bottom at z"""
    n = 7; pr = []; f = lambda t: (.46 + .54 * math.sin(pi * (.10 + .80 * t)) ** .8) * .92
    for i in range(n): t0, t1 = i / n, (i + .5) / n; pr += [(f(t0) * .955 * s, z + (.12 + 2.0 * t0) * s), (f(t1) * s, z + (.12 + 2.0 * t1) * s)]
    pr += [(.44 * s, z + 2.12 * s)]; k.ring('paper', pr, 18, (x, y), 1, [.80 + .2 * (i % 2) for i in range(len(pr))])
    for q, r in ((-.05, .50), (2.06, .48)): k.ring('timber', [(0, z + q * s), (r * s, z + q * s), ((r + .04) * s, z + (q + .08) * s), (r * s, z + (q + .18) * s), (0, z + (q + .19) * s)], 14, (x, y), 1, [.5, .6, .7, .7, .6])
    if zt: k.beam('iron', (x, y, z + 2.2 * s), (x, y, zt), .08, .08, 0)
def walllamp(k, f): k.box('iron', f(0, .06, 0), (.45, .12, 1.2), f.R, .04); k.tube('iron', [f(0, .1, -.4), f(0, .8, -.25), f(0, 1.25, .25), f(0, 1.35, .45)], .07, 6); c = f(0, 1.35, 0); plamp(k, c.x, c.y, c.z - 2.35, .95, c.z + .45)
def longbanner(k, f, w, h, strips, sd=0):
    """tall hall banner: sewn strips, weighted pointed foot, cords and tassels; hangs on the frame f"""
    k.tube('timber', [f(-w / 2 - .55, .5, .1), f(w / 2 + .55, .5, .1)], .17, 8, 1, True, 1); [k.disc('bronze', f(s * (w / 2 + .62), .5, .1), f.d, .26, .16, 12) for s in (-1, 1)]; [k.beam('iron', f(s * w * .36, -.5, .1), f(s * w * .36, .55, .1), .12, .12, 0) for s in (-1, 1)]; G = lambda u, v: f(-w / 2 + w * u, .5 + .13 * math.sin(u * 9 + v * 3 + sd) * v, -h * v - 1.5 * (1 - abs(2 * u - 1)) * v ** 6); sub = 4; nv = 12; n = len(strips) * sub
    for i in range(n):
        p = strips[i // sub]
        for j in range(nv):
            I = [(i, j + 1), (i + 1, j + 1), (i + 1, j), (i, j)]; q = [G(a / n, b / nv) for a, b in I]; uv = [((p + .008 + .984 * (a - i // sub * sub) / sub) / 4, -b / nv * h / 18 + sd * .21) for a, b in I]; ok = (q[1] - q[0]).cross(q[2] - q[0]).dot(f.n) > 0; F, B = (1, .7) if ok else (.7, 1); s = f.n * (.04 if ok else -.04); k.poly('awn', [x + s for x in q], uv, F); k.poly('awn', [x - s for x in q[::-1]], uv[::-1], B)
    cord(k, [G(i / n, 1) for i in range(n + 1)], .09, 2, 1)
    for u in (0, .5, 1): g = G(u, 1); k.tube('rope', [g, g - UPZ * .4], .05, 5, 1, True, 1); k.ring('rope', [(.05, g.z - 1.2), (.17, g.z - 1.15), (.12, g.z - .6), (.05, g.z - .4)], 8, (g.x, g.y), 1, [.7, .9, 1, 1])
def councilseat(k, a, r, st):
    """low seat of the council: curved timber back, plank base, stuffed cushion"""
    g = math.radians(a); F = Fr(V((r * math.cos(g), r * math.sin(g), .28)), (-math.cos(g), -math.sin(g), 0)); R = F.R; k.box('timber', F(0, 0, .30), (2.9, 2.5, .28), R, .08); [k.box('timber', F(x, y, .02), (.36, .36, .5), R, .05, .8) for x in (-1.15, 1.15) for y in (-.9, .9)]
    B = lambda t, z, o: F((1.42 + o) * math.sin(t), -.35 - (1.05 + o) * math.cos(t), z); n = 10; h = lambda t: 2.35 - .75 * (abs(t) / 1.25) ** 2.2
    for i in range(n):
        t0, t1 = -1.25 + 2.5 * i / n, -1.25 + 2.5 * (i + 1) / n
        for o, s in ((.0, 1), (.18, -1)): q = [B(t0, .42, o), B(t1, .42, o), B(t1, h(t1), o), B(t0, h(t0), o)]; w = V(F(0, 0, 0)) - (q[0] + q[1]) / 2; w.z = 0; fq(k, 'timber', q, w * s, [.7, .7, 1, 1])
        fq(k, 'timber', [B(t0, h(t0), 0), B(t1, h(t1), 0), B(t1, h(t1), .18), B(t0, h(t0), .18)], (0, 0, 1), 1)
    for s in (-1, 1): fq(k, 'timber', [B(s * 1.25, .42, 0), B(s * 1.25, .42, .18), B(s * 1.25, 1.6, .18), B(s * 1.25, 1.6, 0)], F.n, .8)
    cush(k, F(0, .1, .72), R, 2.55, 2.25, .72, st, a * .013)
def jar2(k, x, y, s, m):
    """large hall jar: shoulder bands, two small ears, wooden lid"""
    k.ring(m, [(.62 * s, .2), (.95 * s, .5 * s), (1.28 * s, 1.3 * s), (1.40 * s, 2.1 * s), (1.36 * s, 2.5 * s), (1.12 * s, 3.1 * s), (.74 * s, 3.5 * s), (.60 * s, 3.7 * s), (.62 * s, 3.95 * s), (.80 * s, 4.12 * s), (.78 * s, 4.24 * s), (.56 * s, 4.2 * s)], 28, (x, y), 1, [.5, .75, .95, 1, 1, 1, .85, .75, .9, 1, 1, .6]); [k.ring('trim', [(r * s, z * s), ((r + .05) * s, (z + .03) * s), ((r + .04) * s, (z + .16) * s), (r2 * s, (z + .19) * s)], 28, (x, y), 1, [.8, 1, 1, .8]) for r, z, r2 in ((1.37, 2.3, 1.36), (1.21, 2.82, 1.10))]; k.ring('timber', [(0, 4.18 * s), (.66 * s, 4.18 * s), (.68 * s, 4.32 * s), (.15 * s, 4.36 * s), (.17 * s, 4.6 * s), (0, 4.64 * s)], 16, (x, y), 1, [.6, .7, 1, .9, 1, 1])
    for q in (0, pi): c = V((x + 1.0 * s * math.cos(q + x), y + 1.0 * s * math.sin(q + x), 3.05 * s)); o = V((math.cos(q + x), math.sin(q + x), 0)); k.tube(m, [c - o * .05 * s, c + o * .42 * s + UPZ * .12 * s, c + o * .40 * s + UPZ * .48 * s, c - o * .28 * s + UPZ * .55 * s], .11 * s, 6, .95, False, 1)
def hallin():
    """great hall: map of sand in the middle with the council round it, leader's seat on a round dais under three banners, scribes, scrolls, wall map"""
    I = Kit('hallin'); n = 12; random.seed(41); C_ = lambda a: (math.cos(a), math.sin(a))
    for i in range(n):
        a = 2 * pi * (i + .5) / n; x, y = 29 * math.cos(a), 29 * math.sin(a); I.ring('adobe', [(2.3, 0), (2.25, 1.0), (2.0, 1.7), (1.55, 2.2), (1.48, 7), (1.5, 11.5), (1.75, 13.6), (2.4, 16), (3.4, 19)], 24, (x, y), None, [.6, .9, .95, .9, .95, .85, .7, .55, .4]); I.ring('trim', [(1.5, 2.6), (1.8, 2.65), (1.8, 3.5), (1.5, 3.55)], 24, (x, y), None, [.7, 1, 1, .8]); I.ring('trim', [(1.5, 11.2), (1.72, 11.25), (1.76, 11.7), (1.55, 11.75)], 24, (x, y), None, [.7, 1, 1, .8]); b = 2 * pi * (i + 1.5) / n; I.beam('timber', (x, y, 17.4), (29 * math.cos(b), 29 * math.sin(b), 17.4), 1.1, 1.3, .12, .6); I.beam('timber', (x, y, 18.0), (0, 0, 18.4), .9, 1.0, .1, .5)
        if i not in (2, 3): f = Fr(V((x, y, 9.5)), (-math.cos(a), -math.sin(a), 0)); f.p = f.p + f.n * 1.45; walllamp(I, f)
    I.ring('trim', [(12.7, .2), (12.75, .5), (12.4, .6), (12.4, 1.6), (12.75, 1.7), (12.75, 1.98), (11.0, 2.02), (10.95, 1.0)], 56, (0, 0), None, [.6, .8, .7, 1, .9, 1, 1, .5])
    # sand map: dunes as ridges, canyon ring, houses, pennants
    H = lambda x, y: 1.35 + .85 * max(0, n3(x * .20 + 4, y * .32, 1)) + .08 * math.sin(x * 1.5 + 2.2 * n3(x * .3, y * .3, 5)) + .95 * math.exp(-((math.hypot(x * .95 + 1.0, y + .2) - 4.6) / .55) ** 2) * (abs(math.atan2(y, x)) >= .24); m_ = 44; G = lambda i, r: V((10.95 * r / 12 * math.cos(2 * pi * i / m_), 10.95 * r / 12 * math.sin(2 * pi * i / m_), 0))
    for i in range(m_):
        for r in range(12): q = [G(i, r), G(i, r + 1), G(i + 1, r + 1)] + ([G(i + 1, r)] if r else []); q = [V((p.x, p.y, H(p.x, p.y) if p.length < 10.8 else 1.4)) for p in q]; I.poly('dune', q, [(p.x / 14, p.y / 14) for p in q], [cl(.62, 1.05, .72 + .34 * (p.z - 1.3)) for p in q])
    for x, y, s in ((-1.2, 0, 1.2), (.7, .9, .62), (-2.6, 1.3, .55), (-.2, -1.8, .6), (-2.7, -1.4, .66), (1.2, -.9, .5), (-1.4, 2.4, .5), (7.4, 3.4, .5), (6.9, -5.2, .45)): z = H(x, y) - .1; I.ring('adobe', [(.52 * s, z), (.50 * s, z + .55 * s), (.42 * s, z + .62 * s), (.40 * s, z + 1.1 * s), (.26 * s, z + 1.32 * s), (0, z + 1.42 * s)], 14, (x, y), 1, [.7, 1, .85, 1, 1, 1])
    for x, y, m in ((6.8, 2.2, 0), (-7.6, 4.0, 2), (2.0, -7.0, 0), (-4.4, -7.6, 2), (8.6, -3.6, 1), (3.0, 7.4, 3)):
        z = H(x, y) - .1; I.tube('timber', [(x, y, z), (x, y, z + 2.1)], .055, 6); P = lambda a, b: V((x + 1.15 * a, y + .10 * math.sin(a * 5), z + 2.05 - .72 * (b * (1 - a) + .5 * a)))
        for a in range(4): q = [P(a / 4, 1), P((a + 1) / 4, 1), P((a + 1) / 4, 0), P(a / 4, 0)]; uv = [((m + .4) / 4, .1), ((m + .45) / 4, .1), ((m + .45) / 4, .13), ((m + .4) / 4, .13)]; I.poly('awn', q, uv, 1); I.poly('awn', q[::-1], uv[::-1], .9)
    # round dais with two steps, leader's seat
    for r, z0, z1 in ((14.2, .2, .95), (12.0, .9, 1.7)): I.ring('adobe', [(r + .06, z0), (r, z1 - .16), (r - .18, z1), (0, z1 + .01)], 44, (0, 37), None, [.6, .95, 1, .97], pi + .13, 2 * pi - .13); I.ring('trim', [(r + .01, z1 - .46), (r + .10, z1 - .42), (r + .10, z1 - .24), (r + .01, z1 - .2)], 44, (0, 37), None, [.8, 1, 1, .8], pi + .13, 2 * pi - .13)
    c = (0, 32.4); z = 1.7
    def rb(m, w, d, r, z0, z1, cx, cy, col=1, tp=.12): o = rr(w, d, r, 4, 3); loft(I, m, o, [(.0, z0), (0, z1 - tp), (-tp * .4, z1 - tp * .3), (-tp, z1)], (cx, cy), [.6 * col, col, col, col]); capf(I, m, o, -tp, z1, (cx, cy), col)
    rb('adobe', 7.6, 5.2, 1.4, z, z + .55, *c); rb('adobe', 6.4, 4.2, 1.1, z + .5, z + 1.9, *c); [rb('adobe', 1.35, 3.9, .6, z + 1.8, z + 3.25, s * 2.55, 32.3) for s in (-1, 1)]; [rb('trim', 1.55, 4.1, .7, z + 3.2, z + 3.52, s * 2.55, 32.3, 1, .10) for s in (-1, 1)]
    A = [(-3.3, 0), (-3.3, 2.0), (-3.3, 4.0), (-3.55, 5.6), (-3.75, 6.7), (-3.2, 7.9), (-2.1, 8.7), (-1.1, 9.0), (0, 9.7)]; A += [(-x, q) for x, q in A[-2::-1]]; cc = (0, 4.4)   # shell-shaped back
    for s_, y, m, d in ((1, 34.3, 'adobe', 1.3), (.80, 34.14, 'trim', .3), (.70, 34.04, 'adobe', .3)):
        F_ = lambda p, o=0: V((p[0], y + o, z + 1.0 + p[1])); P = [(x * s_, cc[1] + (q - cc[1]) * s_) for x, q in A]
        for a, b in zip(P, P[1:] + P[:1]): t = face([F_(cc), F_(a), F_(b)], (0, -1, 0)); I.poly(m, t, [(p.x / TILE[m], p.z / TILE[m]) for p in t], .97); fq(I, m, [F_(a), F_(b), F_(b, d), F_(a, d)], (a[0] + b[0], 0, a[1] + b[1] - 2 * cc[1]), .8)
        if s_ == 1: [I.poly(m, face([F_(cc, d), F_(a, d), F_(b, d)], (0, 1, 0)), [(0, 0), (.2, 0), (.2, .2)], .7) for a, b in zip(P, P[1:])]
    cush(I, (0, 32.0, z + 2.2), (0, 0, 0), 3.7, 3.3, .95, 0); cush(I, (0, 33.55, z + 3.9), (74, 0, 0), 3.4, 2.7, .9, 2, .3); flatrug(I, (0, 27.6, z + .12), 6.6, 4.8, 0, ((.5, 0), (1, .5)))
    for s in (-1, 1):   # standing lamps on the dais
        x, y = s * 6.4, 33.2; I.ring('timber', [(1.0, z), (.95, z + .3), (.3, z + .5)], 14, (x, y), 1, [.7, 1, 1]); I.tube('timber', [V((x, y, z + .3)), V((x, y, z + 7.2))], .16, 8, 1, True, 1); I.tube('timber', [V((x, y, z + 7.0)), V((x - s * .7, y - .2, z + 7.5)), V((x - s * 1.2, y - .4, z + 7.2))], .10, 6, 1, True, 1); plamp(I, x - s * 1.2, y - .4, z + 4.2, 1.15, z + 7.2)
    for x, st, w, h in ((-8.2, [0, 1, 0], 5.2, 12), (0, [2, 0, 2], 6.0, 12.6), (8.2, [0, 1, 0], 5.2, 12)): longbanner(I, Fr((x, 38.2 if x == 0 else 37.4, 17.2), (-x * .018, -1, 0)), w, h, st, x)
    for j, a in enumerate((-52, -26, 0, 26, 52)): councilseat(I, a, 17.4, (0, 3, 2, 3, 0)[j]); councilseat(I, 180 - a, 17.4, (0, 3, 2, 3, 0)[j])
    for q, a in enumerate((-39, 13, 39, 219, 167, 141, -13, 193)):   # small round tables between the seats
        g = math.radians(a); x, y = 18.2 * math.cos(g), 18.2 * math.sin(g); I.ring('timber', [(.32, .25), (.24, .5), (.2, 1.3), (.95, 1.45), (1.0, 1.62), (0, 1.64)], 16, (x, y), 1, [.6, .8, .7, .7, 1, 1])
        if q % 3 != 1: I.ring('clayr', [(.2, 1.64), (.36, 1.85), (.27, 2.2), (.14, 2.35), (.18, 2.45), (0, 2.42)], 12, (x - .3, y + .1), 1); I.ring('clayo', [(.1, 1.64), (.17, 1.86), (.13, 1.84), (0, 1.7)], 10, (x + .35, y - .2), 1)
        else: I.tube('linen', [V((x - .5, y, 1.77)), V((x + .4, y + .25, 1.77))], .13, 8, 1, True, 1); I.tube('horn', [V((x - .35, y - .35, 1.75)), V((x + .45, y - .1, 1.75))], .11, 8, 1, True, 1)
    A0, A1 = math.radians(-76.5), math.radians(256.5); W = lambda a, r=39.7, z=0: Fr(V((r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)), (-math.cos(math.radians(a)), -math.sin(math.radians(a)), 0))
    I.ring('trim', [(39.3, .2), (39.3, 4.4), (39.0, 4.5), (39.0, 5.0), (40.1, 5.05)], 56, (0, 0), round(2 * pi * 39.3 / TILE['trim']), [.6, .9, 1, 1, 1], A1, A0); I.ring('adobe', [(39.1, .2), (39.1, 1.0), (39.6, 1.05)], 56, (0, 0), round(2 * pi * 39.3 / TILE['adobe']), [.6, .95, 1], A1, A0)
    for r0, r1, n in ((13.4, 18.4, 22), (18.5, 23.7, 28), (24.4, 30.0, 34), (30.1, 36.3, 40)):
        for i in range(n): h = i + .5 * (n % 4 == 2); b0, b1 = 2 * pi * h / n + .05 / r1, 2 * pi * (h + 1) / n - .05 / r1; P = lambda r, b: V((r * math.cos(b), r * math.sin(b), .275)); fq(I, 'clayo' if random.random() < .12 else 'clayr', [P(r0, b0), P(r1, b0), P(r1, b1), P(r0, b1)], (0, 0, 1), U(.72, 1.0))
    [I.ring('trim', [(r + .35, .24), (r + .3, .31), (r - .3, .31), (r - .35, .24)], 56, (0, 0), None, [.7, .9, .9, .7]) for r in (36.6, 24.0, 13.2)]
    for a in (22, 52, 128, 158, 202, 338):   # scroll shelves
        F = W(a, 38.9); [I.box('timber', F(s * 4.6, .5, 5.2), (.45, 1.9, 10.0), F.R, .06) for s in (-1, 1)]; [I.box('timber', F(0, .5, q), (9.2, 1.9, .26), F.R, .04) for q in (1.3, 3.5, 5.7, 7.9, 10.1)]; I.box('trim', F(0, .5, 10.5), (10.2, 2.3, .5), F.R, .1); I.box('timber', F(0, -.35, 5.2), (9.2, .15, 9.6), F.R, 0, .45)
        for z_ in (1.43, 3.63, 5.83, 8.03):
            x = -4.0
            while x < 3.6:
                q = U(0, 1)
                if q < .62: n = random.choice((2, 3)); [I.tube(random.choice(('linen', 'horn', 'linen', 'ochre')), [F(x + .32 * j, -.1, z_ + .17), F(x + .32 * j, 1.15, z_ + .17)], .16, 8, U(.75, 1), True, 1) for j in range(n)]; I.tube('linen', [F(x + .16, -.1, z_ + .45), F(x + .16, 1.1, z_ + .45)], .16, 8, U(.8, 1), True, 1); x += .32 * n + .35
                elif q < .82: I.box(random.choice(('trim', 'cloth')), F(x + .55, .45, z_ + .42), (1.1, 1.2, .8), F.R, .08, U(.8, 1)); x += 1.6
                else: c = F(x + .45, .5, 0); I.ring('clayo', [(.25, z_), (.42, z_ + .35), (.38, z_ + .75), (.2, z_ + 1.0), (.28, z_ + 1.15), (0, z_ + 1.15)], 12, (c.x, c.y), 1, [.7, 1, 1, .8, 1, .6]); x += 1.3
    for a, s, m in ((37, 1.25, 'clayr'), (42, .95, 'clayo'), (112, 1.1, 'clayo'), (68, 1.1, 'clayr'), (143, 1.3, 'clayr'), (215, 1.2, 'clayo'), (220, .9, 'clayr'), (325, 1.25, 'clayo')): c = W(a, 36.4)(0, 0, 0); jar2(I, c.x, c.y, s, m)
    for F, uv in ((W(0, 38.75), ((.505, .505), (.995, .995))), (W(180, 38.75), ((.505, .005), (.995, .495)))):   # wall map in a timber frame, woven star opposite
        w, zc = 9.0, 10.6; q = [F(-w / 2, .1, zc - w / 2), F(w / 2, .1, zc - w / 2), F(w / 2, .1, zc + w / 2), F(-w / 2, .1, zc + w / 2)]; t = [(uv[0][0], uv[0][1]), (uv[1][0], uv[0][1]), (uv[1][0], uv[1][1]), (uv[0][0], uv[1][1])]; I.poly('rugm', q if (q[1] - q[0]).cross(q[2] - q[0]).dot(F.n) > 0 else [q[1], q[0], q[3], q[2]], t, 1); [I.box('timber', F(s * (w / 2 + .2), .12, zc), (.55, .5, w + 1.0), F.R, .08) for s in (-1, 1)]; [I.box('timber', F(0, .14, zc + s * (w / 2 + .2)), (w + 1.5, .55, .55), F.R, .08) for s in (-1, 1)]; [I.disc('bronze', F(sx * (w / 2 + .2), .42, zc + sz * (w / 2 + .2)), F.n, .22, .1, 10) for sx in (-1, 1) for sz in (-1, 1)]
    for a, s in ((-48, 0), (228, 2)):   # scribes' places
        F = W(a, 33.4, .27); flatrug(I, F(0, -.3, .1), 9.0, 5.6, math.degrees(math.atan2(F.d.y, F.d.x)), ((.5, 0), (1, .5))); I.box('timber', F(0, 0, 1.75), (6.4, 2.7, .28), F.R, .08); [I.box('timber', F(e * 2.75, 0, .95), (.4, 2.2, 1.5), F.R, .08) for e in (-1, 1)]; I.box('timber', F(0, 0, 1.2), (5.2, .3, .5), F.R, .05); cush(I, F(0, -2.1, .5), F.R, 2.4, 2.0, .65, s)
        I.box('linen', F(-.9, .1, 1.92), (1.8, 1.3, .04), F.R, 0, .95); [I.tube('horn', [F(-.9 + e * .92, -.62, 1.99), F(-.9 + e * .92, .8, 1.99)], .10, 8, 1, True, 1) for e in (-1, 1)]; [I.tube(m, [F(1.0 + .34 * j, -.5, 2.03), F(1.0 + .34 * j, .75, 2.03)], .15, 8, 1, True, 1) for j, m in enumerate(('linen', 'ochre', 'linen'))]; c = F(2.6, .5, 0); I.ring('clayr', [(.2, 2.16), (.3, 2.3), (.26, 2.5), (.16, 2.5), (.14, 2.3), (0, 2.3)], 12, (c.x, c.y), 1); I.tube('timber', [F(2.6, .5, 2.05), F(2.72, .42, 2.8)], [.03, .045], 6, 1, True, 1)
    [longbanner(I, W(a, 39.2, 16.6), 4.0, 9.0, [0, 2], a) for a in (243, 297)]; flatrug(I, (0, -28.2, .36), 29, 8.0, 90, ((0, 0), (.5, 1.75)))
    I.tube('timber', [V((7.5 * math.cos(2 * pi * i / 32), 7.5 * math.sin(2 * pi * i / 32), 12.6)) for i in range(33)], .34, 8, 1, False, 8); [I.beam('iron', (7.5 * math.cos(b), 7.5 * math.sin(b), 12.7), (1.0 * math.cos(b), 1.0 * math.sin(b), 18.2), .12, .12, 0) for b in [pi / 4 + pi / 2 * i for i in range(4)]]; I.ring('timber', [(0, 17.3), (1.3, 17.4), (1.3, 18.4)], 16, (0, 0), 1, [.6, .8, .8]); [plamp(I, 7.5 * math.cos(b), 7.5 * math.sin(b), 9.7, .85, 12.5) for b in [pi / 4 * i for i in range(8)]]
    I.cyl = []; I.bx = []; return I
well9 = sand9.well

# ---------- counters and street
def bench():
    """market bench: three worn planks on three splayed trestles, 14.4 x 2.7, top at 2.14"""
    k = Kit('bench'); r_ = random.Random(3)
    for i, (y, w) in enumerate(((-.92, .86), (-.02, .88), (.90, .84))): k.box('timber', (r_.uniform(-.12, .12), y, 2.0), (14.3 + r_.uniform(-.2, .2), w, .27), (r_.uniform(-.6, .6), 0, r_.uniform(-.15, .15)), .05, r_.uniform(.88, 1.02), grain=(1, 0, 0))
    for x in (-5.9, 0, 5.9):
        k.box('timber', (x, 0, 1.74), (.42, 2.5, .28), None, .05, .85, grain=(0, 1, 0))
        for s in (-1, 1): k.beam('timber', (x, s * 1.12, -.6), (x, s * .72, 1.7), .34, .34, .05, .9)
        k.beam('timber', (x, -.98, .72), (x, .98, .72), .2, .24, .04, .8)
    k.beam('timber', (-5.9, 0, .72), (5.9, 0, .72), .2, .26, .04, .82); k.cyl = []; k.bx = []; return k
def cmat():
    """woven counter mat with fringe"""
    k = Kit('cmat'); flatrug(k, (0, 0, .09), 4.0, 2.05, 0, ((0, .01), (.5, .985)), .07); k.cyl = []; k.bx = []; return k
def flak():
    """padded desert vest on a small stand: quilted body, high collar, shoulder pads, pouches with flaps, belt"""
    k = Kit('flak'); seg = 28; E = .72; pw = lambda v: math.copysign(abs(v) ** E, v); S = [(.24, .74, .42), (.27, .79, .46), (.46, .80, .47), (.50, .77, .45), (.54, .80, .47), (.76, .82, .48), (.80, .79, .46), (.84, .83, .49), (1.06, .87, .50), (1.10, .84, .48), (1.14, .88, .50), (1.36, .88, .48), (1.52, .80, .43), (1.64, .62, .37), (1.72, .44, .33)]; T = TILE['ochre']
    P = lambda i, a: V((S[i][1] * pw(math.cos(a)), S[i][2] * pw(math.sin(a)), S[i][0]))
    for i in range(len(S) - 1):
        for j in range(seg): I = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; q = [P(a, 2 * pi * b / seg) for a, b in I]; k.poly('ochre', q, [(b / seg * 4.4 / T, S[a][0] / T) for a, b in I], [.55 if a in (3, 6, 9) else (.75 + .25 * min(1, S[a][0])) for a, b in I])
    k.poly('dark', [P(0, -2 * pi * b / seg) for b in range(seg)], [(0, 0)] * seg, .6)
    def coll(z0, z1, w0, d0, w1, d1, m):
        f = lambda w, d, a, z: V((w * pw(math.cos(a)), d * pw(math.sin(a)), z))
        for j in range(seg):
            a, b = 2 * pi * j / seg, 2 * pi * (j + 1) / seg
            if abs(((a + b) / 2 + pi / 2 + pi) % (2 * pi) - pi) < .22: continue
            fq(k, m, [f(w0, d0, a, z0), f(w0, d0, b, z0), f(w1, d1, b, z1), f(w1, d1, a, z1)], (math.cos(a), math.sin(a), 0), 1); fq(k, m, [f(w0 - .06, d0 - .06, a, z0), f(w0 - .06, d0 - .06, b, z0), f(w1 - .07, d1 - .07, b, z1), f(w1 - .07, d1 - .07, a, z1)], (-math.cos(a), -math.sin(a), 0), .5); fq(k, m, [f(w1, d1, a, z1), f(w1, d1, b, z1), f(w1 - .07, d1 - .07, b, z1), f(w1 - .07, d1 - .07, a, z1)], (0, 0, 1), 1.0)
    coll(1.66, 2.02, .47, .36, .50, .39, 'ochre'); k.poly('dark', [V((.42 * math.cos(2 * pi * j / 16), .31 * math.sin(2 * pi * j / 16), 1.74)) for j in range(16)], [(0, 0)] * 16, .7)
    for s in (-1, 1):
        soft(k, 'ochre', (s * .74, 0, 1.58), (.52, .74, .26), rot(0, s * 24, 0), .6, .03, 14, 7, .95, s); soft(k, 'dark', (s * .84, 0, 1.18), (.12, .52, .62), None, .8, 0, 12, 6)
        for z, w in ((1.16, .36), (.64, .42)): soft(k, 'trim', (s * .40, -.52, z), (w, .20, .32), None, .45, .03, 12, 7, 1, z); k.box('trim', (s * .40, -.625, z + .10), (w + .04, .05, .14), None, .02, .85); k.disc('bronze', (s * .40, -.66, z + .06), (0, -1, 0), .035, .03, 8)
    k.tube('trim', [V((0, -y, z)) for z, y in ((.26, .47), (.5, .475), (.8, .485), (1.1, .505), (1.36, .49), (1.54, .43), (1.68, .37))], .035, 6, .7, True, 1)
    B = lambda a, z: V((.835 * pw(math.cos(a)), .505 * pw(math.sin(a)), z))
    for j in range(seg): a, b = 2 * pi * j / seg, 2 * pi * (j + 1) / seg; fq(k, 'cloth', [B(a, .34), B(b, .34), B(b, .47), B(a, .47)], (math.cos(a), math.sin(a), 0), 1)
    k.box('bronze', (0, -.53, .405), (.24, .05, .18), None, .03); k.ring('timber', [(0, .0), (.62, 0), (.64, .05), (.6, .10), (.10, .12), (.09, .3)], 18, (0, 0), 1, [.6, .8, 1, 1, .8, .7]); k.cyl = []; k.bx = []; return k
def ball(k, m, c, r, col=1, squash=1.0, ax=None, n=10, crown=False):
    c = V(c); R = ax or Matrix.Identity(3); h = 7; T = TILE[m]; P = lambda i, j: c + R @ V((r * math.sin(pi * j / h) * math.cos(2 * pi * i / n), r * math.sin(pi * j / h) * math.sin(2 * pi * i / n), -r * squash * math.cos(pi * j / h) * (1 - .10 * math.exp(-(pi - pi * j / h) * 4))))
    for i in range(n):
        for j in range(h):
            I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; I = I[1:] if j == 0 else I[:3] if j == h - 1 else I; k.poly(m, [P(*q) for q in I], [(a / n * 6 * r / T + c.x, b / h * 3 * r / T + c.y) for a, b in I], [col * (.62 + .38 * b / h) for a, b in I])
    if crown: [k.poly(m, [c + V((r * .22 * math.cos(q), r * .22 * math.sin(q), r * squash * .9)), c + V((r * .22 * math.cos(q + .9), r * .22 * math.sin(q + .9), r * squash * .9)), c + V((r * .34 * math.cos(q + .45), r * .34 * math.sin(q + .45), r * squash * 1.28))], [(0, 0), (.02, 0), (.01, .02)], .8) for q in [i * 1.256 for i in range(5)]]
def fruits():
    """food on the market bench: pomegranates, apricots, dates in trays, two bowls of spice, flat breads. 13.6 x 2.6, stands on z = 0"""
    k = Kit('fruits'); r_ = random.Random(12)
    def tray(x, w=2.55, d=2.3, h=.62):
        R = rot(14, 0, r_.uniform(-3, 3)); c = V((x, 0, .32)); q = lambda a, b, z: c + R @ V((a, b, z)); k.box('timber', q(0, 0, .04), (w - .1, d - .1, .1), R, .02, .7, grain=(1, 0, 0)); [k.box('timber', q(s * w / 2, 0, h / 2), (.12, d, h), R, .03, .95, grain=(0, 1, 0)) for s in (-1, 1)]; [k.box('timber', q(0, s * d / 2, h / 2), (w + .12, .12, h), R, .03, 1, grain=(1, 0, 0)) for s in (-1, 1)]; k.box('timber', (x, .55, .25), (w * .8, .4, .5), None, .04, .7); return q
    for x, m, r, nx, ny, sq, cr in ((-5.4, 'clayr', .36, 3, 3, .95, True), (-2.65, 'clayo', .25, 5, 4, .92, False)):
        q = tray(x)
        for lay in (0, 1):
            for i in range(nx - lay):
                for j in range(ny - lay): ball(k, m, q((i - (nx - 1 - lay) / 2) * r * 2.04 + r_.uniform(-.03, .03), (j - (ny - 1 - lay) / 2) * r * 2.04 + r_.uniform(-.03, .03), .12 + r * sq + lay * r * 1.45), r * r_.uniform(.92, 1.04), r_.uniform(.82, 1.02), sq, rot(r_.uniform(-25, 25), r_.uniform(-25, 25), r_.uniform(0, 360)), 12 if r > .3 else 10, cr)
    q = tray(.1)
    for i in range(46): t = i / 46; ball(k, 'trim', q(r_.uniform(-1.05, 1.05) * (1 - .45 * t), r_.uniform(-.92, .92) * (1 - .45 * t), .20 + .55 * t), .115, r_.uniform(.75, 1.05), 1.75, rot(90 + r_.uniform(-25, 25), 0, r_.uniform(0, 360)), 7)
    for x, y, m in ((2.35, -.25, 'dune'), (3.95, .15, 'clayr')):
        k.ring('clayo', [(.42, 0), (.5, .06), (.72, .4), (.78, .56), (.72, .57), (.66, .45)], 20, (x, y), 1, [.6, .8, 1, 1, 1, .7]); N = 20
        for i in range(N):
            f = lambda r, a: V((x + r * math.cos(a), y + r * math.sin(a), .50 + .62 * (1 - r / .70) ** 1.15 + .02 * math.sin(a * 7 + r * 9))); a, b = 2 * pi * i / N, 2 * pi * (i + 1) / N
            for r0, r1 in ((0, .2), (.2, .45), (.45, .70)): Q = [f(r0, a), f(r1, a), f(r1, b)] + ([f(r0, b)] if r0 else []); k.poly(m, Q, [(p.x / TILE[m], p.y / TILE[m]) for p in Q], [1.05, .9, .9, 1.05][:len(Q)])
    for i, (x, y) in enumerate(((5.4, -.3), (5.55, -.22), (5.35, -.12), (5.5, -.25), (5.95, .55))): z = .02 + .17 * i if i < 4 else .02; r = .82 - .03 * i; k.ring('horn', [(0, z), (r * .9, z), (r, z + .07), (r * .93, z + .14), (r * .6, z + .17), (0, z + .15)], 20, (x, y), 1, [.6, .65, .85, 1, .92, .95])
    k.box('linen', (5.55, 0, .012), (2.2, 2.0, .03), (0, 0, 8), 0, .9); k.cyl = []; k.bx = []; return k
SX = 2830
def street(n):
    """main street from the gate camp to the steps of the great hall, one closed bed of worn slabs with kerb stones; aprons to the shop doors"""
    x0, x1 = [(2694, 2786), (2786, 2876), (2876, 2966)][n]; k = Kit('street_' + 'abc'[n]); W = lambda x, z: (-(x - SX), z - 24000); SLX = {}
    def sl(P, z, m='strata', c=1.0, gap=.10): slab(k, [W(*q) for q in P], z, m, c, gap, .10, .7)
    def edge(i):   # wavy row line i, the same for both neighbours
        r = random.Random(i * 7 + 3); return (r.uniform(-.5, .5), r.uniform(-.35, .35))
    a, b = round((x0 - 2694) / 4.5), round((x1 - 2694) / 4.5)
    for i in range(a, b):
        r = random.Random(100 + i); X0, X1 = 2694 + 4.5 * i, 2694 + 4.5 * (i + 1); e0, e1 = edge(i), edge(i + 1); Lx = lambda e, X, z: X + e[0] + e[1] * z / 7; z = -7.2; cuts = [z]
        while z < 7.2: w = r.uniform(3.0, 5.6); z = 7.2 if 7.2 - z - w < 2.4 else z + w; cuts.append(z)
        for za, zb in zip(cuts, cuts[1:]):
            P = [(Lx(e0, X0, za), 24000 + za), (Lx(e1, X1, za), 24000 + za), (Lx(e1, X1, zb), 24000 + zb), (Lx(e0, X0, zb), 24000 + zb)]; h = r.uniform(.26, .36); c = r.uniform(.80, 1.02)
            if r.random() < .22: t = r.uniform(.35, .65); m0 = tuple(p + (q - p) * t for p, q in zip(P[0], P[1])); m1 = tuple(p + (q - p) * (t + r.uniform(-.15, .15)) for p, q in zip(P[3], P[2])); sl([P[0], m0, m1, P[3]], h, c=c); sl([m0, P[1], P[2], m1], h - .05, c=c * .95)
            else: sl(P, h, c=c)
        for s in (-1, 1):   # kerb, with openings where a shop apron joins
            X = X0 + e0[0]; zc = 24000 + s * 7.75
            if any(abs((X0 + X1) / 2 - ax) < 7.4 and s == sd for ax, sd in ((2728, -1), (2818, -1), (2903, -1), (2818, 1), (2885, 1))): continue
            m = (X0 + X1) / 2; [sl([(p, zc - .5), (q, zc - .5), (q, zc + .5), (p, zc + .5)], .44 + r.uniform(-.04, .05), c=r.uniform(.78, .95), gap=.06) for p, q in ((X0, m), (m, X1))]
    for ax, sd in ((2728, -1), (2818, -1), (2903, -1), (2818, 1), (2885, 1)):
        if not x0 <= ax < x1: continue
        r = random.Random(ax + sd); zs = [7.3, 10.6, 14.1, 17.4, 20.6]
        for j in range(4):
            x = ax - 7; hi = ax + 7
            while x < hi - .1: w = r.uniform(2.8, 4.8); nx = hi if hi - x - w < 2.2 else x + w; sl([(x, 24000 + sd * zs[j]), (nx, 24000 + sd * zs[j]), (nx + r.uniform(-.2, .2) * (nx < hi), 24000 + sd * zs[j + 1]), (x, 24000 + sd * zs[j + 1])], r.uniform(.22, .32), c=r.uniform(.80, 1.02)); x = nx
    k.cyl = []; k.bx = []; return k

def ruin(name, sd, L, top):
    """worn earth wall: thick foot, soft crown, ends weathered down to stubs, fallen lumps. top(u) = height along u 0..1"""
    k = Kit(name); T = TILE['adobe']; m = int(L / .62); SH = [(1, -1.2), (.98, .10), (.86, .32), (.80, .60), (.70, .84), (.42, .97), (0, 1.0), (-.42, .97), (-.70, .84), (-.80, .60), (-.86, .32), (-.98, .10), (-1, -1.2)]; S = []
    for i in range(m + 1):
        u = i / m; x = L * (u - .5); h = max(.12, top(u) + .32 * n3(x * .55, sd, 1) + .14 * n3(x * 1.9, sd, 2)); e = min(1, (min(u, 1 - u) * L / 1.1) ** .5) if 0 < u < 1 else .05; w = (1.12 + .16 * n3(x * .3, sd, 5)) * max(.05, e) * (.72 + .28 * min(1, h / 3)); cy = .30 * n3(x * .16, sd, 9)
        S.append([V((x, cy + w * a * (1 + .07 * n3(x * .9, a * 2, b * 3 + sd)), (h * b if b > 0 else b) + (.10 * n3(x * 1.3, a * 3, sd + 7) if b > .2 else 0))) for a, b in SH])
    N = len(SH); v = [0]
    for j in range(N - 1): v.append(v[-1] + (S[m // 3][j + 1] - S[m // 3][j]).length / T)
    C_ = [.55, .72, .90, .97, 1, 1.02, 1.03, 1.02, 1, .97, .90, .72, .55]
    for i in range(m):
        for j in range(N - 1): I = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)][::-1]; k.poly('adobe', [S[a][b] for a, b in I], [(L * a / m / T, v[b]) for a, b in I], [C_[b] for a, b in I])
    for i, s in ((0, -1), (m, 1)): c = sum(S[i][1:-1], V((0, 0, 0))) / (N - 2); [k.poly('adobe', face([c, S[i][j], S[i][j + 1]], (s, 0, 0)), [(0, 0), (.05, 0), (.05, .05)], .8) for j in range(N - 1)]
    r_ = random.Random(sd)
    for i in range(9): r = r_.uniform(.22, .62); ball(k, 'adobe', (r_.uniform(-.5, .5) * (L + 1), r_.choice((-1, 1)) * r_.uniform(1.2, 2.3), r * .25), r, r_.uniform(.8, 1), r_.uniform(.6, .8), rot(r_.uniform(-20, 20), r_.uniform(-20, 20), r_.uniform(0, 90)), 9)
    k.cyl = []; k.bx = []; return k
def lowwall_a(): return ruin('lowwall_a', 3, 19.5, lambda u: 4.3 - 2.9 * math.exp(-((u - 0) / .10) ** 2) - 1.7 * math.exp(-((u - 1) / .16) ** 2) - 1.1 * math.exp(-((u - .62) / .09) ** 2))
def lowwall_b(): return ruin('lowwall_b', 8, 17.5, lambda u: 1.9 + 2.9 * cl(0, 1, (u - .05) / .035) - .7 * cl(0, 1, (u - .19) / .02) - 2.9 * cl(0, 1, (u - .37) / .03) + .5 * cl(0, 1, (u - .46) / .03) + 2.0 * cl(0, 1, (u - .60) / .03) - 1.3 * cl(0, 1, (u - .88) / .03))

def wtrough():
    """dug-out water trough of planks with iron bands, 6.5 x 2.2; closes around the old solid block of waterstore. centre = (0, -2.9)"""
    k = Kit('wtrough'); r_ = random.Random(4); W, L, H = 1.02, 3.2, 1.84
    for s in (-1, 1):
        for j, (z, h) in enumerate(((.30, .62), (.92, .60), (1.52, .60))): k.box('timber', (r_.uniform(-.04, .04), -2.9 + s * (W + .03 * (2 - j)), z), (2 * L + .1, .17, h), (s * 2 * (0), 0, r_.uniform(-.25, .25)), .045, r_.uniform(.84, 1.02), grain=(1, 0, 0))
        for j, (z, h) in enumerate(((.42, .84), (1.28, .86))): k.box('timber', (s * (L - .12), -2.9, z), (.17, 2 * W - .1, h), None, .045, r_.uniform(.84, 1.0), grain=(0, 1, 0))
        k.box('timber', (0, -2.9 + s * W, H + .04), (2 * L + .34, .34, .16), None, .05, 1.02, grain=(1, 0, 0)); k.box('timber', (s * (L - .02), -2.9, H + .05), (.34, 2 * W - .3, .15), None, .05, .97, grain=(0, 1, 0)); k.box('timber', (s * 2.3, -2.9, .06), (.5, 2.7, .28), None, .06, .8, grain=(0, 1, 0))
        for u in (-1.55, 1.55): k.box('iron', (u, -2.9 + s * (W + .125), .95), (.26, .06, 1.72), None, .02); k.box('iron', (u, -2.9 + s * (W + .02), H + .135), (.26, .4, .04), None, .01)
    watquad(k, 0, -2.9, 1.60, 2 * L - .3, 2 * W - .14); k.cyl = []; k.bx = []; return k
def glass10():
    """the glass house's bottles and drops again: twenty sides and a smooth outline in place of facets"""
    o = Kit.ring
    def ring(self, m, prof, seg=16, *a, **b):
        if m in ('glassa', 'glassb') and len(prof) > 2:
            P = [prof[0]] + list(prof) + [prof[-1]]; Q = []
            for i in range(1, len(P) - 2):
                for t in (0, .25, .5, .75): Q.append(tuple(max(0, .5 * (2 * P[i][c] + (P[i + 1][c] - P[i - 1][c]) * t + (2 * P[i - 1][c] - 5 * P[i][c] + 4 * P[i + 1][c] - P[i + 2][c]) * t * t + (3 * P[i][c] - P[i - 1][c] - 3 * P[i + 1][c] + P[i + 2][c]) * t ** 3)) if c == 0 else .5 * (2 * P[i][c] + (P[i + 1][c] - P[i - 1][c]) * t + (2 * P[i - 1][c] - 5 * P[i][c] + 4 * P[i + 1][c] - P[i + 2][c]) * t * t + (3 * P[i][c] - P[i - 1][c] - 3 * P[i + 1][c] + P[i + 2][c]) * t ** 3) for c in (0, 1)))
            Q.append(tuple(prof[-1])); prof = Q; seg = max(seg, 16)
            a = tuple([1] * len(prof) if isinstance(x, list) else x for x in a); b = {q: ([1] * len(prof) if isinstance(w, list) else w) for q, w in b.items()}
        return o(self, m, prof, seg, *a, **b)
    Kit.ring = ring
    try: k = sand6.glass()
    finally: Kit.ring = o
    k.m = {q: v for q, v in k.m.items() if q.startswith('glass')}; k.name = 'glass10'; k.cyl = []; k.bx = []; return k
def flipcheck(names):
    """signed volume of every loose shell; closed shells that come out negative are inside out"""
    import bmesh
    for n in names:
        for o in [q for q in bpy.data.objects if q.type == 'MESH' and q.name.startswith(n + '__')]:
            bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0005); bm.faces.ensure_lookup_table(); seen = set(); bad = []; tot = 0
            for f in bm.faces:
                if f.index in seen: continue
                st = [f]; seen.add(f.index); C = []; op = 0
                while st:
                    g = st.pop(); C.append(g)
                    for e in g.edges:
                        op += len(e.link_faces) == 1
                        for h in e.link_faces:
                            if h.index not in seen: seen.add(h.index); st.append(h)
                c0 = sum((v.co for g in C for v in g.verts), V((0, 0, 0))) / sum(len(g.verts) for g in C); vol = sum((g.verts[0].co - c0).dot((g.verts[i].co - c0).cross(g.verts[i + 1].co - c0)) for g in C for i in range(1, len(g.verts) - 1)) / 6; tot += 1
                if vol < -.0008 and len(C) > 5: bad.append((len(C), round(vol, 3), op, tuple(round(x, 1) for x in c0)))
            if bad: print('FLIP', o.name, len(bad), 'of', tot, bad[:4])
            bm.free()

def cartload():
    """four tied grain sacks and a coil of rope on the cart bed (z = 3.02)"""
    k = Kit('cartload'); S = [(0, 0), (.62, .0), (.95, .18), (1.05, .62), (1.0, 1.15), (.80, 1.55), (.42, 1.82), (.19, 1.95), (.18, 2.03), (.34, 2.24), (.40, 2.42), (.0, 2.22)]; C_ = [.5, .55, .75, .95, 1, 1, .9, .65, .6, .95, 1, .6]
    for i, (x, y, z, tx, ty, s) in enumerate(((-.15, -.78, 3.02, 6, -5, .96), (-.05, .98, 3.02, -7, 4, 1.0), (1.75, .12, 3.02, 3, 8, 1.02), (.75, .10, 4.45, 74, 25, .86))):
        A = rot(tx, ty, 40 * i); c = V((x, y, z + (.72 if i == 3 else 0))) - (A @ V((0, 0, .9 * s)) if i == 3 else V((0, 0, 0))); lathe(k, 'burlap', [(a * s, b * s) for a, b in S], c, 20, C_, 11 + i, .07, A, el=.95)
        for q in (0, 1): k.tube('rope', [c + A @ V((.21 * s * math.cos(2 * pi * j / 12), .21 * s * math.sin(2 * pi * j / 12), (1.96 + .07 * q) * s)) for j in range(13)], .05, 5, 1, False, 1)
        k.tube('rope', [c + A @ V((.2 * s, 0, 2.0 * s)), c + A @ V((.42 * s, .1, 1.8 * s)), c + A @ V((.62 * s, .16, 1.62 * s))], .045, 5, 1, True, 1)
    for q in range(3): k.tube('rope', [V((3.0 + (.62 - .05 * q) * math.cos(2 * pi * j / 18), -.95 + (.62 - .05 * q) * math.sin(2 * pi * j / 18), 3.1 + .13 * q)) for j in range(19)], .075, 5, 1, False, 1)
    k.cyl = []; k.bx = []; return k

# ---------- output
_m = sand.mats
def mats():
    M = _m()
    for c in ('trim', 'cloth'): M.setdefault(c, M['timber'])
    for m, t in NEWM.items():
        k = bpy.data.materials.new('M_' + m); k.use_nodes = True; nt = k.node_tree; bs = nt.nodes['Principled BSDF']; M[m] = k
        def tx(f, cs): n = nt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(f'{S_}/tex/{t}_{f}.png', check_existing=True); n.image.colorspace_settings.name = cs; return n
        nt.links.new(tx('color', 'sRGB').outputs[0], bs.inputs['Base Color']); nt.links.new(tx('roughness', 'Non-Color').outputs[0], bs.inputs['Roughness']); nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tx('normal', 'Non-Color').outputs[0], nm.inputs[1]); nt.links.new(nm.outputs[0], bs.inputs['Normal'])
        if m == 'emb': nt.links.new(tx('glow', 'sRGB').outputs[0], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = 3
    return M
sand.mats = mats
_C = 'awn cloth linen ochre'; KEEP = dict(stepped=_C, terrace=_C, twin=_C, clinic=_C, sshop=_C, sshop_b=_C, sshop_c=_C, shade=_C, shade_b=_C, watersail=_C, well=_C, winshade='awn', seat='awn', sandtools='kitm rope', pile_c='cloth rope', camp_a=_C + ' rope', camp_b=_C + ' rope', tarpa='awn', tarpb='awn', tarpc='awn', tarpd='awn', basin='adobe')
_sp = sand.split; CURN = ['']
def split(k, M, cap=17000):
    if CURN[0] in KEEP: k.m = {m: L for m, L in k.m.items() if m in KEEP[CURN[0]].split()}
    _sp(k, M, cap)
def named(n, fn):
    def f(): CURN[0] = n; random.seed(sum(map(ord, n.split('_')[0] if n[-2:] in ('_b', '_c') and n[:5] in ('sshop', 'shade') else n))); k = fn(); k.name = n; return k
    return f
sand.split = split
S10 = dict(stepped=with_(sand2.stepped), terrace=with_(sand.terrace), twin=with_(sand.twin), clinic=with_(sand6.clinic, pal=(1, 0), valance=.9), sshop=with_(sand.sshop, pal=(0, 1), valance=1.0), sshop_b=with_(sand.sshop, pal=(2, 1), valance=1.0), sshop_c=with_(sand.sshop, pal=(3, 1), valance=1.0), shade=with_(sand.shade, pal=(0, 1)), shade_b=with_(sand.shade, pal=(2, 1)), watersail=with_(sand8.watersail, pal=(2, 1)), winshade=winshade, seat=seat2,
    camp_a=with_(sand5.camp_a, pal=(0, 1), w=3.6), camp_b=with_(sand5.camp_b, pal=(2, 1), w=3.4), well=with_(well9, pal=(2, 1), valance=.8), tarpa=lambda: tarp(0), tarpb=lambda: tarp(1), tarpc=lambda: tarp(2), tarpd=lambda: tarp(3),
    dummy=dummy, sandtools=sandtools, rugrack=rugrack, packs=packs, pile_c=sand7.pile_c, coalbed=coalbed, waterdisc=waterdisc, waterrect=waterrect, basin=basin, gourd=gourd, scarf=scarf, scree_a=lambda: scree('scree_a', 5), scree_b=lambda: scree('scree_b', 8), rock_s=rock_s, rest=rest, waystation=waystation, hallin=hallin, cartload=cartload, wtrough=wtrough, glass10=glass10, lowwall_a=lowwall_a, lowwall_b=lowwall_b, bench=bench, cmat=cmat, flak=flak, fruits=fruits, street_a=lambda: street(0), street_b=lambda: street(1), street_c=lambda: street(2))
sand.SAND.clear(); sand.SAND.update({n: named(n, f) for n, f in S10.items()})
NOSEAT = {'cartload', 'wtrough', 'glass10', 'lowwall_a', 'lowwall_b', 'bench', 'cmat', 'flak', 'fruits', 'street_a', 'street_b', 'street_c', 'hallin', 'coalbed', 'waterdisc', 'waterrect', 'scree_a', 'scree_b', 'rock_s', 'dummy', 'rugrack', 'packs', 'rest', 'waystation', 'gourd', 'scarf', 'sandtools', 'tarpa', 'tarpb', 'tarpc', 'tarpd', 'camp_a', 'camp_b', 'well'}
sand.seat = lambda k, *a, **b: k if k.name in NOSEAT else _seat(k, *a, **b)
if __name__ == '__main__':      # several jobs in one go, split by //
    import traceback; A_ = sys.argv[sys.argv.index('--') + 1:]; J_ = [[]]; [J_.append([]) if q == '//' else J_[-1].append(q) for q in A_]
    for j_ in J_:
        if j_[0].startswith('CAM='): os.environ['CAM'] = j_.pop(0)[4:]
        sys.argv = ['x', '--'] + j_
        try: sand.run(); flipcheck(j_[-1].split(','))
        except Exception: print('JOBFAIL', j_[:2], traceback.format_exc()[-900:])
