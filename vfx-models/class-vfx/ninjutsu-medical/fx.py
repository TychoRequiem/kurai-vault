"""Shared engine for the ninjutsu / medical clips. Models come from Sculta (.glb); this file only
imports, shades, animates and renders them. Every frame is a pure function of time."""
import bpy, sys, os, math, argparse
import numpy as np
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.RandomState

# ---------------------------------------------------------------- node expressions
class X:
    def __init__(s, sock, g): s.k, s.g = sock, g
    def _m(s, op, *o, clamp=False):
        n = s.g.nt.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
        for i, v in enumerate((s,) + o):
            if isinstance(v, X): s.g.nt.links.new(v.k, n.inputs[i])
            else: n.inputs[i].default_value = v
        return X(n.outputs[0], s.g)
    def __add__(s, o): return s._m('ADD', o)
    __radd__ = __add__
    def __mul__(s, o): return s._m('MULTIPLY', o)
    __rmul__ = __mul__
    def __sub__(s, o): return s._m('SUBTRACT', o)
    def __rsub__(s, o): return (s * -1.0) + o
    def __truediv__(s, o): return s._m('DIVIDE', o)
    def __pow__(s, o): return s._m('POWER', o)
    def abs(s): return s._m('ABSOLUTE')
    def sin(s): return s._m('SINE')
    def cos(s): return s._m('COSINE')
    def asin(s): return s._m('ARCSINE')
    def sqrt(s): return s._m('SQRT')
    def atan2(s, o): return s._m('ARCTAN2', o)
    def min(s, o): return s._m('MINIMUM', o)
    def max(s, o): return s._m('MAXIMUM', o)
    def sat(s): return s._m('ADD', 0.0, clamp=True)
    def exp(s): return s._m('EXPONENT')
    def ss(s, a, b):
        """smoothstep from a to b"""
        n = s.g.nt.nodes.new('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP'
        s.g.nt.links.new(s.k, n.inputs[0])
        lo, hi, t0, t1 = (a, b, 0.0, 1.0) if not (isinstance(a, float) and isinstance(b, float) and a > b) else (b, a, 1.0, 0.0)
        for i, v in ((1, lo), (2, hi), (3, t0), (4, t1)):
            if isinstance(v, X): s.g.nt.links.new(v.k, n.inputs[i])
            else: n.inputs[i].default_value = v
        return X(n.outputs[0], s.g)

class G:
    """one material graph; .knobs are per-frame values"""
    def __init__(s, name, method='BLENDED'):
        s.mat = bpy.data.materials.new(name); s.mat.use_nodes = True
        s.mat.surface_render_method = method; s.mat.use_backface_culling = False
        s.nt = s.mat.node_tree; s.nt.nodes.clear(); s.knobs = {}
    def new(s, t): return s.nt.nodes.new(t)
    def knob(s, name, v=0.0):
        n = s.new('ShaderNodeValue'); n.outputs[0].default_value = v; s.knobs[name] = n.outputs[0]
        return X(n.outputs[0], s)
    def set(s, **kw):
        for k, v in kw.items(): s.knobs[k].default_value = float(v)
    def attr(s, name, kind='GEOMETRY'):
        n = s.new('ShaderNodeAttribute'); n.attribute_name = name; n.attribute_type = kind
        return (*s.split(n.outputs['Color']), X(n.outputs['Alpha'], s))
    def split(s, sock):
        n = s.new('ShaderNodeSeparateXYZ'); s.nt.links.new(sock, n.inputs[0])
        return tuple(X(o, s) for o in n.outputs)
    def obj(s): return s.split(s.new('ShaderNodeTexCoord').outputs['Object'])
    def world(s): return s.split(s.new('ShaderNodeNewGeometry').outputs['Position'])
    def normal(s): return s.split(s.new('ShaderNodeNewGeometry').outputs['Normal'])
    def facing(s, blend=0.5):
        n = s.new('ShaderNodeLayerWeight'); n.inputs[0].default_value = blend
        return X(n.outputs['Facing'], s)
    def back(s): return X(s.new('ShaderNodeNewGeometry').outputs['Backfacing'], s)
    def vec(s, x, y, z):
        n = s.new('ShaderNodeCombineXYZ')
        for i, v in enumerate((x, y, z)):
            if isinstance(v, X): s.nt.links.new(v.k, n.inputs[i])
            else: n.inputs[i].default_value = v
        return n.outputs[0]
    def noise(s, x, y, z, scale=1.0, detail=2.0, rough=0.5, distort=0.0):
        n = s.new('ShaderNodeTexNoise'); n.noise_dimensions = '3D'
        s.nt.links.new(s.vec(x, y, z), n.inputs['Vector'])
        n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail
        n.inputs['Roughness'].default_value = rough; n.inputs['Distortion'].default_value = distort
        o = n.outputs['Fac'] if 'Fac' in n.outputs else n.outputs[0]
        return X(o, s).ss(0.25, 0.75)
    def ramp(s, x, stops, interp='LINEAR'):
        n = s.new('ShaderNodeValToRGB'); s.nt.links.new(x.k, n.inputs[0]); r = n.color_ramp; r.interpolation = interp
        while len(r.elements) < len(stops): r.elements.new(1.0)
        for e, (p, c) in zip(r.elements, stops): e.position = p; e.color = (*c, 1)
        return n.outputs[0]
    def scale(s, col, k):
        n = s.new('ShaderNodeVectorMath'); n.operation = 'SCALE'; s.nt.links.new(col, n.inputs[0])
        if isinstance(k, X): s.nt.links.new(k.k, n.inputs['Scale'])
        else: n.inputs['Scale'].default_value = k
        return n.outputs[0]
    def addc(s, a, b):
        n = s.new('ShaderNodeVectorMath'); n.operation = 'ADD'; s.nt.links.new(a, n.inputs[0]); s.nt.links.new(b, n.inputs[1])
        return n.outputs[0]
    def mixc(s, f, a, b):
        return s.addc(s.scale(a, 1.0 - f), s.scale(b, f))
    def rgb(s, c):
        n = s.new('ShaderNodeRGB'); n.outputs[0].default_value = (*c, 1); return n.outputs[0]
    def out(s, col, alpha=None, extra=None):
        """emission of col, covered by alpha. extra = shader added underneath"""
        o = s.new('ShaderNodeOutputMaterial'); e = s.new('ShaderNodeEmission'); s.nt.links.new(col, e.inputs[0]); sh = e.outputs[0]
        if extra is not None:
            a = s.new('ShaderNodeAddShader'); s.nt.links.new(sh, a.inputs[0]); s.nt.links.new(extra, a.inputs[1]); sh = a.outputs[0]
        if alpha is not None:
            m = s.new('ShaderNodeMixShader'); t = s.new('ShaderNodeBsdfTransparent')
            s.nt.links.new(alpha.k, m.inputs[0]); s.nt.links.new(t.outputs[0], m.inputs[1]); s.nt.links.new(sh, m.inputs[2]); sh = m.outputs[0]
        s.nt.links.new(sh, o.inputs[0]); return s.mat
    def energy(s, d, pal, alpha=1.0, edge=0.10, hot=5.0, body=1.3):
        """crisp banded energy: d<0 empty, thin dark lip, body colour, bright, white core"""
        d = d.sat()
        col = s.ramp(d, pal)
        k = body + d.ss(0.45, 0.95) * hot
        return s.out(s.scale(col, k), d.ss(0.0, edge) * alpha)

BLUE = [(0.0, (0.004, 0.012, 0.09)), (0.13, (0.006, 0.05, 0.42)), (0.32, (0.012, 0.22, 1.0)), (0.58, (0.10, 0.62, 1.0)), (0.85, (0.72, 0.95, 1.0)), (1.0, (1, 1, 1))]
PALE = [(0.0, (0.05, 0.08, 0.45)), (0.3, (0.22, 0.34, 1.0)), (0.65, (0.62, 0.76, 1.0)), (1.0, (1, 1, 1))]
GREEN = [(0.0, (0.0, 0.045, 0.022)), (0.14, (0.002, 0.16, 0.07)), (0.34, (0.012, 0.60, 0.24)), (0.60, (0.16, 1.0, 0.48)), (0.85, (0.72, 1.0, 0.82)), (1.0, (1, 1, 1))]
MINT = [(0.0, (0.02, 0.22, 0.12)), (0.35, (0.12, 0.78, 0.42)), (0.7, (0.62, 1.0, 0.78)), (1.0, (1, 1, 1))]

# ---------------------------------------------------------------- easing
def sat(x): return np.clip(x, 0.0, 1.0)
def ss(a, b, x):
    x = sat((np.asarray(x, float) - a) / (b - a)); return x * x * (3 - 2 * x)
def expo(x, k=6.0):
    """fast in, slow out; 0..1"""
    x = np.maximum(np.asarray(x, float), 0); return (1 - np.exp(-k * x))
def bump(x, a, b, c, d): return ss(a, b, x) * (1 - ss(c, d, x))

# ---------------------------------------------------------------- scene
def load(name):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, 'models', name + '.glb'))
    out = {}
    for o in set(bpy.data.objects) - before:
        if o.type == 'MESH':
            me = o.data.copy(); me.transform(o.matrix_world); out[o.name.split('.')[0]] = me
        bpy.data.objects.remove(o)
    return out

