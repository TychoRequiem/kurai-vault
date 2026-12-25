"""round 2 ground: the earth behind the rock ring and beside the pass is cut away down below the clouds, so no bare slope is left; what stays gets grass
python carve.py -> exp/carve.png (R,G height, B = kind + 8 write) ; read in Studio by kit module Carve"""
import numpy as np, plan as P
from PIL import Image
D = P.D; ST = 4; X0, Z0, NX, NZ = -560, -560, 280, 320
X, Z = np.meshgrid(X0 + (np.arange(NX) + .5) * ST, Z0 + (np.arange(NZ) + .5) * ST); F = P.field(X, Z); H = np.clip(F['h'], -70, 130); e, top, g = F['e'], F['top'], F['gap']; sm = P.sm
near = np.full(X.shape, -1e9)
for m in P.MESA.values(): near = np.maximum(near, P.sdv(m['P'], X, Z))
pas = P.dl(P.STREET['gate']['S'], X, Z); n1 = P.nz(X, Z, .06); zone = (Z > 340) & (np.abs(X + 40) < 150)
rim = P.L0 + 4 * sm((-e) / 24) * (1 - g); rim = rim + (-62 - rim) * sm((-e - (30 - 25 * g)) / 13); prof = P.L0 + .18 * np.maximum(0, pas - 11); prof = prof + (-62 - prof) * sm((pas - 25) / 11); prof = np.where(Z > 520, -62, prof)
N = np.where(e < 0, np.minimum(H, rim), H); N = np.where(zone & (e < 0), prof, N); keep = (top > 1) | (near > -3) & (e > -4); N = np.where(keep, H, N); W = (np.abs(N - H) > .3) | ((e < 6) & ~keep & (F['w'] < -3)); W &= ~keep
K = np.where(P.nz(X, Z, .025) > .5, 1, 0); K = np.where(zone & (pas < 8 + 3 * (n1 - .5)), 2, K); K = np.where(N < -14, 4, K)
q = np.round((N + 80) * 256).astype(int); A = np.zeros((512, 512, 4), np.uint8); A[..., 3] = 255; A[:NZ, :NX, 0] = q >> 8; A[:NZ, :NX, 1] = q & 255; A[:NZ, :NX, 2] = K + 8 * W; Image.fromarray(A, 'RGBA').save(D + '/exp/carve.png'); print('CHECK', int(A[..., :3].astype(np.int64).sum()), 'columns', int(W.sum()))
