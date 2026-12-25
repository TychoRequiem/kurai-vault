"""blender -b --python make15.py -- <suit>    Sculta shells -> UV -> helper bake -> paint -> pack for Studio -> preview"""
import bpy, sys, os, json, math, time, hashlib
import numpy as np
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.stdout.reconfigure(line_buffering=True)
import kit15, designs, paint15
from kit15 import CENT, ATLAS
argv = sys.argv[sys.argv.index('--') + 1:]; SET = argv[0]; T0 = time.time(); RES = 2048; OUT = f'{HERE}/{SET}'; os.makedirs(OUT, exist_ok=True)
MN = ['steel', 'iron', 'mail', 'cloth', 'leather', 'leather2', 'gamb', 'quilt', 'void']
S = designs.SUITS[SET](); obj = S.build(OUT)
V = []; F = {}; cur = None
for l in open(obj):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l[:2] in ('o ', 'g '): cur = l[2:].strip(); F.setdefault(cur, [])
    elif l.startswith('f '):
        ix = [int(t.split('/')[0]) - 1 for t in l.split()[1:]]; F[cur] += [(ix[0], ix[k], ix[k + 1]) for k in range(1, len(ix) - 1)]
V = np.array(V)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'
pr = bpy.context.preferences.addons['cycles'].preferences
try:
    pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = d.type != 'CPU'
    sc.cycles.device = 'CPU' if os.environ.get('GENTLE') else 'GPU'  # gentle mode leaves the graphics card to the desktop
except Exception as e: print('cpu', e)
def node(t, ty, **k):
    n = t.nodes.new(ty)
    for a, b in k.items(): setattr(n, a, b)
    return n
BM = {}
for i, n in enumerate(MN):
    m = bpy.data.materials.new('bk_' + n); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); L = t.links.new; node(t, 'ShaderNodeOutputMaterial', name='OUT'); geo = node(t, 'ShaderNodeNewGeometry')
    vm = node(t, 'ShaderNodeVectorMath', operation='MULTIPLY_ADD'); L(geo.outputs['Position'], vm.inputs[0]); vm.inputs[1].default_value = (.01,) * 3; vm.inputs[2].default_value = (.4,) * 3; e = node(t, 'ShaderNodeEmission', name='POS'); L(vm.outputs[0], e.inputs[0])
    for nm in ('GUV', 'GMX'):
        uv = node(t, 'ShaderNodeUVMap'); uv.uv_map = nm; vm = node(t, 'ShaderNodeVectorMath', operation='MULTIPLY_ADD'); L(uv.outputs[0], vm.inputs[0]); vm.inputs[1].default_value = (.05,) * 3; vm.inputs[2].default_value = (.1, .1, 0); e = node(t, 'ShaderNodeEmission', name=nm); L(vm.outputs[0], e.inputs[0])
    ed = node(t, 'ShaderNodeAmbientOcclusion', samples=24, inside=True, only_local=True); ed.inputs['Distance'].default_value = .045; cv = node(t, 'ShaderNodeAmbientOcclusion', samples=24, only_local=True); cv.inputs['Distance'].default_value = .09
    cb = node(t, 'ShaderNodeCombineXYZ'); L(ed.outputs[1], cb.inputs[0]); L(cv.outputs[1], cb.inputs[1]); e = node(t, 'ShaderNodeEmission', name='MSK'); L(cb.outputs[0], e.inputs[0])
    a_ = node(t, 'ShaderNodeAmbientOcclusion', samples=32, only_local=True); a_.inputs['Distance'].default_value = .5; e = node(t, 'ShaderNodeEmission', name='AO'); L(a_.outputs[1], e.inputs[0])
    e = node(t, 'ShaderNodeEmission', name='IDM'); e.inputs[0].default_value = ((i + 1) / 16,) * 3 + (1,)
    bv = node(t, 'ShaderNodeBevel', samples=8); bv.inputs[0].default_value = .012; df = node(t, 'ShaderNodeBsdfDiffuse', name='NRM'); L(bv.outputs[0], df.inputs['Normal']); BM[n] = m
