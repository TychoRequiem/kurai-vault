"""Moving cloth for Leaf 43 (split skirt) and Leaf 44 (dress and apron): whole panels that hang from the torso with bones, instead of halves on the legs. Nothing is painted again: sheets l43, v44, s44 as they are.
python moving_4344.py 43|44|both   -> models/hq_m43.glb, hq_m44.glb (still parts), hq_m43_<part>.glb / hq_m44_<part>.glb (panels, with skin), leaf43m_bones.json, leaf44m_bones.json, leaf43m_parts.json, leaf44m_parts.json
Old files are only read: leaf_43hd.py, leaf_44hd.py. Axes: studs, torso space, +x = right, front = -z; bones unrotated at rest, + about X = forward."""
import sys, json, struct, numpy as np
from hd import *
import geo
A2 = np.array
# ---------------------------------------------------------------- bones: one entry per panel
# pre = prefix, x = columns, hinge = height of r1 (above it the cloth stays still), step = distance of the rows, rows, hem, back
SPEC = dict(
    SkirtFrontR=dict(pre='SFR', x=(.85, .30), hinge=-.78, step=.44, rows=3, hem=-2.10, back=0),
    SkirtFrontL=dict(pre='SFL', x=(-.30, -.85), hinge=-.78, step=.44, rows=3, hem=-2.10, back=0),
    SkirtBack=dict(pre='SB', x=(.5, 0., -.5), hinge=-.78, step=.33, rows=4, hem=-2.10, back=1),
    WrapSkirtFront=dict(pre='WF', x=(.5, 0., -.5), hinge=-.66, step=.54, rows=3, hem=-2.28, back=0),
    WrapSkirtBack=dict(pre='WB', x=(.5, 0., -.5), hinge=-.74, step=.70, rows=2, hem=-2.28, back=1),
    LinenApron=dict(pre='AP', x=(.5, 0., -.5), hinge=-.66, step=.54, rows=3, hem=-2.28, back=0))          # LinenApron: the same places as WrapSkirtFront, so both move as one
def bones(s, off):
    """[name, parent, place in torso space]; off(y) = distance of the cloth from the body"""
    p = s['pre']; z = lambda y: (1 if s['back'] else -1) * (.5 + off(y) - .017); L = [(p + '_hold', p + '_root', (float(np.mean(s['x'])), s['hinge'], z(s['hinge'])))]
    for i, x in enumerate(s['x']):
        for r in range(s['rows']): y = s['hinge'] - s['step'] * r; L.append((f'{p}_c{i + 1}_r{r + 1}', f'{p}_c{i + 1}_r{r}' if r else p + '_hold', (x, y, z(y))))
    return L
def weights(s, V):
    """points x (hold, c1 r1.., c2 r1.., ..). Down: from hold to r1 over the first half step under the hinge, half and half at every bone; across: straight between two columns"""
    n, X = s['rows'], A2(s['x']); q = np.clip((s['hinge'] - V[:, 1]) / s['step'], 0, None); K = np.zeros((len(V), n + 1)); a = np.clip(q + .5, 0, n - 1e-6); i = a.astype(int); f = a - i; top = q < .5; f[top] = q[top] * 2; i[top] = 0
    for k in range(len(V)): K[k, i[k]] += 1 - f[k]; K[k, min(i[k] + 1, n)] += f[k]
    H = np.stack([np.interp(-V[:, 0], -X, np.eye(len(X))[c]) for c in range(len(X))], 1); return np.concatenate([K[:, :1]] + [K[:, 1:] * H[:, [c]] for c in range(len(X))], 1)
