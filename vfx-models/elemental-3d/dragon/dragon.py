# blender -b --python dragon.py -- <outdir> : one dragon for all five elements: head, jaw, body piece, tail. It looks along -Y, up is Z, 1 unit = 1 stud. Writes dragon.glb, about.json and look_*.png
import bpy, bmesh, math, sys, os, json
from mathutils import Vector as V, Matrix
out = sys.argv[sys.argv.index("--") + 1]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

def link(o): S.collection.objects.link(o); return o
def ball(c, r, rot=(0, 0, 0), seg=28):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1)
    me = bpy.data.meshes.new("b"); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new("b", me)); o.location, o.scale, o.rotation_euler = c, r, rot; return o
def horn(pts, sides=10, flat=1.0, up=V((0, 0, 1))):  # pts: (x,y,z,r): a smooth tapering tube
    P = [V(p[:3]) for p in pts]; R = [p[3] for p in pts]; n = len(P); L = []
    for i in range((n - 1) * 5 + 1):
        t = i / 5; k = min(int(t), n - 2); u = t - k
        p0, p1, p2, p3 = P[max(k - 1, 0)], P[k], P[k + 1], P[min(k + 2, n - 1)]
        L.append((0.5 * (2 * p1 + (p2 - p0) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (3 * p1 - p0 - 3 * p2 + p3) * u ** 3), R[k] * (1 - u) + R[k + 1] * u))
    bm = bmesh.new(); rings = []; s = None
    for i, (p, r) in enumerate(L):
        d = (L[min(i + 1, len(L) - 1)][0] - L[max(i - 1, 0)][0]).normalized()
        if s is None: s = d.cross(up); s = s if s.length > .2 else V((1, 0, 0))
        s = (s - d * s.dot(d)).normalized(); q = s.cross(d).normalized()
        rings.append([bm.verts.new(p + s * math.cos(a) * r * flat + q * math.sin(a) * r) for a in [2 * math.pi * k / sides for k in range(sides)]])
    for a, b in zip(rings, rings[1:]):
        for k in range(sides): bm.faces.new((a[k], a[(k + 1) % sides], b[(k + 1) % sides], b[k]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("h"); bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new("h", me))
def both(f): return [f(1), f(-1)]
def join(L, name):
    bpy.ops.object.select_all(action="DESELECT")
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.join(); o = bpy.context.object; o.name = name
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); return o
def melt(o, vox, smooth, tris):  # one skin over all the pieces
    for t, kw in (("REMESH", dict(mode="VOXEL", voxel_size=vox)), ("SMOOTH", dict(factor=0.5, iterations=smooth))):
        m = o.modifiers.new(t, t)
        for k, v in kw.items(): setattr(m, k, v)
        bpy.ops.object.modifier_apply(modifier=t)
    m = o.modifiers.new("D", "DECIMATE"); m.ratio = min(1, tris / (2 * len(o.data.polygons))); bpy.ops.object.modifier_apply(modifier="D"); return o

# ---------------------------------------------------------------- head
skin = [ball((0, 0.5, 0.15), (1.15, 1.35, 0.95)), ball((0, -0.9, 0.05), (0.86, 1.4, 0.62)), ball((0, -2.2, -0.02), (0.6, 1.2, 0.4)), ball((0, -3.2, -0.04), (0.46, 0.5, 0.3)), ball((0, -3.55, -.16), (.26, .26, .24)), ball((0, 1.5, -0.1), (1.0, 1.0, 0.95))]
skin += [horn([(0, 0.9, 1.0, .16), (0, -0.6, .72, .2), (0, -1.9, .4, .15), (0, -3.1, .27, .1)])]                                        # ridge of the nose
skin += sum((both(lambda s, f=f: f(s)) for f in (
    lambda s: horn([(s * .35, -1.35, .55, .12), (s * .78, -.75, .74, .27), (s * 1.08, .05, .92, .27), (s * 1.2, .8, 1.05, .1)]),            # heavy brow
    lambda s: horn([(s * .38, -3.2, -.24, .1), (s * .68, -1.8, -.32, .17), (s * 1.12, -.2, -.32, .3), (s * 1.2, .9, -.3, .22)]),              # cheek and lip
    lambda s: horn([(s * .2, -3.5, .14, .07), (s * .36, -3.3, .3, .13), (s * .46, -2.95, .3, .1), (s * .5, -2.6, .2, .04)]),                                                                                   # nostril
    lambda s: ball((s * 1.0, .55, -.25), (.42, .75, .6)))), [])