def cut_slots(me, cuts):
    """real rounded holes through the front plate, with a short inner wall so the steel has thickness"""
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); uvs = list(bm.loops.layers.uv)
    for cx, z0, z1, w in cuts:
        k = w * .58; pl = [((cx - w, 0, 0), (1, 0, 0)), ((cx + w, 0, 0), (-1, 0, 0)), ((0, 0, z0), (0, 0, 1)), ((0, 0, z1), (0, 0, -1))] + [((cx + sx * (w - k), 0, zz), (-sx, 0, sz)) for sx in (-1, 1) for zz, sz in ((z0, 1), (z1, -1))]
        def near(f): X = [v.co.x for v in f.verts]; Z = [v.co.z for v in f.verts]; return max(X) > cx - w and min(X) < cx + w and max(Z) > z0 and min(Z) < z1 and f.calc_center_median().y > .3 and f.normal.y > .1
        for co, no in pl:
            bm.normal_update(); fs = [f for f in bm.faces if near(f)]; bmesh.ops.bisect_plane(bm, geom=fs + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts}), dist=1e-5, plane_co=co, plane_no=no)
        bm.normal_update(); old = {e for e in bm.edges if e.is_boundary}
        dead = [f for f in bm.faces if near(f) and all((f.calc_center_median() - Vector(co)).dot(Vector(no)) > 0 for co, no in pl)]; ed = {e for f in dead for e in f.edges}; bmesh.ops.delete(bm, geom=dead, context='FACES_ONLY'); new = {}
        rim = [e for e in ed if e.is_valid and len(e.link_faces) == 1 and e not in old]; print('slot', round(cx, 2), 'removed', len(dead), 'rim', len(rim))
        for e in rim:
            f = e.link_faces[0]; lp = next(l for l in f.loops if l.edge == e); a, b_ = lp.vert, lp.link_loop_next.vert; q = [[l[u].uv.copy() for u in uvs] for l in (lp, lp.link_loop_next)]
            for v in (a, b_):
                if v not in new: new[v] = bm.verts.new(v.co - Vector((0, .045, 0)))
            nf = bm.faces.new((b_, a, new[a], new[b_])); nf.material_index = f.material_index; nf.smooth = False
            for l, src in zip(nf.loops, (q[1], q[0], q[0], q[1])):
                for u, val in zip(uvs, src): l[u].uv = val
        for e in [e for e in ed if e.is_valid and not e.link_faces]: bm.edges.remove(e)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3]); bm.to_mesh(me); bm.free()
# ---- closed rings: the shell offsets the two ends of a ring differently, which leaves a hairline crack; weld them
for g, f in F.items():
    M = S.meta.get(g)
    if not M: continue
    lo = np.array(f).min(); R_, C_ = M['R'], M['C']; a = lo + (np.arange(R_)[:, None] * C_ * 2 + np.arange(2)).ravel(); b_ = a + (C_ - 1) * 2
    if b_.max() < len(V) and np.linalg.norm(V[a] - V[b_], axis=1).max() < .035: V[a] = V[b_] = (V[a] + V[b_]) / 2