# ---------------------------------------------------------------- cloth
def cloth(M, p, strips, ys, off, vf, inside, th, lp, warp=None, ends=(1, 1), uf=lambda t: t * 64., inner=None):
    """one panel, one closed skin. strips: lists of t (a strip stays on one island of the painting), off(t, y) = outer distance, vf(y) = height in the painting, inside = first row with an inside"""
    ys = list(ys); n = len(strips); out = []
    for k, T in enumerate(strips):
        T = np.asarray(T, float); G, I, X, Y = [], [], [], []
        for y in ys:
            t = warp(T, y) if warp else T; o = off(t, y); g = lambda q: (lambda r: np.stack([r[0], np.full(len(t), y), r[1]], 1))(outline(t % 6, 1, .5, q)); G.append(g(o)); I.append(g(np.maximum(o - th, .006))); ux, vy = p.uv(uf(t), np.full(len(t), vf(y))); X.append(ux); Y.append(vy)
        G, I, X, Y = map(np.array, (G, I, X, Y)); a = min(len(T) // 2, len(T) - 2); e = np.cross(G[1, a] - G[0, a], G[1, a + 1] - G[0, a]); fl = (e @ (G[0, a] * [1, 0, 1])) < 0
        M.grid(G, X, Y, flip=fl); w = np.interp(np.linspace(0, 1, len(T)), [0, 1], [3 + 8 * k, 11 + 8 * k]); M.grid(I[inside:], lp.uv(w, 0)[0], lp.uv(0, np.linspace(3, 27, len(ys) - inside))[1], flip=not fl)
        face(M, [G[-1], I[-1]], X[[-1, -1]], A2([Y[-1], Y[-1] - 3 * p.c.k]), (0, -1, 0))
        for c, on in ((0, k == 0 and ends[0]), (-1, k == n - 1 and ends[1])):
            if on: d = (G[:, c] - G[:, 1 if c == 0 else -2]).sum(0); face(M, np.stack([G[:, c], I[:, c]], 1), np.stack([X[:, c], X[:, c] + (3 if c == 0 else -3) * p.c.k], 1), Y[:, [c, c]], d)
        out.append(G)
    return out
def shell(M, p, off, rh, top, v0, kv, cap):
    """still layer round the hips: straight to the hip joint, then a round shell about the axis of the legs. The legs come out of it in every pose; it closes the view when a panel swings"""
    T = [.02, .97, 1.03, 1.5, 2.0, 2.5, 2.97, 3.03, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]; an = lambda y: max(0., (-1.0 - y) / rh); HA = np.radians([10, 28, 48])
    def mod(Q, y, t):
        a = an(y)
        if a: Q = Q.copy(); Q[:, 1] = -1.0 - rh * np.sin(a); Q[:, 2] *= np.cos(a)
        return Q
    sheet(M, p, 1, .5, T, [top, -1.0] + [-1.0 - rh * a for a in HA], lambda t, y: np.where(side6(np.asarray(t, float) % 6), .046 - .030 * min(1., an(y) / .35), rh - .5 if y <= -1 else off), top, gain=0, uf=lambda t: np.asarray(t, float) * p.w / 6 - (p.w if np.min(t) >= 6 else 0), v0=v0, kv=kv, mod=mod, yf=lambda t, y: np.full(len(t), -1.0 - rh * np.sin(an(y)) if y < -1 else y, float))
    x, z = outline(A2(T) % 6, 1, .5, np.full(len(T), .020)); e = np.stack([x, 0 * x - 1.03, z], 1); q = cap; face(M, [e, e * [.02, 1, .02]], q.uv(15 + 12 * np.sin(np.linspace(0, 6, len(T))), 0)[0], q.uv(0, A2([4, 26]))[1], (0, -1, 0))
# ---------------------------------------------------------------- Leaf 43
def build43():
    import leaf_43hd as L; PAINT[L.B] = False; L.paint_l43(); p, lin = P['skt'], P['lin']; med = MED(p); O_ = L.O_
    off = lambda t, y: np.maximum(O_(y) + (.425 + .25 * float(S01((-1.0 - y) / .5))) * (p.rel(np.asarray(t) * 64., np.full(len(t), L.VS(y))) - med), .012)
    ys = [-.655, -.78, -.86, -.95, -1.06, -1.22, -1.40, -1.60, -1.80, -1.97, -2.08, -2.10]; kw = dict(vf=L.VS, inside=2, th=.034, lp=lin); W = L.W_; ms = {}
    wr = lambda T, y: np.where(T > 1.03, 1.03 + (T - 1.03) * (2 - W(y) - 1.03) / .97, T); wl = lambda T, y: 4 - wr(4 - T, y); TR = A2([.5, .75, .97, 1.03, 1.27, 1.52, 1.76, 1.9999])
    M = Mesh('SkirtFrontR', 'Torso'); cloth(M, p, [TR], ys, off, warp=wr, **kw); ms['SkirtFrontR'] = M.finish(56)
    M = Mesh('SkirtFrontL', 'Torso'); cloth(M, p, [4 - TR[::-1]], ys, off, warp=wl, **kw); ms['SkirtFrontL'] = M.finish(56)
    M = Mesh('SkirtBack', 'Torso'); cloth(M, p, [[3.5, 3.75, 3.97, 4.03], [4.03, 4.35, 4.67, 5.0, 5.33, 5.65, 5.97, 6.02], [6.02, 6.25, 6.5]], ys, off, **kw); ms['SkirtBack'] = M.finish(56)
    M = Mesh('SkirtVeil', 'Torso'); shell(M, P['bhp'], .056, .566, -.72, 13, .5, lin); ms['SkirtVeil'] = M.finish(54); return ms, {n: O_ for n in SPEC}
# ---------------------------------------------------------------- Leaf 44
TF = [.30, .56, .80, .97, 1.03, 1.13, 1.37, 1.61, 1.80, 2.0]; TL = [2.0, 2.20, 2.45, 2.72, 2.97, 3.03, 3.20, 3.44, 3.70]; YW = [-.66, -.76, -.90, -1.11, -1.345, -1.58, -1.75, -1.92]          # columns and rows that dress and apron share: the apron is the dress front, moved outwards, so the two cannot cross
def build44():
    import leaf_44hd as L; PAINT[L.S] = PAINT[L.B] = False; L.paint_v44(); p, lin = P['drs'], P['lin']; L.paint_s44(); a, la = P['apr'], P['lin']; md, ma = MED(p), MED(a); ms = {}
    dr = lambda t, y: np.maximum(L.O_(y) + (.425 + .2 * float(S01((-1.0 - y) / .5))) * (p.rel(np.asarray(t) * 64., np.full(len(t), L.V(y))) - md), .012); kw = dict(vf=L.V, th=.034, lp=lin)
    M = Mesh('WrapSkirtFront', 'Torso'); cloth(M, p, [TF, TL], [L.CUT, -.60] + YW + [-2.10, -2.26, L.YB], dr, inside=3, **kw); ms['WrapSkirtFront'] = M.finish(56)
    M = Mesh('WrapSkirtBack', 'Torso'); cloth(M, p, [[3.70, 3.97, 4.03], [4.03, 4.35, 4.67, 5.0, 5.33, 5.65, 5.97, 6.02], [6.02, 6.30]], [L.CUT, -.62, -.74, -.84, -.96, -1.10, -1.30, -1.52, -1.75, -2.0, -2.26, L.YB], dr, inside=2, **kw); ms['WrapSkirtBack'] = M.finish(56)
    M = Mesh('DressVeil', 'Torso'); shell(M, lin, .056, .566, -.72, 3, .5, lin); ms['DressVeil'] = M.finish(54)
    H = -1.92; va = lambda y: L.VA(y) if y > -1.07 else L.VA(-1.07) + (y + 1.07) / (H + 1.07) * (L.HA - L.VA(-1.07)); GAP = .046
    def ap(t, y):
        t = np.asarray(t, float); f = np.minimum(t, 4 - t); b = np.where(f < 1, L.AR(y), L.AF(y)) + .32 * (a.rel(L.UA(t), np.full(len(t), va(y))) - ma); return np.maximum(b, dr(t, y) + GAP) if y <= -.655 else np.where(f < 1, L.AR(y), L.AF(y))
    M = Mesh('LinenApron', 'Torso'); G = cloth(M, a, [TF, TL], [L.AT, -.625] + YW, ap, va, 2, .016, la, uf=L.UA); k = P['pkt']
    o = G[0][2 + YW.index(-1.11):2 + YW.index(-1.58) + 1, TF.index(1.13):TF.index(1.61) + 1] - [0, 0, .024]; u, v = k.uv(np.linspace(.4, 33.6, 3), 0)[0], k.uv(0, np.linspace(.4, 35.6, 3))[1]; face(M, o, u, v, (0, 0, -1)); b = o + [0, 0, .026]          # the pocket has points on the same columns and rows as the apron
    for e, f, uu, vv, d in ((o[0], b[0], u, v[0], (0, 1, 0)), (o[-1], b[-1], u, v[-1], (0, -1, 0))): face(M, [e, f], uu, A2([vv, vv]), d)
    for c, d in ((0, (1, 0, 0)), (-1, (-1, 0, 0))): face(M, np.stack([o[:, c], b[:, c]], 1), np.full((3, 2), u[c]), v, d)
    ms['LinenApron'] = M.finish(54); g = [float((A2(ap(T, y)) - .016 - dr(T, y)).min()) for T in (TF, TL) for y in YW]; print('smallest room between apron and dress %.3f' % min(g)); return ms, {n: L.O_ for n in SPEC}
# ---------------------------------------------------------------- files
def skinned(M, s, off, path, atlas=2048.):
    """glb with skin, centred on its own box (as skirt_07.glb)"""
    L = bones(s, off); c = M.center; root = L[0][1]; pos = {root: np.zeros(3)}; pos.update({n: A2(q) - c for n, _, q in L}); par = {n: q for n, q, _ in L}; J = [root] + [n for n, _, _ in L]; W = weights(s, M.V); assert (W > 1e-9).sum(1).max() <= 4, 'more than 4 bones'
    o = np.argsort(-W, 1, kind='stable')[:, :4]; w = np.take_along_axis(W, o, 1).astype('<f4'); w /= w.sum(1, keepdims=True); j = np.where(w > 0, o + 1, 0).astype('u1'); B = b''; views, acc = [], []
    def put(a, typ, ct, tgt=None, mm=False):
        nonlocal B; raw = a.tobytes(); v = dict(buffer=0, byteOffset=len(B), byteLength=len(raw)); v.update(dict(target=tgt) if tgt else {}); views.append(v); B += raw + b'\0' * (-len(raw) % 4); d = dict(bufferView=len(views) - 1, componentType=ct, count=len(a), type=typ); d.update(dict(min=a.min(0).tolist(), max=a.max(0).tolist()) if mm else {}); acc.append(d); return len(acc) - 1
    at = dict(POSITION=put((M.V - c).astype('<f4'), 'VEC3', 5126, 34962, True), NORMAL=put(M.N.astype('<f4'), 'VEC3', 5126, 34962), TEXCOORD_0=put((M.UV / atlas).astype('<f4'), 'VEC2', 5126, 34962), JOINTS_0=put(j, 'VEC4', 5121, 34962), WEIGHTS_0=put(w, 'VEC4', 5126, 34962)); f = put(M.F.astype('<u4').ravel(), 'SCALAR', 5125, 34963)
    I = np.stack([np.eye(4) for _ in J]); I[:, :3, 3] = [-pos[n] for n in J]; ib = put(I.transpose(0, 2, 1).astype('<f4'), 'MAT4', 5126); nodes = [dict(name=n, translation=[float(v) for v in pos[n] - (pos[par[n]] if n in par else 0)]) for n in J]
    for i, n in enumerate(J): ch = [k for k, m in enumerate(J) if par.get(m) == n]; nodes[i].update(dict(children=ch) if ch else {})
    nodes.append(dict(name=M.name, mesh=0, skin=0)); G = dict(asset=dict(version='2.0', generator='kurai'), scene=0, scenes=[dict(nodes=[0, len(J)])], nodes=nodes, meshes=[dict(name=M.name, primitives=[dict(attributes=at, indices=f, material=0)])], skins=[dict(name=M.name + 'Rig', joints=list(range(len(J))), inverseBindMatrices=ib, skeleton=0)], materials=[dict(name='cloth', pbrMetallicRoughness=dict(baseColorFactor=[.8, .8, .8, 1], metallicFactor=0, roughnessFactor=1))], accessors=acc, bufferViews=views, buffers=[dict(byteLength=len(B))])
    t = json.dumps(G, separators=(',', ':')).encode(); t += b' ' * (-len(t) % 4); open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(t) + len(B)) + struct.pack('<II', len(t), 0x4E4F534A) + t + struct.pack('<II', len(B), 0x004E4942) + B)
    return dict(part=M.name, file=path.split('/')[-1][:-4], pre=s['pre'], columns=len(s['x']), rows=s['rows'], tail=round(s['hinge'] - s['step'] * (s['rows'] - 1) - s['hem'], 4), side=1 if s['back'] else -1, centre=c.tolist(), size=(M.hi - M.lo).tolist(), tris=len(M.F), points=len(M.V), bones=[dict(name=n, parent=par.get(n), torso=[round(float(v), 4) for v in pos[n] + c], part=[round(float(v), 4) for v in pos[n]]) for n in J])
