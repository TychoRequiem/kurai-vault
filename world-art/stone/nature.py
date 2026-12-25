"""Mist nature kit: trees (own shapes, checked by check_tree), bushes, reeds, boulders, rock pillars, cliffs, mountains.
All rocks are closed shells from under the sea bed to the top. Trees store k.clumps / k.limbs for the check."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infra import *
import crown as CR

def tuft(k, mat, c, d, s, col=1.0, up=None):
    """one solid leaf blade; its foot sits at c and it grows along d"""
    c, d = V(c), V(d).normalized(); x = d.cross(UPZ); x = x.normalized() if x.length > 1e-3 else V((1, 0, 0)); u = x.cross(d).normalized(); w = s * .13; e = c + d * s - UPZ * s * .12; m = c + d * s * .5; P = [c - x * w * .5, c + x * w * .5, m + x * w, e, m - x * w]
    for q, n, g in ((P, u, 1), ([p - u * .05 for p in P], -u, .7)):
        for a, b, r in ((0, 1, 2), (0, 2, 4), (4, 2, 3)): fq(k, 'vegg', [q[a], q[b], q[r]], n, col * g)
def clump(k, c, rx, rz_, kind='pine', n=24, sd=0, ry=None):
    """one leaf clump (closed body with solid leaves over it, see crown.py)"""
    CR.PAL['kind'] = kind; CR.Q.seed(sd * 7 + 3); CR.pad(k, V(c), rx, ry or rx, rz_, n, 2, True, 1.0); p = k.pads[-1]; b = p['f0'] + p['nb']; L = k.fol[b:]
    del k.fol[b:]                                                                   # a leaf that does not touch its clump is left out
    for x in range(0, len(L) - 3, 4):
        if any((p['bv'].find_nearest(v)[3] if p['bv'].find_nearest(v)[3] is not None else 9) < .07 for t in L[x:x + 4] for v in t[0]) or any(p['bv'].find_nearest(v)[0] and (v - p['bv'].find_nearest(v)[0]).dot(p['bv'].find_nearest(v)[1]) < 0 for t in L[x:x + 4] for v in t[0]): k.fol += L[x:x + 4]
    k.clumps.append((V(c), rx, rz_))
def limb(k, P, r0, r1, seg=8): P = [V(p) for p in P]; n = len(P) - 1; k.tube('bark', P, [r0 + (r1 - r0) * (i / n) ** .8 for i in range(n + 1)], seg, [.7] + [1] * n, True, None); k.limbs.append((P, r0, r1))
def curve(P, n=8):
    P = [V(p) for p in P]; Q = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for j in range(n): t = j / n; o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [P[-1]]
def roots(k, r, n=5, L=2.4):
    for i in range(n): a = 2 * pi * (i + U(-.2, .2)) / n; d = V((math.cos(a), math.sin(a), 0)); limb(k, [d * r * .3 + UPZ * 1.7, d * r * 1.05 + UPZ * .6, d * (r + L * .6) - UPZ * .15, d * (r + L) - UPZ * 1.2], r * .5, .12, 6)
def tree(n): k = new(n); k.clumps, k.limbs, k.pads, k.fol = [], [], [], []; return k
def pine(n, T, B, r0, rx, sd):
    """wind-bent pine with flat leaf shelves: T trunk points, B = (height share, direction, length, rise, clump radius)"""
    k = tree(n); random.seed(sd); C = curve(T, 6); limb(k, C, r0, r0 * .24, 10); roots(k, r0); top = C[-1]; clump(k, top + UPZ * -.5, rx, rx * .30, 'pine', 30, sd)
    for i, (h, a, L, up, pr) in enumerate(B):
        p = C[int(h * (len(C) - 1))]; dd = V((math.cos(math.radians(a)), math.sin(math.radians(a)), 0)); e = p + dd * L + UPZ * up; m = p.lerp(e, .5) + UPZ * (U(-.2, .5)) + dd.cross(UPZ) * U(-.6, .6); Q = curve([p - dd * .1, m, e], 5); limb(k, Q, r0 * .42 * (1.15 - h * .5), .10, 7); clump(k, e - UPZ * .25 - dd * pr * .25, pr, pr * .30, 'pine', 20, sd + i + 1)
    k.col = [['c', T[0][0], T[0][1], r0 * 1.05, -1, T[1][2]]]; a, b = V(T[1]), V(T[2]); k.col.append(['b', *((a + b) / 2), r0 * 1.5, r0 * 1.5, (b - a).length, 0, math.degrees(math.atan2(b.x - a.x, b.z - a.z)), 0]); return k
def pine_a(): return pine('pine_a', [(0, 0, -1), (.4, .2, 8), (2.6, .4, 17), (2.2, -.4, 25), (3.2, 0, 31)], [(.42, 200, 8.5, 2.2, 5.0), (.52, 20, 8.0, 1.6, 4.8), (.62, 110, 7.6, 2.0, 4.6), (.70, 285, 7.2, 1.6, 4.6), (.80, 170, 6.0, 1.4, 4.2)], 1.15, 6.4, 11)
def pine_b(): return pine('pine_b', [(0, 0, -1), (-1.2, 0, 6), (-4.4, .6, 13), (-9.0, .4, 18), (-13.0, 0, 21)], [(.36, 30, 7.4, 3.0, 4.8), (.5, 120, 6.8, 2.2, 4.4), (.6, 270, 7.0, 2.0, 4.6), (.72, 60, 6.4, 3.0, 4.4), (.82, 230, 5.8, .8, 4.0)], 1.2, 5.6, 12)
def pine_c(): return pine('pine_c', [(0, 0, -1), (0, .1, 5), (.7, 0, 9), (.3, .3, 12.5), (.8, .2, 15)], [(.45, 190, 4.4, .9, 3.2), (.56, 40, 4.4, .9, 3.2), (.68, 290, 4.0, 1.0, 3.0), (.78, 120, 3.6, 1.0, 2.9)], .62, 3.9, 13)
def umbrella(n, H, R, r0, bend, sd, m=5):
    """the wide tree of the old village: bent trunk, rising boughs, one broad flat crown of joined cushions"""
    k = tree(n); random.seed(sd); C = curve([(0, 0, -1), (bend * .5, .4, H * .26), (bend, -.4, H * .50), (bend * .8, 0, H * .72), (bend * .9, 0, H * .93)], 6); limb(k, C, r0, r0 * .16, 12); roots(k, r0 * 1.05, 6, 3.4); t = C[-1]; clump(k, t - UPZ * H * .035, R * .60, R * .16, 'umb', 58, sd)
    for i in range(m):
        a = 2 * pi * (i + U(-.12, .12)) / m + sd; o = V((math.cos(a), math.sin(a), 0)); p = C[int((.52 + .10 * (i % 3)) * (len(C) - 1))]; e = V((t.x, t.y, H * U(.78, .87))) + o * R * U(.60, .68); q = p.lerp(e, .45) + o * R * .08 - UPZ * H * .035; r = R * U(.40, .47); limb(k, curve([p - o * .2, q, e, e + o * r * .25 + UPZ * r * .08], 5), r0 * .50, .12, 8); clump(k, e, r, r * .34, 'umb', 40, sd + 5 + i)
    k.col = [['c', 0, 0, r0 * 1.1, -1, H * .22], ['b', bend * .75, 0, H * .38, r0 * 1.7, r0 * 1.7, H * .34, 0, math.degrees(math.atan2(bend * .5, H * .24)), 0]]; return k
def umb_a(): return umbrella('umb_a', 50, 25, 2.5, 3.0, 4, 6)
def umb_b(): return umbrella('umb_b', 33, 16, 1.6, -2.4, 9, 5)
def cypress(n, H, R, sd, m=7):
    """slim conifer: hanging tiers that shrink to a point round one trunk that runs into the tip"""
    k = tree(n); random.seed(sd); limb(k, [(0, 0, -1), (.15, 0, H * .3), (-.1, .1, H * .65), (0, 0, H * .955)], R * .20, .10, 9); roots(k, R * .20, 5, 1.8); z = H * .17
    for i in range(m): t = i / (m - 1); r = R * (1 - t) ** .80 * .78 + R * .30; h = (H * .86) / m; clump(k, (U(-.10, .10) * r, U(-.10, .10) * r, z + H * .035 + H * .70 * t ** .93), r, h * .72, 'cone', int(40 - 18 * t), sd + i)
    k.col = [['c', 0, 0, R * .24, -1, H * .4]]; return k
def cyp_a(): return cypress('cyp_a', 44, 7.0, 21, 7)
def cyp_b(): return cypress('cyp_b', 29, 5.2, 22, 6)
def shrub():
    k = tree('shrub'); random.seed(31)
    for i, (x, y, r) in enumerate(((0, 0, 3.0), (2.7, .8, 2.4), (-1.8, 1.8, 2.3))): limb(k, [(x * .3, y * .3, -.7), (x * .8, y * .8, .6), (x, y, r * 1.22)], .3, .08, 6); clump(k, (x, y, r * .60), r, r * .98, 'bush', 20, 60 + i)
    return k
def bamboo():
    """grove of jointed canes, each with narrow leaves in tiers on thin twigs"""
    k = new('bamboo'); rr = random.Random(6); CR.PAL['kind'] = 'cane'
    for c in range(7):
        a = c * 2.4 + rr.uniform(-.4, .4); q = 4.2 * math.sqrt((c + .4) / 7); H = 27 * rr.uniform(.72, 1.08); R = rr.uniform(.26, .38); la = a + rr.uniform(-.7, .7); lean = rr.uniform(2, 5); o = V((math.cos(a) * q, math.sin(a) * q, -1)); k.col.append(['c', o.x, o.y, R + .25, -1, 13]); at = lambda t: o + V((math.cos(la) * lean * t ** 2.3, math.sin(la) * lean * t ** 2.3, (H + 1) * (t - .05 * t ** 4))); pts, rad, cl = [], [], []; m = 11; tone = rr.uniform(.8, 1.05)
        for i in range(m): t = i / m; w = R * (1 - .72 * t ** 1.4); pts += [at(t), at(t + .006), at(t + .012)]; rad += [w * .95, w * 1.28, w * .95]; cl += [tone * .8, tone * 1.2, tone * (.7 if i < 2 else .95)]
        k.tube('cane', pts + [at(1)], rad + [.04], 6, cl + [tone], False)
        for i in range(4, 12):
            t = min(.985, i / m + .006); b0 = i * 2.6 + c
            for g in range(2 if i < 11 else 3):
                b = b0 + g * pi + rr.uniform(-.5, .5); dd = V((math.cos(b), math.sin(b), .35)).normalized(); l = rr.uniform(2.0, 3.4) * (1.15 - .35 * t); p0 = at(t); p1 = p0 + dd * l; k.tube('cane', [p0, p0 + dd * l * .55 + UPZ * .2, p1 - UPZ * .35], [.07, .05, .02], 3, tone * .9, False)
                for j in range(7):
                    e = .25 + .75 * (j + .5) / 7; p = p0.lerp(p1, e) - UPZ * .35 * e * e; sg = 1 if j % 2 else -1; side = V((-dd.y, dd.x, 0)); v = (dd * rr.uniform(.5, 1) + side * sg * rr.uniform(.3, 1) + UPZ * rr.uniform(-.75, -.1)).normalized(); Lf = rr.uniform(1.8, 2.8); x = v.cross(UPZ).normalized() * Lf * .13; nn = x.cross(v).normalized(); nn = nn if nn.z > 0 else -nn; g_ = rr.uniform(.3, .8); P = [p, p + v * Lf * .35 - x, p + v * Lf - UPZ * .1 * Lf, p + v * Lf * .35 + x]; P = P if (P[1] - P[0]).cross(P[2] - P[0]).dot(nn) > 0 else P[::-1]; CR.face(k, P, [nn] * 4, [CR.green(g_ - .15), CR.green(g_), CR.green(g_ + .15), CR.green(g_)], [(.5, .5), (.503, .5), (.503, .503), (.5, .503)])
    return k
def cards(k, mat, n, R, s, spread, sd): random.seed(sd); [tuft(k, mat, (R * math.sqrt((i + .5) / n) * math.cos(i * 2.4), R * math.sqrt((i + .5) / n) * math.sin(i * 2.4), -.5), (math.cos(i * 2.4) * spread * U(.4, 1), math.sin(i * 2.4) * spread * U(.4, 1), 1), s * U(.8, 1.15), U(.8, 1.1), (math.cos(i * 1.3), math.sin(i * 1.3), 0)) for i in range(n)]
def reeds(): k = new('reeds'); cards(k, 'reed', 12, 2.3, 6.2, .12, 41); k.ground = .5; return k
def fern_(): k = new('fern_'); cards(k, 'fern', 7, .5, 3.4, .75, 42); lump(k, 'moss', (0, 0, -.1), .7, .5, 7, 3, .5); return k
def ivy():
    """wall ivy from solid leaves; the wall is the plane y 0, leaves reach a little into it"""
    k = new('ivy'); CR.PAL['kind'] = 'bush'; CR.Q.seed(43); random.seed(43); CR.climb(k, lambda x, z: (V((x, -.02, z)), V((0, -1, 0))), 8.5, 12, 34); [k.tube('bark', [(x0, .02, -.3), (x0 * .7 + .2, -.06, 4), (x0 * .4, -.05, 8 + x0)], [.16, .12, .05], 5, .9, True, 1) for x0 in (-1.6, 0, 1.4)]; return k

# ---------- rock
def rock(k, rx, ry, prof, seg=36, amp=.16, crack=.10, sd=0, side='basalt', topm='moss', nz=.62, freq=1.0, c=(0, 0, 0), drift=(0, 0), step=0, zs=.02):
    """closed rock: prof = [(z, scale)] bottom to top, radial noise plus sharp upright cracks; faces that look up get the top material"""
    G = []; c = V(c); zt = prof[-1][0]; zb = prof[0][0]
    for z, s in prof:
        row = []; t = (z - zb) / (zt - zb); ox, oy = drift[0] * t * t, drift[1] * t * t
        for i in range(seg):
            a = 2 * pi * i / seg; u, w = math.cos(a), math.sin(a); f = 1 + amp * NZ.noise(V((u * 1.7 * freq + sd, w * 1.7 * freq + sd, z * zs))) + amp * .5 * NZ.noise(V((u * 4.3 * freq - sd, w * 4.3 * freq, z * zs * 2.2 + sd))); r = abs(NZ.noise(V((u * 3.1 * freq + sd * 2, w * 3.1 * freq, z * zs * .25 + sd)))); f -= crack * max(0, 1 - r * 7); se = (abs(u) ** 3 + abs(w) ** 3) ** (-1 / 3) * .35 + .65; row.append(c + V((ox + rx * s * f * u * se, oy + ry * s * f * w * se, z + (step * NZ.noise(V((u * 2 + sd, w * 2, z * .05))) if zb < z < zt else 0))))
        G.append(row)
    T, Tm = TILE[side], TILE[topm]; per = 2 * pi * max(rx, ry); ur = max(1, round(per / T)); n = len(prof); cen = [sum(r, V()) / seg for r in G]
    for j in range(n - 1):
        for i in range(seg):
            i2 = (i + 1) % seg; q = [G[j][i], G[j][i2], G[j + 1][i2], G[j + 1][i]]; uv = [(i / seg * ur, q[0].z / T), ((i + 1) / seg * ur, q[1].z / T), ((i + 1) / seg * ur, q[2].z / T), (i / seg * ur, q[3].z / T)]; dep = lambda p, jj: .62 + .55 * min(1, max(0, ((p - cen[jj]).length / max(1, (rx + ry) / 2 * prof[jj][1]) - .72) / .45)); cc = [dep(q[0], j), dep(q[1], j), dep(q[2], j + 1), dep(q[3], j + 1)]
            for tri in ((0, 1, 2), (0, 2, 3)):
                p = [q[x] for x in tri]; m = (p[1] - p[0]).cross(p[2] - p[0])
                if m.length < 1e-6: continue
                up = m.normalized().z > nz and p[0].z > zb + 1; k.poly(topm if up else side, p, [(v.x / Tm, v.y / Tm) for v in p] if up else [uv[x] for x in tri], [min(1.05, cc[x] * (1.05 if up else 1)) for x in tri])
    for row, rev, m_ in ((G[0], True, side), (G[-1], False, topm)):
        o = sum(row, V()) / seg
        for i in range(seg): a, b = row[i], row[(i + 1) % seg]; p = [o, b, a] if rev else [o, a, b]; k.poly(m_, p, [(v.x / Tm, v.y / Tm) for v in p], .55 if rev else 1)
    return G
def zz(z0, z1, n, f): return [(z0 + (z1 - z0) * i / n, f(i / n)) for i in range(n + 1)]
def boulder(n, rx, ry, h, sd, m=30):
    """angular block: one closed convex stone with broad facets, moss on what looks up"""
    k = new(n); rr = random.Random(sd); P = []
    for i in range(m): cz = 1 - 2 * (i + .5) / m; q = math.sqrt(1 - cz * cz); a = i * 2.39996 + rr.uniform(-.5, .5); w = rr.uniform(.80, 1.0); e = V((q * math.cos(a), q * math.sin(a), cz)); g = (abs(e.x) ** 5 + abs(e.y) ** 5 + abs(e.z) ** 5) ** -.2; P.append(V((e.x * g * rx * w, e.y * g * ry * w, h * .28 + e.z * g * h * .62 * w)))
    for f in CR.hull([p for p in P]):
        q = [P[x] for x in f]; N = (q[1] - q[0]).cross(q[2] - q[0]).normalized()
        if N.dot(sum(q, V()) / 3 - V((0, 0, h * .28))) < 0: q = q[::-1]; N = -N
        up = N.z > .80; mt = 'moss' if up else 'shoreb'; T = TILE[mt]; ax = max(range(3), key=lambda x: abs(N[x])); u, v = [(1, 2), (0, 2), (0, 1)][ax]; k.poly(mt, q, [(p[u] / T, p[v] / T) for p in q], [.62 + .42 * min(1, max(0, (p.z + h * .2) / h)) for p in q])
    B(k, 0, 0, h * .3, rx * 1.5, ry * 1.5, h * 1.0); return k
def bould_a(): return boulder('bould_a', 4.2, 3.4, 4.0, 5)
def bould_b(): return boulder('bould_b', 7.4, 5.4, 7.6, 9, 38)
def bould_c(): return boulder('bould_c', 2.2, 2.6, 1.9, 14, 22)
def shaft(k, c, R, H, sd, lean=(0, 0), ledges=(.42, .74), top=.62, seg=30):
    """one closed rock shaft: steps in at every ledge, ends in a broken dome"""
    n = 24; P = []
    for i in range(n + 1):
        t = i / n; s_ = 1.16 - .30 * min(1, t * 3); s_ -= sum(.17 * smooth_((t - l) * 26 + .5) for l in ledges); s_ *= 1 if t < .90 else (1 - ((t - .90) / .10) ** 2 * (1 - .34)); P.append((-22 + (H + 22) * (t if t < .90 else .90 + (t - .90) * .7), s_))
    G = rock(k, R, R * .84, P, seg, .30, .17, sd, drift=lean, step=2.6, zs=.03, nz=.56, c=(*c, 0)); return G, P
def smooth_(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def pillar(n, parts, sd):
    """giant sea rock from joined shafts of different height: the lower ones make terraces for trees"""
    k = new(n); k.at['top'] = []
    for i, (x, y, R, H, lean) in enumerate(parts):
        G, P = shaft(k, (x, y), R, H, sd + i * 5, lean, (.40, .70) if i == 0 else (.55,)); c = sum(G[-1], V()) / len(G[-1]); k.at['top'].append([round(c.x, 1), round(c.y, 1), round(min(v.z for v in G[-1]), 1), round(R * P[-1][1] * .8, 1)])
        for j in range(6): a, b = P[int(j * 4)], P[min(24, int(j * 4) + 4)]; t = ((a[0] + b[0]) / 2 + 22) / (H + 22); k.col.append(['c', x + lean[0] * t * t, y + lean[1] * t * t, R * .84 * min(a[1], b[1]) * .92, a[0], b[0]])
    return k
def pil_a(): return pillar('pil_a', [(0, 0, 19, 104, (5, 2)), (15, -7, 13, 46, (2, -2)), (-13, 9, 11, 27, (-1, 1))], 3)
def pil_b(): return pillar('pil_b', [(0, 0, 25, 138, (-8, 4)), (-20, -9, 17, 72, (-4, -2)), (17, 13, 15, 40, (2, 3)), (4, -22, 12, 22, (0, -2))], 8)
def pil_c(): return pillar('pil_c', [(0, 0, 14, 66, (3, -3)), (-11, 7, 9.5, 30, (-1, 1))], 13)
def cliff(n, rx, ry, H, sd):
    """thick closed cliff block, steep front, terraces, mossy tops"""
    k = new(n); f = lambda t: 1.06 - .10 * t - .10 * (t > .34) * min(1, (t - .34) * 12) - .12 * (t > .68) * min(1, (t - .68) * 12) - (.10 if t > .96 else 0); rock(k, rx, ry, zz(-24, H, 22, f), 52, .17, .10, sd, step=5, zs=.018, freq=1.5); return k
def cliff_a(): return cliff('cliff_a', 74, 40, 104, 6)
def cliff_b(): return cliff('cliff_b', 62, 36, 128, 17)
def cliff_c(): return cliff('cliff_c', 82, 42, 84, 26)
def mount(n, rx, ry, H, sd): k = new(n); rock(k, rx, ry, [(-30, 1.0), (0, .96)] + zz(H * .07, H * .97, 17, lambda t: .93 * (1 - t) ** .82 + .035) + [(H, .012)], 60, .34, .20, sd, 'basaltm', 'mossm', .66, 1.35, step=H * .05, zs=.006); return k
def mount_a(): return mount('mount_a', 300, 170, 330, 4)
def mount_b(): return mount('mount_b', 240, 150, 420, 15)
def mount_c(): return mount('mount_c', 340, 180, 250, 23)
def drift_(): k = new('drift_'); random.seed(3); limb_ = lambda P, a, b: k.tube('barkd', curve(P, 4), [a + (b - a) * i / (4 * (len(P) - 1)) for i in range(4 * (len(P) - 1) + 1)], 8, 1, True, None); limb_([(-6, 0, .2), (-2, .6, .75), (3, .1, .8), (7.4, -.6, 1.5)], .85, .22); limb_([(1.6, .3, .8), (3.2, 1.7, 1.7), (4.0, 2.4, 3.0)], .34, .07); limb_([(-2.4, .5, .8), (-3.0, -1.2, 1.5), (-4.2, -2.0, 2.4)], .32, .07); B(k, .5, 0, .6, 12, 1.4, 1.3); return k

# ---------- the tree rule, per type, before any copy is placed
def check_tree(n, k):
    """trunk well into the top crown, a limb at least 2 studs into every clump, no blunt end in sight, every card starts inside a core"""
    def inside(T, p):
        c = 0; q = V(p); d = V((.0137, .0071, 1)).normalized()
        for _ in range(12):
            h = T.ray_cast(q, d)
            if not h[0]: break
            c += 1; q = h[0] + d * 1e-3
        return c % 2 == 1
    K = [(p['bv'], p['hi'], p['c']) for p in k.pads]; bad = []; samp = []
    for P, r0, r1 in k.limbs:
        s = [];  [s.extend([a.lerp(b, i / 10) for i in range(10)]) for a, b in zip(P, P[1:])]; s.append(P[-1]); samp.append((s, sum((b - a).length for a, b in zip(P, P[1:])) / (len(s) - 1), r1))
    dep = []
    for T, zt, c in K: dep.append(max(sum(inside(T, p) for p in s) * st for s, st, _ in samp))
    top = max(range(len(K)), key=lambda i: K[i][1]); s, st, _ = samp[0]; td = sum(inside(K[top][0], p) for p in s) * st
    need = 2.0
    if td < need: bad.append(f'trunk only {td:.1f} in top crown')
    bad += [f'clump {i} held {d:.1f}' for i, d in enumerate(dep) if d < need]
    for i, (s, _, r1) in enumerate(samp):
        if s[-1].z > .2 and not any(inside(T, s[-1]) for T, *_ in K): bad.append(f'limb {i} ends in the open')
    loose = 0
    for p, nxt in zip(k.pads, [x['f0'] for x in k.pads[1:]] + [len(k.fol)]):      # leaves after the body faces, 4 triangles each
        L = k.fol[p['f0'] + p['nb']:nxt]
        for x in range(0, len(L) - 3, 4):
            q = [v for t in L[x:x + 4] for v in t[0]]
            if not any(inside(p['bv'], v) or (p['bv'].find_nearest(v)[3] or 0) < .08 for v in q): loose += 1
    if loose: bad.append(f'{loose} loose cards')
    print(f'TREE {n}: {"FAIL " + "; ".join(bad[:8]) if bad else "PASS"} | clumps {len(K)}, least hold {min(dep):.1f}, trunk in crown {td:.1f}'); return not bad

TREES = dict(umb_a=umb_a, umb_b=umb_b, pine_a=pine_a, pine_b=pine_b, pine_c=pine_c, cyp_a=cyp_a, cyp_b=cyp_b, shrub=shrub)
NATURE = dict(**TREES, bamboo=bamboo, reeds=reeds, fern_=fern_, ivy=ivy, bould_a=bould_a, bould_b=bould_b, bould_c=bould_c, pil_a=pil_a, pil_b=pil_b, pil_c=pil_c, cliff_a=cliff_a, cliff_b=cliff_b, cliff_c=cliff_c, mount_a=mount_a, mount_b=mount_b, mount_c=mount_c, drift_=drift_)
def guarded(n, f):
    def g():
        k = f(); ok = check_tree(n, k)
        if not ok and 'export' in sys.argv: raise SystemExit(f'tree rule failed: {n}, nothing exported')
        return k
    return g
if __name__ == '__main__': run({n: (guarded(n, f) if n in TREES else f) for n, f in NATURE.items()})