def grid_of(me, keep_up=True):
    """one-sided vertex/face arrays from a Sculta sheet"""
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    faces = [tuple(p.vertices) for p in me.polygons if p.normal.z > 0.5] if keep_up else [tuple(p.vertices) for p in me.polygons]
    key, idx, vv = {}, {}, []
    for f in faces:
        for i in f:
            k = tuple(np.round(co[i], 3))
            if k not in key: key[k] = len(vv); vv.append(co[i])
            idx[i] = key[k]
    return np.array(vv), np.array([[idx[i] for i in f] for f in faces], dtype=object)

class Many:
    """N copies of a flat Sculta sheet in one mesh, re-posed every frame"""
    def __init__(s, name, me, n, mat, seed=0):
        v, f = grid_of(me); s.n, s.m = n, len(v); s.x, s.y = v[:, 0], v[:, 1]
        faces = [tuple(int(i) + k * s.m for i in q) for k in range(n) for q in f]
        s.me = bpy.data.meshes.new(name); s.me.from_pydata(np.zeros((n * s.m, 3)).tolist(), [], faces)
        s.a = s.me.attributes.new('A', 'FLOAT_COLOR', 'POINT'); s.b = s.me.attributes.new('B', 'FLOAT_COLOR', 'POINT')
        s.me.materials.append(mat); s.o = bpy.data.objects.new(name, s.me); bpy.context.collection.objects.link(s.o)
        s.o.visible_shadow = False
        s.seed = rng(seed + 11).rand(n)
    def _put(s, P, alpha, heat, cut, extra):
        one = np.ones((s.n, 1))
        def col(v): return np.broadcast_to(np.asarray(v, float).reshape(-1, 1) if np.ndim(v) == 1 else np.asarray(v, float), (s.n, s.m))
        P = np.where((col(alpha) > 0.002)[..., None], P, P[:, :1, :])
        s.me.vertices.foreach_set('co', P.astype(np.float32).ravel())
        A = np.stack([one * s.x, one * s.y, s.seed[:, None] * np.ones(s.m), col(alpha)], -1)
        B = np.stack([col(heat), col(cut), col(extra), np.ones((s.n, s.m))], -1)
        s.a.data.foreach_set('color', A.astype(np.float32).ravel()); s.b.data.foreach_set('color', B.astype(np.float32).ravel())
        s.me.update()
