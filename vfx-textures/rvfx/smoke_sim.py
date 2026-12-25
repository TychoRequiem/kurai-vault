"""KuraiRVfx 2026-12-23: burst of smoke, small 3D fluid simulation, 4x4 sheet of 16 frames (1024 px), greyscale + alpha, lit from above.
python smoke_sim.py burst|wisp [quick]"""
import os, sys, numpy as np
from scipy import fft, ndimage as nd
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); kind = sys.argv[1]; quick = 'quick' in sys.argv
N = 72 if quick else 112; UP = 2; T = 256; rng = np.random.default_rng(11 if kind == 'burst' else 5); f4 = np.float32
g = (np.arange(N, dtype=f4) + .5) / N - .5
Z, Y, X = np.meshgrid(g, g, g, indexing='ij')                      # Z is up
IDX = np.stack(np.meshgrid(*[np.arange(N, dtype=f4)] * 3, indexing='ij'))
k = fft.fftfreq(N).astype(f4) * 2 * np.pi; kr = fft.rfftfreq(N).astype(f4) * 2 * np.pi
KZ, KY, KX = np.meshgrid(k, k, kr, indexing='ij'); K2 = KZ**2 + KY**2 + KX**2; K2[0, 0, 0] = 1
rf = lambda a: fft.rfftn(a, workers=4); ir = lambda a: fft.irfftn(a, s=(N, N, N), workers=4).astype(f4)
def noise(scale, seed):
    r = np.random.default_rng(seed); s = int(scale); a = r.random((s, s, s)).astype(f4)
    return nd.zoom(np.pad(a, 1, mode='wrap'), (N / s), order=3, mode='wrap', grid_mode=True)[:N + 0, :N, :N] if False else nd.map_coordinates(a, IDX * s / N, order=3, mode='grid-wrap').astype(f4)
def project(u, target=None):
    U = [rf(c) for c in u]; d = 1j * (KZ * U[0] + KY * U[1] + KX * U[2])
    if target is not None: d = d - rf(target)
    p = -d / K2; p[0, 0, 0] = 0
    return np.stack([ir(U[0] - 1j * KZ * p), ir(U[1] - 1j * KY * p), ir(U[2] - 1j * KX * p)])
def adv(a, u, dt): return nd.map_coordinates(a, IDX - u * dt, order=1, mode='nearest').astype(f4)
burst = kind == 'burst'
r = np.sqrt(X**2 + Y**2 + (Z + (.1 if burst else .28))**2)
lump = noise(7, 1) * .6 + noise(13, 2) * .4
u = np.stack([(noise(11, 10 + i) - .5) + .6 * (noise(20, 20 + i) - .5) for i in range(3)]) * (7 if burst else 5); u = project(u * np.exp(-(r / .3)**2))
rho = np.clip((.13 if burst else .075) - r + (lump - .5) * .12, 0, .04) / .04; rho = rho.astype(f4)
tex = IDX.copy() ; frames = []; steps = 64
want = np.unique(np.round(np.linspace(0, 1, 16)**1.25 * (steps - 1)).astype(int)) if burst else np.round(np.linspace(4, steps - 1, 16)).astype(int)
want = list(want); assert len(want) == 16, want
det = [nd.map_coordinates(np.random.default_rng(50 + i).random((s, s, s)).astype(f4), IDX * s / N, order=1, mode='grid-wrap') for i, s in enumerate((18, 34, 56))]
det = sum(w * (1 - np.abs(2 * d - 1)) for w, d in zip((.5, .3, .2), det))
def render(rho, fade):
    n = nd.map_coordinates(det, tex, order=1, mode='grid-wrap') - .5; d = np.clip(np.minimum(rho, 1.2) + n * 1.5 - .12, 0, 1.4) * np.clip(rho * 4, 0, 1)
    d = np.clip(d - fade * (.85 if burst else .22), 0, None); d = nd.zoom(d, UP, order=1); s = 1. / (N * UP)
    dens = d * (34 if burst else 15)
    shade = np.exp(-np.cumsum(dens[::-1], 0)[::-1] * s * 1.5)                       # light from above
    side = np.exp(-np.cumsum(dens, 1) * s * 1.1)                                    # a little from the viewer's side
    a = 1 - np.exp(-dens * s * 1.7); tr = np.cumprod(1 - a, 1); w = a * np.concatenate([np.ones_like(tr[:, :1]), tr[:, :-1]], 1)
    al = w.sum(1); col = (w * (.17 + .73 * shade + .18 * side)).sum(1) / np.maximum(al, 1e-4)
    im = np.stack([col, al])[:, ::-1]
    if not burst: M = im.shape[1]; c0 = int(M * .17); im = im[:, int(M * .24):int(M * .24) + M - 2 * c0, c0:M - c0]
    return np.stack([np.asarray(Image.fromarray(c.astype(f4)).resize((T, T), Image.LANCZOS)) for c in im])
for s in range(steps):
    if s in want:
        q = len(frames) / 15; frames.append(render(rho, max(0, q - .35) / .65)); print(s, round(float(frames[-1][1].max()), 2), flush=True)
    t = s / steps
    tgt = np.exp(-(r / .12)**2) * (1.35 * np.exp(-s / 5.) if burst else 0) * 1.0
    if s < (3 if burst else 30): rho = np.maximum(rho, (r < (.12 if burst else .05 * (1 - s / 40))).astype(f4) * lump * 1.5)
    u[0] += rho * (.03 if burst else .10)
    w = [np.gradient(u[2], axis=1) - np.gradient(u[1], axis=2), np.gradient(u[0], axis=2) - np.gradient(u[2], axis=0), np.gradient(u[1], axis=0) - np.gradient(u[0], axis=1)]
    m = np.sqrt(w[0]**2 + w[1]**2 + w[2]**2); n = np.stack(np.gradient(m)); n /= np.sqrt((n**2).sum(0)) + 1e-5; e = .32 if burst else .4
    u += e * np.stack([n[1] * w[2] - n[2] * w[1], n[2] * w[0] - n[0] * w[2], n[0] * w[1] - n[1] * w[0]]).astype(f4)
    u = project(u, tgt); u *= .965 if burst else .985
    lim = np.clip(1 - (np.maximum(np.maximum(abs(X), abs(Y)), abs(Z)) - .36) / .12, 0, 1); u *= lim
    sp = N / 112
    rho = adv(rho, u, sp) * (.992 if burst else .996); tex = np.stack([adv(c, u, sp) for c in tex]); u = np.stack([adv(c, u, sp) for c in u])
S = Image.new('RGBA', (4 * T, 4 * T)); e = np.clip((1 - np.maximum(*np.meshgrid(*[abs(np.linspace(-1, 1, T))] * 2))) / .12, 0, 1)
hi = np.percentile(frames[4][0][frames[4][1] > .4], 97)
for i, (c, a) in enumerate(frames):
    im = np.zeros((T, T, 4)); v = np.clip(c / hi, 0, 1); im[..., :3] = v[..., None]; im[..., 3] = np.clip(a * 1.05, 0, 1) * e * (1 - .55 * max(0, i / 15 - .5) / .5) * 1
    S.paste(Image.fromarray((im * 255 + rng.random(im.shape) * .9).clip(0, 255).astype(np.uint8)), ((i % 4) * T, (i // 4) * T))
S.save(os.path.join(OUT, f'smoke_{kind}.png'))
P = Image.new('RGB', S.size, (58, 62, 60)); P.paste(S, (0, 0), S); P.save(os.path.join(OUT, f'_chk_{kind}.jpg'), quality=85); print('done')
