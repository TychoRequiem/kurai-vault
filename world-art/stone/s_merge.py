"""Round 2: all loose tufts become a few merged meshes (ferns and tough grass instead of desert plants), stone buttresses against the houses.
Reads placements.json (from Studio) + exp/yard.glb, homes.glb, halls.glb. python s_merge.py -> exp/merged.glb, exp/data_m2.png"""
import json, math, struct, random, os, sys, numpy as np
from glbkit import *
import plan as P
D = P.D; M.all.clear(); T['stone'] = 18; T['moss'] = 16; T['vegg'] = 8
def load(path, want):
    b = open(path, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[28 + n:]; o = {}
    def acc(i): a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; dt = {5126: np.float32, 5123: np.uint16, 5125: np.uint32, 5121: np.uint8}[a['componentType']]; c = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; r = np.frombuffer(B, dt, a['count'] * c, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, c); return r.astype(float) / (65535 if dt == np.uint16 and a.get('normalized') else 255 if dt == np.uint8 and a.get('normalized') else 1)
    for nd in J['nodes']:
        if 'mesh' not in nd or not want(nd['name']): continue
        for p in J['meshes'][nd['mesh']]['primitives']: A = p['attributes']; i = acc(p['indices']).astype(int).ravel(); v = acc(A['POSITION'])[i] * np.array([-1, 1, -1]); o.setdefault(nd['name'], []).append((v.reshape(-1, 3, 3), acc(A['TEXCOORD_0'])[i].reshape(-1, 3, 2) * np.array([1, -1]), (acc(A['COLOR_0'])[i][:, 0] if 'COLOR_0' in A else np.ones(len(i))).reshape(-1, 3)))
    return o
def put(g, mat, G, x, y, z, yaw, s, tone=1.0):
    a = math.radians(yaw); c, q = math.cos(a), math.sin(a); R_ = np.array([[c, 0, q], [0, 1, 0], [-q, 0, c]]); L = g.m.setdefault(mat, [])
    for v, uv, col in G:
        w = (v @ R_.T) * s + np.array([x, y, z]); nn = np.cross(w[:, 1] - w[:, 0], w[:, 2] - w[:, 0]); nn /= np.maximum(np.linalg.norm(nn, axis=1), 1e-9)[:, None]
        for i in range(len(w)): L.append((tuple(map(tuple, w[i])), tuple(map(tuple, uv[i])), tuple(np.minimum(1, col[i] * tone)), tuple(nn[i])))
cell = lambda x, z: f'{int((x + 700) // 175)}{int((z + 700) // 175)}'
def tufts(I):
    Y = load(D + '/exp/green.glb', lambda n: n.startswith(('tough', 'fern'))); r = random.Random(2); n = [0, 0]
    def one(k, x, y, z, a, s, t=1.0):
        g = M.all.get('green' + cell(x, z)) or M('green' + cell(x, z)); [put(g, m.split('__')[1], G, x, y - (.0 if k == 'tough' else .05), z, a, s, t) for m, G in Y.items() if m.startswith(k + '__')]; n[k == 'fern'] += 1
    for k, x, y, z, a, s in I:
        if k == 'p': one('fern', x, y + 2.2 * s, z, a, s * .92, 1.0); continue
        one('fern' if k == 'a' else 'tough', x, y, z, a, s * (.85 if k == 'a' else 1.0), r.uniform(.82, 1.12))
    print('grass, ferns', n)
def buttresses(H):
    G = {}; [G.update(load(f'{D}/exp/{f}.glb', lambda n: True)) for f in ('homes', 'halls')]; K = {}; BOX = []; r = random.Random(5); DR = [(q['x'], q['z']) for q in json.load(open(D + '/dress.json')) if q['g'] == 'Props']; cnt = 0
    for n, L in G.items():
        k, m = n.split('__'); V_ = np.concatenate([v.reshape(-1, 3) for v, _, _ in L]); K.setdefault(k, []).append((m, V_))
    for k, x, y, z, yaw, s in H:
        if k not in K or k == 'gate': continue
        big = k in ('hall', 'minor'); top = 15.0 if big else 8.2; wd = 3.4 if big else 2.1; foot = 4.2 if big else 2.7; A = np.concatenate([v for m, v in K[k]]); an = np.degrees(np.arctan2(A[:, 2], A[:, 0])) % 360; rad = np.hypot(A[:, 0], A[:, 2]); GL = np.concatenate([v for m, v in K[k] if m[:4] in ('pane', 'pape', 'dusk')] or [np.zeros((1, 3))]); ga = np.degrees(np.arctan2(GL[:, 2], GL[:, 0])) % 360; ok = []
        for a in range(0, 360, 8):
            d = np.abs((an - a + 180) % 360 - 180); lo = rad[(d < 9) & (A[:, 1] > .8) & (A[:, 1] < 4)]; hi = rad[(d < 9) & (A[:, 1] > top - 3) & (A[:, 1] < top + 1.5)]
            if len(lo) < 3 or len(hi) < 3: continue
            ok.append((a, float(lo.max()), float(hi.max()), int(((np.abs((ga - a + 180) % 360 - 180) < math.degrees((wd * .5 + .9) / max(6, lo.max()))) & (GL[:, 1] < top + .6)).sum())))
        if not ok: continue
        med = float(np.median([q[1] for q in ok])); use = []
        for a, r0, r1, w in sorted(ok, key=lambda q: abs(q[1] - med)):
            if w or abs(r0 - med) > .55 or r1 > r0 + .9 or any(abs((a - b + 180) % 360 - 180) < (38 if big else 52) for b, *_ in use): continue
            q = math.radians(a); lx, lz = math.cos(q), math.sin(q); t = math.radians(yaw); dx, dz = lx * math.cos(t) + lz * math.sin(t), -lx * math.sin(t) + lz * math.cos(t); cx, cz = x + dx * (r0 * s + foot * s / 2), z + dz * (r0 * s + foot * s / 2)
            if min([math.dist((cx, cz), p) for p in DR] + [99]) < 3.6 or P.near_way(cx, cz, foot * .5) > -.4 or any(k2 != k and math.dist((cx, cz), (x2, z2)) < 9 for k2, x2, y2, z2, *_ in H): continue
            use.append((a, r0, dx, dz))
            if len(use) >= (7 if big else 4): break
        for a, r0, dx, dz in use:
            g = M.all.get('butt' + cell(x, z)) or M('butt' + cell(x, z)); yw = math.degrees(math.atan2(dx, dz)); R0 = r0 * s; lay = [(0, .34, foot, wd + .5), (.34, .68, foot * .72, wd + .1), (.68, 1.0, foot * .44, wd - .2)]
            for i, (h0, h1, dp, w_) in enumerate(lay):
                y0, y1 = y + top * s * h0 - (.6 if i == 0 else 0), y + top * s * h1; dp *= s; w_ *= s; e = R0 + dp / 2 - .7; g.box('stone', (x + dx * e, (y0 + y1) / 2, z + dz * e), (w_, y1 - y0, dp + 1.4), yw + r.uniform(-1.2, 1.2), r.uniform(.9, 1.04)); nxt = (lay[i + 1][2] if i < 2 else .2) * s; e0, e1 = R0 + nxt - .1, R0 + dp + .28; sx, sz = dz, -dx; hw = w_ / 2 + .22      # sloped cap
                a0, a1, b0, b1 = [(x + dx * e_ + sx * hw * q, yy, z + dz * e_ + sz * hw * q) for e_, yy, q in ((e0, y1 + .95 * s, -1), (e0, y1 + .95 * s, 1), (e1, y1 + .05, -1), (e1, y1 + .05, 1))]; c0, c1 = [(p[0], y1 - .35, p[2]) for p in (b0, b1)]; f0, f1 = [(p[0], y1 - .35, p[2]) for p in (a0, a1)]
                for F_ in ([a0, a1, b1, b0], [b0, b1, c1, c0], [a0, b0, c0, f0], [a1, f1, c1, b1], [f0, c0, c1, f1]):
                    nn = np.cross(np.array(F_[1]) - F_[0], np.array(F_[2]) - F_[0]); mid = np.mean(F_, 0) - np.mean([a0, a1, b0, b1, c0, c1, f0, f1], 0); F_ = F_ if nn @ mid > 0 else F_[::-1]; g.quad('stone', F_, None, 1.02)
            e = R0 + foot * s * .42; BOX.append([round(v, 2) for v in (x + dx * e, y + top * s * .3, z + dz * e, wd * s, top * s * .64, foot * s * .84, yw)]); cnt += 1
    print('buttresses', cnt); return BOX
if __name__ == '__main__':
    J = json.load(open(D + '/placements.json')); tufts(J['tufts']); BOX = buttresses(J['houses']); info = glb(D + '/exp/merged.glb'); pack(D + '/exp/data_m2.png', dict(box=BOX, pos={n: [round(q, 3) for q in v[:6]] for n, v in info.items()})); s = {}
    for n, v in info.items(): q = n.split('__')[1]; s[q] = s.get(q, 0) + v[6]
    print('meshes', len(info), 'triangles', s, 'MB', round(os.path.getsize(D + '/exp/merged.glb') / 1e6, 2))