class Strips(Many):
    def path(s, fn, width, alpha=1.0, heat=0.5, cut=0.0, extra=0.0, side=None, norm=None, cam=None):
        """fn(u) with u shape (1,65) -> (N,65,3); width (N,65) or scalar"""
        L = 65; u = np.linspace(0, 1, L)[None, :]
        P = fn(u); T = np.gradient(P, axis=1)
        T /= np.linalg.norm(T, axis=-1, keepdims=True) + 1e-9
        if norm is not None: S = np.cross(T, norm(u))
        elif side is None:
            c = np.array(cam if cam is not None else bpy.context.scene.camera.matrix_world.translation)
            S = np.cross(T, P - c)
        else: S = np.broadcast_to(side(u), P.shape).copy()
        S /= np.linalg.norm(S, axis=-1, keepdims=True) + 1e-9
        W = np.broadcast_to(width(u) if callable(width) else width, (s.n, L))
        iu = np.round(s.x * (L - 1)).astype(int)
        Q = P[:, iu] + S[:, iu] * (W[:, iu] * s.y[None, :])[..., None]
        if np.ndim(alpha) == 2: alpha = alpha[:, iu]
        if np.ndim(heat) == 2: heat = heat[:, iu]
        if np.ndim(cut) == 2: cut = cut[:, iu]
        s._put(Q, alpha, heat, cut, extra)