head = melt(join(skin, "head"), .07, 4, 2600)
hard = sum((both(lambda s, f=f: f(s)) for f in (
    lambda s: horn([(s * .4, .35, .55, .3), (s * .6, .95, 1.1, .3), (s * .95, 1.9, 1.55, .25), (s * 1.3, 3.1, 1.75, .17), (s * 1.35, 4.2, 2.35, .02)]),            # great horns
    lambda s: horn([(s * .6, .3, .3, .2), (s * 1.05, 1.0, .55, .21), (s * 1.55, 1.7, .75, .15), (s * 1.95, 2.6, .7, .02)]),
    lambda s: horn([(s * .6, .3, -.1, .2), (s * 1.15, 1.0, -.08, .25), (s * 1.75, 1.6, -.1, .15), (s * 2.1, 2.4, -.35, .02)], flat=.5),
    lambda s: horn([(s * .5, .4, -.4, .2), (s * 1.0, 1.0, -.62, .22), (s * 1.4, 1.6, -.85, .13), (s * 1.6, 2.3, -1.25, .02)], flat=.5),
    lambda s: horn([(s * .36, -3.05, -.1, .15), (s * .42, -3.2, -.62, .1), (s * .4, -3.05, -1.15, .01)], 8))), [])                        # fangs
for i in range(6): hard += both(lambda s: horn([(s * (.42 + .085 * i), -2.65 + .42 * i, -.25, .1), (s * (.44 + .085 * i), -2.62 + .42 * i, -.72 + .03 * i, .01)], 5))
for i in range(4): hard += [horn([(0, .1 + .62 * i, .95 - .06 * i, .16), (0, .55 + .62 * i, 1.6 - .1 * i, .1), (0, 1.15 + .62 * i, 1.95 - .16 * i, .01)], 6, .5)]  # comb
head = join([head] + hard, "head")
eyes = join(both(lambda s: ball((s * .8, -.62, .42), (.2, .3, .15), (0, 0, s * .35), 12)), "eyes")

# ---------------------------------------------------------------- lower jaw, hinge in its origin (0, .6, -.45 of the head)
skin = [ball((0, -.2, -.1), (.85, .9, .42)), ball((0, -1.6, -.12), (.62, 1.5, .27)), ball((0, -3.0, -.02), (.46, .6, .24))]
skin += both(lambda s: horn([(s * .85, .1, .02, .24), (s * .72, -1.3, .05, .18), (s * .46, -2.8, .12, .14)]))
jaw = melt(join(skin, "jaw"), .07, 3, 900)
hard = []
for i in range(6): hard += both(lambda s: horn([(s * (.42 + .07 * i), -3.05 + .44 * i, .1, .08), (s * (.43 + .07 * i), -3.05 + .44 * i, .45 - .02 * i, .01)], 5))
hard += [horn([(0, -2.6 + .7 * i, -.25, .13), (0, -2.3 + .7 * i, -.75, .08), (0, -1.9 + .7 * i, -1.1, .01)], 6, .5) for i in range(3)]        # beard
jaw = join([jaw] + hard, "jaw")

