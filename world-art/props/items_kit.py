"""Shared helpers for the small item models (2026-12-22). Textures: numpy + PIL. Meshes: headless Blender.
Meshes are written in Roblox axes (x right, y up, z back) and converted on export."""
import math, os
D = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- textures
class Atlas:
    """Regions are painted at 2x and shrunk. px = (x, y, w, h) in a 1024 sheet, y from the top."""
    def __init__(s, name, size=1024, seed=1):
        import numpy as np
        s.np = np; s.name = name; s.S = size; s.r = np.random.default_rng(seed)
        s.C = np.full((size, size, 3), .25); s.M = np.zeros((size, size)); s.R = np.full((size, size), .7); s.N = np.zeros((size, size, 3)); s.N[..., 2] = 1; s.N[..., :2] = 0
    def grid(s, w, h):
        np = s.np; y, x = np.mgrid[0:h, 0:w]; return (x + .5) / w, 1 - (y + .5) / h
    def noise(s, w, h, sx, sy=None):
        from scipy.ndimage import gaussian_filter as G
        a = G(s.r.normal(size=(h, w)), (sy or sx, sx), mode='wrap'); return a / a.std()
    def put(s, px, fn, strength=1.0):
        np = s.np; from PIL import Image
        x, y, w, h = px; W, H = w * 2, h * 2; U, V = s.grid(W, H)
        c, m, r, z = fn(U, V, lambda a, b=None: s.noise(W, H, a, b)); one = np.ones((H, W))
        c = np.clip(np.broadcast_to(c, (H, W, 3)) if np.ndim(c) != 2 else np.stack([c] * 3, -1), 0, 1); m = one * m; r = np.clip(one * r, .06, 1); z = one * z
        half = lambda a: a.reshape(h, 2, w, 2, *a.shape[2:]).mean((1, 3))
        z = half(z) * strength; gy, gx = np.gradient(z); nx, ny = -gx, gy; l = np.sqrt(nx * nx + ny * ny + 1)
        s.C[y:y+h, x:x+w] = half(c); s.M[y:y+h, x:x+w] = half(m); s.R[y:y+h, x:x+w] = half(r); s.N[y:y+h, x:x+w] = np.stack([nx / l, ny / l, 1 / l], -1)
    def save(s):
        from PIL import Image; np = s.np
        f = lambda a: Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8'))
        f(s.C).save(f'{D}/items_{s.name}_color.png'); f(s.M).convert('L').save(f'{D}/items_{s.name}_metal.png'); f(s.R).convert('L').save(f'{D}/items_{s.name}_rough.png'); f(s.N * .5 + .5).save(f'{D}/items_{s.name}_normal.png')

def rgb(*c):
    import numpy as np; return np.array(c, float)
def mix(a, b, t):
    import numpy as np; t = np.clip(t, 0, 1); t = t[..., None] if np.ndim(t) == 2 and any(np.ndim(q) in (1, 3) for q in (a, b)) else t; return a * (1 - t) + b * t
def step(a, lo, hi):
    import numpy as np; t = np.clip((a - lo) / (hi - lo), 0, 1); return t * t * (3 - 2 * t)