class Cards(Many):
    def place(s, C, sx, sy=None, rot=0.0, alpha=1.0, heat=0.5, cut=0.0, extra=0.0):
        """camera-facing cards at centres C (N,3)"""
        m = bpy.context.scene.camera.matrix_world.to_3x3(); R = np.array(m.col[0]); U = np.array(m.col[1])
        sx = np.broadcast_to(sx, (s.n,)); sy = sx if sy is None else np.broadcast_to(sy, (s.n,)); rot = np.broadcast_to(rot, (s.n,))
        x = s.x[None] * sx[:, None]; y = s.y[None] * sy[:, None]; c, q = np.cos(rot)[:, None], np.sin(rot)[:, None]
        s._put(C[:, None, :] + (x * c - y * q)[..., None] * R + (x * q + y * c)[..., None] * U, alpha, heat, cut, extra)

def add(name, me, mat, shadow=False):
    me = me.copy(); me.materials.clear(); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.visible_shadow = shadow; return o
def strip_faces(me, keep):
    import bmesh
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b, geom=[f for f in b.faces if not keep(f)], context='FACES'); b.to_mesh(me); b.free(); return me

# ---------------------------------------------------------------- materials used by both clips
def m_line(pal, name, hot=4.0):
    g = G(name); u, v, sd, al = g.attr('A'); h, cut, ex, _ = g.attr('B')
    d = (1.0 - v.abs()) * 1.1 - cut
    return g.energy(d * (0.45 + h), pal, alpha=al, edge=0.18, hot=hot, body=1.4)
def m_feather(pal, name, su=2.2, sv=2.0, k=1.1, hot=5.0, tail=0.55):
    """pointed streak whose tail (u=0) tears into licks"""
    g = G(name); u, v, sd, al = g.attr('A'); h, cut, ex, _ = g.attr('B')
    n = g.noise(u * su + ex, v * sv + sd * 31.0, sd * 57.0, 1.6, 3.0, 0.55)
    body = 1.0 - v.abs() ** 1.5
    d = body * (0.55 + h) + (n - 0.6) * k * (1.15 - u * tail) - cut * 1.6 - (1.0 - u.ss(0.0, 0.45)) * 0.35
    return g.energy(d, pal, alpha=al, edge=0.08, hot=hot)
def m_ribbon(pal, name, strands=5.0, hot=4.5):
    """broad flowing sheet made of long strands, bright where heat is"""
    g = G(name); u, v, sd, al = g.attr('A'); h, cut, ex, _ = g.attr('B')
    a = g.noise(u * 1.3 - ex, v * strands + sd * 41.0, sd * 23.0, 1.0, 2.0, 0.5)
    b = g.noise(u * 2.6 - ex * 1.6, v * strands * 2.4 + sd * 17.0, sd * 71.0, 1.0, 2.0, 0.55)
    edge = 1.0 - v.abs() ** 2.0
    ends = u.ss(0.0, 0.18) * u.ss(1.0, 0.78)
    d = (a * 0.62 + b * 0.38) * edge.ss(0.0, 0.55) * (0.65 + h) + (h - 0.5) * 0.45 * edge - (1.0 - ends) * 0.9 - cut * 1.2 - 0.20
    return g.energy(d, pal, alpha=al, edge=0.22, hot=hot, body=1.2)