SETOF = dict(SkirtFrontR='l43', SkirtFrontL='l43', SkirtBack='l43', SkirtVeil='l43', WrapSkirtFront='v44', WrapSkirtBack='v44', DressVeil='v44', LinenApron='s44')
def write(nr, ms, off):
    D = [skinned(ms[n], SPEC[n], off[n], f'{R}/models/hq_m{nr}_{n}.glb') for n in ms if n in SPEC]; json.dump(D, open(f'{R}/models/leaf{nr}m_bones.json', 'w'), indent=1); still = [m for n, m in ms.items() if n not in SPEC]; geo.glb(still, f'{R}/models/hq_m{nr}.glb', atlas=A2([2048., 2048.]))
    json.dump({n: dict(center=m.center.tolist(), size=(m.hi - m.lo).tolist(), limb=m.limb, set=SETOF[n], tris=len(m.F)) for n, m in ms.items()}, open(f'{R}/models/leaf{nr}m_parts.json', 'w'))
    np.savez(f'{R}/models/leaf{nr}m_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in ms if n in SPEC for k in 'V N UV F'.split()}); print(nr, {n: len(m.F) for n, m in ms.items()}, 'sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
if __name__ == '__main__':
    w = sys.argv[1] if len(sys.argv) > 1 else 'both'
    for nr, f in ((43, build43), (44, build44)):
        if w in (str(nr), 'both'): write(nr, *f())
