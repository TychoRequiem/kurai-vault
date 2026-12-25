"""terrain of Cloud as one 512 px picture: R,G = height, B = ground kind per 4 stud column. python terra.py -> exp/terra.png + chk/_terrain.jpg"""
import numpy as np, plan as P
from PIL import Image
D = P.D; ST = 4; X0, Z0, NX, NZ = -560, -560, 280, 320
X, Z = np.meshgrid(X0 + (np.arange(NX) + .5) * ST, Z0 + (np.arange(NZ) + .5) * ST); F = P.field(X, Z); H = np.clip(F['h'], -70, 130); e, w, st, nr, top = F['e'], F['w'], F['street'], F['near'], F['top']
gy, gx = np.gradient(H, ST); sl = np.hypot(gx, gy); n1, n2 = P.nz(X, Z, .06), P.nz(X, Z, .025)
# 0 grass, 1 leafy grass, 2 path, 3 ground, 4 rock, 5 sand/gravel, 6 mud (lake bed), 7 paving bed
K = np.where(n2 > .56, 1, 0); K = np.where((nr < 5 + 7 * n1) & (nr > 0) & (top < 1), np.where(n1 > .52, 3, K), K)
lane = np.full(X.shape, 1e9)
for n in ('ne', 'nw', 'sw', 'se'): lane = np.minimum(lane, P.dl(P.STREET[n]['S'], X, Z) - P.STREET[n]['w'] / 2)
K = np.where((lane < 1.5 + 2.2 * (n1 - .5)) & (top < 1), 2, K)
for c in (P.TRAIN, P.ORE, P.FIRE): K = np.where(np.hypot(X - c[0], Z - c[1]) < c[2] - 3 + 8 * (n1 - .5), 2, K)
g = P.STREET['gate']; pas = P.dl(g['S'], X, Z); K = np.where((Z > 340) & (pas < 9 + 3 * (n1 - .5)), 2, K)
pv = np.full(X.shape, 1e9)
for n in ('market', 'north', 'school', 'lms', 'lmn'): pv = np.minimum(pv, P.dl(P.STREET[n]['S'], X, Z) - P.STREET[n]['w'] / 2)
pv = np.minimum(pv, np.where(Z < 352, pas - g['w'] / 2, 1e9))
for (x, z, r), y in P.DISC:
    if y == P.L0: pv = np.minimum(pv, np.hypot(X - x, Z - z) - r)
K = np.where((pv < 1.0) & (top < 1), 7, K); tv = np.full(X.shape, 1e9)
for n in ('top', 'topn', 'topc', 'scho'): tv = np.minimum(tv, P.dl(P.STREET[n]['S'], X, Z) - P.STREET[n]['w'] / 2)
for (x, z, r), y in P.DISC:
    if y != P.L0: tv = np.minimum(tv, np.hypot(X - x, Z - z) - r)
rim = np.full(X.shape, 1e9)
for m in P.MESA.values(): s = P.sdv(m['P'], X, Z); rim = np.minimum(rim, np.where(s > 0, s - m['rim'], 1e9))
K = np.where((top > 1) & ((tv < 1.0) | (rim < 1.0)), 7, K); K = np.where((sl > .95) & (e < 8), 4, K); K = np.where((e < -8) & ((sl > .6) | (n1 < .6)) & ~((Z > 340) & (pas < 13)), 4, K)
K = np.where((w > -3.2 + 2 * n1) & (top < 1) & (w < 1) & (e > -30), 5, K); K = np.where((w >= 1) & (top < 1), 6, K); K = np.where(H < -20, 4, K)
near_ = np.full(X.shape, -1e9)
for m in P.MESA.values(): near_ = np.maximum(near_, P.sdv(m['P'], X, Z))
sh = (top > 1) & (near_ < 11)
q = np.round((H + 80) * 256).astype(int); A = np.zeros((512, 512, 4), np.uint8); A[..., 3] = 255; A[:NZ, :NX, 0] = q >> 8; A[:NZ, :NX, 1] = q & 255; A[:NZ, :NX, 2] = K + 8 * ((w > -9) & (top < 1) & (e > -14)) + 16 * sh
Image.fromarray(A, 'RGBA').save(D + '/exp/terra.png'); v = A[..., :3].astype(np.int64); print('CHECK', int(v.sum()), 'height', H.min().round(1), H.max().round(1))
C = np.array([(110, 140, 70), (90, 125, 60), (170, 145, 105), (130, 110, 80), (140, 132, 124), (170, 165, 150), (100, 110, 110), (200, 195, 180)]); L = np.clip(.8 + (H - np.roll(np.roll(H, 1, 0), 1, 1)) * .05, .4, 1.4); im = C[K] * L[..., None]; im = np.where((H < 0)[..., None] & (e > -14)[..., None] & (top < 1)[..., None], im * .4 + np.array([30, 80, 120]) * .6, im); Image.fromarray(np.clip(im, 0, 255).astype('uint8')).resize((NX * 3, NZ * 3)).save(D + '/chk/_terrain.jpg', quality=88)
