# The thrown boulder (after Reel.py's rock): one faceted stone about 2 across, and the same stone broken into 9 solid pieces that fit together.
# blender -b --python boulder.py   -> ingame/boulder/*.tri, mids.json, view.png ; then python tools/vfx_mesh.py ingame/boulder jutsufx/ink/boulder
import bpy, bmesh, math, os, json
import numpy as np
from mathutils import Vector, Matrix, noise
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, "ingame", "boulder"); os.makedirs(O, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
g = np.random.default_rng(92)

def hull(pts):
    b = bmesh.new(); [b.verts.new(p) for p in pts]; r = bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=[x for x in set(r["geom_interior"] + r["geom_unused"]) if isinstance(x, bmesh.types.BMVert)], context="VERTS")
    bmesh.ops.dissolve_limit(b, angle_limit=math.radians(9), verts=b.verts, edges=b.edges); return b
def cut(b, co, no, fill=True):
    """keeps what lies behind the plane"""
    r = bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=co, plane_no=no, clear_outer=True); e = [x for x in r["geom_cut"] if isinstance(x, bmesh.types.BMEdge)]
    if fill and e: bmesh.ops.contextual_create(b, geom=e)
v = g.normal(size=(60, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; v = v * g.uniform(.84, 1.14, (60, 1)) * [1.12, .98, .92]
body = hull([Vector(p) for p in v])
for _ in range(5):            # big flat breaks, as in the clip
    n = Vector(g.normal(size=3)).normalized(); cut(body, n * g.uniform(.74, .86), n)
seeds = [Vector(p) for p in g.normal(size=(9, 3)) * .48]
def finish(b, name, bevel, rough):
    """worn edges and an uneven skin"""
    bmesh.ops.remove_doubles(b, verts=b.verts, dist=.012); bmesh.ops.recalc_face_normals(b, faces=b.faces)
    bmesh.ops.bevel(b, geom=b.edges[:], offset=bevel, segments=1, profile=.6, affect="EDGES", clamp_overlap=True); bmesh.ops.triangulate(b, faces=b.faces)
    bmesh.ops.subdivide_edges(b, edges=[e for e in b.edges if e.calc_length() > .55], cuts=1); bmesh.ops.triangulate(b, faces=b.faces)
    for x in b.verts: x.co += x.co.normalized() * noise.noise(x.co * 3.1 + Vector((7, 3, 1))) * rough + Vector([noise.noise(x.co * 6 + Vector((k * 9, 0, 0))) for k in range(3)]) * rough * .4
    bmesh.ops.recalc_face_normals(b, faces=b.faces); me = bpy.data.meshes.new(name); b.to_mesh(me); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
objs = [finish(body.copy(), "boulder", .055, .035)]
for i, s in enumerate(seeds):
    b = body.copy()
    for j, t in enumerate(seeds):
        if i != j and len(b.faces): d = (t - s); cut(b, (s + t) / 2 + Vector(g.normal(size=3)) * 0, d.normalized())
    if len(b.verts) > 4: b = hull([x.co.copy() for x in b.verts])      # a cell is always convex: closed for certain
    if len(b.faces) > 3 and b.calc_volume(signed=False) > .04: objs.append(finish(b, "piece%d" % (len(objs) - 1), .035, .012))
mids = {}
for o in objs:
    me = o.data; me.calc_loop_triangles(); fn = {p.index: p.normal for p in me.polygons}; rows = []; P = np.array([x.co for x in me.vertices]); lo, hi = P.min(0), P.max(0)
    for t in me.loop_triangles:
        for l in t.vertices: p = me.vertices[l].co; n = (fn[t.polygon_index] * .85 + me.vertices[l].normal * .15).normalized(); rows.append((*p, *n, p.x + p.z * .3, p.y + p.z * .3))
    np.savetxt(os.path.join(O, o.name + ".tri"), np.array(rows), "%.5f"); m = (lo + hi) / 2; mids[o.name] = dict(mid=[round(float(m[0]), 4), round(float(m[2]), 4), round(float(-m[1]), 4)], tris=len(rows) // 3)
json.dump(mids, open(os.path.join(O, "mids.json"), "w")); print("BOULDER", mids)
# a look: the stone from two sides, then broken open
mat = bpy.data.materials.new("m"); mat.use_nodes = True; mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.25, .19, .14, 1); mat.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .95
for o in objs: o.data.materials.append(mat)
two = objs[0].copy(); sc.collection.objects.link(two); objs[0].location.x = -3; two.location.x = -.3; two.rotation_euler = (1.2, .7, 2.4)
for o in objs[1:]: m = Vector(np.array([x.co for x in o.data.vertices]).mean(0)); o.location = Vector((3.3, 0, 0)) + m * .9
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); cam.location = (.3, -13, 3.2); cam.rotation_euler = (math.radians(77), 0, 0); cam.data.lens = 50; sc.camera = cam
sun = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); sc.collection.objects.link(sun); sun.rotation_euler = (.7, -.5, .3); sun.data.energy = 4
sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (.5, .6, .75, 1); sc.world.node_tree.nodes["Background"].inputs[1].default_value = .7
sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.device = "CPU"; sc.render.threads_mode = "FIXED"; sc.render.threads = 8; sc.render.resolution_x, sc.render.resolution_y = 1200, 500; sc.view_settings.view_transform = "Standard"; sc.render.filepath = os.path.join(O, "view.png"); bpy.ops.render.render(write_still=True)
