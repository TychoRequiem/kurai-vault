"""gap_4344.py: does the apron stay outside the dress? Every point of the inside of the apron against the point of the dress it lies on (same row and column), in the poses of leaf44m_pose.npz; below 0 = through it"""
import numpy as np
from moving_4344 import R
Z, Q = np.load(f'{R}/models/leaf44m_mesh.npz'), np.load(f'{R}/models/leaf44m_pose.npz'); D, E = Z['WrapSkirtFront_V'], Z['LinenApron_V']; DN = Z['WrapSkirtFront_N']
out = np.abs(D[:, 0]) - 1 > np.abs(D[:, 2]) - .5; pairs = []
for i, (e, n) in enumerate(zip(E, Z['LinenApron_N'])):
    if e[1] > -.67 or e[1] < -1.93: continue
    k = np.argmin(np.hypot(D[:, 1] - e[1], 0) * 50 + np.linalg.norm(D - e, axis=1) - 5 * ((DN * n * -1).sum(1) > .5)) if (n @ np.array([e[0] if abs(n[0]) > abs(n[2]) else 0, 0, e[2] if abs(n[2]) > abs(n[0]) else 0])) < 0 else -1          # inside of the apron looks at the body, the outside of the dress away from it
    if k >= 0 and abs(D[k, 1] - e[1]) < .01 and np.linalg.norm(D[k] - e) < .12: pairs.append((i, k))
I, K = np.array(pairs).T; print(len(I), 'pairs')
for ps in ('stand', 'walk', 'sprint', 'slide', 'slide0', 'kick'): v = ((Q[f'{ps}|LinenApron|V'][I] - Q[f'{ps}|WrapSkirtFront|V'][K]) * Q[f'{ps}|WrapSkirtFront|N'][K]).sum(1); print(ps, 'least room %.3f' % v.min(), 'points through', int((v < 0).sum()))