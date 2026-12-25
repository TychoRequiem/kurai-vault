"""Mist kit core: materials, curved roofs, round walls with real window recesses, shell checks, preview and export.
heavy.ps1 blender <file.py> <log> prev <out> <names> | export <out> <names> | check - <names>.  Front = -Y, z up, studs. z 0 = ground."""
import sys, os, json
D_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D_)
import mlib
from mlib import *
from mlib import Kit, V, U, TILE
from mathutils import noise as NZ
from mathutils.bvhtree import BVHTree
pi = math.pi; UPZ = V((0, 0, 1)); I3 = Matrix.Identity(3)
def rz(a): return Matrix.Rotation(math.radians(a), 3, 'Z')
# material: texture (own tex/ or leaf hd/), tint, studs per tile
MAT = dict(plaster=('lime', (1, .985, .95), 20), plasterg=('lime', (.70, .73, .78), 20), plasterb=('lime', (.58, .74, .90), 20), timber=('drift', (.46, .34, .28), 8), trim=('drift', (.98, .84, .66), 8), board=('lacq', (.24, .44, .68), 8), blue=('lacq', (.17, .33, .60), 8), navy=('lacq', (.13, .19, .30), 8), red=('lacq', (.76, .17, .13), 8), gold=('lacq', (.95, .70, .22), 8),
    tile=('glaze', (.24, .48, .84), 10), tileb=('plate', (.66, .43, .33), 12), plum=('plate', (.52, .25, .31), 12), teal=('plate', (.36, .62, .70), 12), verdi=('plate', (.36, .62, .70), 12), bigblue=('glaze', (.16, .38, .78), 18),
    stone=('block', (1, .98, .95), 14), flag=('pave', (1, .98, .94), 18), moss=('moss', (.98, 1, .62), 14), basalt=('granite', (1, .96, .90), 46), shore=('granite', (.9, .9, .9), 30), bark=('drift', (.62, .46, .36), 10), rope=('linen', (.62, .52, .38), 1.5), cloth=('linen', (.15, .28, .52), 4), sail=('linen', (.90, .87, .78), 6), rust=('linen', (.66, .17, .13), 4), shoreb=('granite', (1, .96, .90), 20), basaltm=('granite', (1, .96, .92), 90), mossm=('moss', (.9, 1, .62), 60), cane=('drift', (.66, .72, .44), 6), barkd=('drift', (.80, .72, .62), 8), reed=('reed', (1, 1, .85), 1), fern=('fern', (1, 1, .82), 1))
CUT = ('reed', 'fern')
PLAIN = dict(iron=((.085, .095, .10), .72, .3), pane=((.10, .19, .28), .10, 0), paper=((.93, .80, .52), .8, 0), bronze=(( .30, .22, .11), .4, .8), fish=((.20, .28, .33), .3, .2), straw=((.48, .42, .27), .9, 0), leafy=((.018, .034, .024), 1, 0), dusk=((.30, .37, .40), .8, 0), pale=((.62, .64, .60), .8, 0), ember=((1, .32, .06), .8, 0))
TILE.clear(); TILE.update({m: v[2] for m, v in MAT.items()}); TILE.update({m: 8 for m in PLAIN})
HD = D_ + '/../leaf/hd/'
def materials():
    M = {}
    for m, (t, tint, _) in MAT.items():
        k = bpy.data.materials.new('M_' + m); k.use_nodes = True; nt = k.node_tree; bs = nt.nodes['Principled BSDF']; M[m] = k; base = (D_ + '/tex/' if os.path.exists(f'{D_}/tex/{t}_color.png') else HD) + t
        def tx(f, cs): n = nt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(f'{base}_{f}.png', check_existing=True); n.image.colorspace_settings.name = cs; return n
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; nt.links.new(tx('color', 'sRGB').outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*[c ** 2.2 for c in tint], 1)
        vc = nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name = 'Col'; m2 = nt.nodes.new('ShaderNodeMix'); m2.data_type = 'RGBA'; m2.blend_type = 'MULTIPLY'; m2.inputs[0].default_value = 1; nt.links.new(mx.outputs[2], m2.inputs[6]); nt.links.new(vc.outputs[0], m2.inputs[7]); nt.links.new(m2.outputs[2], bs.inputs['Base Color'])
        if t in CUT: nt.links.new(tx('color', 'sRGB').outputs[1], bs.inputs['Alpha'])
        nt.links.new(tx('roughness', 'Non-Color').outputs[0], bs.inputs['Roughness']); nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tx('normal', 'Non-Color').outputs[0], nm.inputs[1]); nt.links.new(nm.outputs[0], bs.inputs['Normal'])
    k = bpy.data.materials.new('M_leaf4'); k.use_nodes = True; nt = k.node_tree; bs = nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value = .88; M['leaf4'] = k; TILE['leaf4'] = 1; vc = nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name = 'Col'; gm = nt.nodes.new('ShaderNodeGamma'); gm.inputs[1].default_value = 2.2; nt.links.new(vc.outputs[0], gm.inputs[0]); tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(D_ + '/tex/puff_color.png'); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; nt.links.new(tx.outputs[0], mx.inputs[6]); nt.links.new(gm.outputs[0], mx.inputs[7]); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])
    nx = nt.nodes.new('ShaderNodeTexImage'); nx.image = bpy.data.images.load(D_ + '/tex/puff_normal.png'); nx.image.colorspace_settings.name = 'Non-Color'; nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(nx.outputs[0], nm.inputs[1]); nt.links.new(nm.outputs[0], bs.inputs['Normal'])
    for m, (c, r, mt) in PLAIN.items():
        k = bpy.data.materials.new('M_' + m); k.use_nodes = True; bs = k.node_tree.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value = (*c, 1); bs.inputs['Roughness'].default_value = r; bs.inputs['Metallic'].default_value = mt; M[m] = k
        if m in ('paper', 'ember'): bs.inputs['Emission Color'].default_value = (*c, 1); bs.inputs['Emission Strength'].default_value = 1.3
    return M

