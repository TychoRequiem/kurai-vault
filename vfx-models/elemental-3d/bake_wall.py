# Earth wall v2 -> pieces for Roblox (2026-12-23). blender -b --python bake_wall.py -- rocks|strips
# rocks:  every stone with the original paint baked to pictures, plus a picture of where it glows; loose stones merged per side
# strips: the ring dust, splash crown and pale rings as twelve moments under each other (u runs round, so a turn is a slide)
import bpy, sys, os, math, random, json, traceback, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
WHAT = sys.argv[sys.argv.index("--") + 1]
OUT = os.path.join(HERE, "ingame"); os.makedirs(OUT, exist_ok=True)
sys.argv = ["x", "--", "render", OUT, "50", "8", "0"]
LOG = []; T0 = time.time()
def say(*a): LOG.append("%5.1f " % (time.time() - T0) + " ".join(str(x) for x in a)); open(os.path.join(OUT, WHAT + ".log"), "w").write("\n".join(LOG))
src = open(os.path.join(HERE, "earth_v2.py"), encoding="utf-8").read().replace("\r\n", "\n").split("\n")
line = lambda a, b: "\n".join(src[a - 1:b])


def bake_light(s, normal=None):
    """the game adds its own sun: only half of the painted light stays in the paint"""
    if normal is None: normal = s.n("ShaderNodeNewGeometry").outputs["Normal"]
    d = s.n("ShaderNodeVectorMath", operation="DOT_PRODUCT"); s.put(d.inputs[0], normal); d.inputs[1].default_value = (-.441, -.635, .635)
    return s.add(.86, s.mul(d.outputs["Value"], .30))


HOT = "    hv=g.mul(g.f('POWER',g.step(vd.outputs[0],.050,.0),1.5),g.step(g.add(g.sub(dab,.5),.62),.12,.30)); hs=g.mul(g.f('POWER',g.step(g.add(edge('ecv'),g.mul(wob,.6)),.085,.0),1.5),.85); hc_=g.mul(g.step(edge('ecc'),.16,.0),.9)\n    hot_=g.mx(hv,g.mx(hs,hc_)); g.hot=g.vec(hot_,hot_,hot_)\n"


def start():
    head = line(1, 182).replace("from kit import *", "from kit import *\nG.light=bake_light", 1)
    a = "    hot=g.mx(0,g.sub(L,1.05))"
    assert head.count(a) == 1
    head = head.replace(a, HOT + a).replace("    return g.out(col)\ndef ground_mat", "    KEEP.update(g=g,col=col)\n    return g.out(col)\ndef ground_mat", 1)
    globals()["KEEP"] = {}
    exec(compile(head, "earth_head", "exec"), globals())
    assert "g" in KEEP


