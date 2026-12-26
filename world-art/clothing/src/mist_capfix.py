"""mist_capfix.py: two ways to repair the pale, blurred top of MistStripeSleeve. The live files hq_mistshared* are only read, never written.
The top reads 10 x 10 units of the painting (front middle, just under the shoulder) over a face of 66 x 66 units: six times stretched, and the front of the sleeve shows the same pixels.
  mistcapa = maps only: the band above the first dark stripe a quarter darker all round, no weave in the patch that the top reads
  mistcapb = maps unchanged: the top of the two sleeves reads the striped part of the painting at (nearly) true scale; needs a new upload of MistStripeSleeveR and L"""
import os, sys, shutil, json, subprocess
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.dirname(H) + '/models/'; X, Y, K, W = 18, 812, 6.1, 781          # place of the painting 'str'
for t in 'ab':
    for k in ('color', 'color_game', 'normal', 'rough', 'metal'): shutil.copy(f'{M}hq_mistshared_{k}.png', f'{M}hq_mistcap{t}_{k}.png')
    shutil.copy(M + 'mistshared_parts.json', f'{M}mistcap{t}_parts.json'); shutil.copy(M + 'hq_mistshared.glb', f'{M}hq_mistcap{t}.glb')
yy, xx = np.mgrid[0:2048, 0:2048]; u, v = (xx - X) / K, (yy - Y) / K; st = lambda a, b, q: (lambda z: z * z * (3 - 2 * z))(np.clip((q - a) / (b - a), 0, 1))
band = (xx >= X - 14) & (xx < X + W + 14) & (v > -2.3) & (v < 16); patch = (st(56, 58.5, u) * st(72, 69.5, u) * st(-1, 1, v) * st(13.2, 12.4, v))[..., None]
for k in ('color', 'color_game', 'normal'):
    f = f'{M}hq_mistcapa_{k}.png'; i = Image.open(f); a = np.asarray(i).astype(float); x0, x1, y0, y1 = X - 14, X + W + 14, Y - 14, Y + int(16 * K); q = a[y0:y1, x0:x1, :3]; p = patch[y0:y1, x0:x1]; b = band[y0:y1, x0:x1, None]
    s = np.stack([gaussian_filter(q[int(1 * K) + 14:int(12 * K) + 14, int(57 * K) + 14:int(71 * K) + 14, c], 14, mode='nearest') for c in range(3)], -1); z = q.copy(); z[int(1 * K) + 14:int(12 * K) + 14, int(57 * K) + 14:int(71 * K) + 14] = s; q = q + (z - q) * p
    if k != 'normal': L = np.median(q[14 + int(4 * K):14 + int(11 * K), 60:-60], (0, 1)); q = np.where(b, np.maximum(q * .75, np.minimum(q, L * .64)), q)
    a[y0:y1, x0:x1, :3] = q; Image.fromarray(np.clip(a + .5, 0, 255).astype('u1'), i.mode).save(f)
subprocess.run([sys.executable, H + '/small.py', 'mistcapa', 'mistcapb'], check=True)
# b: the same build with another top; only the two sleeves differ
sys.argv = ['mist_capfix.py', 'glb', 'nopic']; import mist_shared as m; from hd import *
def sleeve(M_):
    p = Half(P['str']); G = sheet(M_, p, .5, .5, m.TA, [1.02, .93, .78, .55, .32, .14, 0, -.20, -.42, -.59, -.612, m.YW], limb_off(m.SLV, .5), m.YT, gain=lambda y: .8 * float(S01((1.0 - np.mean(y)) / .14)), line=2, th=.026)
    r = G[0]; flat(M_, [r, r * [.90, 1, .90] + [0, .020, 0], r * [0, 1, 0] + [0, .026, 0]], P['str'], (0, 1, 0), 47, (64, 49))
S = 'mistcapb'; m.S = S; B = {k: (f, S) for k, (f, _) in m.B.items()}; B.update(two(S, 'MistStripeSleeve', 'Arm', sleeve)); run('mistcapb', {S: (2048, 2048)}, [m.paint_shared], B, [])
A, C = (json.load(open(f'{M}{n}_parts.json')) for n in ('mistshared', 'mistcapb')); print('parts that moved:', [k for k in A if not np.allclose(A[k]['center'] + A[k]['size'], C[k]['center'] + C[k]['size'], atol=2e-4)])
for k in ('color_game_1k', 'normal_1k', 'rough_1k', 'metal_1k'):
    a, b = (np.asarray(Image.open(f'{M}hq_{n}_{k}.png')).astype(int) for n in ('mistshared', 'mistcapa')); d = np.abs(a - b); d = d.max(-1) if d.ndim > 2 else d; r = np.argwhere(d > 1); print(k, 'a differs in', len(r), 'pixels', r.min(0).tolist() + r.max(0).tolist() if len(r) else '')