def curve(pts, n=24):
    """smooth line through the points; each point = (x, y, width)"""
    P = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i-1], P[i], P[i+1], P[i+2]
        for k in range(n):
            t = k / n; out.append(tuple(.5 * (2*b[j] + (c[j]-a[j])*t + (2*a[j]-5*b[j]+4*c[j]-d[j])*t*t + (3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in range(3)))
    return out + [tuple(pts[-1])]
def ink(w, h, strokes, dry=.5, seed=3):
    """brush strokes -> 0..1 mask. strokes in 0..1 coordinates, y up, width as a share of the picture width"""
    import numpy as np; from PIL import Image, ImageDraw; from scipy.ndimage import gaussian_filter as G
    k = 2; im = Image.new('L', (w * k, h * k), 0); d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    for s in strokes:
        c = curve(s)
        for i in range(len(c) - 1):
            for q in range(5):
                t = q / 5; x, y, b = (c[i][j] * (1 - t) + c[i+1][j] * t for j in range(3)); b = max(.4, b * w * k / 2); x *= w * k; y = (1 - y) * h * k; d.ellipse((x - b, y - b * .92, x + b, y + b * .92), fill=255)
    a = np.asarray(im.resize((w, h), Image.LANCZOS)) / 255.; e = G(r.normal(size=(h, w)), 1.6); e /= e.std(); f = G(r.normal(size=(h, w)), (1, 9)); f /= f.std()
    a = np.clip((G(a, 1.0) - .5 + e * .07) * 5 + .5, 0, 1); return a * (1 - dry * np.clip(f - 1.0, 0, 1) * .7)

# ---------------------------------------------------------------- meshes
def reg(px, inset=3, S=1024):
    """pixel region -> uv box (u0, v0, u1, v1)"""
    x, y, w, h = px; return ((x + inset) / S, 1 - (y + h - inset) / S, (x + w - inset) / S, 1 - (y + inset) / S)
def at(r, u, v): return (r[0] + (r[2] - r[0]) * u, r[1] + (r[3] - r[1]) * v)
class B:
    def __init__(s): s.v = []; s.f = []; s.uv = []
    def face(s, p, uv):
        i = len(s.v); s.v += [tuple(q) for q in p]; s.f.append(tuple(range(i, i + len(p)))); s.uv.append(list(uv)); return s
    def add(s, o, fn=None):
        i = len(s.v); s.v += [tuple(fn(*p)) if fn else p for p in o.v]; s.f += [tuple(k + i for k in q) for q in o.f]; s.uv += o.uv; return s
def loft(b, rings, r, us=None, wrap=1.0, v0=0.0, cap0=None, cap1=None, closed=True, capuv=.5):
    """rings: lists of n points (x, y, z), joined in order. u runs along the rings, v around."""
    n = len(rings[0]); acc = [0]
    for a, c in zip(rings, rings[1:]):
        acc.append(acc[-1] + max(1e-5, sum(math.dist(p, q) for p, q in zip(a, c)) / n))
    us = us or [a / acc[-1] for a in acc]; m = n if closed else n - 1; d = n if closed else n - 1
    for i in range(len(rings) - 1):
        for j in range(m):
            j1 = (j + 1) % n; w0, w1 = v0 + j / d * wrap, v0 + (j + 1) / d * wrap
            b.face([rings[i][j], rings[i+1][j], rings[i+1][j1], rings[i][j1]], [at(r, us[i], w0), at(r, us[i+1], w0), at(r, us[i+1], w1), at(r, us[i], w1)])
    for k, c in ((0, cap0), (-1, cap1)):
        if c:
            q = rings[k]; o = [sum(p[i] for p in q) / n for i in range(3)]
            uv = [at(c, .5 + capuv * math.cos(2 * math.pi * j / n), .5 + capuv * math.sin(2 * math.pi * j / n)) for j in range(n)]
            for j in range(n):
                j1 = (j + 1) % n; b.face([q[j], q[j1], o], [uv[j], uv[j1], at(c, .5, .5)])
    return b
def ring(rx, ry, n=12, p=2.0, ph=0.0):
    """flat closed ring in 2D, p > 2 = squarer"""
    s = lambda a, e: math.copysign(abs(a) ** e, a); return [(rx * s(math.cos(t), 2 / p), ry * s(math.sin(t), 2 / p)) for t in [2 * math.pi * i / n + ph for i in range(n)]]
def lathe(b, prof, r, n=20, axis='y', us=None, wrap=1.0, cap0=None, cap1=None, sq=(1, 1), p=2.0):
    """prof: (radius, height) list turned around the axis"""
    f = {'y': lambda a, c, h: (a, h, c), 'z': lambda a, c, h: (a, c, h), 'x': lambda a, c, h: (h, a, c)}[axis]
    return loft(b, [[f(x, y, h) for x, y in ring(max(1e-4, q) * sq[0], max(1e-4, q) * sq[1], n, p)] for q, h in prof], r, us, wrap, 0, cap0, cap1)
def tube(b, path, rad, r, n=8, us=None, cap0=None, cap1=None, up=(0, 1, 0), closed=False, flat=1.0, wrap=1.0):
    """round bar along a path; rad = number or one per point"""
    P = [tuple(p) for p in path]; m = len(P); R = rad if hasattr(rad, '__len__') else [rad] * m; rings = []
    nrm = lambda a: (lambda l: tuple(x / l for x in a))(max(1e-9, math.sqrt(sum(x * x for x in a)))); X = lambda a, c: (a[1]*c[2]-a[2]*c[1], a[2]*c[0]-a[0]*c[2], a[0]*c[1]-a[1]*c[0]); u = up
    for i in range(m):
        q0, q1 = (P[i-1], P[(i+1) % m]) if closed else (P[max(0, i-1)], P[min(m-1, i+1)]); t = nrm([q1[k] - q0[k] for k in range(3)])
        s = X(t, u); s = nrm(s) if sum(x*x for x in s) > 1e-8 else nrm(X(t, (1, .01, .3))); w = X(s, t); u = w
        rings.append([tuple(P[i][k] + R[i] * (math.cos(a) * s[k] + flat * math.sin(a) * w[k]) for k in range(3)) for a in [2 * math.pi * j / n for j in range(n)]])
    if closed: rings.append(rings[0])
    return loft(b, rings, r, us, wrap, 0, None if closed else cap0, None if closed else cap1)
def slab(b, pts, t, r, bev=.0, side=None, uvbox=None, axis='z', bend=None, rb=None):
    """flat outline pts (x, y) with thickness t and small bevels; faces mapped straight on. axis = thin direction"""
    f = {'z': lambda x, y, d: (x, y, d), 'y': lambda x, y, d: (x, d, -y), 'x': lambda x, y, d: (d, y, -x)}[axis]; g = (lambda x, y, d: f(x, y, d + bend(x, y))) if bend else f
    n = len(pts); x0, y0, x1, y1 = uvbox or (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)); uv = lambda q, x, y: at(q, (x - x0) / (x1 - x0), (y - y0) / (y1 - y0))
    ins = []
    for i in range(n):
        a, c, d = pts[i-1], pts[i], pts[(i+1) % n]; e1 = (c[0]-a[0], c[1]-a[1]); e2 = (d[0]-c[0], d[1]-c[1]); l1, l2 = math.hypot(*e1) or 1, math.hypot(*e2) or 1; n1, n2 = (-e1[1]/l1, e1[0]/l1), (-e2[1]/l2, e2[0]/l2); m = (n1[0]+n2[0], n1[1]+n2[1]); k = max(.35, (m[0]*m[0]+m[1]*m[1]) / 2); ins.append((c[0] + m[0] / k * bev, c[1] + m[1] / k * bev))
    h = t / 2; side = side or r; rb = rb or r
    b.face([g(x, y, h) for x, y in ins], [uv(r, x, y) for x, y in ins]); b.face([g(x, y, -h) for x, y in ins[::-1]], [uv(rb, x, y) for x, y in ins[::-1]])
    for i in range(n):
        j = (i + 1) % n
        if bev:
            for s in (1, -1):
                q = [g(*ins[i], s*h), g(*pts[i], s*(h-bev)), g(*pts[j], s*(h-bev)), g(*ins[j], s*h)]; w = [uv(r, *ins[i]), uv(r, *pts[i]), uv(r, *pts[j]), uv(r, *ins[j])]; b.face(q[::s], w[::s])
        d = h - bev; b.face([g(*pts[i], d), g(*pts[i], -d), g(*pts[j], -d), g(*pts[j], d)], [at(side, i / n, 1), at(side, i / n, 0), at(side, (i+1) / n, 0), at(side, (i+1) / n, 1)])
    return b

def build(name, b, mat, size=None, weld=.0004, angle=35):
    """to a Blender object; size = exact Roblox size to fit, centred. Prints triangles, size and centre."""
    import bpy; import bmesh
    lo = [min(p[i] for p in b.v) for i in range(3)]; hi = [max(p[i] for p in b.v) for i in range(3)]; c = [(a + d) / 2 for a, d in zip(lo, hi)]; own = [d - a for a, d in zip(lo, hi)]
    k = [size[i] / own[i] for i in range(3)] if size else (1, 1, 1); V = [((p[0] - c[0]) * k[0], (p[1] - c[1]) * k[1], (p[2] - c[2]) * k[2]) for p in b.v]
    me = bpy.data.meshes.new(name); me.from_pydata([(x, -z, y) for x, y, z in V], [], b.f); uv = me.uv_layers.new(name='UV'); i = 0
    for q in b.uv:
        for t in q: uv.data[i].uv = t; i += 1
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=weld); bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(angle))
    s = size or own; print('PART', name, 'tris', sum(len(p.vertices) - 2 for p in me.polygons), 'own', [round(x, 3) for x in own], 'size', [round(x, 3) for x in s], 'centre', [round(x, 4) for x in c], flush=True); return o
