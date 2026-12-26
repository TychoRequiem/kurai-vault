# blender -b --python bell.py -- <outdir> : wbell = the shell of Still Water Bell (a dome of water, radius 1), wfalls0-3 = Falling Curtain (a sheet of falling water, 24 wide, 15 high, four moments that go round).
# Paint: wave_*.png of water-new (foam at v = .5, the foot, and at v = 0 and 1, the lip; streaks up the face between them). Writes bell.glb, bell.json (middle, size) and look_*.png
import bpy, bmesh, math, sys, json
from mathutils import Vector as V, noise
out = sys.argv[sys.argv.index("--") + 1]; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; TAU = 2 * math.pi
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))
def mesh(name, P, UV, F):
    me = bpy.data.meshes.new(name); me.from_pydata(P, [], F); u = me.uv_layers.new(name="UVMap")
    for f in me.polygons:
        for i in f.loop_indices: u.data[i].uv = UV[me.loops[i].vertex_index]
    me.polygons.foreach_set("use_smooth", [True] * len(F)); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); return o
def bell():
    N, M = 112, 30; P = []; UV = []; F = []
    for i in range(M + 1):
        a = -.06 + (math.pi / 2 + .06) * min(i / M, .995)
        for k in range(N + 1):
            b = TAU * k / N; d = V((math.cos(b) * math.cos(a), math.sin(b) * math.cos(a), math.sin(a))); w = max(0, math.cos(a)) ** .5
            cur = max(0, math.sin(8 * b + 6.5 * a + .9 * noise.noise(d * 2.2))) ** 2 * .02 + max(0, math.sin(17 * b + 9 * a + 1.5 * noise.noise(d * 3 + V((5, 0, 0))))) ** 3 * .012
            q = 1 + w * cur + .008 * noise.noise(d * 3.4) + .035 * max(0, 1 - a / .16) ** 2 * (1 + .6 * math.sin(11 * b))
            P.append(d * q); UV.append((4 * k / N + .55 * a, .505 + .33 * i / M))
    for i in range(M):
        for k in range(N): A = i * (N + 1) + k; F.append((A, A + 1, A + N + 2, A + N + 1))
    return mesh("wbell", P, UV, F)
def falls(n):
    X, Y = 80, 20; ph = TAU * n / 4; P = []; UV = []; F = []
    nz = lambda x, y, s=0: noise.noise(V((x, y, s)))
    def top(x): e = sm(12, 9.6, abs(x)); return 15 * (.80 + .20 * e) + .55 * math.sin(x * 1.1 + ph) * e + .8 * nz(x * .5, 0, 3) + .35 * math.sin(x * 2.7 - ph)
    def half(x, t):  # half its thickness: a rolled lip, thin in the middle, a broad foaming foot; nothing at its ends
        e = sm(12.0, 10.6, abs(x)); y = t * 15
        fall = .30 * math.sin(y * TAU / 7.5 + ph + 5 * nz(x * .55, 0)) + .16 * math.sin(y * TAU / 3.75 + ph + 7 * nz(x * .9, 4)) + .34 * nz(x * 1.3, 9) + .2 * math.sin(x * 3.1 + 2 * nz(x, 2))
        lip = .75 * math.exp(-((t - .95) / .06) ** 2); foot = 1.25 * (1 - sm(0, .16, t)) * (1 + .35 * math.sin(x * 1.7 + ph) + .3 * nz(x * 1.1, ph))
        return max(.05, (.55 + fall * (.4 + .6 * t) + lip + foot) * e * math.sqrt(max(0, 1 - max(0, (t - .95) / .05) ** 2)) + .03)
    for s in (1, -1):
        for j in range(Y + 1):
            t = j / Y
            for i in range(X + 1):
                x = -12 + 24 * i / X; bow = .5 * math.sin(x * .33 + .6)
                P.append((x + .25 * nz(t * 3, x, 6), bow + s * half(x + (0 if s > 0 else 40) * 0 + .01 * s, t) * (1 if s > 0 else .85 + .3 * nz(x, t * 4, 8)), top(x) * t)); UV.append((x / 9 + .03 * s, .505 + .475 * t))
    W = X + 1; B = W * (Y + 1)
    for o in (0, B):
        for j in range(Y):
            for i in range(X): A = o + j * W + i; F.append((A, A + 1, A + W + 1, A + W))
    for i in range(X): A = Y * W + i; F.append((A, A + 1, B + A + 1, B + A))  # over the lip
    for j in range(Y):
        for i in (0, X): A = j * W + i; F.append((A, A + W, B + A + W, B + A))  # its ends
    return mesh("wfalls%d" % n, P, UV, F)
L = [bell()] + [falls(n) for n in range(4)]; about = {}
S.render.engine = "BLENDER_WORKBENCH"; S.display.shading.show_cavity = True; S.display.shading.color_type = "SINGLE"; S.display.shading.single_color = (.35, .6, .75); S.render.resolution_x, S.render.resolution_y = 800, 520
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); S.collection.objects.link(cam); S.camera = cam
for o, at, to in ((L[0], V((2.6, -2.6, 1.3)), V((0, 0, .4))), (L[1], V((14, -30, 12)), V((0, 0, 7)))):
    for x in L: x.hide_render = x is not o
    cam.location = at; cam.rotation_euler = (to - at).to_track_quat("-Z", "Y").to_euler(); S.render.filepath = f"{out}/look_{o.name}.png"; bpy.ops.render.render(write_still=True)
bpy.data.objects.remove(cam)
for i, o in enumerate(L):
    lo = [min(v.co[c] for v in o.data.vertices) for c in range(3)]; hi = [max(v.co[c] for v in o.data.vertices) for c in range(3)]; mid = V([(p + q) / 2 for p, q in zip(lo, hi)])
    # as an attribute in the game: the upload turns shapes half round, so x and z change sign
    about[o.name] = dict(mid=[round(-mid.x, 4), round(mid.z, 4), round(mid.y, 4)], size=[round(hi[0] - lo[0], 4), round(hi[2] - lo[2], 4), round(hi[1] - lo[1], 4)], tris=sum(len(p.vertices) - 2 for p in o.data.polygons))
    for v in o.data.vertices: v.co -= mid
    o.location = (i * 30, 0, 0)
json.dump(about, open(out + "/bell.json", "w")); print("ABOUT", json.dumps(about))
bpy.ops.export_scene.gltf(filepath=out + "/bell.glb", export_format="GLB", export_materials="NONE", export_animations=False)
