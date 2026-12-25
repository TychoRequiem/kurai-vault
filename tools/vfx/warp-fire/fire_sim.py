"""Small 3D fire simulation on the graphics card (NVIDIA Warp), rendered to picture strips.
  venv\\Scripts\\python.exe fire_sim.py burst out.png            burst as 4x4 strip, 1024 px, real alpha
  venv\\Scripts\\python.exe fire_sim.py tail  out.png            torn tail, 4x4 looping strip, head at the top
Options: --seed 3 --cool 1.0 --swirl 1.0 --size 256 --grid 1.0 --frames-dir DIR
Uses about 300 MB of video memory. Colours are the ones measured in the Fireball target."""
import argparse, os, time
import numpy as np
import warp as wp
from PIL import Image

os.environ.setdefault("WARP_CACHE_PATH", os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache"))
wp.config.quiet = True
wp.init()
V = wp.vec3


@wp.func
def at(f: wp.array3d(dtype=wp.vec3), i: int, j: int, k: int):
    return f[wp.clamp(i, 0, f.shape[0] - 1), wp.clamp(j, 0, f.shape[1] - 1), wp.clamp(k, 0, f.shape[2] - 1)]


@wp.func
def samp(f: wp.array3d(dtype=wp.vec3), p: wp.vec3):
    i = int(wp.floor(p[0])); j = int(wp.floor(p[1])); k = int(wp.floor(p[2]))
    a = p[0] - float(i); b = p[1] - float(j); c = p[2] - float(k)
    x00 = at(f, i, j, k) * (1.0 - a) + at(f, i + 1, j, k) * a
    x10 = at(f, i, j + 1, k) * (1.0 - a) + at(f, i + 1, j + 1, k) * a
    x01 = at(f, i, j, k + 1) * (1.0 - a) + at(f, i + 1, j, k + 1) * a
    x11 = at(f, i, j + 1, k + 1) * (1.0 - a) + at(f, i + 1, j + 1, k + 1) * a
    return (x00 * (1.0 - b) + x10 * b) * (1.0 - c) + (x01 * (1.0 - b) + x11 * b) * c


@wp.func
def back(u: wp.array3d(dtype=wp.vec3), p: wp.vec3, dt: float):
    m = p - samp(u, p) * (0.5 * dt)
    return p - samp(u, m) * dt


@wp.kernel
def advect(u: wp.array3d(dtype=wp.vec3), f: wp.array3d(dtype=wp.vec3), out: wp.array3d(dtype=wp.vec3), dt: float):
    i, j, k = wp.tid()
    out[i, j, k] = samp(f, back(u, wp.vec3(float(i), float(j), float(k)), dt))


@wp.kernel
def correct(u: wp.array3d(dtype=wp.vec3), f: wp.array3d(dtype=wp.vec3), fw: wp.array3d(dtype=wp.vec3),
            bk: wp.array3d(dtype=wp.vec3), out: wp.array3d(dtype=wp.vec3), dt: float):
    i, j, k = wp.tid()
    p = back(u, wp.vec3(float(i), float(j), float(k)), dt)
    a = int(wp.floor(p[0])); b = int(wp.floor(p[1])); c = int(wp.floor(p[2]))
    lo = at(f, a, b, c); hi = lo
    for n in range(1, 8):
        s = at(f, a + (n & 1), b + ((n >> 1) & 1), c + ((n >> 2) & 1))
        lo = wp.min(lo, s); hi = wp.max(hi, s)
    r = fw[i, j, k] + (f[i, j, k] - bk[i, j, k]) * 0.5
    out[i, j, k] = wp.max(lo, wp.min(hi, r))


@wp.kernel
def curl(u: wp.array3d(dtype=wp.vec3), w: wp.array3d(dtype=wp.vec3)):
    i, j, k = wp.tid()
    dx = (at(u, i + 1, j, k) - at(u, i - 1, j, k)) * 0.5
    dy = (at(u, i, j + 1, k) - at(u, i, j - 1, k)) * 0.5
    dz = (at(u, i, j, k + 1) - at(u, i, j, k - 1)) * 0.5
    w[i, j, k] = wp.vec3(dy[2] - dz[1], dz[0] - dx[2], dx[1] - dy[0])


@wp.kernel
def forces(u: wp.array3d(dtype=wp.vec3), q: wp.array3d(dtype=wp.vec3), w: wp.array3d(dtype=wp.vec3),
           out: wp.array3d(dtype=wp.vec3), dt: float, buoy: wp.vec3, eps: float, turb: float, t: float, seed: int,
           wind: wp.vec3, pull: float):
    i, j, k = wp.tid()
    g = wp.vec3(wp.length(at(w, i + 1, j, k)) - wp.length(at(w, i - 1, j, k)),
                wp.length(at(w, i, j + 1, k)) - wp.length(at(w, i, j - 1, k)),
                wp.length(at(w, i, j, k + 1)) - wp.length(at(w, i, j, k - 1)))
    n = g / (wp.length(g) + 1.0e-5)
    h = q[i, j, k][0]
    v = u[i, j, k] + wp.cross(n, w[i, j, k]) * (eps * dt) + buoy * (h * dt)
    s = wp.rand_init(seed)
    c = wp.curlnoise(s, wp.vec4(float(i) * 0.075, float(j) * 0.075, float(k) * 0.075, t * 0.05))
    v = v + c * (turb * wp.min(h, 1.0) * dt)
    out[i, j, k] = v + (wind - v) * (pull * dt)


@wp.kernel
def burn(q: wp.array3d(dtype=wp.vec3), div: wp.array3d(dtype=float), dt: float, rate: float, cool: float, puff: float):
    i, j, k = wp.tid()
    c = q[i, j, k]
    b = wp.min(c[1], rate * dt)
    h = wp.max(c[0] + b * 1.6 - dt * cool * (0.012 + 0.030 * c[0] * c[0]), 0.0)
    q[i, j, k] = wp.vec3(wp.min(h, 1.6), c[1] - b, c[2] * 0.985 + b)
    div[i, j, k] = -puff * b


@wp.kernel
def soften(q: wp.array3d(dtype=wp.vec3), out: wp.array3d(dtype=wp.vec3), k0: float):
    i, j, k = wp.tid()
    m = (at(q, i + 1, j, k) + at(q, i - 1, j, k) + at(q, i, j + 1, k) + at(q, i, j - 1, k) + at(q, i, j, k + 1) + at(q, i, j, k - 1)) / 6.0
    out[i, j, k] = q[i, j, k] * (1.0 - k0) + m * k0


@wp.kernel
def add_div(u: wp.array3d(dtype=wp.vec3), div: wp.array3d(dtype=float)):
    i, j, k = wp.tid()
    div[i, j, k] = div[i, j, k] + 0.5 * (at(u, i + 1, j, k)[0] - at(u, i - 1, j, k)[0]
        + at(u, i, j + 1, k)[1] - at(u, i, j - 1, k)[1] + at(u, i, j, k + 1)[2] - at(u, i, j, k - 1)[2])


@wp.func
def pa(p: wp.array3d(dtype=float), i: int, j: int, k: int):
    if i < 0 or j < 0 or k < 0 or i >= p.shape[0] or j >= p.shape[1] or k >= p.shape[2]:
        return 0.0
    return p[i, j, k]


@wp.kernel
def jacobi(p: wp.array3d(dtype=float), div: wp.array3d(dtype=float), out: wp.array3d(dtype=float)):
    i, j, k = wp.tid()
    out[i, j, k] = (pa(p, i + 1, j, k) + pa(p, i - 1, j, k) + pa(p, i, j + 1, k) + pa(p, i, j - 1, k)
                    + pa(p, i, j, k + 1) + pa(p, i, j, k - 1) - div[i, j, k]) / 6.0


@wp.kernel
def project(u: wp.array3d(dtype=wp.vec3), p: wp.array3d(dtype=float)):
    i, j, k = wp.tid()
    u[i, j, k] = u[i, j, k] - 0.5 * wp.vec3(pa(p, i + 1, j, k) - pa(p, i - 1, j, k),
        pa(p, i, j + 1, k) - pa(p, i, j - 1, k), pa(p, i, j, k + 1) - pa(p, i, j, k - 1))


@wp.kernel
def source(u: wp.array3d(dtype=wp.vec3), q: wp.array3d(dtype=wp.vec3), c: wp.vec3, r: float, t: float, seed: int,
           heat: float, fuel: float, out_speed: float, lump: float):
    i, j, k = wp.tid()
    d = wp.vec3(float(i), float(j), float(k)) - c
    l = wp.length(d)
    s = wp.rand_init(seed)
    n = d / (l + 1.0e-4)
    a = wp.noise(s, wp.vec4(n[0] * 1.7, n[1] * 1.7, n[2] * 1.7, t)) + 0.5 * wp.noise(s, wp.vec4(n[0] * 4.0, n[1] * 4.0, n[2] * 4.0, t * 1.7 + 9.0))
    rr = r * (1.0 + lump * a)
    if l < rr:
        m = wp.noise(s, wp.vec4(d[0] * 0.11, d[1] * 0.11, d[2] * 0.11, t * 1.3 + 40.0))
        e = wp.clamp((rr - l) / (0.25 * r), 0.0, 1.0)
        cur = q[i, j, k]
        q[i, j, k] = wp.vec3(wp.max(cur[0], heat * e * (0.8 + 0.5 * m)), wp.max(cur[1], fuel * e * wp.max(0.2, 0.7 + 1.3 * m)), cur[2])
        u[i, j, k] = u[i, j, k] + n * (out_speed * (0.6 + 1.6 * wp.max(a, -0.3)) * (l / rr))


@wp.func
def ramp(h: float):
    # deep red > red-orange > orange > yellow > pale yellow, sRGB values from the target
    a = wp.vec3(0.30, 0.06, 0.05); b = wp.vec3(0.80, 0.22, 0.10); c = wp.vec3(0.97, 0.50, 0.14)
    d = wp.vec3(1.0, 0.76, 0.32); e = wp.vec3(1.0, 0.93, 0.62)
    if h < 0.22:
        return a + (b - a) * (h / 0.22)
    if h < 0.48:
        return b + (c - b) * ((h - 0.22) / 0.26)
    if h < 0.8:
        return c + (d - c) * ((h - 0.48) / 0.32)
    return d + (e - d) * wp.min((h - 0.8) / 0.35, 1.0)


@wp.kernel
def render(q: wp.array3d(dtype=wp.vec3), img: wp.array2d(dtype=wp.vec4), scale: float, off: wp.vec2, dens: float):
    y, x = wp.tid()
    px = off[0] + (float(x) + 0.5) * scale
    pz = off[1] - (float(y) + 0.5) * scale
    col = wp.vec3(0.0, 0.0, 0.0); tr = float(1.0)
    for s in range(q.shape[1] * 2):
        h = samp(q, wp.vec3(px, float(s) * 0.5, pz))[0]
        if h > 0.03 and tr > 0.01:
            a = 1.0 - wp.exp(-dens * 0.5 * wp.smoothstep(0.03, 0.5, h))
            col = col + ramp(h) * (a * tr)
            tr = tr * (1.0 - a)
    if px < 0.0 or pz < 0.0 or px > float(q.shape[0] - 1) or pz > float(q.shape[2] - 1):
        tr = 1.0; col = wp.vec3(0.0, 0.0, 0.0)
    img[y, x] = wp.vec4(col[0], col[1], col[2], 1.0 - tr)


class Sim:
    def __init__(s, shape):
        z = lambda d=wp.vec3: wp.zeros(shape, dtype=d)
        s.n = shape
        s.u, s.u2, s.a, s.b, s.w, s.q, s.q2 = [z() for _ in range(7)]
        s.p, s.p2, s.div = z(float), z(float), z(float)

    def adv(s, f, dst, vel, dt):
        wp.launch(advect, s.n, [vel, f, s.a, dt]); wp.launch(advect, s.n, [vel, s.a, s.b, -dt])
        wp.launch(correct, s.n, [vel, f, s.a, s.b, dst, dt])

    def step(s, dt, t, a, buoy, eps, turb, wind, pull, rate, cool, puff, iters=40, soft=0.10):
        s.adv(s.q, s.q2, s.u, dt); s.adv(s.u, s.u2, s.u, dt)
        wp.launch(soften, s.n, [s.q2, s.q, soft])
        wp.launch(curl, s.n, [s.u2, s.w])
        wp.launch(forces, s.n, [s.u2, s.q, s.w, s.u, dt, V(*buoy), eps, turb, t, a.seed + 5, V(*wind), pull])
        wp.launch(burn, s.n, [s.q, s.div, dt, rate, cool, puff])
        wp.launch(add_div, s.n, [s.u, s.div])
        for _ in range(iters // 2):
            wp.launch(jacobi, s.n, [s.p, s.div, s.p2]); wp.launch(jacobi, s.n, [s.p2, s.div, s.p])
        wp.launch(project, s.n, [s.u, s.p])

    def picture(s, w, h, scale, off, dens):
        ss = 2
        im = wp.zeros((h * ss, w * ss), dtype=wp.vec4)
        wp.launch(render, im.shape, [s.q, im, scale / ss, wp.vec2(*off), dens])
        r = im.numpy()
        return r.reshape(h, ss, w, ss, 4).mean((1, 3))


def rim(f, px, strength):
    """soft red glow round the fire: blurred alpha in the rim colour, laid behind it"""
    a = f[..., 3]; r = max(1, int(px)); k = np.exp(-0.5 * (np.arange(-3 * r, 3 * r + 1) / r) ** 2); k /= k.sum()
    b = np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 1, np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 0, a))
    b = np.clip(b * strength, 0, 1) * (1 - a)
    return np.concatenate([f[..., :3] + b[..., None] * np.array([0.78, 0.17, 0.08]), (a + b)[..., None]], -1).astype(np.float32)