# ---------- helpers
def merge(k, src, at=(0, 0, 0), rot=0, s=1.0):
    """add another kit's polygons, turned by rot degrees round z and moved"""
    R = rz(rot) if not isinstance(rot, Matrix) else rot; t = V(at)
    for m, L in src.m.items(): k.m.setdefault(m, []).extend([([R @ (V(p) * s) + t for p in q[0]], *q[1:]) for q in L])
    return k
def spin(k, a): q = Kit(k.name); merge(q, k, (0, 0, 0), a); k.m = q.m; return k
def fq(k, mat, pts, n, col=1.0, grain=None):
    p = [V(q) for q in pts]; m = (p[1] - p[0]).cross(p[2] - p[0]) + ((p[2] - p[0]).cross(p[3] - p[0]) if len(p) > 3 else V((0, 0, 0))); c = list(col) if isinstance(col, (list, tuple)) else [col] * len(p)
    f = m.dot(V(n)) > 0; k.quad(mat, p if f else p[::-1], c if f else c[::-1], grain)
def swap(k, a, b): k.m.setdefault(b, []).extend(k.m.pop(a, [])); return k
def lamp(k, x, y, z, s=1.0, hook=True):
    """hanging lantern: iron cage round a glowing paper drum; z = where it hangs from"""
    if hook: k.tube('iron', [(x, y, z), (x, y, z - .75 * s)], .06 * s, 5, 1, True, 1)
    k.ring('iron', [(0, z - .95 * s), (.62 * s, z - .95 * s), (.18 * s, z - .55 * s), (0, z - .55 * s)][::1], 14, (x, y), 1); k.ring('paper', [((.44 + .07 * math.sin(pi * i / 8)) * s * (1 if i % 2 else .96), z - (2.5 - 1.57 * i / 8) * s) for i in range(9)], 16, (x, y), 1, [1.0 if i % 2 else .76 for i in range(9)])
    k.ring('iron', [(0, z - 2.72 * s), (.56 * s, z - 2.72 * s), (.56 * s, z - 2.48 * s), (0, z - 2.48 * s)], 14, (x, y), 1)
    for i in range(4): a = pi / 4 + pi / 2 * i; c, q = math.cos(a) * .54 * s, math.sin(a) * .54 * s; k.beam('iron', (x + c, y + q, z - 2.5 * s), (x + c, y + q, z - .90 * s), .09 * s, None, 0)
def rope(k, a, b, sag=1.0, r=.09, n=8, mat='rope'):
    a, b = V(a), V(b); k.tube(mat, [a.lerp(b, i / n) - UPZ * sag * 4 * (i / n) * (1 - i / n) for i in range(n + 1)], r, 5, 1, True, 1)
