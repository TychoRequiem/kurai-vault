"""Terrain and plan data of Mist as the pixels of one 512 px picture, so nothing has to be typed over into Studio.
python terra.py  -> exp/mist_data.png (heights + ground kind per 4 stud column, then the items) and chk/_terrain.jpg"""
import json, math, sys, os
import plan as P
D = P.D; ST = 4; X0, Z0, NX, NZ = -712, -640, 356, 360
B64 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'
PASS = P.spline([(2, 560), (2, 600), (-8, 645), (-40, 688), (-92, 712), (-150, 716)], 12)      # the forest road leaves through a bending gorge
def full(x, z):
    """ground inside the edge, and behind the edge a closed rock mass that carries the cliffs"""
    e = P.edge(x, z); h = P.ground(x, z)
    if e < 0:
        a = math.degrees(math.atan2(z, x)); top = 62 + 46 * P.noise(x, z, .006) + 26 * P.noise(x, z, .02); t = P.smooth((-e - 7) / 46); h = h + (top - h) * t - 30 * P.smooth((-e - 95) / 40)
    if z > 555:
        q = P.dline(PASS, x, z) + (P.noise(x, z, .06) - .5) * 7; h = h + (6 - h) * P.smooth((33 - q) / 19)
    return max(-40, min(125, h))
def kind(x, z, h, sl):
    e = P.edge(x, z); r = min(P.rd(x, z), P.dline(PASS, x, z)) if z > 555 else P.rd(x, z); n = P.noise(x, z, .06)
    if e < 0 and z > 555 and r < 17: return 5 if r < 6 else 3 if r < 12 else 7
    if e < -9: return 7 if sl > .55 or n < .55 else 4
    if r < 6.2 + 2.4 * (n - .5) and h > 1: return 5
    if math.hypot(x - P.MARSH[0], z - P.MARSH[1]) < 86 and h < 3.4 and h > -5: return 6
    if sl > .95 or (math.hypot(x - P.HEAD[0], z - P.HEAD[1]) < 66 and sl > .5): return 1
    if h < -3.2: return 0
    if h < 2.7 + 2.2 * (n - .5): return 2
    if any(math.hypot(x - a, z - b) < c * (.72 + .5 * n) for a, b, c in P.CLEAR): return 3
    return 4 if P.noise(x, z, .035) > .47 else 3
if __name__ == '__main__':
    H = [[full(X0 + (i + .5) * ST, Z0 + (j + .5) * ST) for j in range(NZ)] for i in range(NX)]; K = []; s = []
    for i in range(NX):
        r = []
        for j in range(NZ):
            a, b, c, d = H[max(0, i - 1)][j], H[min(NX - 1, i + 1)][j], H[i][max(0, j - 1)], H[i][min(NZ - 1, j + 1)]; h = H[i][j]; k = kind(X0 + (i + .5) * ST, Z0 + (j + .5) * ST, h, max(abs(b - a), abs(d - c)) / 8); q = int(round((h + 48) * 22)); r.append(k); s.append(B64[q >> 6] + B64[q & 63] + str(k))
        K.append(r)
    # one picture: x = column i, y = row j -> R,G = height, B = ground kind; below it the items, 4 pixels each
    from PIL import Image; import numpy as np
    pl = json.load(open(D + '/plan.json')); names = sorted({i['m'] for i in pl['items']}); areas = sorted({i['a'] for i in pl['items']}); A = np.zeros((512, 512, 3), np.uint8)
    for i in range(NX):
        for j in range(NZ): q = int(round((H[i][j] + 48) * 256)); A[j, i] = (q >> 8, q & 255, K[i][j])
    u = lambda v, k, o: int(round((v + o) * k)); B = []
    for t in pl['items']: x, y, z, r, c = u(t['x'], 32, 1000), u(t['y'], 64, 100), u(t['z'], 32, 1000), u(t['r'], 100, 0) % 36000, u(t['s'], 80, 0); B += [names.index(t['m']), x >> 8, x & 255, y >> 8, y & 255, z >> 8, z & 255, r >> 8, r & 255, c, areas.index(t['a']), t.get('t', 0)]
    for n in range(0, len(B), 3): p = n // 3; A[364 + p // 512, p % 512] = B[n:n + 3]
    v = A.astype(np.int64).reshape(-1); chk = int((v * (np.arange(len(v)) % 251 + 1)).sum() % 1000003); A2 = np.dstack([A, np.full((512, 512), 255, np.uint8)]); Image.fromarray(A2, 'RGBA').save(D + '/exp/mist_data.png')
    print('ITEMS', len(pl['items']), 'CHECK', chk); print('NAMES', ' '.join(names)); print('AREAS', ' '.join(areas)); print('height', round(min(map(min, H)), 1), round(max(map(max, H)), 1))
    from PIL import Image
    C = [(70, 84, 84), (92, 100, 104), (142, 138, 122), (70, 92, 66), (54, 80, 62), (150, 138, 112), (84, 82, 66), (104, 112, 118)]; im = Image.new('RGB', (NX, NZ))
    for i in range(NX):
        for j in range(NZ): h = H[i][j]; l = .75 + (H[i][j] - H[max(0, i - 1)][max(0, j - 1)]) * .06; c = C[K[i][j]]; c = tuple(v * .5 + w * .5 for v, w in zip(c, (30, 60, 72))) if h < 0 else c; im.putpixel((i, j), tuple(int(max(0, min(255, v * max(.4, min(1.5, l))))) for v in c))
    im.resize((NX * 3, NZ * 3)).save(D + '/chk/_terrain.jpg', quality=88)
