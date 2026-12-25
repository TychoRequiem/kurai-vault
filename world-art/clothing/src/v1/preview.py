"""Tiny software renderer: R6 body with a shirt/pants template + our 3D parts, to judge before uploading anything."""
import numpy as np, json, os
from PIL import Image
from cloth import TORSO, RARM, LARM

def rot(ax, deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a)
    return {'x': np.array([[1, 0, 0], [0, c, -s], [0, s, c]]), 'y': np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]), 'z': np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[ax]

# Roblox axes: +x = character's left... front is -z, right side is +x
SIZE = {'Torso': (2, 2, 1), 'Head': (1.2, 1.2, 1.2), 'Left Arm': (1, 2, 1), 'Right Arm': (1, 2, 1), 'Left Leg': (1, 2, 1), 'Right Leg': (1, 2, 1)}
POS = {'Torso': (0, 0, 0), 'Head': (0, 1.6, 0), 'Left Arm': (-1.5, 0, 0), 'Right Arm': (1.5, 0, 0), 'Left Leg': (-.5, -2, 0), 'Right Leg': (.5, -2, 0)}
PIV = {'Left Arm': (-1, .5, 0), 'Right Arm': (1, .5, 0), 'Left Leg': (-1, -1, 0), 'Right Leg': (1, -1, 0), 'Head': (0, 1, 0), 'Torso': (0, 0, 0)}
RUN = {'Left Arm': 48, 'Right Arm': -40, 'Left Leg': -42, 'Right Leg': 50}

def face(n, w, h, d):
    """corners TL,TR,BR,BL as seen from outside"""
    x, y, z = w / 2, h / 2, d / 2
    return np.array({'F': [(x, y, -z), (-x, y, -z), (-x, -y, -z), (x, -y, -z)], 'B': [(-x, y, z), (x, y, z), (x, -y, z), (-x, -y, z)],
                     'R': [(x, y, z), (x, y, -z), (x, -y, -z), (x, -y, z)], 'L': [(-x, y, -z), (-x, y, z), (-x, -y, z), (-x, -y, -z)],
                     'U': [(x, y, z), (-x, y, z), (-x, y, -z), (x, y, -z)], 'D': [(x, -y, -z), (-x, -y, -z), (-x, -y, z), (x, -y, z)]}[n], float)

def body(shirt, pants, skin):
    """returns list of (verts4, uv4, tex, part)"""
    out = []; S = np.asarray(shirt, float) / 255; P = np.asarray(pants, float) / 255
    def comp(layers):
        c = np.ones(S.shape[:2] + (3,)) * skin
        for l in layers: c = c * (1 - l[..., 3:]) + l[..., :3] * l[..., 3:]
        return c
    k = S.shape[1] / 585
    t_t, t_a, t_l = comp([P, S]), comp([S]), comp([P])
    def box(part, tex, rects):
        for f, (x, y, w, h) in rects.items():
            v = face(f, *SIZE[part]); uv = np.array([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], float) * k
            out.append((v, uv, tex, part))
    r = {f: (x, y, w, 128) for f, (x, y, w) in TORSO.items()}; r['U'] = (231, 8, 128, 64); r['D'] = (231, 204, 128, 64); box('Torso', t_t, r)
    for part, tex, M, ux in (('Right Arm', t_a, RARM, 217), ('Left Arm', t_a, LARM, 308), ('Right Leg', t_l, RARM, 217), ('Left Leg', t_l, LARM, 308)):
        r = {f: (x, 355, 64, 128) for f, x in M.items()}; r['U'] = (ux, 289, 64, 64); r['D'] = (ux, 485, 64, 64); box(part, tex, r)
    return out

def head_mesh(skin):
    out = []; n = 20; tex = np.ones((4, 4, 3)) * skin; prof = [(.0, .6), (.42, .6), (.56, .5), (.6, .34), (.6, -.34), (.56, -.5), (.42, -.6), (0, -.6)]
    for i in range(n):
        a0, a1 = 2 * np.pi * i / n, 2 * np.pi * (i + 1) / n
        for (r0, y0), (r1, y1) in zip(prof[:-1], prof[1:]):
            out.append((np.array([(r0 * np.cos(a0), y0, r0 * np.sin(a0)), (r0 * np.cos(a1), y0, r0 * np.sin(a1)), (r1 * np.cos(a1), y1, r1 * np.sin(a1)), (r1 * np.cos(a0), y1, r1 * np.sin(a0))]), np.zeros((4, 2)) + 1, tex, 'Head'))
    return out

