"""python forge15.py <suit>    No Blender: Sculta models the shells, this script lays them out, shades and paints the textures and packs the suit for Studio."""
import os
for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[k] = '2'
import sys, json, math, time, base64
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.stdout.reconfigure(line_buffering=True)
import kit15, designs, paint15
from kit15 import CENT, ATLAS, BODY
SET = sys.argv[1]; RES = int(sys.argv[2]) if len(sys.argv) > 2 else 2048; T0 = time.time(); OUT = f'{HERE}/{SET}'; os.makedirs(OUT, exist_ok=True); PAD = 5
MN = ['steel', 'iron', 'mail', 'cloth', 'leather', 'leather2', 'gamb', 'quilt', 'void']
unit = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)

# ---- read Sculta's shells: every sheet is a grid with an outer and an inner side; keep the outer one
S = designs.SUITS[SET](); obj = S.build(OUT); V = []; F = {}; cur = None
for l in open(obj):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l[:2] in ('o ', 'g '): cur = l[2:].strip(); F.setdefault(cur, [10 ** 9, 0])
    elif l.startswith('f '):
        ix = [int(t.split('/')[0]) - 1 for t in l.split()[1:]]; F[cur][0] = min(F[cur][0], *ix); F[cur][1] = max(F[cur][1], *ix)
V = np.array(V); G = []
for name, (lo, hi) in F.items():
    M = S.meta[name]; R, C = M['R'], M['C']; assert hi - lo + 1 == 2 * R * C, (name, hi - lo + 1, 2 * R * C)
    limb, mat = name.split('__')[:2]; g = V[lo:hi + 1].reshape(R, C, 2, 3); mid = g.mean(2); i, j = np.unravel_index(np.argmin(np.linalg.norm(mid - np.array(M['p']), axis=2)), (R, C))
    side = 0 if (g[i, j, 0] - g[i, j, 1]) @ np.array(M['d']) > 0 else 1; X = g[:, :, side] + np.array(CENT[limb]); U, W = np.array(M['U']), np.array(M['V'])
    fn = np.cross(X[min(i, R - 2), min(j, C - 2) + 1] - X[min(i, R - 2), min(j, C - 2)], X[min(i, R - 2) + 1, min(j, C - 2)] - X[min(i, R - 2), min(j, C - 2)]); mir = bool(fn @ (g[i, j, side] - g[i, j, 1 - side]) < 0)
    G.append(dict(name=name, limb=limb, mat=MN.index(mat), X=X, U=U, V=W, mir=mir))  # mir: the texture runs right to left so it is never mirrored


# ---- pack the rectangles of one atlas
def pack(sz, dens):
    sky = [(0, 0, RES)]; res = {}
    for k in sorted(range(len(sz)), key=lambda k: -min(sz[k])):
        w, h = (max(3, math.ceil(s * dens)) + 2 * PAD for s in sz[k]); best = None
        for rot in (0, 1):
            a, b = (h, w) if rot else (w, h)
            for q in range(len(sky)):
                x = sky[q][0]
                if x + a > RES: break
                y = 0; r = q
                while r < len(sky) and sky[r][0] < x + a: y = max(y, sky[r][1]); r += 1
                if y + b <= RES and (best is None or (y + b, x) < best[0]): best = ((y + b, x), x, y, a, b, rot)
        if best is None: return None
        _, x, y, a, b, rot = best; res[k] = (x, y, a, b, rot); new = []
        for sx, sy, sw in sky:
            if sx + sw <= x or sx >= x + a: new.append((sx, sy, sw)); continue
            if sx < x: new.append((sx, sy, x - sx))
            if sx + sw > x + a: new.append((x + a, sy, sx + sw - x - a))
        new.append((x, y + b, a)); sky = sorted(new)
    return res


def occlusion(P, N, far=.55, near=.10, nd=56, px=.012):
    """soft corner shadow: look at the limb from many sides and count from where each point is covered"""
    k = np.arange(nd) + .5; z = 1 - 2 * k / nd; t = k * 2.399963; D = np.stack([np.sqrt(1 - z * z) * np.cos(t), np.sqrt(1 - z * z) * np.sin(t), z], 1); wl = np.zeros(len(P)); al = np.zeros(len(P)); bs = np.zeros(len(P))
    for d in D:
        a = unit(np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (1, 0, 0))); b = np.cross(d, a); u, v, h = P @ a, P @ b, P @ d; iu = ((u - u.min()) / px).astype(int); iv = ((v - v.min()) / px).astype(int); W = iu.max() + 1; q = iv * W + iu
        buf = np.full((iv.max() + 1) * W, -99.); np.maximum.at(buf, q, h); c = N @ d; w = np.nonzero(c > .08)[0]; gap = buf[q[w]] - h[w] - .014 - px * 1.6 * np.sqrt(1 - c[w] ** 2) / c[w]
        wl[w] += c[w]; al[w] += c[w] * np.where(gap > 0, np.where(gap < far, 1., .35), 0); bs[w] += c[w] * ((gap > 0) & (gap < near))
    return 1 - al / np.maximum(wl, 1e-6), bs / np.maximum(wl, 1e-6)


srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 0, 1) ** (1 / 2.4) - .055)
for at in 'AB':
    L = [g for g in G if ATLAS[g['limb']] == at]; sz = [(g['U'][-1], g['V'][-1]) for g in L]; lo, hi = 40., 900.
    while hi - lo > 1.5:
        m = (lo + hi) / 2; lo, hi = (m, hi) if pack(sz, m) else (lo, m)
    R = pack(sz, lo); DEN = lo; print('ATLAS', at, len(L), 'pieces, px/stud at 1024:', round(DEN * 1024 / RES), 'T', round(time.time() - T0)); tiles = []
    for k, g in enumerate(L):
        x, y, a, b, rot = R[k]; w, h = (b, a) if rot else (a, b); U, W, X = g['U'], g['V'], g['X']; sc = ((w - 2 * PAD) / max(U[-1], 1e-6), (h - 2 * PAD) / max(W[-1], 1e-6)); g['rect'] = (x, y, a, b, rot, w, h, sc)
        u = np.clip((np.arange(w) + .5 - PAD) / sc[0], 0, U[-1]); v = np.clip((np.arange(h) + .5 - PAD) / sc[1], 0, W[-1]); u = U[-1] - u if g['mir'] else u
        def at_(co, K): j = np.clip(np.searchsorted(K, co, 'right') - 1, 0, len(K) - 2); return j, (co - K[j]) / np.maximum(K[j + 1] - K[j], 1e-9)
        j, fj = at_(u, U); i, fi = at_(v, W); fj, fi = fj[None, :, None], fi[:, None, None]; I, J = i[:, None], j[None]
        P = (X[I, J] * (1 - fj) + X[I, J + 1] * fj) * (1 - fi) + (X[I + 1, J] * (1 - fj) + X[I + 1, J + 1] * fj) * fi
        du = (X[I, J + 1] - X[I, J]) * (1 - fi) + (X[I + 1, J + 1] - X[I + 1, J]) * fi; dv = (X[I + 1, J] - X[I, J]) * (1 - fj) + (X[I + 1, J + 1] - X[I, J + 1]) * fj; du = -du if g['mir'] else du
        n = np.cross(du, dv); bad = np.linalg.norm(n, axis=2) < 1e-10; n[bad] = np.nan_to_num(unit(np.nanmean(np.where(bad[..., None], np.nan, n), axis=(0, 1)))) if not bad.all() else (0, 0, 1); n = unit(n)
        cl = np.linalg.norm(X[:, 0] - X[:, -1], axis=1).max() < .003; md = ('nearest', 'wrap' if cl else 'nearest')
        blur = lambda f, s: unit(np.stack([gaussian_filter(f[..., q], s, mode=md) for q in range(3)], 2)); nb = blur(n, max(1., .010 * DEN)); nc = blur(n, max(1.2, .016 * DEN)); tu, tv = unit(du), unit(dv)
        curv = (np.gradient(nc, axis=1) * tu).sum(2) * DEN + (np.gradient(nc, axis=0) * tv).sum(2) * DEN if min(w, h) > 2 else np.zeros((h, w))
        g['nb'], g['tu'], g['tv'], g['n0'], g['P'] = nb, tu, tv, n, P
        tiles.append(dict(P=P.reshape(-1, 3), nb=nb.reshape(-1, 3), cu=curv.ravel(), gu=np.broadcast_to(u[None], (h, w)).ravel(), gv=np.broadcast_to(v[:, None], (h, w)).ravel(), gm=np.full(w * h, U[-1]), gvm=np.full(w * h, W[-1]), mid=np.full(w * h, g['mat']), k=np.full(w * h, k)))
    A = {q: np.concatenate([t[q] for t in tiles]) for q in tiles[0]}; N = len(A['P']); ao = np.ones(N); near = np.zeros(N); limbs = np.array([g['limb'] for g in L])[A['k']]
    ends = np.concatenate([[0], np.cumsum([len(t['P']) for t in tiles])])
    for limb in dict.fromkeys(g['limb'] for g in L):  # one limb at a time, on every second texel
        ks = [k for k, g in enumerate(L) if g['limb'] == limb]; sub = []
        for k in ks: h, w = L[k]['P'].shape[:2]; sub.append((ends[k] + (np.arange(0, h, 2)[:, None] * w + np.arange(0, w, 2)[None])))
        q = np.concatenate([s.ravel() for s in sub]); a_, b_ = occlusion(A['P'][q], A['nb'][q]); o0 = 0
        for k, s in zip(ks, sub):
            h, w = L[k]['P'].shape[:2]; e = o0 + s.size
            for src, dst in ((a_, ao), (b_, near)): dst[ends[k]:ends[k + 1]] = gaussian_filter(np.repeat(np.repeat(src[o0:e].reshape(s.shape), 2, 0), 2, 1)[:h, :w], 2).ravel()
            o0 = e
    print('SHADED', at, 'T', round(time.time() - T0)); P = A['P']; mid = A['mid']; o = {q: np.zeros(N, np.float32) for q in ('h', 'black', 'ink', 'trim', 'rivet')}
    o.update(gu=A['gu'].astype(np.float32), gv=A['gv'].astype(np.float32), gmax=A['gm'].astype(np.float32), gvmax=A['gvm'].astype(np.float32)); step = paint15.step; o['cav'] = np.maximum(step(.10, .55, near), step(9, 40, -A['cu']) * .8).astype(np.float32); o['edge'] = (step(9, 38, A['cu']) * (1 - .7 * o['cav'])).astype(np.float32)
    for limb in dict.fromkeys(g['limb'] for g in L):
        w = np.nonzero(limbs == limb)[0]; sub = {q: v[w] for q, v in o.items()}; mm = mid[w]; sub['is'] = lambda nm, mm=mm: (mm == MN.index(nm)).astype(float)
        for d in S.details.get(limb, []): d(P[w], sub)
        for q in o: o[q][w] = sub[q]
    col, ro, mt, h = paint15.paint(P, mid, MN, o, ao, designs.COL[SET]); print('PAINTED', at, 'T', round(time.time() - T0))

    # ---- corner normals of the light mesh (40 degree smoothing), then the fine normals relative to them
    for limb in dict.fromkeys(g['limb'] for g in L):
        T = []; own = []
        for k, g in enumerate(L):
            if g['limb'] != limb: continue
            X = g['X']; r, c = X.shape[:2]; I, J = np.meshgrid(np.arange(r - 1), np.arange(c - 1), indexing='ij'); q = np.stack([I * c + J, I * c + J + 1, (I + 1) * c + J + 1, (I + 1) * c + J], -1).reshape(-1, 4); q = q[:, ::-1] if g['mir'] else q
            f = np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]); x = X.reshape(-1, 3); ar = np.linalg.norm(np.cross(x[f[:, 1]] - x[f[:, 0]], x[f[:, 2]] - x[f[:, 0]]), axis=1); g['tri'] = f[ar > 2e-6]; T.append(x[g['tri']]); own.append(np.full(len(g['tri']), k))
        T, own = np.concatenate(T), np.concatenate(own); fn = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); un = unit(fn); key = np.concatenate([np.round(T.reshape(-1, 3), 3), np.repeat(own, 3)[:, None]], 1); _, vid = np.unique(key, axis=0, return_inverse=True); vid = np.asarray(vid).reshape(-1); CN = np.zeros((len(T) * 3, 3))
        order = np.argsort(vid, kind='stable'); cut = np.nonzero(np.diff(vid[order]))[0] + 1
        for grp in np.split(order, cut): fi_ = grp // 3; ok = (un[fi_] @ un[fi_].T) > math.cos(math.radians(40)); CN[grp] = unit(ok @ fn[fi_])
        CN = CN.reshape(-1, 3, 3)
        for k, g in enumerate(L):
            if g['limb'] == limb: g['cn'] = CN[own == k]
    tex = {q: np.full((RES, RES, c), bg, np.float32) for q, c, bg in (('color', 3, .22), ('normal', 3, .5), ('roughness', 1, .7), ('metalness', 1, 0.))}; tex['normal'][..., 2] = 1; col = srgb(col)
    for k, g in enumerate(L):
        x, y, a, b, rot, w, hh, sc = g['rect']; s = slice(ends[k], ends[k + 1]); H = h[s].reshape(hh, w); X = g['X']; r, c = X.shape[:2]
        ns = np.zeros((r * c, 3)); np.add.at(ns, g['tri'].ravel(), g['cn'].reshape(-1, 3)); ns = unit(ns).reshape(r, c, 3)  # smooth normal of the light mesh, spread over the tile
        U, W = g['U'], g['V']; u = np.clip((np.arange(w) + .5 - PAD) / sc[0], 0, U[-1]); u = U[-1] - u if g['mir'] else u; v = np.clip((np.arange(hh) + .5 - PAD) / sc[1], 0, W[-1]); j, fj = at_(u, U); i, fi = at_(v, W); fj, fi = fj[None, :, None], fi[:, None, None]; I, J = i[:, None], j[None]
        n4 = [ns[I, J], ns[I, J + 1], ns[I + 1, J], ns[I + 1, J + 1]]; ns = unit((n4[0] * (1 - fj) + n4[1] * fj) * (1 - fi) + (n4[2] * (1 - fj) + n4[3] * fj) * fi)
        sharp = (ns * g['n0']).sum(2, keepdims=True) < .80; ns = np.where(sharp, g['n0'], ns); tu = unit(g['tu'] - ns * (g['tu'] * ns).sum(2, keepdims=True)); tv = np.cross(ns, tu); nb = g['nb']; nz = np.maximum((nb * ns).sum(2), .35); nx, ny = (nb * tu).sum(2) / nz, (nb * tv).sum(2) / nz
        stu = np.linalg.norm(g['tu'], axis=2); gx = np.gradient(H, axis=1) * DEN; gy = np.gradient(H, axis=0) * DEN; nx, ny = np.clip(nx, -1.2, 1.2) - gx, np.clip(ny, -1.2, 1.2) - gy
        til = dict(color=col[s].reshape(hh, w, 3), roughness=ro[s].reshape(hh, w, 1), metalness=mt[s].reshape(hh, w, 1))
        if rot: nx, ny = -ny, nx
        nn = np.stack([nx, ny, np.ones_like(nx)], 2); nn /= np.linalg.norm(nn, axis=2, keepdims=True); til['normal'] = nn * .5 + .5
        for q, t in til.items(): tex[q][y:y + b, x:x + a] = np.rot90(t, -1) if rot else t  # rows run upwards: (u, v) -> (-v, u)
        P2 = np.stack([U[np.arange(c)][None].repeat(r, 0), W[:, None].repeat(c, 1)], 2).reshape(-1, 2); P2[:, 0] = U[-1] - P2[:, 0] if g['mir'] else P2[:, 0]; P2 = P2 * sc + PAD; P2 = np.stack([w * 0 + a - P2[:, 1], P2[:, 0]], 1) if rot else P2; g['uv'] = (P2 + (x, y)) / RES
    for q, t in tex.items():
        t = t.reshape(RES // 2, 2, RES // 2, 2, -1).mean((1, 3))
        if q == 'normal': v_ = t * 2 - 1; t = v_ / np.linalg.norm(v_, axis=2, keepdims=True) * .5 + .5
        im = (np.clip(t[::-1], 0, 1) * 255 + .5).astype(np.uint8); Image.fromarray(im if im.shape[2] == 3 else im[..., 0]).save(f'{OUT}/{SET}_{at}_{q}.png')
    print('SAVED', at, 'T', round(time.time() - T0))

# ---- fit to the standard blocky R15 body and pack for Studio (Roblox axes: x, z, -y)
blob = bytearray(); index = []
for limb in CENT:
    L = [g for g in G if g['limb'] == limb]
    if not L: continue
    P = np.concatenate([g['X'].reshape(-1, 3)[g['tri']].reshape(-1, 3) for g in L]); N = np.concatenate([g['cn'].reshape(-1, 3) for g in L]); uv = np.concatenate([g['uv'][g['tri']].reshape(-1, 2) for g in L])
    P = (kit15.fit(limb, P) - np.array(BODY[limb]))[:, [0, 2, 1]] * (1, 1, -1); N = N[:, [0, 2, 1]] * (1, 1, -1); lo, hi = P.min(0), P.max(0)
    key = np.concatenate([np.round((P - lo) / np.maximum(hi - lo, 1e-9) * 65535), np.round(N * 60), np.round(np.stack([uv[:, 0], 1 - uv[:, 1]], 1) * 65535)], 1).astype(int); uq, inv = np.unique(key, axis=0, return_inverse=True); fc = np.asarray(inv).reshape(-1, 3); assert len(uq) < 65536
    index.append([limb, ATLAS[limb], len(uq), len(fc), [round(float(x), 5) for x in lo], [round(float(x), 5) for x in hi], len(blob)]); blob += uq[:, :3].astype('<u2').tobytes() + np.clip(uq[:, 6:8], 0, 65535).astype('<u2').tobytes() + uq[:, 3:6].astype('i1').tobytes() + fc.astype('<u2').tobytes()
    if len(blob) % 2: blob += b'\0'
open(f'{OUT}/{SET}.txt', 'wb').write(base64.b64encode(bytes(blob))); json.dump(index, open(f'{OUT}/{SET}.idx.json', 'w')); print('PACK', len(blob), 'bytes; triangles per suit', sum(i[3] * (2 if i[0].startswith('Right') else 1) for i in index), [i[:4] for i in index]); print('DONE', SET, round(time.time() - T0), 's')
