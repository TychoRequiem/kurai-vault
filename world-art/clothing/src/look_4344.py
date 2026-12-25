"""look_4344.py: look_sand.py (light of the game roughly copied, poses of all limbs) with the moving panels of leaf43m / leaf44m in the places that sim_4344.py worked out. json as look_sand, plus "moving": "43" or "44" (or absent = the old halves on the legs), "hide" also takes "set:part" """
import os
H = os.path.dirname(os.path.abspath(__file__)); q = open(H + '/look_sand.py', encoding='utf8').read(); q = q[:q.index("s = s.replace(\"print('TRIS'\"")]; __file__ = H + '/look_sand.py'; exec(q)
s = s.replace("if n in J.get('hide', []) or n not in info", "if n in J.get('hide', []) or s + ':' + n in J.get('hide', []) or n not in info").replace("f = f'{R}/models/hq_{s}_'\n", "f = f'{R}/models/hq_{J.get(\"maps\", {}).get(s, s)}_'\n", 1)
s = s.replace("print('TRIS'", """PN = {}
def panels():
    nr = J.get('moving')
    if not nr: return
    Z, Q = np.load(f'{R}/models/leaf{nr}m_mesh.npz'), np.load(f'{R}/models/leaf{nr}m_pose.npz'); info = json.load(open(f'{R}/models/leaf{nr}m_parts.json'))
    for n in {k.rsplit('_', 1)[0] for k in Z.files}:
        if n in J.get('hide', []): continue
        f = f"{R}/models/hq_{info[n]['set']}_"; g = lambda k: f + k + ('_1k' if J.get('small', 1) else '') + '.png'; m = mat(n, g('color_game'), J['tint'].get(n, '#ffffff'), g('normal'), g('rough'), g('metal')); tris[n] = info[n]['tris']; F, UV = Z[n + '_F'], Z[n + '_UV'] / 2048.
        for ps in {v[2] for v in J['views']}:
            V, N = Q[f'{ps}|{n}|V'], Q[f'{ps}|{n}|N']; me = bpy.data.meshes.new(n); me.from_pydata([C(v) for v in V.tolist()], [], F.tolist()); u = me.uv_layers.new(); u.data.foreach_set('uv', np.stack([UV[F.ravel(), 0], 1 - UV[F.ravel(), 1]], 1).ravel()); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(F)); me.normals_split_custom_set_from_vertices([C(v) for v in N.tolist()]); o = bpy.data.objects.new(n + ps, me); sc.collection.objects.link(o); PN.setdefault(ps, []).append(o)
panels()
def swing(k):
    for a, L in PN.items():
        for o in L: o.hide_render = a != k
print('TRIS'""", 1)
s = s.replace("ANG = dict(", "ANG = dict(slide0={'Right Leg': (82, 0), 'Left Leg': (18, 0), 'Right Arm': (-35, 25), 'Left Arm': (40, -35)}, ")
s = s.replace("    pose(ps); c = cs[0]", "    pose(ps); swing(ps); c = cs[0]")
__file__ = H + '/look44.py'; exec(compile(s, __file__, 'exec'))