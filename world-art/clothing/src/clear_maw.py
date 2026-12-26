"""clear_maw.py: how far the clothes of Mist 13-18 stand off the body, front, back and side, per height (from the glb files). python clear_maw.py"""
import json, struct, os, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/models/'
def glb(f):
    b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[28 + n:]
    def acc(i):
        a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; k = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)[a['type']]; t = {5126: '<f4', 5123: '<u2', 5125: '<u4', 5121: 'u1'}[a['componentType']]
        return np.frombuffer(B, t, a['count'] * k, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, k)
    out = {}
    for nd in J['nodes']:
        if 'mesh' in nd: p = J['meshes'][nd['mesh']]['primitives'][0]; out[nd.get('name')] = (acc(p['attributes']['POSITION']).astype(float), acc(p['indices']).reshape(-1, 3))
    return out
L = {13: [('hq_v13', 'mist13', ['PegJacket']), ('hq_mistshared', 'mistshared', ['MistWaistWrap'])], 14: [('hq_v14', 'mist14', ['TealWrap', 'KnotBand', 'FogWrapTop'])], 15: [('hq_v15', 'mist15', ['DiagTunic'])], 16: [('hq_v16', 'mist16', ['HighVest'])],
     17: [('hq_v17', 'mist17', ['TealTop']), ('hq_mistshared', 'mistshared', ['MistWaistWrap', 'MistMottleHip'])], 18: [('hq_v18', 'mist18', ['TideCoat', 'TideSash'])]}
ys = [.9, .7, .5, .3, .1, 0, -.1, -.2, -.3, -.4, -.5, -.6]; rng = np.random.default_rng(0)
print('y', *ys)
for k, v in L.items():
    T = []
    for f, t, ns in v:
        g = glb(R + f + '.glb'); info = json.load(open(R + t + '_parts.json'))
        for n in ns: P, I = g[n]; c = np.array(info[n]['center']); T.append((P - (P.max(0) + P.min(0)) / 2 + c)[I])
    T = np.concatenate(T); S = np.concatenate([(T * rng.dirichlet((1, 1, 1), len(T))[:, :, None]).sum(1) for _ in range(80)]); print('==', k)
    row = lambda m, q: ' '.join('%.3f' % q[(abs(S[:, 1] - y) < .05) & m].max(initial=0) for y in ys)
    for s, q in (('front', -S[:, 2] - .5), ('back', S[:, 2] - .5)):
        for a, b in ((-.95, -.35), (-.35, .35), (.35, .95)): print(s, 'x', a, b, row((S[:, 0] > a) & (S[:, 0] < b), q))
    print('side', row(S[:, 0] > -9, abs(S[:, 0]) - 1))