# ---------------------------------------------------------------- one piece of the body: overlapping scales, a spine, a paler belly. Long 2, thick 2, the next one goes over its end
def piece(name, long, tail=False):
    bm = bmesh.new(); N, M = 16, 8 if tail else 2; R = (lambda u: max(.03, (1 - u) ** .8)) if tail else (lambda u: 1); rings = []
    for i in range(M + 1):
        u = i / M; rings.append([bm.verts.new((math.cos(a) * R(u) * .9, (u - .5) * long, math.sin(a) * R(u) * .96)) for a in [2 * math.pi * k / N for k in range(N)]])
    for a, b in zip(rings, rings[1:]):
        for k in range(N): bm.faces.new((a[k], a[(k + 1) % N], b[(k + 1) % N], b[k]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    def plate(a, y, w, l, r, up):  # one scale: w = half its angle, l = its length, up = how far its tip stands off
        P = lambda da, dy, h: bm.verts.new((math.cos(a + da) * (R(min(1, max(0, (y + dy) / long + .5))) * .9 + h), y + dy, math.sin(a + da) * (R(min(1, max(0, (y + dy) / long + .5))) * .96 + h)))
        k = r; p = [P(-w, 0, .0), P(0, 0, .05 * k), P(w, 0, .0), P(-w * 1.02, l * .55, up * .5), P(0, l * .5, up * .75 + .06 * k), P(w * 1.02, l * .55, up * .5), P(0, l, up), P(0, l * .92, 0)]
        for f in ((0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 6), (4, 5, 6), (3, 6, 7), (6, 5, 7)): bm.faces.new([p[q] for q in f])
    rows = 14 if tail else 5
    for i in range(rows):
        y = -long / 2 + long * i / rows; r = R(i / rows); n = 14; step = 2 * math.pi / n
        for k in range(n):
            a = math.pi / 2 + (k + (i % 2) * .5) * step; s = math.sin(a)
            if s > -.55: plate(a, y, step * .53, long / rows * 1.75, r, .15 * r)
        if i % 2 == 0 or tail:  # wide belly plates
            for q in (-1, 1): plate(-math.pi / 2 + q * .31, y, .36, long / rows * (2.5 if not tail else 1.5), r, .09 * r)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me))
    if tail:
        fins = [horn([(0, -long / 2 + long * x, r * .8, .22 * r + .06), (0, -long / 2 + long * x + .7, r * 1.5 + .2, .1), (0, -long / 2 + long * x + 1.5, r * 1.6 + .35, .01)], 6, .45) for x, r in ((.05, .9), (.25, .75), (.45, .55), (.65, .38))]
        fins += sum((both(lambda s: horn([(0, long * .38, 0, .12), (s * .5, long * .5, z * .6, .16), (s * .75, long * .72, z, .01)], 6, .4)) for z in (.5, -.5)), [])
    else:
        fins = [horn([(0, -.7, .7, .34), (0, -.25, 1.25, .24), (0, .35, 1.65, .14), (0, 1.15, 1.8, .01)], 8, .4)]
    return join([o] + fins, name)
body, tail = piece("body", 2.3), piece("tail", 7, True)

# ---------------------------------------------------------------- smooth but with crisp creases, simple box map, file
about = {}
for i, o in enumerate((head, eyes, jaw, body, tail)):
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=4); bpy.ops.object.mode_set(mode="OBJECT")
    lo = V([min(v.co[c] for v in o.data.vertices) for c in range(3)]); hi = V([max(v.co[c] for v in o.data.vertices) for c in range(3)]); mid, sz = (lo + hi) / 2, hi - lo
    about[o.name] = dict(mid=[round(mid.x, 3), round(mid.z, 3), round(-mid.y, 3)], size=[round(sz.x, 3), round(sz.z, 3), round(sz.y, 3)], tris=sum(len(p.vertices) - 2 for p in o.data.polygons))
    o["mid"] = mid
json.dump(about, open(out + "/about.json", "w")); print("ABOUT", json.dumps(about))

# ---------------------------------------------------------------- a look at it, before the pieces are moved to their middles
mat = bpy.data.materials.new("m"); mat.use_nodes = True; mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.25, .42, .75, 1); mat.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .45
for o in (head, eyes, jaw, body, tail): o.data.materials.clear(); o.data.materials.append(mat)
jaw.location, jaw.rotation_euler = (0, .6, -.45), (math.radians(24), 0, 0)
extra = []
for k in range(4):
    b = link(body.copy()) if k else body; b.location = (0, 2.6 + 1.9 * k, 0); extra.append(b)
tail.location = (0, 2.6 + 1.9 * 4 + 2.5, 0)
S.render.engine = "BLENDER_WORKBENCH"; S.display.shading.light = "STUDIO"; S.display.shading.show_cavity = True; S.display.shading.color_type = "SINGLE"; S.display.shading.single_color = (.5, .62, .85)
S.render.resolution_x, S.render.resolution_y = 1000, 640
cam = link(bpy.data.objects.new("c", bpy.data.cameras.new("c"))); S.camera = cam
for n, at, to in (("side", (13, 1, 2), (0, 2.5, 0)), ("front", (4.5, -9, 2.2), (0, -.5, 0)), ("top", (5, -3, 12), (0, 3, 0))):
    cam.location = [c * 1.25 for c in at]; cam.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler(); S.render.filepath = f"{out}/look_{n}.png"; bpy.ops.render.render(write_still=True)
for b in extra[1:]: bpy.data.objects.remove(b)
for i, o in enumerate((head, eyes, jaw, body, tail)):
    o.rotation_euler = (0, 0, 0); m = V(o["mid"])
    for v in o.data.vertices: v.co -= m
    o.location = (i * 9, 0, 0)
bpy.data.objects.remove(cam)
bpy.ops.export_scene.gltf(filepath=out + "/dragon.glb", export_format="GLB", export_materials="NONE", export_animations=False)
