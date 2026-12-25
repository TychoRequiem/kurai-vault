"""Small cloth solver (position based): a loose tube of cloth on a box limb, pinned at both ends, sags into real folds.
Saves the relief (in template pixels) on the body strip, x order R,F,L,B like the template."""
import numpy as np, os, sys
from scipy.ndimage import zoom, gaussian_filter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sim'); os.makedirs(OUT, exist_ok=True)

def ring(t, a, b):
    """point on the box outline at strip position t (studs, 0 = back edge of the right side); right = +x, front = -z"""
    per = 4 * (a + b); t = t % per; w, d = 2 * a, 2 * b
    x = np.where(t < d, a, np.where(t < d + w, a - (t - d), np.where(t < 2 * d + w, -a, -a + (t - 2 * d - w))))
    z = np.where(t < d, b - t, np.where(t < d + w, -b, np.where(t < 2 * d + w, -b + (t - d - w), b)))
    return x, z

def sdf(x, z, a, b, r=.10):
    qx, qz = np.abs(x) - (a - r), np.abs(z) - (b - r); ox, oz = np.maximum(qx, 0), np.maximum(qz, 0); l = np.hypot(ox, oz)
    out = l > 1e-9; ins = np.maximum(qx, qz)
    d = np.where(out, l, ins) - r
    nx = np.where(out, ox / np.maximum(l, 1e-9), (qx >= qz) * 1.) * np.sign(x); nz = np.where(out, oz / np.maximum(l, 1e-9), (qx < qz) * 1.) * np.sign(z)
    return d, nx, nz