# ---- one mesh per limb, outer shell only, UVs from the grid
OBJ = {}; LIMBS = [l for l in CENT if any(g.startswith(l + '__') for g in F)]
for limb in LIMBS:
    vs = []; fs = []; ms = []; uv = []; guv = []; gmx = []; ox = 0.; c = np.array(CENT[limb])
    for g, f in F.items():
        if not g.startswith(limb + '__'): continue
        M = S.meta.get(g) or next(v for k, v in S.meta.items() if k == g); f = np.array(f); lo = f.min(); q = f - lo; R, C = M['R'], M['C']
        n = np.cross(V[f[:, 1]] - V[f[:, 0]], V[f[:, 2]] - V[f[:, 0]]); ctr = V[f].mean(1); A_, B_ = (q % 2 == 0).all(1), (q % 2 == 1).all(1); d = np.linalg.norm(ctr - np.array(M['p']), axis=1); sg = (n @ np.array(M['d'])) / (np.linalg.norm(n, axis=1) * np.linalg.norm(M['d']) + 1e-12)
        near = np.argsort(d + (A_ | B_ == 0) * 99 + (np.abs(sg) < .5) * 50)[:8]; vote = sum((1 if A_[i] else -1) * sg[i] for i in near)
        if abs(vote) < .6: print('VOTE?', g, round(float(vote), 2))
        use = np.ones(len(f), bool) if M['keep'] else (A_ if vote > 0 else B_); f, q = f[use], q[use]
        if q.max() // 2 >= R * C: print('GRID?', g, q.max(), R, C)
        U, W = np.array(M['U']), np.array(M['V']); side = q % 2; cell = q // 2; u, v = U[cell % C], W[cell // C]; inner = (side == (1 if vote > 0 else 0)).all(1)
        base = len(vs); ids = np.unique(f); mp = {x: base + i for i, x in enumerate(ids)}; vs += list(V[ids] + c)
        for t in range(len(f)):
            if M['keep'] and side[t].min() != side[t].max(): off = side[t] * .03
            else: off = np.zeros(3)
            shift = U[-1] + .3 if (M['keep'] and inner[t]) else 0
            fs.append(tuple(mp[x] for x in f[t])); ms.append(g.split('__')[1]); uv += [(ox + shift + u[t][k] + off[k], v[t][k] + off[k]) for k in range(3)]; guv += [(u[t][k], v[t][k]) for k in range(3)]; gmx += [(U[-1], W[-1])] * 3
        ox += (U[-1] + .3) * (2 if M['keep'] else 1)
    me = bpy.data.meshes.new(limb); me.from_pydata(vs, [], fs); used = sorted(set(ms), key=MN.index)
    for x in used: me.materials.append(BM[x])
    me.polygons.foreach_set('material_index', [used.index(x) for x in ms])
    for nm, dat in (('UVMap', uv), ('GUV', guv), ('GMX', gmx)): me.uv_layers.new(name=nm).data.foreach_set('uv', np.array(dat, np.float32).ravel())
    if limb == 'Head' and S.cuts: me.update(); cut_slots(me, S.cuts)
    me.uv_layers.active_index = 0; me.uv_layers[0].active_render = True; o = bpy.data.objects.new(limb, me); bpy.context.collection.objects.link(o); OBJ[limb] = o
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0004); bpy.ops.mesh.dissolve_degenerate(threshold=.0004); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40))
print('TRIS', {k: len(o.data.polygons) for k, o in OBJ.items()}, 'suit', sum(len(o.data.polygons) * (2 if k.startswith('Right') else 1) for k, o in OBJ.items()), 'T', round(time.time() - T0))
srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 0, 1) ** (1 / 2.4) - .055)
b = sc.render.bake; b.use_clear = False; b.margin = 8; b.margin_type = 'EXTEND'; b.normal_g = 'POS_Y'; b.use_selected_to_active = False; sc.world = bpy.data.worlds.new('w')
for at in 'AB':
    objs = [OBJ[l] for l in LIMBS if ATLAS[l] == at]
    for x in bpy.context.selected_objects: x.select_set(False)
    for x in objs: x.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(udim_source='CLOSEST_UDIM', rotate=True, rotate_method='CARDINAL', scale=True, margin_method='FRACTION', margin=.0025, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT'); ua = ga = 0
    for x in objs:
        u = np.empty(len(x.data.loops) * 2, np.float32); x.data.uv_layers[0].data.foreach_get('uv', u); u = u.reshape(-1, 3, 2) if len(u) == len(x.data.polygons) * 6 else None
        if u is not None: ua += np.abs(np.cross(u[:, 1] - u[:, 0], u[:, 2] - u[:, 0])).sum() / 2
        ga += sum(p.area for p in x.data.polygons)
    DEN = math.sqrt(max(ua, .3) / ga) * RES; print('ATLAS', at, 'fill', round(float(ua), 2), 'px/stud at 1024', round(DEN / 2))
    img = {k: bpy.data.images.new(k, RES, RES, float_buffer=True) for k in ('POS', 'IDM', 'MSK', 'AO', 'NRM', 'GUV', 'GMX')}
    for im in img.values(): im.colorspace_settings.name = 'Non-Color'
    cp = []
    for pi, ob in enumerate(objs): k = ob.copy(); k.hide_render = False; k.data = ob.data.copy(); k.data.transform(Matrix.Translation((10 * pi, 0, 0))); bpy.context.collection.objects.link(k); cp.append(k)
    for x in OBJ.values(): x.hide_render = True
    for x in bpy.context.selected_objects: x.select_set(False)
    for x in cp: x.select_set(True)
    bpy.context.view_layer.objects.active = cp[0]; bpy.ops.object.join(); J = bpy.context.view_layer.objects.active; J.data.uv_layers.active_index = 0
    tn = {}
    for m in BM.values():
        tn[m.name] = m.node_tree.nodes.get('TGT') or node(m.node_tree, 'ShaderNodeTexImage', name='TGT'); m.node_tree.nodes.active = tn[m.name]
    KEY = hashlib.md5((''.join(l.split(' = ', 1)[0].rsplit('__', 1)[0] + l.split(' = ', 1)[1] for l in open(f'{OUT}/{SET}.sculta') if ATLAS[l.split('__')[0]] == at) + str(RES) + 'weld' + (str(S.cuts) if at == 'A' and S.cuts else '')).encode()).hexdigest(); CACHE = f'{OUT}/bake_{at}.npz'; hit = os.path.exists(CACHE) and str(np.load(CACHE)['key']) == KEY
    for k, spp in () if hit else (('POS', 1), ('IDM', 1), ('GUV', 1), ('GMX', 1), ('MSK', 6), ('AO', 6), ('NRM', 8)):
        for m in BM.values(): m.node_tree.links.new(m.node_tree.nodes[k].outputs[0], m.node_tree.nodes['OUT'].inputs['Surface']); tn[m.name].image = img[k]
        sc.cycles.samples = spp; bpy.ops.object.bake(type='NORMAL' if k == 'NRM' else 'EMIT')
    arr = {}
    for k, im in img.items(): a = np.empty(RES * RES * 4, np.float32); im.pixels.foreach_get(a); arr[k] = a.reshape(RES, RES, 4)[..., :3].copy(); bpy.data.images.remove(im)
    if hit: arr = {k: v.astype(np.float32) for k, v in np.load(CACHE).items() if k != 'key'}; print('reused shading passes', at)
    else: np.savez(CACHE, key=KEY, **{k: v if k in ('POS', 'GUV', 'GMX') else v.astype(np.float16) for k, v in arr.items()})
    bpy.data.objects.remove(J); print('T bake', at, round(time.time() - T0))
    PID = np.where(arr['IDM'][..., 0] > .03, np.round((arr['POS'][..., 0] - .4) / .01 / 10).astype(int) + 1, 0); ys, xs = np.nonzero(PID); P = (arr['POS'][ys, xs].astype(np.float64) - .4) / .01; P[:, 0] -= 10 * (PID[ys, xs] - 1); N = len(P)
    mid = np.clip(np.round(arr['IDM'][ys, xs, 0] * 16).astype(int) - 1, 0, len(MN) - 1); ao = arr['AO'][ys, xs, 0]; pid = PID[ys, xs]
    o = {k: np.zeros(N, np.float32) for k in ('h', 'black', 'ink', 'trim', 'rivet')}; g_ = (arr['GUV'][ys, xs] - .1) / .05; gm = (arr['GMX'][ys, xs] - .1) / .05; o.update(gu=g_[:, 0], gv=g_[:, 1], gmax=gm[:, 0], gvmax=gm[:, 1])
    cav = step_ = paint15.step(.15, .8, 1 - arr['MSK'][ys, xs, 1]); o['cav'] = cav.astype(np.float32); bend = np.linalg.norm(arr['NRM'][ys, xs, :2] * 2 - 1, axis=1); o['edge'] = (paint15.step(.10, .42, bend) * (.35 + .65 * paint15.step(.12, .55, 1 - arr['MSK'][ys, xs, 0])) * (1 - .7 * cav)).astype(np.float32)
    for i, x in enumerate(objs):
        w = np.nonzero(pid == i + 1)[0]; sub = {k: v[w] for k, v in o.items()}; mm = mid[w]; sub['is'] = lambda nm, mm=mm: (mm == MN.index(nm)).astype(float)
        for d in S.details.get(x.name, []): d(P[w], sub)
        for k in o: o[k][w] = sub[k]
    col, ro, mt, h = paint15.paint(P, mid, MN, o, ao, designs.COL[SET])
    H = np.zeros((RES, RES)); H[ys, xs] = h; Q = np.full((RES, RES, 3), 99.); Q[ys, xs] = P
    def grad(ax):
        f = np.roll(H, -1, ax) - H; bk = H - np.roll(H, 1, ax); lim = 6.3 / DEN; a = np.abs(np.roll(Q, -1, ax) - Q).sum(-1) < lim; c = np.abs(Q - np.roll(Q, 1, ax)).sum(-1) < lim; return (f * a + bk * c) / np.maximum(a.astype(int) + c, 1) * DEN
    gx, gy = grad(1), grad(0); nb = arr['NRM'] * 2 - 1; nb[np.linalg.norm(nb, axis=-1) < .5] = (0, 0, 1)
    nn = np.stack([nb[..., 0] / np.maximum(nb[..., 2], .2) - gx, nb[..., 1] / np.maximum(nb[..., 2], .2) - gy, np.ones((RES, RES))], -1); nn /= np.linalg.norm(nn, axis=-1)[..., None]
    def full(v, bg): a = np.empty((RES, RES, v.shape[1])); a[:] = bg; a[ys, xs] = v; return a
    def save(a, name):
        a = a.reshape(RES // 2, 2, RES // 2, 2, -1).mean((1, 3))
        if name == 'normal': v = a * 2 - 1; a = v / np.linalg.norm(v, axis=-1)[..., None] * .5 + .5
        if a.shape[2] == 1: a = np.repeat(a, 3, 2)
        im = bpy.data.images.new('o_' + name, RES // 2, RES // 2, alpha=False); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.concatenate([np.clip(a, 0, 1), np.ones(a.shape[:2] + (1,))], 2).astype(np.float32).ravel()); im.filepath_raw = f'{OUT}/{SET}_{at}_{name}.png'; im.file_format = 'PNG'; im.save()
    save(srgb(full(col, .05)), 'color'); save(nn * .5 + .5, 'normal'); save(full(ro[:, None], .7), 'roughness'); save(full(mt[:, None], 0), 'metalness'); print('T paint', at, round(time.time() - T0))
# ---- fit to the standard blocky R15 body, then pack for Studio (Roblox axes: x, z, -y)
for limb, ob in OBJ.items():
    co = np.empty(len(ob.data.vertices) * 3, np.float32); ob.data.vertices.foreach_get('co', co); ob.data.vertices.foreach_set('co', kit15.fit(limb, co.reshape(-1, 3)).astype(np.float32).ravel()); ob.data.update()
CENT = kit15.BODY
blob = bytearray(); index = []
for limb, ob in OBJ.items():
    me = ob.data; me.calc_loop_triangles(); nl = len(me.loops); co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3) - np.array(CENT[limb], np.float32); vi = np.empty(nl, int); me.loops.foreach_get('vertex_index', vi); nr = np.empty(nl * 3, np.float32); me.corner_normals.foreach_get('vector', nr); nr = nr.reshape(-1, 3); uv = np.empty(nl * 2, np.float32); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    P = co[vi][:, [0, 2, 1]] * (1, 1, -1); R = nr[:, [0, 2, 1]] * (1, 1, -1); lo, hi = P.min(0), P.max(0); key = np.concatenate([np.round((P - lo) / np.maximum(hi - lo, 1e-9) * 65535), np.round(R * 60), np.round(np.stack([uv[:, 0], 1 - uv[:, 1]], 1) * 65535)], 1).astype(int)
    uq, inv = np.unique(key, axis=0, return_inverse=True); inv = np.asarray(inv).reshape(-1); tr = np.array([t.loops[:] for t in me.loop_triangles]); fc = inv[tr]; assert len(uq) < 65536
    index.append([limb, ATLAS[limb], len(uq), len(fc), [round(float(x), 5) for x in lo], [round(float(x), 5) for x in hi], len(blob)]); blob += uq[:, :3].astype('<u2').tobytes() + np.clip(uq[:, 6:8], 0, 65535).astype('<u2').tobytes() + uq[:, 3:6].astype('i1').tobytes() + fc.astype('<u2').tobytes()
    if len(blob) % 2: blob += b'\0'
import base64
open(f'{OUT}/{SET}.txt', 'wb').write(base64.b64encode(bytes(blob))); json.dump(index, open(f'{OUT}/{SET}.idx.json', 'w')); print('PACK', len(blob), 'bytes', [i[:4] for i in index])
# ---- preview
if os.environ.get('GENTLE'): print('DONE', SET, round(time.time() - T0), 's'); sys.exit(0)  # looked at in Studio instead
MT = {}
for at in 'AB':
    m = bpy.data.materials.new('prev' + at); m.use_nodes = True; t = m.node_tree; bs = t.nodes['Principled BSDF']
    def tx(n, cs): k = t.nodes.new('ShaderNodeTexImage'); k.image = bpy.data.images.load(f'{OUT}/{SET}_{at}_{n}.png'); k.image.colorspace_settings.name = cs; return k.outputs[0]
    t.links.new(tx('color', 'sRGB'), bs.inputs['Base Color']); t.links.new(tx('roughness', 'Non-Color'), bs.inputs['Roughness']); t.links.new(tx('metalness', 'Non-Color'), bs.inputs['Metallic']); nm = t.nodes.new('ShaderNodeNormalMap'); nm.uv_map = 'UVMap'; t.links.new(tx('normal', 'Non-Color'), nm.inputs['Color']); t.links.new(nm.outputs[0], bs.inputs['Normal']); MT[at] = m
for x in OBJ.values(): x.data.materials.clear(); x.data.materials.append(MT[ATLAS[x.name]]); x.data.polygons.foreach_set('material_index', [0] * len(x.data.polygons))
def char(pos, rz):
    M = Matrix.Translation(pos) @ Matrix.Rotation(math.radians(rz), 4, 'Z')
    for l, x in OBJ.items():
        for k in ((1, -1) if l.startswith('Right') else (1,)): d = bpy.data.objects.new('c', x.data); d.matrix_world = M @ Matrix.Scale(k, 4, (1, 0, 0)); bpy.context.collection.objects.link(d)
w = sc.world; w.use_nodes = True; t = w.node_tree; bg = t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground'); wo = t.nodes.get('World Output') or t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.outputs[0], wo.inputs[0]); env = t.nodes.new('ShaderNodeTexEnvironment'); hd = os.path.join(bpy.utils.resource_path('LOCAL'), 'datafiles', 'studiolights', 'world'); env.image = bpy.data.images.load(os.path.join(hd, 'courtyard.exr')); lp = t.nodes.new('ShaderNodeLightPath'); mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; t.links.new(lp.outputs[0], mx.inputs[0]); t.links.new(env.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.20, .30, .38, 1); t.links.new(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .9
def sun(rot, e, a, c=(1, 1, 1)): l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = a; l.color = c; k = bpy.data.objects.new('s', l); k.rotation_euler = [math.radians(q) for q in rot]; bpy.context.collection.objects.link(k)
sun((52, 0, 205), 3.2, .08, (1, .96, .9)); sun((62, 0, 20), 1.2, .3, (.8, .88, 1))
char((-4.2, 0, 0), 20); char((0, 0, 0), 0); char((4.2, 0, 0), 150)
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.cycles.samples = 48; sc.cycles.use_denoising = True; cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); sc.camera = co
def shot(name, loc, at, lens, res): co.location = loc; co.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = lens; sc.render.resolution_x, sc.render.resolution_y = res; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 93; sc.render.filepath = f'{OUT}/{name}.jpg'; bpy.ops.render.render(write_still=True)
shot('sheet', (0, 22, 4.6), (0, 0, 2.75), 60, (1900, 900)); shot('close', (-1.6, 9, 4.6), (0, 0, 3.5), 72, (1100, 1100)); print('DONE', SET, round(time.time() - T0), 's')