def tri(name, parts):
    """corner list: place, normal, uv. parts = [(mesh, matrix)]"""
    rows = []
    for me, m in parts:
        me.calc_loop_triangles(); nm = m.to_3x3().inverted().transposed(); uv = me.uv_layers["UVMap" if "UVMap" in me.uv_layers else "sh"].data
        cn = me.corner_normals
        for t in me.loop_triangles:
            for l in t.loops:
                p = m @ me.vertices[me.loops[l].vertex_index].co; n = (nm @ cn[l].vector).normalized(); w = uv[l].uv
                rows.append((*p, *n, w[0], w[1]))
    np.savetxt(os.path.join(OUT, name + ".tri"), np.array(rows), "%.5f"); say(name, "tris", len(rows) // 3)


def cycles(n):
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = n; sc.cycles.use_denoising = False
    sc.render.threads_mode = "FIXED"; sc.render.threads = 8; sc.view_settings.view_transform = "Standard"


def rocks_():
    global R
    start(); I = Matrix()
    for c in meta["crags"]:
        o = rocks[c["name"]]; edge_attrs(o.data); o.data.materials.append(M["rock"]); setp(o, seed=random.Random(c["name"]).uniform(0, 50), ck=0, heat=0); c["o"] = o
    R = random.Random(9)
    exec(compile(line(190, 204), "loose", "exec"), globals()); exec(compile(line(273, 279), "trail", "exec"), globals())
    loose = meta["rubble"] + meta["chips"] + meta["plates"]; main = [c["name"] for c in meta["crags"] if c["name"].startswith("main")]
    butt = [c["name"] for c in meta["crags"] if c["name"].startswith("butt")]; spire = [c["name"] for c in meta["crags"] if c["name"].startswith("spire")]
    keep = set(main + butt + spire + loose)
    for o in list(bpy.data.objects):
        if o.name.split(".")[0] not in keep or o not in rocks.values(): o.hide_render = True; o.hide_set(True)
    for n in loose:
        o = rocks[n]; dm = o.modifiers.new("d", "DECIMATE"); dm.decimate_type = "COLLAPSE"; dm.ratio = min(1, 90 / max(1, len(o.data.polygons)))
        new = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); old = o.data; o.modifiers.clear()
        for q in list(bpy.data.objects):
            if q.type == "MESH" and q.data == old: q.data = new
        for at in ("ecv", "ecc", "eck", "cut"):
            if at in new.attributes: new.attributes.remove(new.attributes[at])
        edge_attrs(new)
    g, col = KEEP["g"], KEEP["col"]; em = [n for n in g.t.nodes if n.type == "EMISSION"][0]
    img = g.n("ShaderNodeTexImage"); img.name = "TARGET"
    cycles(24)
    for i, n in enumerate(loose):
        o = rocks[n]; o.hide_render = False; o.hide_set(False); o.location = (60 + 14 * i, 0, 0); setp(o, seed=3.1 * i, ck=0, heat=0)
    for name, group in (("A", main), ("B", butt), ("C", spire + loose)):
        bpy.ops.object.select_all(action="DESELECT")
        for n in group:
            o = rocks[n]; o.select_set(True); [o.data.uv_layers.remove(u) for u in list(o.data.uv_layers)]; o.data.uv_layers.new(name="UVMap")
            o.data.uv_layers["UVMap"].active_render = True
        bpy.context.view_layer.objects.active = rocks[group[0]]
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.002, area_weight=0., correct_aspect=True, scale_to_bounds=False)
        bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.0025, rotate=True, shape_method="CONCAVE")
        bpy.ops.object.mode_set(mode="OBJECT"); say(name, "unwrapped")
        for tag, sock in (("paint", col), ("heat", g.hot)):
            g.t.links.new(sock, em.inputs[0]); im = bpy.data.images.new("wall%s_%s" % (name, tag), 1024, 1024); img.image = im
            if tag == "heat": im.colorspace_settings.name = "Non-Color"
            g.t.nodes.active = img; img.select = True
            bpy.ops.object.bake(type="EMIT", margin=8, use_clear=True)
            im.filepath_raw = os.path.join(OUT, im.name + ".png"); im.file_format = "PNG"; im.save(); say(name, tag, "baked")
    for n in main + butt + spire: tri(n, [(rocks[n].data, I)])
    for n in ("rubble0", "rubble3", "chip0", "chip1", "chip3"): tri(n, [(rocks[n].data, I)])
    Tn = Matrix.Translation; Rt = Matrix.Rotation; foots, slabs, run = {}, {}, {}
    side = lambda x, y: ("L" if x < -2.6 else "R" if x > 2.6 else "M") + ("f" if y < 0 else "b")
    for d in foot:
        m = Tn(d["p"]) @ Rt(d["rot"][2], 4, "Z") @ Rt(d["rot"][0], 4, "X") @ Rt(d["rot"][1], 4, "Y") @ Matrix.Scale(d["s"], 4)
        foots.setdefault(side(d["p"].x, d["p"].y), []).append((d["o"].data, m))
    for d in plates:
        ax = Vector((0, 0, 1)).cross(d["d"]); m = Tn(d["p"] + Vector((0, 0, .03 + .34 * d["s"]))) @ Rt(-d["tilt"], 4, ax) @ Rt(d["z"], 4, "Z") @ Matrix.Scale(d["s"], 4)
        foots.setdefault(side(d["p"].x, d["p"].y), []).append((d["o"].data, m))
    for d in trail:
        m = Tn(d["p"]) @ Rt(d["r"][2], 4, "Z") @ Rt(d["r"][0], 4, "X") @ Rt(d["r"][1], 4, "Y") @ Matrix.Scale(d["s"], 4)
        run.setdefault(min(4, int((d["p"].y + 8.2) / 1.15)), []).append((d["o"].data, m))
    for k, v in foots.items(): tri("Foot" + k, v)
    for k, v in run.items(): tri("Trail%d" % max(k, 0), v)
    json.dump([dict(name=c["name"], x=c["x"], y=c["y"], h=c["h"], t0=round(c["t0"] - T_RISE, 3), dur=c["dur"], tw=c["tw"]) for c in meta["crags"]], open(os.path.join(OUT, "crags.json"), "w"))


def strips():
    start()
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    SJ = json.load(open(W + r"\models\vfx_shells.json")); sh = load("vfx_shells")
    for n, o in sh.items(): shell_uv(o, SJ[n]); tri("shell_" + n, [(o.data, Matrix())]); o.hide_render = True
    me = bpy.data.meshes.new("strip"); me.from_pydata([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(name="sh")
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    o = bpy.data.objects.new("strip", me); link(o); cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); link(cam); sc.camera = cam
    cam.data.type = "ORTHO"; cam.data.ortho_scale = 1; cam.location = (.5, .5, 2); o.scale = (1, .083, 1); cam.location.y = .0415
    cycles(16); sc.cycles.pixel_filter_type = "BOX"; sc.cycles.filter_width = 1.; sc.render.film_transparent = True; sc.render.resolution_x = 2048; sc.render.resolution_y = 170; sc.render.resolution_percentage = 100
    sc.cycles.transparent_max_bounces = 4; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
    e_ = lambda q, e0: max(e0 + (1.02 - e0) * q ** 1.25, 1.05 * (1 - ss(-.05, .16, q)))
    jobs = {
        "wave": ("wave", lambda q: dict(seed=12.4, op=1, spin=0, vf=0, pal=1, e=e_(q, .12))),
        "crown": ("crown", lambda q: dict(seed=7.7, op=1, spin=0, k=3.6, base=.14, dirt=0, rise=eout(q / .40, 2.4), e=ss(.34, 1, q) * 1.12)),
        "band": ("band", lambda q: dict(seed=5.2, op=1, spin=0, open=0, head=.93, len=.88 * (.35 + .65 * ss(0, .25, q)), th=(1 - ss(.35, 1, q)) * ss(0, .10, q))),
        "helix": ("band", lambda q: dict(seed=9.1, op=1, spin=0, open=1, head=1.55 * eout(q, 1.7), len=.62 * (.35 + .65 * ss(0, .25, q)), th=.62 * (1 - ss(.35, 1, q)) * ss(0, .10, q))),
    }
    for name, (mat, fn) in jobs.items():
        o.data.materials.clear(); o.data.materials.append(M[mat])
        for k in range(12):
            setp(o, **fn((k + .5) / 12)); o.update_tag(); bpy.context.view_layer.update()
            sc.render.filepath = os.path.join(OUT, "strip", "%s_%02d.png" % (name, k)); bpy.ops.render.render(write_still=True)
        say(name, "done")


try:
    (rocks_ if WHAT == "rocks" else strips)(); say("done")
except Exception:
    say(traceback.format_exc())