def save_sheet(frames, path, cols, pad_rgb=(0.80, 0.22, 0.10)):
    """premultiplied frames -> straight alpha sheet; empty pixels carry the rim colour outward"""
    h, w = frames[0].shape[:2]; m = max(4, w // 32)             # every cell fades out before its edge
    ex = np.clip(np.minimum(np.arange(w), np.arange(w)[::-1]) / m, 0, 1); ey = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / m, 0, 1)
    frames = [f * (ey[:, None] * ex[None])[..., None].astype(np.float32) for f in frames]
    rows = (len(frames) + cols - 1) // cols
    out = np.zeros((rows * h, cols * w, 4), np.float32)
    for n, f in enumerate(frames):
        r, c = divmod(n, cols); a = f[..., 3:4]
        rgb = np.where(a > 0.02, f[..., :3] / np.maximum(a, 1e-4), np.array(pad_rgb, np.float32))
        out[r * h:(r + 1) * h, c * w:(c + 1) * w] = np.concatenate([rgb, a], -1)
    Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8), "RGBA").save(path)


def burst(a):
    """a body of fire that swells, is pulled up into tongues and tears apart"""
    g = a.grid; S = Sim((int(128 * g), int(112 * g), int(168 * g)))
    c = (64 * g, 56 * g, 62 * g); up = (0, 0, 1.15 * g); fr = []
    S.u.fill_(V(*up)); t = 0.0
    for n in range(16):
        for sub in range(3):
            if n < 6:
                r = (17 + 15 * min(1.0, (t + 2) / 9.0)) * g * (1.0 if n < 4 else 0.8)
                wp.launch(source, S.n, [S.u, S.q, V(*c), r, t * 0.06, a.seed, 1.05 - 0.05 * n, 0.45, 0.20 * g, 0.38])
            S.step(1.0, t, a, (0, 0, 0.02 * g), 0.40 * a.swirl, 0.95 * g * a.swirl, up, 0.05, 0.05, a.cool * 1.45, 0.6)
            t += 1.0
        fr.append(rim(S.picture(a.size, a.size, 152 * g / a.size, (-12 * g, 163 * g), 0.065 / g), a.size / 70, 0.7))
    return fr