def render(quads, yaw=20, pitch=8, size=(460, 700), pose=None, bg=(.60, .63, .66), ss=2, center=(0, -.55, 0), span=7.2, tris=None):
    W, H = size[0] * ss, size[1] * ss; img = np.ones((H, W, 3)) * np.array(bg); img *= np.linspace(1.12, .82, H)[:, None, None]
    zb = np.full((H, W), 1e9); V = rot('x', pitch) @ rot('y', yaw + 180); L = V @ np.array([.0, 0, 0]); sc = H / span
    light = np.array([-.35, .65, .68]); light /= np.linalg.norm(light)
    def place(v, part):
        v = np.asarray(v, float) + POS[part]
        if pose and part in pose: p = np.array(PIV[part]); v = (v - p) @ rot('x', pose[part]).T + p
        return (v - center) @ V.T
    def tri(p, uv, tex, n=None, alpha=False):
        x = p[:, 0] * sc + W / 2; y = H / 2 - p[:, 1] * sc; z = -p[:, 2]
        ar = (x[1] - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (y[1] - y[0])
        if ar <= 1e-6 * 0 and ar == 0: return
        x0, x1 = max(0, int(x.min())), min(W, int(x.max()) + 2); y0, y1 = max(0, int(y.min())), min(H, int(y.max()) + 2)
        if x0 >= x1 or y0 >= y1: return
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        w1 = ((X - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (Y - y[0])) / ar; w2 = ((x[1] - x[0]) * (Y - y[0]) - (X - x[0]) * (y[1] - y[0])) / ar; w0 = 1 - w1 - w2
        e = -1e-6; m = (w0 >= e) & (w1 >= e) & (w2 >= e)
        Z = w0 * z[0] + w1 * z[1] + w2 * z[2]; sl = np.s_[y0:y1, x0:x1]; m &= Z < zb[sl]
        if not m.any(): return
        u = w0 * uv[0, 0] + w1 * uv[1, 0] + w2 * uv[2, 0]; v = w0 * uv[0, 1] + w1 * uv[1, 1] + w2 * uv[2, 1]
        ty, tx = np.clip(v[m].astype(int), 0, tex.shape[0] - 1), np.clip(u[m].astype(int), 0, tex.shape[1] - 1); c = tex[ty, tx]
        if n is None: N = np.cross(p[1] - p[0], p[2] - p[0]); N /= np.linalg.norm(N) + 1e-9; N = N if N[2] > 0 else -N; d = np.full(m.sum(), max(0, N @ light))
        else:
            NN = w0[m][:, None] * n[0] + w1[m][:, None] * n[1] + w2[m][:, None] * n[2]; NN /= np.linalg.norm(NN, axis=1, keepdims=True) + 1e-9; d = np.clip(NN @ light, 0, 1)
        c = np.clip(c[:, :3] * (.52 + .62 * d)[:, None], 0, 1)
        img[sl][m] = c; zb[sl][m] = Z[m]
    for v, uv, tex, part in quads:
        p = place(v, part)
        for a in ((0, 1, 2), (0, 2, 3)): tri(p[list(a)], uv[list(a)], tex)
    for v, nrm, uv, f, tex, part in (tris or []):
        p = place(v, part); q = nrm @ (rot('x', pose[part]).T if pose and part in pose else np.eye(3)) @ V.T
        for a in f:
            P = p[a]
            if np.cross(P[1] - P[0], P[2] - P[0])[2] <= 0: continue       # backface culling, as in the engine
            tri(P, uv[a], tex, q[a])
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype('u1')); return im.resize(size, Image.LANCZOS)

def sheet(shirt, pants, path, skin=(.80, .62, .49), tris=None, views=(('f', 24, None), ('s', 90, None), ('b', 200, None), ('run', -40, RUN)), size=(460, 700)):
    q = body(Image.open(shirt).convert('RGBA'), Image.open(pants).convert('RGBA'), np.array(skin)) + head_mesh(np.array(skin))
    ims = [render(q, yaw=y, pose=p, tris=tris, size=size) for _, y, p in views]
    s = Image.new('RGB', (size[0] * len(ims), size[1]))
    for i, im in enumerate(ims): s.paste(im, (i * size[0], 0))
    s.save(path, quality=92)