def m_star(pal, name, hot=7.0):
    g = G(name); x, y, sd, al = g.attr('A'); h, cut, ex, _ = g.attr('B')
    q = (x.abs() + 0.0001) ** 0.42 + (y.abs() + 0.0001) ** 0.42
    d = (1.0 - q) * 2.6
    r = (x * x + y * y).sqrt()
    glow = ((1.0 - r * 1.15).max(0.0) ** 3.0) * 0.30
    return g.energy(d.max(0.0) + glow, pal, alpha=al, edge=0.32, hot=hot)
def m_dot(pal, name, hot=5.0):
    g = G(name); x, y, sd, al = g.attr('A'); h, cut, ex, _ = g.attr('B')
    d = 1.0 - (x * x + y * y).sqrt()
    return g.energy(d * (0.7 + h), pal, alpha=al, edge=0.2, hot=hot)
def m_glow(col, name, p=2.6):
    g = G(name); x, y, sd, al = g.attr('A')
    r = (x * x + y * y).sqrt(); a = (1.0 - r).max(0.0) ** p
    return g.out(g.rgb(col), a * al)
def m_solid(name, col, rough=0.8, rim=(0, 0, 0)):
    g = G(name, 'DITHERED'); b = g.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    k = g.knob('rim', 0.0); f = g.facing(0.35)
    g.out(g.scale(g.rgb(rim if any(rim) else (0.5, 0.6, 0.8)), (f ** 2.2) * k), None, b.outputs[0]); return g
def m_dust(name, dark, light, rim):
    """two-tone toon dust that is eaten away by noise. object colour = seed, dissolve, rim light, -"""
    g = G(name, 'DITHERED'); oi = g.new('ShaderNodeObjectInfo'); sd, dis, rl = g.split(oi.outputs['Color'])
    x, y, z = g.obj(); nx, ny, nz = g.normal()
    n = g.noise(x + sd * 40.0, y + sd * 13.0, z, 0.9, 1.0, 0.5)
    l = nx * 0.35 + ny * 0.30 + nz * 0.85 + (n - 0.5) * 0.9
    col = g.mixc(l.ss(0.28, 0.40), g.rgb(dark), g.mixc(l.ss(0.86, 0.96), g.rgb(tuple(0.72 * a + 0.28 * b for a, b in zip(light, dark))), g.rgb(light)))
    f = g.facing(0.5)
    col = g.addc(col, g.scale(g.rgb(rim), rl * f.ss(0.45, 0.8)))
    n2 = g.noise(x * 1.1 + sd * 9.0, y * 1.1, z * 1.1 + sd * 77.0, 0.75, 0.0, 0.5)
    a = (n2 * 0.55 + (nz * 0.5 + 0.5) * 0.45 + (1.0 - f) * 0.15 - dis * 1.2)._m('GREATER_THAN', 0.0)
    return g.out(col, a)

