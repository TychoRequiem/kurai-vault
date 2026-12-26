"""clear_stw.py: how far the clothes of the Stone outfits stand off the body, front, back and side, per height (from the glb files; after clear_maw.py). python clear_stw.py [nr ..]"""
import json, struct, os, sys, glob, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/models/'
def glb(f):
    b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[28 + n:]
    def acc(i):
        a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; k = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)[a['type']]; t = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}[a['componentType']]
        return np.frombuffer(B, t, a['count'] * k, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, k)
    return {nd.get('name'): (acc(p['attributes']['POSITION']).astype(float), acc(p['indices']).reshape(-1, 3)) for nd in J['nodes'] if 'mesh' in nd for p in J['meshes'][nd['mesh']]['primitives'][:1]}
WRAP = {20, 22, 63, 64}; ys = [1.0, .85, .7, .5, .3, .1, 0, -.1, -.2, -.3, -.4, -.5, -.6, -.8]; rng = np.random.default_rng(0); print('y', *ys)
for n in [int(a) for a in sys.argv[1:]] or [19, 20, 21, 22, 23, 24, 60, 61, 62, 63, 64, 65]:
    info = json.load(open(R + f'stone{n}_parts.json')); T = []; names = []
    g = {}
    for f in glob.glob(R + f'hq_v{n}.glb') + glob.glob(R + f'hq_v{n}_*.glb'): g.update(glb(f))
    if n in WRAP: g.update({'MistWaistWrap': glb(R + 'hq_mistshared.glb')['MistWaistWrap']}); info['MistWaistWrap'] = json.load(open(R + 'mistshared_parts.json'))['MistWaistWrap']
    for k, v in info.items():
        if v.get('limb', 'Torso') != 'Torso' or k not in g or k.startswith('StoneLace') and n == 24: continue
        P, I = g[k]; T.append((P - (P.max(0) + P.min(0)) / 2 + np.array(v['center']))[I]); names.append(k)
    T = np.concatenate(T); S = np.concatenate([(T * rng.dirichlet((1, 1, 1), len(T))[:, :, None]).sum(1) for _ in range(60)]); print('==', n, *names)
    row = lambda m, q: ' '.join('%.2f' % q[(abs(S[:, 1] - y) < .05) & m].max(initial=0) for y in ys)
    for s, q in (('front', -S[:, 2] - .5), ('back ', S[:, 2] - .5)):
        for a, b in ((-1, -.33), (-.33, .33), (.33, 1)): print(s, '%5.2f %5.2f' % (a, b), row((S[:, 0] > a) & (S[:, 0] < b), q))
    print('side R      ', row(S[:, 0] > .5, S[:, 0] - 1)); print('side L      ', row(S[:, 0] < -.5, -S[:, 0] - 1))