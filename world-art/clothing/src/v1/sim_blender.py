"""Real cloth folds: a loose tube (rest shape larger than the limb) on a round limb of the same circumference, simulated in Blender.
Saves relief points: strip position u (studs), depth y, height d. Unrolled later onto the box faces."""
import bpy, numpy as np, os, sys, time, math
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sim'); os.makedirs(OUT, exist_ok=True)
S = .4
def job(name, per, L, ease, slack, twist, seed, pins=None, frames=70, bend=1.5, res=2, grav=1., press=0., bump=.05, squash=1.0, joint=None):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    rng = np.random.default_rng(seed); nu, nv = int(per * 64 / res), int(L * 64 / res); r = per / 2 / math.pi
    t = (np.arange(nu) + .5) / nu * per; s = np.linspace(0, 1, nv + 1); sn = np.sin(np.pi * s)
    def tube(rad, tw, sy, yl=None):
        th = (t[None] + tw * s[:, None]) / per * 2 * np.pi; rad = np.asarray(rad)
        if rad.ndim == 1: rad = rad[:, None]
        return np.dstack([rad * np.cos(th), rad * np.sin(th), np.broadcast_to(-(s * L * sy)[:, None], th.shape)])
    N = np.zeros((nv + 1, nu)); yy, xx = np.meshgrid(s * L, t, indexing='ij')
    for _ in range(26):                                             # smooth random bumps start the folds
        k, m, p = rng.integers(1, 9), rng.uniform(-7, 7), rng.uniform(0, 6.28); N += rng.standard_normal() * np.sin(k * xx / per * 2 * np.pi + m * yy + p)
    N /= N.std()
    P = tube(r + .02 + .05 * sn[:, None] ** .6 + bump * N * sn[:, None] ** .7, twist, 1); R = tube(r * (1 + (ease - 1) * sn ** .5), 0, slack)
    F = [(j * nu + i, j * nu + (i + 1) % nu, (j + 1) * nu + (i + 1) % nu, (j + 1) * nu + i) for j in range(nv) for i in range(nu)]
    W = np.zeros((nv + 1, nu), bool); W[:1] = True; W[-1:] = True
    if pins is not None:
        q = np.broadcast_to(pins(s[:, None] * L, t[None]), W.shape); W |= q; P = np.where((q & (s[:, None] < .97))[..., None], tube(np.full(nv + 1, r + .018), 0, 1), P)
    me = bpy.data.meshes.new(name); me.from_pydata((P.reshape(-1, 3) * S).tolist(), [], F); me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    ob.shape_key_add(name='Basis'); k = ob.shape_key_add(name='rest'); k.data.foreach_set('co', (R.reshape(-1, 3) * S).ravel().astype('f4')); k.value = 0
    g = ob.vertex_groups.new(name='pin'); g.add(np.flatnonzero(W.ravel()).tolist(), 1.0, 'REPLACE')
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r * S, depth=(L + 1) * S, location=(0, 0, -L / 2 * S)); bx = bpy.context.object
    bx.modifiers.new('col', 'COLLISION'); bx.collision.thickness_outer = .012 * S; bx.collision.cloth_friction = 15
    md = ob.modifiers.new('cloth', 'CLOTH'); c = md.settings; c.quality = 8; c.mass = .3; c.tension_stiffness = c.compression_stiffness = 40; c.shear_stiffness = 15; c.bending_stiffness = bend
    c.tension_damping = c.compression_damping = 10; c.shear_damping = 8; c.bending_damping = .6; c.air_damping = 2
    c.vertex_group_mass = 'pin'; c.pin_stiffness = 1; c.rest_shape_key = me.shape_keys.key_blocks['rest']; c.effector_weights.gravity = grav
    c.use_pressure = press != 0; c.uniform_pressure_force = press
    md.collision_settings.collision_quality = 3; md.collision_settings.distance_min = .004 * S; md.collision_settings.use_self_collision = True; md.collision_settings.self_distance_min = .012 * S
    sc = bpy.context.scene; sc.frame_end = frames; md.point_cache.frame_end = frames; t0 = time.time()
    for f in range(1, frames + 1): sc.frame_set(f)
    ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); V = np.zeros(len(ev.vertices) * 3, 'f4'); ev.vertices.foreach_get('co', V); V = V.reshape(nv + 1, nu, 3) / S
    np.savez_compressed(f'{OUT}/{name}.npz', P=V, r=r, per=per, L=L); print('DONE', name, round(time.time() - t0, 1), flush=True)
sh = lambda a, b, w: (lambda y, t: (y < a) | ((y < b) & ((np.abs(t - .5) < w) | (np.abs(t - 3.5) < w))))
A, LG, T = dict(per=4, L=73 / 64), dict(per=4, L=76 / 64), dict(per=6, L=101 / 64)
J = {
    'tA': dict(A, ease=1.14, slack=1.25, twist=.10, seed=2, bend=1.5), 'tB': dict(A, ease=1.10, slack=1.22, twist=.45, seed=3, bend=1.5), 'tC': dict(A, ease=1.18, slack=1.30, twist=-.3, seed=4, bend=.7),
    'tT': dict(T, ease=1.10, slack=1.16, twist=.15, seed=1, bend=1.5, pins=sh(.08, .7, .30)),
}
if os.path.exists(OUT + '/jobs.py'): exec(open(OUT + '/jobs.py').read())
for n in sys.argv[sys.argv.index('--') + 1:]: job(n, **J[n])