def simulate(name, a, b, L, ease=1.18, slack=1.25, twist=0.0, pins=None, bend=.05, g=3., steps=(260, 260, 220), nv=None, seed=0, top_out=.02, bot_out=.02, cap=.085, press=6., nz0=.05):
    rng = np.random.default_rng(seed); per = 4 * (a + b); P = None; full = int(round(per * 64)); fv = int(round(L * 64))
    for lvl, st in zip((4, 2, 1), steps):
        nu, nv = full // lvl, fv // lvl; t = (np.arange(nu) + .5) / nu * per; s = np.linspace(0, 1, nv + 1)
        if P is None:
            x, z = ring(t, a, b); n = np.hypot(x, z); P = np.zeros((nv + 1, nu, 3))
            sc = 1 + .10 * np.sin(np.pi * s)[:, None]
            tw = twist * s[:, None]; x2, z2 = ring(t[None] + tw, a, b)
            P[..., 0], P[..., 2] = x2 * sc, z2 * sc; P[..., 1] = -s[:, None] * L
            q = gaussian_filter(rng.standard_normal(P.shape), (1.3, 1.6, 0), mode=('nearest', 'wrap', 'nearest')); P += nz0 * q / q.std() * np.sin(np.pi * s)[:, None, None] ** .5
        else:
            Q = np.concatenate([P[:, -2:], P, P[:, :2]], 1); ou = (np.arange(nu) + .5) / 2 - .5 + 2; ov = s * (P.shape[0] - 1)
            from scipy.ndimage import map_coordinates
            gv, gu = np.meshgrid(ov, ou, indexing='ij'); P = np.dstack([map_coordinates(Q[..., i], [gv, gu], order=1, mode='nearest') for i in range(3)])
        # rest shape: extra cloth in the middle, fitted at the ends
        e = 1 + (ease - 1) * np.sin(np.pi * np.clip(s, .0, 1)) ** .5; lu = (per / nu * e)[:, None] * np.ones((1, nu)); lv = L * slack / nv
        W = np.ones((nv + 1, nu)); W[0] = 0; W[-1] = 0
        if pins is not None: W[np.broadcast_to(pins(s[:, None] * L, t[None]), W.shape)] = 0
        def fix(P):
            for j, o, tw in ((0, top_out, 0), (nv, bot_out, twist)):
                x, z = ring(t + tw, a + o, b + o); P[j, :, 0], P[j, :, 1], P[j, :, 2] = x, -s[j] * L, z
            return P
        P = fix(P);
        if pins is not None:
            pm = W == 0; x, z = ring(t, a + .015, b + .015); tgt = np.dstack([np.broadcast_to(x, W.shape), np.broadcast_to(-s[:, None] * L, W.shape), np.broadcast_to(z, W.shape)])
            inner = pm.copy(); inner[0] = inner[-1] = False; P[inner] = tgt[inner]
        V = np.zeros_like(P); dt = 1 / 60; diagr = np.hypot(lv, per / nu * (1 + ease) / 2)
        def con(P, A, B, wa, wb, r, k):
            d = P[B] - P[A]; l = np.linalg.norm(d, axis=-1); w = wa + wb; c = np.where(w > 0, (l - r) / np.maximum(l * w, 1e-9), 0) * k
            c = c[..., None] * d; P[A] += c * wa[..., None]; P[B] -= c * wb[..., None]
        ro = lambda X, k: np.roll(X, k, 1)
        for it in range(st):
            V[..., 1] -= g * dt; dd, ax, az = sdf(P[..., 0], P[..., 2], a, b); V[..., 0] -= ax * press * dt; V[..., 2] -= az * press * dt; V *= .965; V *= W[..., None]; old = P.copy(); P = P + V * dt
            for _ in range(7):
                for o in (0, 1):                                # around
                    A = np.s_[:, o::2]; i2 = (np.arange(o, nu, 2) + 1) % nu; B = np.s_[:, i2]
                    con(P, A, B, W[A], W[B], lu[A], 1.)
                for o in (0, 1):                                # down
                    A = np.s_[o:nv:2]; B = np.s_[o + 1:nv + 1:2]; con(P, A, B, W[A], W[B], lv, 1.)
                for sh in (1, -1):                              # shear, averaged
                    A, B = P[:-1], ro(P, sh)[1:]; d = B - A; l = np.linalg.norm(d, axis=-1, keepdims=True); c = d * (1 - diagr / l) * .10
                    P[:-1] += c * W[:-1, :, None]; P[1:] -= ro(c, -sh) * W[1:, :, None]
                for k in (2, 4):                                # bending keeps folds round
                    m = (P[2 * 0:-2 * k // 2 or None] if False else None)
                    mid = (ro(P, k // 2) + ro(P, -(k // 2))) / 2 - P; P += mid * bend * W[..., None]
                    h = k // 2; mv = np.zeros_like(P); mv[h:-h] = (P[:-2 * h] + P[2 * h:]) / 2 - P[h:-h]; P += mv * bend * W[..., None]
                d, nx, nz = sdf(P[..., 0], P[..., 2], a, b); pen = (np.maximum(.012 - d, 0) - np.maximum(d - cap, 0) * .5) * W
                P[..., 0] += nx * pen; P[..., 2] += nz * pen
            hit = (pen > 0)[..., None]; V = (P - old) / dt; V = np.where(hit, V * .35, V); sp = np.linalg.norm(V, axis=-1, keepdims=True); V *= np.minimum(1, 6 / np.maximum(sp, 1e-6))
    d, _, _ = sdf(P[..., 0], P[..., 2], a, b); y = P[..., 1]
    H = np.clip(d, 0, .5) * 64
    np.savez_compressed(f'{OUT}/{name}.npz', H=H.astype('f4'), y=y.astype('f4')); return H, y, P

ARMY = 72 / 64
JOBS = {
    'torso':   lambda: simulate('torso', 1, .5, 101 / 64, ease=1.13, slack=1.20, twist=.10, seed=1, pins=lambda y, t: (y < .30) | ((y < .75) & ((np.abs(t - .5) < .34) | (np.abs(t - 3.5) < .34)))),
    'torso2':  lambda: simulate('torso2', 1, .5, 101 / 64, ease=1.10, slack=1.16, twist=-.22, seed=5, pins=lambda y, t: (y < .25) | ((y < .6) & ((np.abs(t - .5) < .30) | (np.abs(t - 3.5) < .30)))),
    'sleeve':  lambda: simulate('sleeve', .5, .5, 73 / 64, ease=1.17, slack=1.28, twist=.16, seed=2, pins=lambda y, t: y < .09),
    'sleeve2': lambda: simulate('sleeve2', .5, .5, 73 / 64, ease=1.15, slack=1.24, twist=-.25, seed=7, pins=lambda y, t: y < .09),
    'leg':     lambda: simulate('leg', .5, .5, 76 / 64, ease=1.22, slack=1.26, twist=.12, seed=3),
    'leg2':    lambda: simulate('leg2', .5, .5, 76 / 64, ease=1.20, slack=1.22, twist=-.20, seed=9),
    'sleeve_long': lambda: simulate('sleeve_long', .5, .5, 108 / 64, ease=1.17, slack=1.25, twist=.18, seed=12, pins=lambda y, t: y < .09),
    'leg_long': lambda: simulate('leg_long', .5, .5, 104 / 64, ease=1.18, slack=1.18, twist=.14, seed=13),
}
if __name__ == '__main__':
    import time
    from PIL import Image
    for n in sys.argv[1:] or JOBS:
        t0 = time.time(); H, y, P = JOBS[n](); gy, gx = np.gradient(H); v = (gy * .62 + gx * .18 + .76) / np.sqrt(gx ** 2 + gy ** 2 + 1) / .76
        im = np.clip(v * .55, 0, 1); Image.fromarray((im * 255).astype('u1')).resize((im.shape[1] * 3, im.shape[0] * 3), 3).save(f'{OUT}/{n}.png'); print(n, round(time.time() - t0, 1), 's  max', H.max().round(1), H.shape)