def stage(cam_lens=36, bg=((0.020, 0.023, 0.030), (0.060, 0.066, 0.080)), floor=0.060):
    sc = bpy.context.scene
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sp.inputs[0])
    cr = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(sp.outputs[2], cr.inputs[0]); e = cr.color_ramp.elements
    e[0].position = 0.0; e[0].color = (*bg[1], 1); e[1].position = 0.45; e[1].color = (*bg[0], 1)
    b = nt.nodes.new('ShaderNodeBackground'); nt.links.new(cr.outputs[0], b.inputs[0]); o = nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(b.outputs[0], o.inputs[0])
    def sun(rot, e, col, sh=True):
        l = bpy.data.lights.new('sun', 'SUN'); l.energy = e; l.color = col; l.angle = 0.15; l.use_shadow = sh
        ob = bpy.data.objects.new('sun', l); ob.rotation_euler = [math.radians(a) for a in rot]; sc.collection.objects.link(ob)
    sun((38, -18, 150), 2.6, (1.0, 0.97, 0.92)); sun((-62, 14, 200), 1.6, (0.62, 0.74, 1.0), False)
    # floor: grey tiles fading into the backdrop; effects light it through knobs
    g = G('floor', 'DITHERED'); x, y, z = g.world(); r = (x * x + y * y).sqrt()
    def cell(a): return ((a * math.pi / 1.5).sin())
    chk = (cell(x) * cell(y))._m('GREATER_THAN', 0.0)
    n = g.noise(x, y, 0.0, 0.8, 4.0, 0.6)
    b = g.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value = 0.78; b.inputs['Specular IOR Level'].default_value = 0.0
    base = g.scale(g.rgb((floor, floor * 1.02, floor * 1.08)), 0.82 + chk * 0.22 + n * 0.22)
    fog = r.ss(7.0, 26.0); g.nt.links.new(g.scale(base, 1.0 - fog), b.inputs['Base Color'])
    lc = g.new('ShaderNodeRGB'); g.light_col = lc.outputs[0]
    R, W, A, C = g.knob('R', 1), g.knob('W', 0.6), g.knob('A', 0), g.knob('C', 0)
    q = (r - R) / W; lit = A * ((q * q * -1.0).exp()) + C * ((r * r * -0.22).exp())
    g.out(g.addc(g.scale(g.rgb(bg[1]), fog), g.scale(lc.outputs[0], lit * (0.6 + n * 0.5 + chk * 0.12))), None, b.outputs[0])
    me = bpy.data.meshes.new('floor'); me.from_pydata([(-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)], [], [(0, 1, 2, 3)]); me.materials.append(g.mat)
    fo = bpy.data.objects.new('floor', me); sc.collection.objects.link(fo)
    c = bpy.data.cameras.new('cam'); c.lens = cam_lens; co = bpy.data.objects.new('cam', c); sc.collection.objects.link(co); sc.camera = co
    return g
def look(pos, tgt, roll=0.0):
    c = bpy.context.scene.camera; p, t = Vector(pos), Vector(tgt)
    c.matrix_world = Matrix.Translation(p) @ (t - p).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')
def lamp(name, col, radius=0.4):
    l = bpy.data.lights.new(name, 'POINT'); l.color = col; l.shadow_soft_size = radius; l.use_shadow = False; o = bpy.data.objects.new(name, l); bpy.context.collection.objects.link(o); return o

# ---------------------------------------------------------------- figure
def Rx(*d): 
    """yaw, pitch (forward +), roll in degrees"""
    y, p, r = (math.radians(a) for a in d)
    return Matrix.Rotation(y, 3, 'Z') @ Matrix.Rotation(-p, 3, 'X') @ Matrix.Rotation(r, 3, 'Y')
def frame(z, hint):
    z = z.normalized(); y = hint - z * hint.dot(z)
    y = y.normalized() if y.length > 1e-5 else z.orthogonal().normalized()
    return Matrix((y.cross(z), y, z)).transposed()
