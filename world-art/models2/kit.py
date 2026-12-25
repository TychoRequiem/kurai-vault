"""Models round 1 (2026-12-23): extra shapes, shaders with a palette per village, bake, export, views.
Every object script does: from kit import *; builds Geo's; run(name, [geos], ...).
tools\\heavy.ps1 blender world-art\\models1\\<object>.py <log> <size> <samples> [geo]   (geo = shape and views only, no bake)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit_base import *
from mathutils.bvhtree import BVHTree
W = os.path.dirname(os.path.abspath(__file__)); a_ = sys.argv[sys.argv.index('--') + 1:]
SIZE = int(a_[0]); SPP = int(a_[1]); GEO = 'geo' in a_

# ---------------------------------------------------------------- shapes
def mesh_out(bm): bm.verts.ensure_lookup_table(); bm.verts.index_update(); return [v.co.copy() for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces]
def stone(g, mat, c, r, seed=0, cuts=9, sub=2, rot=0, rough=.05, bury=None, tint=None, k=1.0, depth=(.70, .93), lim=None):
    """worn natural stone: ellipsoid cut by planes, edges stay soft; faces under 'bury' (local z) are left out; lim = decimate to this many triangles"""
    rnd = random.Random(seed); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); P = []
    for _ in range(cuts):
        n = V((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, .8))).normalized(); P.append((n, rnd.uniform(*depth)))
    R = Matrix.Rotation(rot, 3, 'Z'); o = V((seed * 3.7, seed * 1.3, seed * 7.1))
    for v in bm.verts:
        p = v.co.copy()
        for n, d in P:
            e = p.dot(n) - d
            if e > 0: p -= n * e * .94
        p *= 1 + rough * mn.noise(p * 2.2 + o) * 2 + rough * .6 * mn.noise(p * 5 + o); v.co = R @ V((p.x * r[0], p.y * r[1], p.z * r[2]))
    if bury is not None: bmesh.ops.delete(bm, geom=[f for f in bm.faces if max(v.co.z for v in f.verts) < bury], context='FACES')
    if lim and len(bm.faces) > lim:
        me = bpy.data.meshes.new('t'); bm.to_mesh(me); ob = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(ob); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = lim / len(bm.faces)
        dg = bpy.context.evaluated_depsgraph_get(); bm.free(); bm = bmesh.new(); bm.from_mesh(ob.evaluated_get(dg).to_mesh()); bpy.data.objects.remove(ob)
    vs, fs = mesh_out(bm); bm.free(); return g.add([V(c) + v for v in vs], fs, mat, tint, k=k)
def lathe(g, mat, prof, n=16, c=(0, 0, 0), tint=None, k=1.0, M=None, sq=(1, 1)):
    """prof from bottom outside to top (r, z); outward faces"""
    M = M or Matrix.Identity(3); vs = []; lc = []; c = V(c); m = len(prof)
    for r, z in prof: vs += [c + M @ V((cos(2 * pi * j / n) * r * sq[0], sin(2 * pi * j / n) * r * sq[1], z)) for j in range(n)]
    fs = [[i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j] for i in range(m - 1) for j in range(n)]
    return g.add(vs, fs, mat, tint, k=k)
def disc(g, mat, c, r, n=16, tint=None, k=1.0, up=1, wob=0, dome=0):
    c = V(c); vs = [c + V((0, 0, dome))] + [c + V((cos(2 * pi * j / n) * r * (1 + U(-wob, wob)), sin(2 * pi * j / n) * r * (1 + U(-wob, wob)), 0)) for j in range(n)]
    fs = [[0, 1 + j, 1 + (j + 1) % n] for j in range(n)]; return g.add(vs, fs if up > 0 else [f[::-1] for f in fs], mat, tint, k=k)
def log(g, p, q, r0, r1, n=9, seed=0, mat='bark', end='endgrain', segs=5, wob=.05, bend=.06):
    """round wood with uneven bark and sawn or split ends"""
    rnd = random.Random(seed); p, q = V(p), V(q); d = q - p; L = d.length; x = d.orthogonal().normalized(); pts = []; o = V((seed, 2.3 * seed, 0))
    z = d.normalized(); y = z.cross(x); vs = []; lc = []; sh = [1 + rnd.uniform(-.10, .10) for _ in range(n)]
    for i in range(segs + 1):
        t = i / segs; r = lerp(r0, r1, t); c = p + d * t + (x * mn.noise(V((t * 2, 0, 0)) + o) + y * mn.noise(V((t * 2, 5, 0)) + o)) * bend * L
        for j in range(n):
            a = 2 * pi * j / n; rr = r * sh[j] * (1 + rnd.uniform(-wob, wob)); vs.append(c + (x * cos(a) + y * sin(a)) * rr + z * (rnd.uniform(-.03, .03) if i in (0, segs) else 0)); lc.append((t * L + seed * 3, cos(a) * r, sin(a) * r))
    fs = [[i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j] for i in range(segs) for j in range(n)]; per = 2 * pi * max(r0, r1); uv = []
    for f, (i, j) in zip(fs, [(i, j) for i in range(segs) for j in range(n)]): u0, u1 = j / n * per, (j + 1) / n * per; v0, v1 = i / segs * L, (i + 1) / segs * L; uv.append([(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    g.add(vs, fs, mat, rnd.random(), lc, uv); b = segs * n
    for ring, rev in (([vs[j] for j in range(n)], True), ([vs[b + j] for j in range(n)], False)):
        c = sum(ring, V()) / n; lo = [((v - c).dot(x), (v - c).dot(y), 0) for v in ring]; f = list(range(n)); f = f[::-1] if rev else f; g.add(ring, [f], end, rnd.random(), lo, [[(lo[i][0], lo[i][1]) for i in f]])
def ropetube(g, pts, r, n=6, closed=False, cap=True, k=1.0, tint=.5, cuts=5.0): return tube(g, 'rope', pts, r, n, cap, tint, k, None, closed, cuts)
def lashing(g, c, axis, rad, r=.045, turns=4, n=5, per=9, sq=(1, 1), side=None):
    """turns of rope around a post or joint"""
    c, z = V(c), V(axis).normalized(); x = (V(side) if side else z.orthogonal()).normalized(); y = z.cross(x); N_ = turns * per
    pts = [c + x * cos(2 * pi * j / per) * rad * sq[0] + y * sin(2 * pi * j / per) * rad * sq[1] + z * (j / per - turns / 2) * r * 1.9 for j in range(N_ + 1)]; ropetube(g, pts, r, n)
def knot(g, c, r=.09, ax=(0, 0, 1), seed=0, n=5):
    """small trefoil: reads as a real knot"""
    c = V(c); z = V(ax).normalized(); x = z.orthogonal().normalized(); y = z.cross(x); pts = []
    for i in range(18): t = 2 * pi * i / 18; pts.append(c + (x * (sin(t) + 2 * sin(2 * t)) + y * (cos(t) - 2 * cos(2 * t)) - z * sin(3 * t) * .8) * r * .62)
    ropetube(g, pts, r * .62, n, True, False)
def ring3(g, mat, c, ax, R, r, n=12, m=5, tint=.5):
    c = V(c); z = V(ax).normalized(); x = z.orthogonal().normalized(); y = z.cross(x); tube(g, mat, [c + (x * cos(2 * pi * j / n) + y * sin(2 * pi * j / n)) * R for j in range(n)], r, m, False, tint, closed=True)
def cloth(g, mat, P, nu, nv, tint=.5, two=True, th=.02, k=1.0):
    """sheet from a function P(u, v) with its back"""
    vs = [V(P(i / nu, j / nv)) for i in range(nu + 1) for j in range(nv + 1)]; w = nv + 1; fs = [[i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1] for i in range(nu) for j in range(nv)]
    su = [0]; sv = [0]
    for i in range(nu): su.append(su[-1] + (vs[(i + 1) * w + nv // 2] - vs[i * w + nv // 2]).length)
    for j in range(nv): sv.append(sv[-1] + (vs[(nu // 2) * w + j + 1] - vs[(nu // 2) * w + j]).length)
    uv = [[(su[i // w], sv[i % w]) for i in f] for f in fs]; loc = [(su[i // w], sv[i % w], 0) for i in range(len(vs))]; g.add(vs, fs, mat, tint, loc, uv, k)
    if two:
        n = [V((0, 0, 0)) for _ in vs]
        for f in fs:
            q = (vs[f[1]] - vs[f[0]]).cross(vs[f[2]] - vs[f[0]])
            for i in f: n[i] += q
        g.add([v - m.normalized() * th for v, m in zip(vs, n)], [f[::-1] for f in fs], mat, tint, loc, [u[::-1] for u in uv], k * .6)

# ---------------------------------------------------------------- palettes: (dark, light, second, third) in sRGB 0..1
PAL = {
    'plate': dict(raw=((.6, .5, .4), (.8, .7, .6)), stone=((.4, .4, .4),) * 4, wood=((.36, .255, .165), (.56, .41, .27)), paint=((.2, .2, .2), (.3, .3, .3)), tile=((.2, .2, .2), (.3, .3, .3)), moss=((.2, .3, .1), (.4, .5, .2)), m=0, damp=0, warm=0, band=0),
    'mist': dict(raw=((.55, .60, .60), (.76, .80, .78)), stone=((.335, .385, .415), (.47, .515, .53), (.43, .415, .385), (.27, .33, .37)), wood=((.27, .245, .215), (.46, .425, .37)), paint=((.10, .235, .235), (.19, .36, .345)), tile=((.115, .21, .225), (.215, .345, .345)), moss=((.19, .25, .155), (.36, .43, .25)), m=1.0, damp=.38, warm=0, band=0),
    'leaf': dict(raw=((.66, .58, .43), (.86, .80, .66)), stone=((.42, .39, .34), (.60, .56, .48), (.50, .42, .33), (.35, .35, .33)), wood=((.27, .185, .125), (.46, .33, .22)), paint=((.13, .25, .125), (.25, .39, .20)), tile=((.10, .155, .33), (.17, .245, .46)), moss=((.20, .28, .11), (.39, .49, .20)), m=.85, damp=.25, warm=0, band=0),
    'sand': dict(raw=((.62, .40, .17), (.82, .60, .30)), stone=((.60, .42, .27), (.80, .62, .42), (.68, .40, .26), (.52, .35, .24)), wood=((.27, .165, .11), (.44, .29, .19)), paint=((.33, .07, .06), (.48, .13, .10)), tile=((.40, .14, .10), (.55, .22, .15)), moss=((.62, .48, .32), (.80, .65, .45)), m=.55, damp=.12, warm=1, band=1),
}
def scale3(c, k): return tuple(min(1, x * k) for x in c)
def shader(kind, img, pal='mist', big=1.0):
    """painted look of the villages. big = size of the stone pattern (training rocks 0.4)"""
    pl = PAL[pal]; s = N('M_' + kind); at = lambda n_: s.n('ShaderNodeAttribute', attribute_name=n_)
    P = at('loc').outputs['Vector']; t = at('tint').outputs['Fac']; geo = s.n('ShaderNodeNewGeometry'); pos = geo.outputs['Position']; sx = s.n('ShaderNodeSeparateXYZ'); s.put(sx.inputs[0], pos); x, y, z = sx.outputs
    sn = s.n('ShaderNodeSeparateXYZ'); s.put(sn.inputs[0], geo.outputs['Normal']); up = sn.outputs[2]; sl = s.n('ShaderNodeSeparateXYZ'); s.put(sl.inputs[0], P); l0, l1, l2 = sl.outputs
    bv = s.n('ShaderNodeBevel', samples=6); bv.inputs[0].default_value = {'stone': .075 / big, 'wood': .03, 'paint': .03, 'iron': .02}.get(kind, .02)
    dt = s.n('ShaderNodeVectorMath', operation='DOT_PRODUCT'); s.put(dt.inputs[0], bv.outputs[0]); s.put(dt.inputs[1], geo.outputs['Normal']); edge = s.step(dt.outputs['Value'], .995, .90)
    ao = s.n('ShaderNodeAmbientOcclusion', samples=8); ao.inputs['Distance'].default_value = {'iron': .3, 'wood': .35, 'stone': .55 / big}.get(kind, .4); occ = ao.outputs['AO']; crev = s.step(occ, .15, .85)
    ao2 = s.n('ShaderNodeAmbientOcclusion', samples=6); ao2.inputs['Distance'].default_value = .16 if kind != 'stone' else .16 / big; ink = s.step(ao2.outputs['AO'], .25, .80)
    def warp(sc, amt=1.):
        wv = s.n('ShaderNodeVectorMath', operation='MULTIPLY_ADD'); nn = s.n('ShaderNodeTexNoise'); s.put(nn.inputs['Vector'], P); nn.inputs['Scale'].default_value = sc; nn.inputs['Detail'].default_value = 4; s.put(wv.inputs[0], nn.outputs[1]); wv.inputs[1].default_value = (amt,) * 3; s.put(wv.inputs[2], P); return wv.outputs[0]
    b = big if kind == 'stone' else 1; n1 = s.noise(P, 1.3 * b, 4); n2 = s.noise(P, 5. * b, 5, .6); n3 = s.noise(P, 22. * max(b, .55), 3, .6); h = 0.; bst = .35; hd = .12; rough = .85; hs = .5; ps = lambda *c: lin(c)
    if kind == 'stone':
        d_, l_, s2, s3 = pl['stone']; c = s.mix(lin(d_), lin(l_), s.step(n1, .3, .7) if big < 1 else t); c = s.mix(c, lin(s2), s.step(s.math('FRACT', s.mul(t, 7.3)), .72, .9, 0, .7) if big >= 1 else s.step(s.noise(P, .55, 3), .52, .68, 0, .6)); c = s.mix(c, lin(s3), s.step(s.math('FRACT', s.mul(t, 13.7)), .75, .9, 0, .75) if big >= 1 else s.step(s.noise(P, .8, 3, .55, (1, 1.3, .8)), .54, .70, 0, .7))
        c = s.mix(c, (0, 0, 0), s.step(n1, .52, .30, 0, .36)); c = s.mix(c, lin(scale3(l_, 1.28)), s.step(n1, .52, .72, 0, .42)); st = s.noise(P, 9. * b, 4, .6, (1, 1, .22)); c = s.mix(c, lin(scale3(l_, 1.22)), s.step(st, .54, .72, 0, .35)); c = s.mix(c, lin(scale3(d_, .52)), s.step(st, .46, .30, 0, .42))
        bh = 0.
        vh = 0.; core = 0.
        if VEIN:   # bands of ore through the rock; vn = distance to up to three planes
            sv = s.n('ShaderNodeSeparateXYZ'); s.put(sv.inputs[0], at('vn').outputs['Vector']); wob = s.add(s.mul(s.sub(s.noise(pos, 1.1, 4, .6), .5), .75), s.mul(s.sub(n2, .5), .30)); dm = 9.
            for i in range(3): dm = s.math('MINIMUM', dm, s.math('ABSOLUTE', s.add(sv.outputs[i], s.mul(wob, (1., -1., .7)[i]))))
            wd = s.add(.16, s.mul(n1, .36)); core = s.step(s.sub(dm, wd), .03, -.05); halo = s.mul(s.step(dm, 1.05, .15), s.step(n2, .36, .58)); fac = s.voro(warp(2.5, .25), 4.2, 'DISTANCE_TO_EDGE'); cel = s.voro(warp(2.5, .25), 4.2); spk = s.mul(s.step(s.voro(warp(6., .22), 3.4), .24, .20), s.step(dm, 1.0, .45), s.step(n1, .46, .54)); core = s.math('MAXIMUM', core, spk)
            if VEIN == 'coal':
                c = s.mix(c, lin((.16, .165, .18)), s.mul(halo, .62)); cc = s.mix(lin((.030, .032, .038)), lin((.115, .122, .145)), s.step(cel, .25, .55)); cc = s.mix(cc, lin((.29, .31, .36)), s.mul(s.step(n3, .58, .70), .55))
            else:
                c = s.mix(c, lin((.42, .25, .155)), s.mul(halo, .66)); c = s.mix(c, lin((.27, .15, .10)), s.mul(s.step(dm, .75, .25), s.step(n1, .45, .62), .6)); cc = s.mix(lin((.17, .10, .085)), lin((.44, .235, .125)), s.step(n2, .38, .62)); cc = s.mix(cc, lin((.55, .56, .59)), s.mul(s.step(cel, .42, .24), s.step(n3, .42, .55), .85))
            c = s.mix(c, cc, core); c = s.mix(c, (0, 0, 0), s.mul(core, s.step(fac, .07, .01), .7)); vh = s.mul(core, s.add(.35, s.mul(s.step(fac, .0, .12), .35)))
        if pl['band']:   # layers of sandstone
            zz = s.add(s.mul(l2, 1.0), s.mul(s.sub(s.noise(P, .5, 3), .5), 1.3)); q = s.n('ShaderNodeCombineXYZ'); s.put(q.inputs[2], zz); lay = s.noise(q.outputs[0], 1.9 if big < 1 else 4., 4, .7); c = s.mix(c, lin(scale3(s2, .88)), s.step(lay, .50, .60, 0, .75)); c = s.mix(c, lin(scale3(l_, 1.16)), s.step(lay, .44, .34, 0, .7)); bh = s.mul(s.step(lay, .42, .58), .5)
        w_ = warp(4. * b, 1.); ck = s.voro(w_, 1.15 * b, 'DISTANCE_TO_EDGE'); ckm = s.mul(s.step(ck, .035, .004), s.step(s.noise(P, .9 * b, 2), .50, .60)); pit = s.mul(s.step(s.voro(w_, 5.5 * b), .20, .11), s.step(n2, .50, .62)); pit = s.mul(pit, .0 if VEIN else 1.); c = s.mix(c, lin(scale3(d_, .36)), s.math('MAXIMUM', s.mul(ckm, .85), s.mul(pit, .6)))
        if big < 1: ck2 = s.voro(warp(2.4, .5), 1.7, 'DISTANCE_TO_EDGE'); cm2 = s.mul(s.step(ck2, .03, .006), s.step(n1, .46, .58), .7); c = s.mix(c, lin(scale3(d_, .42)), s.mul(cm2, .8)); ckm = s.math('MAXIMUM', ckm, cm2); c = s.mix(c, lin(scale3(l_, 1.2)), s.step(n3, .58, .72, 0, .35)); c = s.mix(c, lin(scale3(d_, .6)), s.step(n3, .42, .30, 0, .35))
        h = s.add(s.add(s.add(s.mul(n1, .5), s.mul(n2, .30)), s.add(s.mul(n3, .07 if big >= 1 else .14), s.mul(s.math('MAXIMUM', ckm, s.mul(pit, .7)), -.22))), bh); bst = .55 if big >= 1 else .75; hd = .12 if big >= 1 else .22; rough = s.add(.72 if pal != 'mist' else .60, s.mul(n2, .3)); h = s.add(h, vh) if VEIN else h; rough = s.sub(rough, s.mul(core, .38 if VEIN == 'coal' else .22)) if VEIN else rough; hi = lin(scale3(l_, 1.48)); hs = .60; inkc = lin(scale3(d_, .22))
    elif kind == 'coalore':   # glossy black blocks
        c = s.mix(lin((.028, .030, .036)), lin((.105, .112, .135)), t); lay = s.noise(P, 6., 3, .6, (.35, .35, 2.2)); c = s.mix(c, lin((.19, .20, .235)), s.step(lay, .54, .68, 0, .6)); c = s.mix(c, lin((.015, .015, .018)), s.step(lay, .45, .32, 0, .8)); h = s.add(s.mul(lay, .5), s.mul(n3, .1)); bst = .5; rough = s.add(.24, s.mul(n2, .28)); hi = lin((.42, .45, .52)); hs = .85; inkc = lin((.012, .012, .015))
    elif kind == 'ironore':   # heavy dark lumps: bare grey metal on the broken faces, rust in the hollows
        mt = s.mul(s.step(s.add(s.mul(s.noise(P, 2.6, 4, .6), .8), s.mul(t, .25)), .44, .56), s.step(occ, .35, .8)); c = s.mix(lin((.20, .12, .095)), lin((.43, .235, .13)), s.step(n2, .40, .64)); c = s.mix(c, s.mix(lin((.34, .345, .37)), lin((.62, .63, .66)), s.step(s.noise(P, 5., 3, .6, (.4, .4, 2.)), .38, .64)), s.mul(mt, .95)); c = s.mix(c, lin((.10, .065, .06)), s.step(s.voro(P, 7.5), .26, .10, 0, .7)); h = s.add(s.mul(n2, .5), s.mul(s.voro(P, 6.5), .15)); bst = .45; rough = s.sub(.80, s.mul(mt, .48)); hi = lin((.82, .82, .84)); hs = .8; inkc = lin((.05, .035, .03))
    elif kind in ('wood', 'paint', 'endgrain'):
        dk, lt = pl['wood']; c = s.mix(lin(dk), lin(lt), t); hi = lin(scale3(lt, 1.42)); inkc = lin(scale3(dk, .22)); rough = .84; hs = .6
        if kind == 'endgrain':
            r_ = s.math('SQRT', s.add(s.mul(l0, l0), s.mul(l1, l1))); rg_ = s.math('SINE', s.mul(s.add(r_, s.mul(n1, .06)), 95.)); c = s.mix(lin(scale3(lt, 1.35)), lin(scale3(lt, .82)), s.step(rg_, -.2, .8, 0, .8)); c = s.mix(c, lin(scale3(dk, .5)), s.mul(s.step(s.noise(P, 14., 3, .7), .56, .66), .8)); h = s.mul(rg_, .2); bst = .3
        else:
            gr = s.noise(P, 7., 5, .62, (.09, 1, 1), .6); gf_ = s.noise(P, 26., 3, .6, (.05, 1, 1)); c = s.mix(c, lin(scale3(lt, 1.25)), s.step(gr, .52, .68, 0, .55)); c = s.mix(c, lin(scale3(dk, .48)), s.step(gr, .47, .32, 0, .8)); c = s.mix(c, lin(scale3(dk, .55)), s.step(gf_, .44, .30, 0, .5))
            h = s.add(s.mul(gr, .6), s.mul(gf_, .25)); bst = .45
            if kind == 'paint':   # worn paint over the grain
                pd, pb = pl['paint']; pc = s.mix(lin(pd), lin(pb), s.step(s.add(s.mul(t, .6), s.mul(n1, .5)), .3, .85)); pc = s.mix(pc, lin(scale3(pd, .6)), s.step(gr, .48, .34, 0, .8)); pc = s.mix(pc, lin(scale3(pb, 1.2)), s.step(gf_, .56, .7, 0, .5)); off = s.math('MAXIMUM', s.mul(s.step(gr, .56, .64), s.step(n1, .44, .56)), s.mul(edge, s.step(n2, .36, .52))); c = s.mix(pc, c, s.mul(off, .85)); h = s.sub(h, s.mul(off, .12)); hs = .35; rough = s.add(.66, s.mul(off, .2))
    elif kind in ('bark', 'firelog'):
        dk, lt = pl['wood']; gr = s.noise(P, 5.5, 5, .65, (.22, 1, 1), 1.2); fl = s.voro(s.noise(P, 1, 1) if False else P, 5.5, 'DISTANCE_TO_EDGE'); mp = s.n('ShaderNodeMapping'); s.put(mp.inputs[0], warp(5., .18)); mp.inputs[3].default_value = (1.3, 4.2, 4.2); fl = s.voro(mp.outputs[0], 1.6, 'DISTANCE_TO_EDGE'); gap = s.step(fl, .11, .02)
        c = s.mix(lin(scale3(dk, .80)), lin(scale3(lt, .82)), s.step(s.add(s.mul(gr, .8), s.mul(t, .2)), .35, .65)); c = s.mix(c, lin(scale3(lt, 1.15)), s.step(gr, .56, .72, 0, .55)); c = s.mix(c, lin(scale3(dk, .30)), s.mul(gap, .9)); h = s.add(s.mul(gr, .4), s.mul(gap, -.6)); bst = .8; rough = .92; hi = lin(scale3(lt, 1.25)); hs = .5; inkc = lin(scale3(dk, .2))
        if kind == 'firelog':   # burnt towards the middle of the fire
            r_ = s.math('SQRT', s.add(s.mul(x, x), s.mul(y, y))); bn = s.step(s.add(r_, s.mul(s.sub(n2, .5), .9)), 1.42, 1.02); sq_ = s.voro(warp(3., .1), 5.5, 'DISTANCE_TO_EDGE'); cr = s.step(sq_, .05, .012); cc = s.mix(lin((.035, .033, .035)), lin((.12, .115, .12)), n2); cc = s.mix(cc, lin((.40, .39, .385)), s.mul(s.step(n3, .50, .66), s.step(r_, .95, .3), .75)); cc = s.mix(cc, lin((.95, .28, .05)), s.mul(cr, s.step(r_, .95, .30), s.step(s.noise(P, 2.6, 3), .50, .62))); c = s.mix(c, cc, bn); h = s.sub(h, s.mul(cr, bn, .5)); hs = s.mul(s.sub(1., bn), .5)
    elif kind == 'iron':
        c = s.mix(lin((.165, .17, .18)), lin((.255, .262, .275)), s.step(n1, .3, .7)); ru = s.mul(s.step(s.noise(P, 3.4, 5, .65), .50, .66), s.step(occ, 1.0, .55, .45, 1.)); c = s.mix(c, lin((.36, .215, .13)), s.mul(ru, .8)); c = s.mix(c, lin((.115, .12, .13)), s.step(s.voro(P, 7.), .42, .15, 0, .45))
        h = s.add(s.add(s.mul(s.voro(P, 6.), .3), s.mul(n2, .3)), s.mul(ru, .15)); bst = .25; rough = s.add(.46, s.mul(ru, .45)); hi = lin((.50, .52, .54)); hs = .75; inkc = lin((.05, .053, .058))
    elif kind == 'brass': c = s.mix(lin((.42, .29, .12)), lin((.66, .49, .22)), s.step(n1, .3, .7)); c = s.mix(c, lin((.20, .27, .21)), s.mul(s.step(occ, .95, .5), s.step(n2, .42, .6), .7)); h = s.mul(n2, .3); bst = .2; rough = .42; hi = lin((.88, .74, .42)); hs = .8; inkc = lin((.11, .075, .03))
    elif kind == 'mirror': c = s.mix(lin((.62, .47, .20)), lin((.93, .82, .50)), s.step(n1, .3, .7)); c = s.mix(c, lin((.98, .93, .74)), s.step(s.noise(P, 1.1, 2, .5, (1, 1, .3)), .54, .66, 0, .7)); h = s.mul(n2, .1); bst = .1; rough = .16; hi = lin((1, .95, .75)); hs = .6; inkc = lin((.16, .11, .04))
    elif kind == 'leather': c = s.mix(lin((.24, .155, .10)), lin((.36, .25, .165)), n2); h = n3; rough = .7; hi = lin((.5, .37, .26)); hs = .6; inkc = lin((.06, .04, .03))
    elif kind == 'rope':   # three strands laid around the tube; loc = (length, cos, sin)
        an = s.math('ARCTAN2', l2, l1); rr = s.math('SQRT', s.add(s.mul(l1, l1), s.mul(l2, l2))); ph = s.add(s.mul(an, 3. if big >= 1 else 3.), s.mul(l0, 1.7)); wv = s.math('ABSOLUTE', s.math('SINE', s.mul(ph, .5))); fb = s.math('SINE', s.add(s.mul(ph, 3.), s.mul(an, 9.)))
        c = s.mix(lin((.36, .29, .19)), lin((.68, .58, .41)), s.step(wv, .15, .95)); c = s.mix(c, lin((.80, .71, .54)), s.mul(s.step(fb, .2, 1.), s.step(wv, .4, .9), .35)); c = s.mix(c, lin((.13, .10, .065)), s.step(wv, .34, .06, 0, .88)); c = s.mix(c, lin((.40, .35, .26)), s.step(n1, .55, .72, 0, .45)); h = s.add(s.math('POWER', wv, .6), s.mul(fb, .05)); bst = .9; hd = .05; rough = .95; hi = lin((.82, .74, .58)); hs = .15; inkc = lin((.10, .08, .055))
    elif kind == 'ash': c = s.mix(lin((.29, .285, .28)), lin((.52, .51, .49)), n2); c = s.mix(c, lin((.11, .11, .115)), s.step(s.noise(P, 5., 5, .7), .48, .68, 0, .85)); r_ = s.math('SQRT', s.add(s.mul(x, x), s.mul(y, y))); c = s.mix(c, lin((.075, .07, .07)), s.step(s.add(r_, s.mul(n2, .5)), 1.2, 1.75, 0, .85)); h = s.add(n2, s.mul(n3, .4)); bst = .6; rough = .98; hi = lin((.7, .7, .68)); hs = .1; inkc = lin((.13, .13, .13))
    elif kind in ('paper', 'script'):
        c = s.mix(lin((.76, .69, .54)), lin((.87, .81, .67)), s.step(n1, .3, .7)); c = s.mix(c, lin((.62, .52, .36)), s.step(s.noise(P, 2.2, 4, .6), .54, .72, 0, .5)); h = s.add(s.mul(n2, .3), s.mul(n3, .1)); bst = .2; rough = .92; hi = lin((.93, .88, .76)); hs = .4; inkc = lin((.24, .18, .11))
        if kind == 'script':   # columns of brush writing, not readable
            u = s.add(x, .5); col = s.math('FRACT', s.mul(u, 8.)); ci = s.math('FLOOR', s.mul(u, 8.)); q = s.n('ShaderNodeCombineXYZ'); s.put(q.inputs[0], s.mul(x, 30.)); s.put(q.inputs[1], s.mul(ci, 7.7)); s.put(q.inputs[2], s.mul(z, 21.)); br = s.noise(q.outputs[0], 1., 2, .6)
            ln = s.mul(s.step(col, .20, .27), s.step(col, .80, .73), s.step(br, .50, .54), s.step(z, -.36, -.34), s.step(s.add(z, s.mul(s.math('SINE', s.mul(ci, 2.3)), .05)), .44, .42), s.step(x, -.40, -.38), s.step(x, .40, .38)); ln = s.mul(ln, s.sub(1., s.mul(s.step(x, .14, .17), s.step(z, -.10, -.13)))); c = s.mix(c, lin((.12, .10, .095)), s.mul(ln, .88))
    elif kind == 'seal': c = s.mix(lin((.40, .055, .045)), lin((.62, .12, .085)), n2); h = n2; bst = .3; rough = .45; hi = lin((.82, .30, .22)); hs = .6; inkc = lin((.12, .015, .015))
    elif kind in ('cloth', 'clothw'):
        pd, pb = pl['paint' if kind == 'cloth' else 'raw']; wx = s.math('SINE', s.mul(l0, WEAVE)); wy = s.math('SINE', s.mul(l1, WEAVE)); streak = s.noise(P, 2.2, 4, .6, (1, .22, 1)); c = s.mix(lin(scale3(pd, 1.05)), lin(scale3(pb, 1.05)), s.step(n1, .3, .7)); c = s.mix(c, lin(scale3(pd, .55)), s.step(s.mul(wx, wy), -.2, -.8, 0, .4)); c = s.mix(c, lin(scale3(pd, .62)), s.step(streak, .55, .72, 0, .55 if FLAG else 0)); c = s.mix(c, lin(scale3(pb, 1.25)), s.step(streak, .44, .30, 0, .5 if FLAG else 0)); h = s.add(s.mul(wx, .1), s.mul(wy, .1)); bst = .3; rough = .95; hi = lin(scale3(pb, 1.5)); hs = .4; inkc = lin(scale3(pd, .3))
    elif kind == 'tile':
        pd, pb = pl['tile']; c = s.mix(lin(pd), lin(pb), t); c = s.mix(c, lin(scale3(pd, .55)), s.step(n2, .5, .32, 0, .7)); c = s.mix(c, lin(scale3(pb, 1.35)), s.step(s.noise(P, 7., 4, .6, (1, .3, 1)), .54, .70, 0, .5)); h = s.add(s.mul(n2, .4), s.mul(n3, .1)); bst = .4; rough = s.add(.42, s.mul(n2, .35)); hi = lin(scale3(pb, 1.6)); hs = .55; inkc = lin(scale3(pd, .25))
    elif kind in ('ore', 'copper'):
        c = s.mix(lin((.15, .15, .16)), lin((.33, .325, .32)), n1); vn = s.step(s.noise(P, 4.5, 4, .6, (1, 1, 1), 1.2), .52, .58); c = s.mix(c, lin((.62, .34, .18) if kind == 'copper' else (.60, .62, .65)), s.mul(vn, .9)); h = s.add(s.mul(n2, .6), s.mul(vn, .1)); bst = .6; rough = s.sub(.85, s.mul(vn, .45)); hi = lin((.60, .60, .60)); hs = .7; inkc = lin((.04, .04, .045))
    elif kind[:4] == 'leaf':   # loc = (0 stalk .. 1 tip, -1 .. 1 across, random)
        lo_, hi_, ve = {'leaf_tom': ((.10, .215, .065), (.27, .43, .12), .55), 'leaf_cab': ((.23, .40, .22), (.55, .68, .38), .85), 'leaf_leek': ((.13, .30, .17), (.36, .53, .27), .3), 'leaf_rad': ((.16, .30, .075), (.40, .54, .16), .7)}[kind]; av = s.math('ABSOLUTE', l1)
        c = s.mix(lin(lo_), lin(hi_), s.step(s.add(s.mul(t, .55), s.mul(n1, .55)), .25, .80)); c = s.mix(c, lin(scale3(hi_, 1.25)), s.step(s.add(l0, s.mul(n2, .3)), .55, 1.2, 0, .45)); c = s.mix(c, lin(scale3(lo_, .55)), s.step(l0, .32, .0, 0, .6))
        vs_ = s.math('ABSOLUTE', s.math('SINE', s.mul(s.sub(s.mul(l0, 5.5), s.mul(av, 1.5)), pi))); vn = s.math('MAXIMUM', s.step(av, .10, .03), s.mul(s.step(vs_, .20, .05), s.step(av, 1., .6), .7 if kind != 'leaf_leek' else 0.)); c = s.mix(c, lin(scale3(hi_, 1.5)), s.mul(vn, ve)); c = s.mix(c, lin((.45, .42, .13)), s.mul(s.step(n2, .60, .72), s.step(av, .55, .95), .55))
        h = s.add(s.mul(vn, -.5), s.mul(n2, .25)); bst = .5; hd = .05; rough = .72; hi = lin(scale3(hi_, 1.35)); hs = .25; inkc = lin(scale3(lo_, .30))
    elif kind[:4] == 'fru_':
        lo_, hi_ = {'fru_tom': ((.62, .055, .03), (.90, .20, .07)), 'fru_rad': ((.62, .08, .17), (.90, .84, .78)), 'fru_leek': ((.52, .64, .36), (.88, .87, .76)), 'fru_stem': ((.17, .27, .09), (.33, .43, .16)), 'fru_cane': ((.47, .40, .20), (.74, .66, .38))}[kind]
        c = s.mix(lin(lo_), lin(hi_), s.step(s.add(s.mul(t, .5), s.mul(n1, .6)), .3, .85) if kind in ('fru_tom', 'fru_stem') else s.step(l0, .75, .1) if kind != 'fru_cane' else s.step(s.noise(P, 5., 4, .6, (.12, 1, 1)), .35, .65))
        if kind == 'fru_tom': c = s.mix(c, lin((.72, .50, .12)), s.mul(s.step(s.math('FRACT', s.mul(t, 5.3)), .70, .80), .75)); c = s.mix(c, lin((.42, .50, .13)), s.step(l0, .82, 1., 0, .5))
        if kind == 'fru_cane': c = s.mix(c, lin((.24, .19, .09)), s.step(s.math('ABSOLUTE', s.math('SINE', s.mul(l0, 3.6))), .10, .03, 0, .9)); c = s.mix(c, lin((.38, .42, .17)), s.step(n1, .55, .70, 0, .5))
        h = s.mul(n2, .3); bst = .2; rough = .30 if kind == 'fru_tom' else .7; hi = lin(scale3(hi_, 1.3)); hs = .35; inkc = lin(scale3(lo_, .35))
    else: c = s.mix(lin((.045, .045, .05)), lin((.13, .13, .14)), n2); h = n2; rough = .8; hi = lin((.24, .24, .26)); hs = .7; inkc = lin((.02, .02, .02))
    if kind in ('stone', 'wood', 'paint', 'bark', 'tile') and pl['m']:   # damp, moss (in Sand: drifted sand)
        k_ = {'wood': .4, 'paint': .3, 'bark': .5, 'tile': .55}.get(kind, .9) * pl['m']; ms = s.mul(s.step(s.noise(pos, 1.05 * (1 if big >= 1 else .5), 4, .62), .50, .60), s.step(n3, .35, .55, .55, 1.)); ms = s.mul(ms, s.math('MAXIMUM', s.step(up, .15, .75), s.step(z, 1.2 / big ** .5, .1, 0, .75)), k_)
        if VEIN and kind == 'stone': ms = s.mul(ms, s.step(dm, .35, .8), .7)
        c = s.mix(c, s.mix(lin(pl['moss'][0]), lin(pl['moss'][1]), n2), ms); h = s.add(h, s.mul(ms, .12, n3)); c = s.mix(c, (0, 0, 0), s.step(z, .75 / big ** .5, .0, 0, pl['damp']))
    ed = s.mul(edge, s.step(occ, .35, .75), s.step(n2, .34, .56), hs); c = s.mix(c, hi, ed); c = s.mix(c, inkc, s.step(crev, 1., 0., 0, .60)); c = s.mix(c, inkc, s.step(ink, 1., 0., 0, .78))
    if SOOT and kind in ('stone', 'iron'):   # inner side of the ring and underside of the kettle
        r_ = s.math('SQRT', s.add(s.mul(x, x), s.mul(y, y))); so = s.step(s.add(r_, s.mul(s.sub(s.noise(pos, 2.2, 4, .6), .5), 1.2)), SOOT, SOOT * .72); c = s.mix(c, lin((.045, .043, .045)), s.mul(so, .88 if kind == 'stone' else .6)); rough = s.math('MAXIMUM', rough, s.mul(so, .92))
    bm = s.n('ShaderNodeBump'); bm.inputs['Strength'].default_value = bst; bm.inputs['Distance'].default_value = hd; s.put(bm.inputs['Height'], h); s.put(bm.inputs['Normal'], bv.outputs[0])
    e = s.n('ShaderNodeEmission'); d = s.n('ShaderNodeBsdfDiffuse'); s.put(d.inputs['Normal'], bm.outputs[0]); o = s.n('ShaderNodeOutputMaterial'); im = s.n('ShaderNodeTexImage'); im.image = img; s.t.nodes.active = im
    rg = s.n('ShaderNodeCombineColor'); [s.put(rg.inputs[i], rough) for i in range(3)]
    def mode(k):
        if k == 'normal': s.t.links.new(d.outputs[0], o.inputs[0])
        else: s.t.links.new(e.outputs[0], o.inputs[0]); s.t.links.new(c if k == 'color' else rg.outputs[0], e.inputs[0])
    return s.m, mode, im
SOOT = 0; VEIN = None
WEAVE = 130.; FLAG = 0
def set_flag(w): global WEAVE, FLAG; WEAVE = w; FLAG = 1
def set_vein(v): global VEIN; VEIN = v
def set_soot(v): global SOOT; SOOT = v

# ---------------------------------------------------------------- bake: one colour map per palette, normal and roughness shared
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP; sc.cycles.use_denoising = False; sc.render.bake.margin = 4; sc.render.threads_mode = 'FIXED'; sc.render.threads = 10; sc.cycles.max_bounces = 2
def bake(O, name, objs, pals, big=1.0):
    kinds = sorted({k for o in objs for k in o['kinds']}); done = {}; sc.cycles.samples = SPP
    for pi_, pal in enumerate(pals):
        img = bpy.data.images.new(name + pal, SIZE, SIZE, alpha=False); modes = []; ims = []
        for k in kinds:
            old = bpy.data.materials.get('M_' + k)
            if old: old.name = 'old_' + k
            m, f, im = shader(k, img, pal, big); modes.append(f); ims.append(im)
            for o in objs:
                for i, kk in enumerate(o['kinds']):
                    if kk == k: o.data.materials[i] = m
        for ch in (('color', 'roughness', 'normal') if pi_ == 0 else ('color',)):
            im = img if ch == 'color' else bpy.data.images.new(name + ch, SIZE, SIZE, alpha=False); im.colorspace_settings.name = 'sRGB' if ch == 'color' else 'Non-Color'
            for f, q in zip(modes, ims): f(ch); q.image = im
            for i, o in enumerate(objs):
                for q in bpy.data.objects: q.hide_render = q is not o
                bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type='NORMAL' if ch == 'normal' else 'EMIT', use_clear=i == 0, margin=4)
            fn = f'{name}_{ch}_{pal}.png' if ch == 'color' else f'{name}_{ch}.png'; im.filepath_raw = O + fn; im.file_format = 'PNG'; im.save(); done[pal if ch == 'color' else ch] = im; print('baked', fn, flush=True)
    return done
def final_mat(done, pal):
    m = bpy.data.materials.new('F_' + pal); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']; tx = {}
    for ch in (pal, 'roughness', 'normal'): tx[ch] = nt.nodes.new('ShaderNodeTexImage'); tx[ch].image = done[ch]
    nt.links.new(tx[pal].outputs[0], bs.inputs['Base Color']); nt.links.new(tx['roughness'].outputs[0], bs.inputs['Roughness']); nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tx['normal'].outputs[0], nm.inputs[1]); nt.links.new(nm.outputs[0], bs.inputs['Normal']); return m
def flat_mat(c=(.5, .5, .5)): m = bpy.data.materials.new('flat'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (*c, 1); return m
def glow_mat(c=(1, .22, .03), s=2.2): m = bpy.data.materials.new('E'); m.use_nodes = True; nt = m.node_tree; e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = s; nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs[0]); return m
FLOOR = 0
def views(O, objs, mats, V_, res=700, ground=(.10, .125, .14), pals=('',), glow=()):
    for o in list(bpy.data.objects):
        if o.name.startswith(('plane_', 'sun', 'cam', 'pt')): bpy.data.objects.remove(o)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, FLOOR)); pl = bpy.context.object; pl.name = 'plane_'; pl.data.materials.append(flat_mat(ground))
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .62, .68, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
    l = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); l.data.energy = 3.0; l.data.angle = .15; l.data.color = (1, .96, .9); l.rotation_euler = (math.radians(48), 0, math.radians(-32)); sc.collection.objects.link(l)
    for o in bpy.data.objects: o.hide_render = False
    sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = 12 if GEO else 28; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88; sc.render.resolution_x = sc.render.resolution_y = res
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    for pal, m in zip(pals, mats):
        for o in objs:
            o.data.materials.clear(); o.data.materials.append(glow_mat() if o.name in glow else m); o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons))
        for n_, (p, t_, ln) in V_.items():
            if pal != pals[0] and n_ not in ('a', 'close'): continue
            cam.data.lens = ln; cam.location = p; cam.rotation_euler = (V(t_) - V(p)).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = O + f'view_{pal}_{n_}.jpg'; bpy.ops.render.render(write_still=True)
def bounds(o): b = [o.matrix_world @ V(c) for c in o.bound_box]; return [round(min(c[i] for c in b), 4) for i in range(3)], [round(max(c[i] for c in b), 4) for i in range(3)]
def run(name, geos, V_, pals=('mist',), big=1.0, plain=(), ground=(.10, .125, .14), each=False, res=700, spread=0, copies=False, floor=0):
    """plain = pieces without texture (glowing embers). each = every piece its own texture set. Offsets stay as built: origin of the object = origin of the file."""
    O = f'{W}/{name}/'; os.makedirs(O, exist_ok=True); objs = [make(g, k_uv=g.name not in plain) for g in geos]; tex = [o for o in objs if o.name not in plain]; info = {}
    sets = [[o] for o in tex] if each else [tex]
    for s_ in sets: pack(s_, SIZE)
    for o, g in zip(objs, geos): lo, hi_ = bounds(o); info[o.name] = dict(tris=g.tris(), min=lo, max=hi_)
    json.dump(info, open(O + 'info.json', 'w'), indent=1); print(json.dumps(info), flush=True)
    global FLOOR; FLOOR = floor
    if GEO:
        if copies: _copies(objs)
        for i, o in enumerate(objs): o.location.x = (i - (len(objs) - 1) / 2) * spread
        views(O, objs, [flat_mat()], V_, res, ground, ('geo',), plain)
        print('DONE', flush=True); return objs
    allm = {}
    for s_ in sets:
        nm = s_[0].name if each else name; dn = bake(O, nm, s_, pals, big)
        for pal in pals: allm.setdefault(pal, {}); m = final_mat(dn, pal); [allm[pal].__setitem__(o.name, m) for o in s_]
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        for at_ in ('tint', 'loc'): q = o.data.attributes.get(at_); q and o.data.attributes.remove(q)
        o.select_set(True); o.hide_render = False
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.export_scene.gltf(filepath=O + name + '.glb', use_selection=True, export_image_format='NONE', export_yup=True, export_materials='NONE', export_vertex_color='NONE')
    if copies: _copies(objs)
    for i, o in enumerate(objs): o.location.x = (i - (len(objs) - 1) / 2) * spread
    if each:
        for pal in pals:
            for o in objs: o['fm'] = pal
        _views_each(O, objs, allm, V_, res, ground, pals, plain)
    else: views(O, objs, [allm[p][tex[0].name] for p in pals], V_, res, ground, pals, plain)
    print('DONE', flush=True); return objs
def _views_each(O, objs, allm, V_, res, ground, pals, plain):
    for i, pal in enumerate(pals):
        views(O, objs, [flat_mat()], {}, res, ground, (pal,), plain)
        for o in objs: o.data.materials.clear(); o.data.materials.append(allm[pal].get(o.name) or glow_mat())
        cam = sc.camera
        for n_, (p, t_, ln) in V_.items():
            if i and n_ not in ('a', 'close'): continue
            cam.data.lens = ln; cam.location = p; cam.rotation_euler = (V(t_) - V(p)).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = O + f'view_{pal}_{n_}.jpg'; bpy.ops.render.render(write_still=True)
def _copies(objs):
    """views only: scrolls and tags at the places of the click parts"""
    b, s, t = objs
    for x in (-2.93, -.93, 1.07, 3.07):
        for o, z in ((s, -.49), (t, .78)): q = bpy.data.objects.new(o.name + 'c', o.data); q.location = (x, -.17 if o is s else -.10, z); sc.collection.objects.link(q)
    s.location = t.location = (0, 0, -60)