def material(atlas):
    import bpy
    m = bpy.data.materials.new('items_' + atlas); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']
    for f, s, cs in (('color', 'Base Color', 'sRGB'), ('metal', 'Metallic', 'Non-Color'), ('rough', 'Roughness', 'Non-Color'), ('normal', 'Normal', 'Non-Color')):
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{D}/items_{atlas}_{f}.png'); t.image.colorspace_settings.name = cs
        if f == 'normal': nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(t.outputs[0], nm.inputs['Color']); nt.links.new(nm.outputs[0], bs.inputs[s])
        else: nt.links.new(t.outputs[0], bs.inputs[s])
    return m
def start():
    import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
def export(objs, name):
    import bpy; from mathutils import Matrix       # Roblox turns imported meshes 180 about up, so turn them back here
    for o in bpy.context.scene.objects: o.select_set(False)
    for o in objs: o.data.transform(Matrix.Rotation(math.pi, 4, 'Z')); o.matrix_world = Matrix.Identity(4); o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{D}/items_{name}.glb', use_selection=True, export_image_format='NONE', export_yup=True); print('EXPORTED', name)
def preview(objs, out, cols=4, res=(1600, 900), turns=((20, -35, 0),), cell=2.4):
    """every object fitted into one cell, drawn once per turn (degrees, Roblox axes x, y, z)"""
    import bpy; from mathutils import Matrix
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; g = w.node_tree.nodes['Background']; g.inputs[0].default_value = (.42, .46, .55, 1); g.inputs[1].default_value = .8
    for e, r, c in ((3.6, (50, 12, 30), (1, .93, .82)), (1.2, (60, 0, 215), (.6, .75, 1))):
        l = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); l.data.energy = e; l.data.color = c; l.rotation_euler = [math.radians(a) for a in r]; sc.collection.objects.link(l)
    N = len(objs) * len(turns); rows = math.ceil(N / cols); i = 0
    for o in objs:
        big = max(max(abs(c) for c in v.co) for v in o.data.vertices) * 2
        for t in turns:
            q = o if t is turns[0] else o.copy()
            if q is not o: sc.collection.objects.link(q)
            rot = (Matrix.Rotation(math.radians(-t[2]), 4, 'Y') @ Matrix.Rotation(math.radians(t[0]), 4, 'X') @ Matrix.Rotation(math.radians(t[1]), 4, 'Z'))
            q.matrix_world = Matrix.Translation(((i % cols - (cols - 1) / 2) * cell, 0, ((rows - 1) / 2 - i // cols) * cell)) @ rot @ Matrix.Scale(2.1 / big, 4); i += 1
    me = bpy.data.meshes.new('bk'); X = cols * cell; Y = rows * cell; me.from_pydata([(-X, 3, -Y), (X, 3, -Y), (X, 3, Y), (-X, 3, Y)], [], [(0, 1, 2, 3)]); bk = bpy.data.objects.new('bk', me); sc.collection.objects.link(bk); mt = bpy.data.materials.new('bk'); mt.use_nodes = True; mt.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.035, .036, .042, 1); mt.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1; me.materials.append(mt)
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; c.type = 'ORTHO'; o.location = (0, -10, 0); o.rotation_euler = (math.pi / 2, 0, 0); c.ortho_scale = max(cols * cell, rows * cell * res[0] / res[1]) if res[0] >= res[1] else max(rows * cell, cols * cell * res[1] / res[0])
    sc.render.engine = 'BLENDER_EEVEE'; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'JPEG'; sc.render.resolution_x, sc.render.resolution_y = res; sc.render.filepath = f'{D}/{out}'; bpy.ops.render.render(write_still=True); print('RENDERED', out)
