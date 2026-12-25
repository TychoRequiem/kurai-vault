"""Turn simulated cloth into a relief strip (template units) seen from outside."""
import numpy as np, os, sys
from scipy.ndimage import map_coordinates, gaussian_filter1d, zoom
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sim'); _c = {}
def relief(name, k=4):
    if (name, k) in _c: return _c[name, k]
    f = np.load(f'{D}/{name}.npz'); P = f['P'].astype(float); r, per, L = float(f['r']), float(f['per']), float(f['L'])
    nv, nu = P.shape[0] - 1, P.shape[1]; up = int(np.ceil(per * 64 * k / nu * 1.5))
    Q = np.concatenate([P[:, -2:], P, P[:, :3]], 1); gv, gu = np.meshgrid(np.linspace(0, nv, nv * up + 1), np.arange(nu * up) / up + 2, indexing='ij')
    from scipy.ndimage import spline_filter
    P = np.dstack([map_coordinates(spline_filter(Q[..., i], 3), [gv, gu], order=3, prefilter=False, mode='nearest') for i in range(3)])
    d = np.hypot(P[..., 0], P[..., 1]) - r; t = (np.arctan2(P[..., 1], P[..., 0]) / 2 / np.pi) % 1 * per; y = -P[..., 2]
    W, H = int(round(per * 64 * k)), int(round(L * 64 * k)); i = np.floor(t * 64 * k).astype(int) % W; j = np.clip((y * 64 * k).astype(int), 0, H - 1)
    G = np.full(W * H, -1.0); np.maximum.at(G, (j * W + i).ravel(), d.ravel()); G = G.reshape(H, W); m = (G > -1).astype(float); G = np.where(G > -1, G, 0)
    bl = lambda A, q: gaussian_filter1d(gaussian_filter1d(A, q, axis=0, mode='nearest'), q, axis=1, mode='wrap')
    s1, n1 = bl(G * m, 1.0), bl(m, 1.0); s2, n2 = bl(G * m, 5), bl(m, 5); F = np.where(n1 > .05, s1 / np.maximum(n1, 1e-6), s2 / np.maximum(n2, 1e-6))
    F = bl(np.clip(F, -.02, .4), 1.2) * 64; _c[name, k] = F; return F
def add(c, name, y0=0, amp=1.0, mask=None, shift=0, y1=None, flip=False, soft=0):
    """press a simulated piece into the canvas from y0 (y1 stretches it)"""
    F = relief(name, c.k)
    if y1 is not None: F = zoom(F, ((y1 - y0) * c.k / F.shape[0], 1), order=1)
    if F.shape[1] != c.W: F = zoom(F, (1, c.W / F.shape[1]), order=1)
    if flip: F = F[:, ::-1]
    if soft: F = gaussian_filter1d(gaussian_filter1d(F, soft * 1.6 * c.k, axis=0, mode='nearest'), soft * c.k, axis=1, mode='wrap')
    F = np.roll(F, int(shift * c.k), 1); a = int(y0 * c.k); h = min(F.shape[0], c.Hh - a); E = np.zeros_like(c.H); E[a:a + h] = F[:h]
    if a + h < c.Hh: E[a + h:] = F[h - 1]
    c.H += amp * E * (1 if mask is None else mask)
if __name__ == '__main__':
    from PIL import Image
    from cloth import Canvas
    for n in sys.argv[1:]:
        F = relief(n); c = Canvas(F.shape[1] // 4, F.shape[0] / 4, 0); c.layer(np.ones_like(c.H), '#7d8a86', 0); c.H += F[:c.Hh]; c.light(dirt=0, wear=0)
        Image.fromarray((c.out * 255).astype('u1')).save(f'{D}/{n}.png'); print(n, F.min().round(2), F.max().round(2), F.std().round(2))