def arcpts(a0, a1, n): return [a0 + (a1 - a0) * i / n for i in range(n + 1)]

class Hull:
    """roof like an upturned boat: ridge along X, concave slopes, eaves and ridge sweep up towards both ends"""
    def __init__(s, L, W, z, rise, eave=2.4, over=2.2, prow=1.6, lift=1.5, lifte=.7, curve=1.35, off=0.0, c=(0, 0)):
        s.L, s.W, s.z, s.rise, s.eave, s.over, s.prow, s.lift, s.lifte, s.cv, s.off, s.c = L, W, z, rise, eave, over, prow, lift, lifte, curve, off, c; s.th = .5
    def S(s, u, v, sd):
        hw = s.W / 2 + s.eave; y = sd * hw * (1 - v) + s.off * v; f = .35 * v + .65 * v ** s.cv; slope0 = s.rise * (.35 + .65 * 0) / hw; ze = s.z - s.eave * (s.rise / hw) * .62 + .9 + s.lifte * abs(u) ** 3; zr = s.z + s.rise + .9 + s.lift * abs(u) ** 3
        return V((s.c[0] + u * (s.L / 2 + s.over + s.prow * v), s.c[1] + y, ze + (zr - ze) * f))
    def under(s, x, y):
        """height of the roof's under side above point x,y (building coordinates)"""
        y0 = y - s.c[1]; sd = 1 if y0 >= s.off else -1; hw = s.W / 2 + s.eave; lo, hi = 0, 1
        for _ in range(30):
            v = (lo + hi) / 2; yy = sd * hw * (1 - v) + s.off * v
            if (yy - y0) * sd > 0: lo = v
            else: hi = v
        u = (x - s.c[0]) / (s.L / 2 + s.over + s.prow * v); return s.S(u, v, sd).z - s.th * 1.12
    def roof(s, k, mat='tile', nx=6, ny=4, barge=True, ridge=True, tail=True):
        T = TILE[mat]
        for sd in (-1, 1):
            G = [[s.S(-1 + 2 * i / nx, j / ny, sd) for j in range(ny + 1)] for i in range(nx + 1)]; N = [[None] * (ny + 1) for _ in range(nx + 1)]; vl = [0]
            for j in range(ny): vl.append(vl[-1] + (G[0][j + 1] - G[0][j]).length)
            for i in range(nx + 1):
                for j in range(ny + 1): a = G[min(i + 1, nx)][j] - G[max(i - 1, 0)][j]; b = G[i][min(j + 1, ny)] - G[i][max(j - 1, 0)]; n = a.cross(b).normalized(); N[i][j] = n if n.z > 0 else -n
            B = [[G[i][j] - N[i][j] * s.th for j in range(ny + 1)] for i in range(nx + 1)]; u0 = random.random(); sh = [.92, 1, 1, .97, .85]
            for i in range(nx):
                for j in range(ny):
                    q = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; uv = [(sd * p.x / T + u0, vl[jj] / T) for p, jj in zip(q, (j, j, j + 1, j + 1))]; c = [sh[j * 4 // ny], sh[j * 4 // ny], sh[(j + 1) * 4 // ny], sh[(j + 1) * 4 // ny]]
                    if sd > 0: q, uv, c = q[::-1], uv[::-1], c[::-1]
                    k.poly(mat, q, uv, c); w = [B[i][j], B[i + 1][j], B[i + 1][j + 1], B[i][j + 1]]; fq(k, 'timber', w, (0, 0, -1), .6, (0, 1, 0))
                fq(k, 'timber', [B[i][0], B[i + 1][0], G[i + 1][0], G[i][0]], (0, sd, 0), .8, (1, 0, 0))
            for i, sx in ((0, -1), (nx, 1)):
                for j in range(ny): fq(k, 'timber', [B[i][j], B[i][j + 1], G[i][j + 1], G[i][j]], (sx, 0, 0), .8, (0, 1, 1))
                if barge:
                    for j in range(ny): a, b = G[i][j] + V((sx * .12, 0, -.28)), G[i][j + 1] + V((sx * .12, 0, -.28)); d = (b - a).normalized(); k.beam('timber', a - d * .06, b + d * .06, .34, 1.0, 0, .95)
            if tail:
                m = int(s.L // 3)
                for i in range(m + 1):
                    x = s.c[0] - s.L / 2 + s.L * i / m; hw = s.W / 2; a = V((x, s.c[1] + sd * (hw - .3), 0)); a.z = s.under(x, a.y) - .16; b = V((x, s.c[1] + sd * (hw + s.eave - .45), 0)); b.z = s.under(x, b.y) - .16; k.beam('timber', a, b, .34, .46, 0, .75)
        for sd in (-1, 1):                                       # wall plate: closes the slot between wall top and roof
            y = s.c[1] + sd * (s.W / 2 - .02); xs = [s.c[0] - s.L / 2 + s.L * i / nx for i in range(nx + 1)]
            for a, b in zip(xs, xs[1:]): [fq(k, 'timber', [(a, y - sd * o, s.z - .35), (b, y - sd * o, s.z - .35), (b, y - sd * o, s.under(b, y) + .22), (a, y - sd * o, s.under(a, y) + .22)], (0, sd * q, 0), .6, (1, 0, 0)) for o, q in ((0, 1), (.3, -1))]
        if ridge:
            P = [s.S(-1 + 2 * i / nx, 1, 1) + UPZ * .12 for i in range(nx + 1)]
            for a, b in zip(P, P[1:]): d = (b - a).normalized(); k.beam('timber', a - d * .05, b + d * .05, 1.15, .62, .1)
            for p, q in ((P[0], P[1]), (P[-1], P[-2])): d = (p - q).normalized(); e = p + d * .9 + UPZ * .5; k.beam('timber', p - d * .5, e, .8, .8, .12); k.beam('timber', e - d * .15, e + d * .5 + UPZ * 1.15, .6, .62, .1)
    def gable(s, k, x, sx, mat='plaster', y0=None, y1=None, z=None, n=10):
        """wall above the eaves, closed up to the under side of the roof"""
        T = TILE[mat]; y0 = -s.W / 2 + s.c[1] if y0 is None else y0; y1 = s.W / 2 + s.c[1] if y1 is None else y1; z = s.z if z is None else z; ys = sorted({y0 + (y1 - y0) * i / n for i in range(n + 1)} | {s.off + s.c[1]})
        for a, b in zip(ys, ys[1:]): q = [V((x, a, z)), V((x, b, z)), V((x, b, max(z, s.under(x, b) + .25))), V((x, a, max(z, s.under(x, a) + .25)))]; uv = [(p.y / T, p.z / T) for p in q]; q, uv = (q, uv) if sx > 0 else (q[::-1], uv[::-1]); k.poly(mat, q, uv, [1, 1, .7, .7] if sx > 0 else [.7, .7, 1, 1])

def slab(k, mat, w, d, z0, z1, c=(0, 0), batter=0.0, top=True, col=(.62, 1), bev=.18):
    """rectangular footing with leaning sides and a chamfered top edge"""
    T = TILE[mat]; h = [(w / 2 + batter, d / 2 + batter, z0), (w / 2, d / 2, z1 - bev), (w / 2 - bev, d / 2 - bev, z1)]; cs = [col[0], col[1], col[1]]
    for j in range(2):
        for (sx, sy), (ex, ey) in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
            P = lambda i, x, y: V((c[0] + h[i][0] * x, c[1] + h[i][1] * y, h[i][2])); q = [P(j, sx, sy), P(j, ex, ey), P(j + 1, ex, ey), P(j + 1, sx, sy)]; k.poly(mat, q, [((p.x if sx != ex else p.y) / T, p.z / T) for p in q], [cs[j], cs[j], cs[j + 1], cs[j + 1]])
    if top: X, Y, Z = h[2]; k.quad(mat, [(c[0] - X, c[1] - Y, Z), (c[0] + X, c[1] - Y, Z), (c[0] + X, c[1] + Y, Z), (c[0] - X, c[1] + Y, Z)], .95, (0, 1, 0))
class Fr:
    """frame on a wall: f(u along, o outwards, h up)"""
    def __init__(s, p, n): s.p, s.n = V(p), V(n).normalized(); s.d = V((-s.n.y, s.n.x, 0)); s.R = Matrix((s.d, -s.n, UPZ)).transposed()
    def __call__(s, u, o, h): return s.p + s.d * u + s.n * o + UPZ * h
def rfr(R, a, z, c=(0, 0)): a = math.radians(a); return Fr((c[0] + R * math.cos(a), c[1] + R * math.sin(a), z), (math.cos(a), math.sin(a), 0))
def wframe(k, f, w, h, lit=False, dep=.6, sill=True, bars=1, cross=2, fr='timber', fw=.38, shut=0, dbl=False):
    """window dressing in a recess: pane at the back, frame, sill, bars; the wall must be open here"""
    k.quad('paper' if lit else 'pane', [f(-w / 2 - .05, -dep, -.05), f(w / 2 + .05, -dep, -.05), f(w / 2 + .05, -dep, h + .05), f(-w / 2 - .05, -dep, h + .05)], [1, 1, .72, .72])
    for sx in (-1, 1): k.box(fr, f(sx * (w / 2 + fw / 2 - .08), .02, h / 2), (fw, .42, h + .02), f.R, 0)
    if dbl:
        q = [f(-w / 2 - .05, -dep - .06, -.05), f(w / 2 + .05, -dep - .06, -.05), f(w / 2 + .05, -dep - .06, h + .05), f(-w / 2 - .05, -dep - .06, h + .05)]; k.quad('paper' if lit else 'dusk', q[::-1], [.72, 1, 1, .8])
        for sx in (-1, 1): k.box(fr, f(sx * (w / 2 + .12), -.78, h / 2), (.4, .3, h + .02), f.R, 0)
        for zz in (-.14, h + .14): k.box(fr, f(0, -.80, zz), (w + .7, .38, .32), f.R, 0)
        for i in range(bars): k.box(fr, f(-w / 2 + w * (i + 1) / (bars + 1), -dep - .14, h / 2), (.13, .12, h), f.R, 0)
    k.box(fr, f(0, .06, h + fw / 2 - .04), (w + 2 * fw + .3, .56, fw), f.R, .05);
    if sill: k.box(fr, f(0, .16, -.14), (w + 2 * fw + .4, .84, .32), f.R, .05)
    for i in range(bars): k.box(fr, f(-w / 2 + w * (i + 1) / (bars + 1), -dep + .12, h / 2), (.15, .16, h), f.R, 0)
    for i in range(cross): k.box(fr, f(0, -dep + .11, h * (i + 1) / (cross + 1)), (w, .10, .13), f.R, 0)
    if shut:
        for sx in ((-1, 1) if shut == 2 else (shut // abs(shut),)): x = sx * (w * .75 + fw); k.box('board', f(x, .16, h / 2), (w * .5, .16, h + .1), f.R, .03, grain=(0, 0, 1)); [k.box('timber', f(x, .27, h * q), (w * .44, .1, .26), f.R, 0) for q in (.2, .8)]
def rwall(k, mat, R0, R1, z0, z1, holes=(), seg=36, t=.7, c=(0, 0), cols=(.95, 1.0), nz=3):
    """round wall with real openings. holes = (angle deg, width, z bottom, z top). Radius goes linearly R0..R1"""
    T = TILE[mat]; Rz = lambda z: R0 + (R1 - R0) * (z - z0) / (z1 - z0); ur = max(1, round(2 * pi * R0 / T)); H = [(math.radians(a) % (2 * pi), w / 2 / Rz((b + e) / 2), b, e) for a, w, b, e in holes]
    A = sorted({round(2 * pi * i / seg, 5) for i in range(seg)} | {round((a + s * h) % (2 * pi), 5) for a, h, _, _ in H for s in (-1, 1)}); B = [A[0]]
    edge = {round((a + s * h) % (2 * pi), 5) for a, h, _, _ in H for s in (-1, 1)}
    for a in A[1:]:
        if a - B[-1] < .02 and a not in edge: continue
        if a - B[-1] < .02 and B[-1] not in edge: B[-1] = a; continue
        B.append(a)
    Z = sorted({round(z0 + (z1 - z0) * i / nz, 4) for i in range(nz + 1)} | {round(q, 4) for h in H for q in h[2:]}); P = lambda r, a, z: V((c[0] + r * math.cos(a), c[1] + r * math.sin(a), z)); cl = lambda z: cols[0] + (cols[1] - cols[0]) * min(1, (z - z0) / max(.1, min(4, z1 - z0)))
    def inh(a, z): return any(abs((a - h[0] + pi) % (2 * pi) - pi) < h[1] - 1e-4 and h[2] < z < h[3] for h in H)
    for i in range(len(B)):
        a, b = B[i], B[(i + 1) % len(B)] + (2 * pi if i == len(B) - 1 else 0)
        for z, y in zip(Z, Z[1:]):
            if inh((a + b) / 2, (z + y) / 2): continue
            k.poly(mat, [P(Rz(z), a, z), P(Rz(z), b, z), P(Rz(y), b, y), P(Rz(y), a, y)], [(a / 2 / pi * ur, z / T), (b / 2 / pi * ur, z / T), (b / 2 / pi * ur, y / T), (a / 2 / pi * ur, y / T)], [cl(z), cl(z), cl(y), cl(y)])
    for a, h, b, e in H:
        n = V((math.cos(a), math.sin(a), 0)); d = V((-n.y, n.x, 0))
        for s in (-1, 1): q = a + s * h; fq(k, mat, [P(Rz(b), q, b), P(Rz(b) - t - .3, q, b), P(Rz(e) - t - .3, q, e), P(Rz(e), q, e)], d * -s, .7)
        for z, s in (((b, 1), (e, -1)) if b > z0 + .01 else ((e, -1),)): fq(k, mat, [P(Rz(z), a - h, z), P(Rz(z), a + h, z), P(Rz(z) - t - .3, a + h, z), P(Rz(z) - t - .3, a - h, z)], (0, 0, s), .6 if s < 0 else .85)
    return Rz
def ribroof(k, prof, seg=32, c=(0, 0), ribs=8, mat='verdi', under=True, tails=0, wall=None):
    """round metal roof from the eave (first) to the top (last): plates, dark under side, rolled ribs, rafter ends"""
    k.ring(mat, prof, seg, c, None, [.9] + [1] * (len(prof) - 2) + [.85]); R, z = prof[0]; r1, z1 = prof[-1]
    if under: k.ring('timber', [(wall or r1 * .9, z - .15), (R - .35, z - .55), (R, z - .4), (R, z)], seg, c, None, [.45, .7, .85, .9])
    for i in range(ribs): a = 2 * pi * (i + .5) / ribs; k.tube(mat, [V((c[0] + r * math.cos(a), c[1] + r * math.sin(a), h + .12)) for r, h in prof], .24, 6, .9, True, 1)
    for i in range(tails): a = 2 * pi * i / tails; q = V((math.cos(a), math.sin(a), 0)); k.beam('timber', V((c[0], c[1], z - .72)) + q * (wall or r1 * .95), V((c[0], c[1], z - .72)) + q * (R - .8), .36, .5, 0, .75)
def leaf(k, x, y, z, a=0, w=.62, h=.88, n=1, ink=True, bend=.05):
    """written sheet(s) at real size: thin, ends lifting a little, ink columns; z = table top"""
    for q in range(n):
        R = rz(a + q * 11); P = lambda u, v, t=0: V((x + q * .07, y + q * .05, z + .012 + q * .02)) + R @ V((u * w, v * h, t)); e = (-.5, -.28, .28, .5); t = (bend, 0, 0, bend * 1.6)
        for i in range(3): p = [P(-.5, e[i], t[i]), P(.5, e[i], t[i]), P(.5, e[i + 1], t[i + 1]), P(-.5, e[i + 1], t[i + 1])]; k.poly('sail', p, [(v.x / 6, v.y / 6) for v in p], [.9, .9, 1, 1]); k.poly('sail', p[::-1], [(v.x / 6, v.y / 6) for v in p[::-1]], .6)
        if ink and q == n - 1: [k.quad('ink', [P(u - .035, v0, .012), P(u + .035, v0, .012), P(u + .035, .30, .012), P(u - .035, .30, .012)], 1) for u, v0 in ((-.3, -.24), (-.1, -.10), (.1, -.24), (.3, .02))]
def lump(k, mat, p, r, h, seg=9, sd=0, sink=.3, col=1.0):
    """closed soft mound (moss, bush core, stone)"""
    p = V(p); T = TILE[mat]; pr = [(0, -sink), (r, -sink), (r * 1.04, h * .25), (r * .8, h * .68), (r * .42, h * .94), (0, h)]; G = [[p + V((x * math.cos(a) * (w := 1 + .22 * NZ.noise(V((math.cos(a) * 1.3 + sd, math.sin(a) * 1.3, z * .5 + sd)))), x * math.sin(a) * w, z)) for a in [2 * pi * i / seg for i in range(seg)]] for x, z in pr]; cs = [.5, .6, .85, 1, 1.05, 1.05]
    for j in range(len(pr) - 1):
        for i in range(seg):
            q = [G[j][i], G[j][(i + 1) % seg], G[j + 1][(i + 1) % seg], G[j + 1][i]]; cc = [cs[j], cs[j], cs[j + 1], cs[j + 1]]
            if j == 0: q, cc = q[1:], cc[1:]
            elif j == len(pr) - 2: q, cc = q[:3], cc[:3]
            k.poly(mat, q, [(v.x / T, (v.y + v.z) / T) for v in q], [x * col for x in cc])

# ---------- checks per connected shell
def shells(objs):
    """[(material, verts, faces)] for every connected shell of a model"""
    import bmesh; out = []
    for o in objs:
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.002); bm.faces.ensure_lookup_table(); seen = set(); M = o.matrix_world
        for f in bm.faces:
            if f.index in seen: continue
            st = [f]; seen.add(f.index); F = []
            while st:
                g = st.pop(); F.append(g)
                for v in g.verts:
                    for h in v.link_faces:
                        if h.index not in seen: seen.add(h.index); st.append(h)
            ix = {}; vs = []; fs = []; op = 0
            for g in F:
                r = []
                for v in g.verts:
                    if v.index not in ix: ix[v.index] = len(vs); vs.append(M @ v.co)
                    r.append(ix[v.index])
                fs.append(r); op += sum(len(e.link_faces) == 1 for e in g.edges)
            out.append((o.name.split('__')[1], vs, fs, op))
        bm.free()
    return out
def check(name, objs, ground=.35, hang=()):
    """floating shells and doubled faces. Shells count as joined when they cut each other or lie closer than .05"""
    S = shells(objs); T = [BVHTree.FromPolygons(v, f, epsilon=0) for _, v, f, _ in S]; lo = [V([min(p[i] for p in v) for i in range(3)]) for _, v, _, _ in S]; hi = [V([max(p[i] for p in v) for i in range(3)]) for _, v, _, _ in S]; n = len(S); adj = [[] for _ in S]; zf = []
    order = sorted(range(n), key=lambda i: lo[i].x)
    for ii, i in enumerate(order):
        for j in order[ii + 1:]:
            if lo[j].x > hi[i].x + .05: break
            if any(lo[j][a] > hi[i][a] + .05 or lo[i][a] > hi[j][a] + .05 for a in (1, 2)): continue
            a, b = (i, j) if len(S[i][1]) <= len(S[j][1]) else (j, i); con = bool(T[i].overlap(T[j])) or any(T[b].find_nearest(p, .05)[0] for p in S[a][1]) or any(T[a].find_nearest(p, .05)[0] for p in S[b][1])
            if not con: c = sum(S[a][1], V()) / len(S[a][1]); h = T[b].ray_cast(c, V((0, 0, 1))); h2 = T[b].ray_cast(c, V((0, 0, -1))); con = bool(h[0] and h2[0] and S[b][3] == 0 and h[1].z > 0 and h2[1].z < 0)
            if con: adj[i].append(j); adj[j].append(i)
            if not con: continue
            for f in S[a][2]:
                p = [S[a][1][q] for q in f]; c = sum(p, V()) / len(p); nn = (p[1] - p[0]).cross(p[2] - p[0]); ar = nn.length
                if ar < .12: continue
                nn.normalize(); q = T[b].find_nearest(c, .012)
                if q[0] and q[1].dot(nn) > .999: zf.append((S[a][0], S[b][0], [round(x, 1) for x in c], round(ar, 1)))
    ok = {i for i in range(n) if lo[i].z <= ground}; st = list(ok)
    while st:
        for j in adj[st.pop()]:
            if j not in ok: ok.add(j); st.append(j)
    fl = [(S[i][0], [round(x, 1) for x in (lo[i] + hi[i]) / 2], [round(x, 1) for x in hi[i] - lo[i]]) for i in range(n) if i not in ok]
    print(f'CHECK {name}: shells {n}, floating {len(fl)}, doubled faces {len(zf)}, open shells {sum(s[3] > 0 for s in S)}')
    for x in fl[:14]: print('   FLOAT', *x)
    for x in zf[:10]: print('   DOUBLE', *x)
    return fl, zf

# ---------- run
def split(k, M, cap=17500):
    for m, L in list(k.m.items()):
        if sum(len(p[0]) - 2 for p in L) <= cap: continue
        parts = [[]]; t = 0
        for p in L:
            if t > cap: parts.append([]); t = 0
            parts[-1].append(p); t += len(p[0]) - 2
        for i, q in enumerate(parts): n = m if i == 0 else m + str(i + 1); k.m[n] = q; M[n] = M[m]; TILE[n] = TILE[m]
def world():
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); w['k'] = 1; sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.45, .62, .86, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .85
    l = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); l.data.energy = 3.1; l.data.angle = .02; l.data.color = (1, .95, .86); l.rotation_euler = (math.radians(48), 0, math.radians(-32)); sc.collection.objects.link(l)
def sheet(files, path, cols=2):
    import subprocess; c = "import sys;from PIL import Image;f=sys.argv[3:];n=int(sys.argv[2]);I=[Image.open(x).convert('RGB') for x in f];w,h=I[0].size;s=Image.new('RGB',(w*n,h*((len(I)+n-1)//n)));[s.paste(i.resize((w,h)),(k%n*w,k//n*h)) for k,i in enumerate(I)];s.save(sys.argv[1],quality=86)"; subprocess.run(['python', '-c', c, path, str(cols), *files], check=True); [os.remove(f) for f in files]
def run(KIT, floor='flag'):
    a = sys.argv[sys.argv.index('--') + 1:]; mode, out_, names = a[0], a[1], a[2]; bpy.ops.wm.read_factory_settings(use_empty=True); M = materials(); names = list(KIT) if names == 'all' else names.split(','); R = {}; KK = {}
    for n in names:
        random.seed(sum(map(ord, n))); k = KIT[n](); k.name = n; c = bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); KK[n] = k; split(k, M); R[n] = k.build(M, c, 38)
        if k.__dict__.get('fol'): import crown; lf = crown.make_leaf(k, M['leaf4']); c.objects.link(lf); R[n].append(lf)
        t = tris(R[n]); print('TRI', n, sum(t.values()), {q.split('__')[1]: v for q, v in t.items()})
    if mode in ('check', 'export'):
        for n in names: check(n, R[n], getattr(KK[n], 'ground', .35))
    if mode == 'export':
        P = {}
        for n in names:
            for o in R[n]: v = [x.co for x in o.data.vertices]; lo = [min(p[i] for p in v) for i in range(3)]; hi = [max(p[i] for p in v) for i in range(3)]; P[o.name] = [round(x, 4) for x in ((lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2, -(lo[1] + hi[1]) / 2, hi[0] - lo[0], hi[2] - lo[2], hi[1] - lo[1])]
        json.dump(dict(pos=P, col={n: getattr(KK[n], 'col', []) for n in names}, at={n: getattr(KK[n], 'at', {}) for n in names}), open(f'{D_}/exp/{out_}.json', 'w')); export([o for n in names for o in R[n]], f'{D_}/exp/{out_}.glb', False); return
    if mode != 'prev': return
    for n in names: check(n, R[n], getattr(KK[n], 'ground', .35))
    world(); g = Kit('floor'); z = -.02; g.quad(floor, [(-400, -400, z), (400, -400, z), (400, 400, z), (-400, 400, z)]); g.build(M); fs = []
    for n in names:
        for m in names:
            for o in R[m]: o.hide_render = m != n
        lo = V([min(v.co[i] for o in R[n] for v in o.data.vertices) for i in range(3)]); hi = V([max(v.co[i] for o in R[n] for v in o.data.vertices) for i in range(3)]); lo.z = max(lo.z, 0); c = (lo + hi) / 2; s = max((hi - lo).length, 6)
        V_ = getattr(KK[n], 'views', None) or [((c.x - s * .55, c.y - s * .95, c.z + s * .22), c), ((c.x + s * 1.05, c.y + s * .5, c.z + s * .55), c), ((c.x + (hi.x - lo.x) * .3, lo.y - min(26, s * .55), lo.z + 5.5), (c.x - (hi.x - lo.x) * .05, c.y, lo.z + min(10, (hi.z - lo.z) * .4))), ((c.x - s * .6, c.y + s * .95, c.z + s * .1), c)]
        for i, (p, q) in enumerate(V_): f = f'{D_}/chk/_{n}_{i}.jpg'; preview(f, p, q, 28, (900, 620)); fs.append(f)
    sheet(fs, f'{D_}/chk/{out_}.jpg', 4 if len(names) > 1 else 2)