def tail(a):
    g = a.grid; S = Sim((int(80 * g), int(64 * g), int(200 * g)))
    c = (40 * g, 32 * g, 172 * g); W = (0, 0, -2.6 * g); fr = []
    S.u.fill_(V(*W)); t = 0.0
    N = 16; warm = 26
    for n in range(warm + N + N // 2):
        for sub in range(3):
            wp.launch(source, S.n, [S.u, S.q, V(*c), 15 * g, t * 0.05, a.seed, 1.15, 0.5, 0.12 * g, 0.35])
            S.step(1.0, t, a, (0.012 * g, 0, 0), 0.34 * a.swirl, 0.42 * g * a.swirl, W, 0.05, 0.05, a.cool * 1.05, 0.7)
            t += 1.0
        if n >= warm:
            fr.append(rim(S.picture(a.size // 2, a.size, 200 * g / a.size, (-10 * g, 199 * g), 0.18 / g), a.size / 90, 0.5))
    k = N // 2                                  # last half-loop fades into the start, so the strip loops
    for i in range(k):
        x = (i + 1) / (k + 1); fr[i] = fr[N + i] * (1 - x) + fr[i] * x
    return fr[:N]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=["burst", "tail"]); ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=3); ap.add_argument("--cool", type=float, default=1.0)
    ap.add_argument("--swirl", type=float, default=1.0); ap.add_argument("--size", type=int, default=256)
    ap.add_argument("--grid", type=float, default=1.0)
    a = ap.parse_args(); t0 = time.time()
    fr = (burst if a.mode == "burst" else tail)(a)
    save_sheet(fr, a.out, 4 if a.mode == "burst" else 8)
    print(a.mode, len(fr), "frames", round(time.time() - t0, 1), "s", wp.get_device())
