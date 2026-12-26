"""Moving lower part of the vest of Mist 16: bones, weights and a glb with skin for HighVestFront and HighVestBack (copy of skirt_10.py).
Per part: X_root (part centre, no weights) > X_hold (still, holds the top edge and the middle of the sides) > X_c1_r1 > X_c1_r2 .., and the same for c2, c3; X = VF or VB. Bones are unrotated at rest: + about X = forward. Numbers for the script: models/mist16_bones.json"""
import json, struct, numpy as np
CX = (.50, 0., -.50); Y0 = -.62; N = 2; STEP = .70 / N
def bones(back):
    """name, parent, place in torso space"""
    from mist_16hd import O_
    p, s = ('VB', 1) if back else ('VF', -1); z = lambda y: s * (.5 + O_(y) - .015); L = [(p + '_hold', p + '_root', (0, Y0, z(Y0)))]
    for i, x in enumerate(CX):
        for r in range(N): y = Y0 - STEP * r; L.append((f'{p}_c{i + 1}_r{r + 1}', f'{p}_c{i + 1}_r{r}' if r else p + '_hold', (x, y, z(y))))
    return L
def weights(V):
    """V in torso space -> points x 13 (hold, then c1 r1-r4, c2, c3)"""
    q = np.clip((Y0 - V[:, 1]) / STEP, 0, None); W = np.zeros((len(V), 1 + 3 * N)); K = np.zeros((len(V), N + 1)); a = np.clip(q + .5, 0, N - 1e-6); i = a.astype(int); f = a - i
    top = q < .5; f[top] = q[top] * 2; i[top] = 0          # hold -> r1 over the first half step; from there half and half at every bone
    for k in range(len(V)): K[k, i[k]] += 1 - f[k]; K[k, min(i[k] + 1, N)] += f[k]
    g = np.clip((V[:, 0] + .5), 0, 1); H = np.stack([np.clip(2 * g - 1, 0, 1), 1 - np.abs(2 * g - 1), np.clip(1 - 2 * g, 0, 1)], 1); W[:, 0] = K[:, 0]
    for c in range(3): W[:, 1 + c * N:1 + (c + 1) * N] = K[:, 1:] * H[:, [c]]
    d = np.clip((Y0 - V[:, 1]) / (N * STEP), 0, 1); f = 1 - (1 - np.clip((np.abs(V[:, 2]) - .04) / .46, 0, 1)) * (1 - .8 * d * d * (3 - 2 * d)); W[:, 1:] *= f[:, None]; W[:, 0] = 1 - W[:, 1:].sum(1)          # round the side it hangs still at the top and goes along more and more towards the hem: the slit opens
    return W
def glb(M, path, back, atlas=2048.):
    L = bones(back); c = M.center; root = L[0][1]; pos = {root: np.zeros(3)}; pos.update({n: np.array(p) - c for n, _, p in L}); par = {n: q for n, q, _ in L}; J = [root] + [n for n, _, _ in L]; W = weights(M.V); o = np.argsort(-W, 1, kind='stable')[:, :4]; w = np.take_along_axis(W, o, 1); assert abs(w.sum(1) - 1).max() < 1e-6, 'more than 4 bones'
    w = w.astype('<f4'); w /= w.sum(1, keepdims=True); j = np.where(w > 0, o + 1, 0).astype('u1'); B = b''; views, acc = [], []
    def put(a, typ, ct, tgt=None, mm=False):
        nonlocal B; raw = a.tobytes(); v = dict(buffer=0, byteOffset=len(B), byteLength=len(raw)); v.update(dict(target=tgt) if tgt else {}); views.append(v); B += raw + b'\0' * (-len(raw) % 4); d = dict(bufferView=len(views) - 1, componentType=ct, count=len(a), type=typ); d.update(dict(min=a.min(0).tolist(), max=a.max(0).tolist()) if mm else {}); acc.append(d); return len(acc) - 1
    at = dict(POSITION=put((M.V - c).astype('<f4'), 'VEC3', 5126, 34962, True), NORMAL=put(M.N.astype('<f4'), 'VEC3', 5126, 34962), TEXCOORD_0=put((M.UV / atlas).astype('<f4'), 'VEC2', 5126, 34962), JOINTS_0=put(j, 'VEC4', 5121, 34962), WEIGHTS_0=put(w, 'VEC4', 5126, 34962)); f = put(M.F.astype('<u4').ravel(), 'SCALAR', 5125, 34963)
    I = np.stack([np.eye(4) for _ in J]); I[:, :3, 3] = [-pos[n] for n in J]; ib = put(I.transpose(0, 2, 1).astype('<f4'), 'MAT4', 5126)
    nodes = [dict(name=n, translation=[float(v) for v in pos[n] - (pos[par[n]] if n in par else 0)]) for n in J]
    for i, n in enumerate(J): ch = [k for k, m in enumerate(J) if par.get(m) == n]; nodes[i].update(dict(children=ch) if ch else {})
    nodes.append(dict(name=M.name, mesh=0, skin=0)); G = dict(asset=dict(version='2.0', generator='kurai'), scene=0, scenes=[dict(nodes=[0, len(J)])], nodes=nodes, meshes=[dict(name=M.name, primitives=[dict(attributes=at, indices=f, material=0)])], skins=[dict(name=M.name + 'Rig', joints=list(range(len(J))), inverseBindMatrices=ib, skeleton=0)], materials=[dict(name='cloth', pbrMetallicRoughness=dict(baseColorFactor=[.8, .8, .8, 1], metallicFactor=0, roughnessFactor=1))], accessors=acc, bufferViews=views, buffers=[dict(byteLength=len(B))])
    t = json.dumps(G, separators=(',', ':')).encode(); t += b' ' * (-len(t) % 4); open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(t) + len(B)) + struct.pack('<II', len(t), 0x4E4F534A) + t + struct.pack('<II', len(B), 0x004E4942) + B)
    return dict(part=M.name, centre=c.tolist(), size=(M.hi - M.lo).tolist(), tris=len(M.F), points=len(M.V), bones=[dict(name=n, parent=par.get(n), torso=[round(float(v), 4) for v in pos[n] + c], part=[round(float(v), 4) for v in pos[n]]) for n in J])
def write(ms, s):
    from hq import R; import geo; N_ = ('HighVestFront', 'HighVestBack'); geo.glb([m for n, m in ms.items() if n not in N_], f'{R}/models/hq_{s}.glb', atlas=np.array((2048, 2048), float))          # the still part alone
    d = [dict(glb(ms[n], f'{R}/models/hq_{s}_{n.lower()}.glb', b), prefix=('VF', 'VB')[b], columns=3, rows=N) for b, n in enumerate(N_)]; json.dump(d, open(f'{R}/models/mist16_bones.json', 'w'), indent=1); print('bones', [(q['part'], q['tris'], q['points']) for q in d])