class Figure:
    def __init__(s, parts, name, cloth, belt, skin, rim=(0, 0, 0)):
        s.mats = {k: m_solid(name + k, c, rim=rim) for k, c in (('cloth', cloth), ('belt', belt), ('skin', skin))}
        use = dict(pelvis='cloth', belt='belt', chest='cloth', collar='belt', head='skin', band='cloth', uparm='cloth', forearm='belt', hand='skin', thigh='cloth', shin='belt', foot='cloth')
        s.o = {}
        for p, m in use.items():
            for sd in (('L', 'R') if p in ('uparm', 'forearm', 'hand', 'thigh', 'shin', 'foot') else ('',)):
                s.o[p + sd] = add(name + p + sd, parts[p], s.mats[m].mat, True)
    def rim(s, k):
        for m in s.mats.values(): m.set(rim=k)
    def pose(s, p, root=(0, 0, 0), yaw=0.0):
        """p: pel(xyz) prot crot hrot(yaw,pitch,roll) hL hR hdL hdR(finger dir) pnL pnR(palm dir) eL eR(elbow pole) fL fR(xyz) fyL fyR(yaw) - all in root space"""
        M = Matrix.Translation(Vector(root)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); s.w = {}
        def put(n, R, t, mir=False):
            m = R.to_4x4(); m.translation = t
            if mir: m = m @ Matrix.Scale(-1, 4, (1, 0, 0))
            s.o[n].matrix_world = M @ m
        V = lambda k: Vector(p[k]); P = V('pel'); Rp = Rx(*p['prot'])
        put('pelvis', Rp, P); put('belt', Rp, P)
        C = P + Rp @ Vector((0, 0, 0.11)); Rc = Rp @ Rx(*p['crot']); put('chest', Rc, C); put('collar', Rc, C)
        H = C + Rc @ Vector((0, 0.005, 0.47)); Rh = Rc @ Rx(*p['hrot']); put('head', Rh, H); put('band', Rh, H)
        def ik(a, b, l1, l2, pole):
            d = b - a; L = min(d.length, (l1 + l2) * 0.999); d = d.normalized(); b = a + d * L
            x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(l1 * l1 - x * x, 0)); q = pole - d * pole.dot(d)
            return a + d * x + (q.normalized() if q.length > 1e-6 else Vector((0, 0, 1))) * h, b
        for sd, sg in (('L', -1), ('R', 1)):
            S = C + Rc @ Vector((0.205 * sg, 0, 0.345)); T = V('h' + sd); E, T = ik(S, T, 0.29, 0.255, V('e' + sd))
            hint = Rc @ Vector((0, 1, 0)); put('uparm' + sd, frame(S - E, hint), S); put('forearm' + sd, frame(E - T, hint), E)
            fd = Vector(p.get('hd' + sd) or (T - E)); put('hand' + sd, frame(-fd, Vector(p.get('pn' + sd) or (0, 1, 0))), T, sg < 0)
            s.w['h' + sd] = np.array(M @ (T + fd.normalized() * 0.07)); s.w['e' + sd] = np.array(M @ E); s.w['s' + sd] = np.array(M @ S)
            J = P + Rp @ Vector((0.095 * sg, 0, -0.04)); F = V('f' + sd) + Vector((0, 0, 0.085)); Rf = Rx(p.get('fy' + sd, 0), p.get('fp' + sd, 0), 0)
            K, F = ik(J, F, 0.43, 0.43, V('k' + sd) if 'k' + sd in p else Rf @ Vector((0, 1, 0)))
            kh = (Rf @ Vector((0, 1, 0))) ; put('thigh' + sd, frame(J - K, kh), J); put('shin' + sd, frame(K - F, kh + Vector((0, 0, 0.6)) if 'fp' + sd in p else kh), K); put('foot' + sd, Rf, F)
        s.w['c'] = np.array(M @ (C + Rc @ Vector((0, 0.0, 0.25)))); s.w['p'] = np.array(M @ P)
def blend(a, b, k):
    k = float(k); return {q: (tuple((1 - k) * np.array(a[q], float) + k * np.array(b[q], float)) if np.ndim(a[q]) else (1 - k) * a[q] + k * b[q]) for q in a}

# ---------------------------------------------------------------- render loop
def run(update, fps, total, name):
    ap = argparse.ArgumentParser(); ap.add_argument('--frames', default='all'); ap.add_argument('--scale', type=int, default=50); ap.add_argument('--samples', type=int, default=8); ap.add_argument('--out', default='t')
    a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:])
    fr = range(total) if a.frames == 'all' else [int(q) for q in a.frames.split(',')] if ',' in a.frames or a.frames.isdigit() else range(*[int(q) for q in a.frames.split(':')])
    sc = bpy.context.scene; r = sc.render; r.engine = 'BLENDER_EEVEE'; r.resolution_x, r.resolution_y, r.resolution_percentage = 1280, 720, a.scale
    sc.eevee.taa_render_samples = a.samples; sc.view_settings.view_transform = 'Raw' if 'Raw' in {i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items} else 'Standard'
    r.image_settings.file_format = 'HDR'; r.fps = fps
    d = os.path.join(HERE, 'frames', a.out); os.makedirs(d, exist_ok=True)
    import time; t0 = time.time()
    for f in fr:
        sc.frame_set(f); update(f / fps); r.filepath = os.path.join(d, f'{f:04d}.hdr'); bpy.ops.render.render(write_still=True)
    print(f'{name}: {len(fr)} frames {time.time() - t0:.1f}s')
