"""Fireball v10 tail: free fire simulation, heat drawn in the reference's own colours. Writes raw light (premultiplied, before tone) as .npy;
jutsufx/ink/v10/tail_sheet.py turns it into the sheet. Run: venv\\Scripts\\python.exe tail_v10.py out.npy [--seed 7 --cool 1 --swirl 1 --gap 1 --wave .35]
Units: 1 u = the reference's unit, the ball is 3.5 u wide. Flight runs up the picture, ball's middle at 0, picture from +1.6 to -7.2 u."""
import argparse, time
import numpy as np
import warp as wp
import fire_sim as F
from fire_sim import V, samp

R = 16.0                     # cells per unit
SIZE = (8.0, 6.0, 11.0)      # units
BALL = 9.0                   # height of the ball's middle in the box


@wp.kernel
def source(u: wp.array3d(dtype=wp.vec3), q: wp.array3d(dtype=wp.vec3), c: wp.vec3, r: float, t: float, seed: int, gap: float, spin: float, cell: float):
    i, j, k = wp.tid()
    d = wp.vec3(float(i), float(j), float(k)) - c
    l = wp.length(d)
    s = wp.rand_init(seed)
    if l < r * 1.25:
        n = d / (l + 1.0e-4)
        a = wp.noise(s, wp.vec4(n[0] * 1.9, n[1] * 1.9, n[2] * 1.2, t))
        rr = r * (1.0 + 0.45 * a)
        if l < rr:
            p = d / cell
            m = wp.noise(s, wp.vec4(p[0] * 1.5, p[1] * 1.5, p[2] * 0.5, t * 1.6 + 40.0)) + 0.5 * wp.noise(s, wp.vec4(p[0] * 3.4, p[1] * 3.4, p[2] * 0.9, t * 2.2 + 7.0))
            e = wp.clamp((rr - l) / (0.3 * r), 0.0, 1.0)
            h = wp.clamp(0.95 + gap * 1.5 * m, 0.0, 1.5) * e
            cur = q[i, j, k]
            q[i, j, k] = wp.vec3(wp.max(cur[0] * 0.8, h), wp.max(cur[1] * 0.8, 0.35 * h), cur[2])
            u[i, j, k] = u[i, j, k] + wp.vec3(-d[1], d[0], 0.0) * (spin / r) + n * (0.10 * cell / 16.0)


@wp.func
def temp(f: float):
    a = wp.lerp(wp.vec3(.015, .002, .001), wp.vec3(.58, .018, .0007), wp.smoothstep(0.0, .32, f))
    a = wp.lerp(a, wp.vec3(2.2, .29, .003), wp.smoothstep(.32, .68, f))
    a = wp.lerp(a, wp.vec3(4.5, 1.16, .20), wp.smoothstep(.63, .93, f))
    return wp.lerp(a, wp.vec3(5., 3.45, 1.62), wp.smoothstep(1., 1.5, f))


@wp.kernel
def draw(q: wp.array3d(dtype=wp.vec3), img: wp.array2d(dtype=wp.vec4), step: float, off: wp.vec2, gain: float, dens: float, cell: float):
    y, x = wp.tid()
    px = off[0] + (float(x) + 0.5) * step
    pz = off[1] - (float(y) + 0.5) * step
    col = wp.vec3(0.0, 0.0, 0.0); tr = float(1.0)
    for s in range(q.shape[1] * 2):
        h = samp(q, wp.vec3(px, float(s) * 0.5, pz))[0]
        heat = wp.max(h - 0.05, 0.0) * gain
        if heat > 0.004 and tr > 0.01:
            a = 1.0 - wp.exp(-heat * dens * 0.5 / cell)
            col = col + temp(heat) * (wp.min(1.0, heat * 4.0) * a * tr)
            tr = tr * (1.0 - a)
    if px < 0.0 or pz < 0.0 or px > float(q.shape[0] - 1) or pz > float(q.shape[2] - 1):
        tr = 1.0; col = wp.vec3(0.0, 0.0, 0.0)
    img[y, x] = wp.vec4(col[0], col[1], col[2], 1.0 - tr)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("out")
    for k, v in dict(cool=1.0, swirl=1.0, gap=1.0, wave=.35, gain=1.15, dens=4.8, wind=.25, spin=.5, soft=.05).items():
        ap.add_argument("--" + k, type=float, default=v)
    ap.add_argument("--seed", type=int, default=7); a = ap.parse_args(); t0 = time.time()
    n = tuple(int(x * R) for x in SIZE); S = F.Sim(n); W = (0.0, 0.0, -a.wind * R); S.u.fill_(V(*W))
    N, SUB, PX, WIDE = 16, 2, 256, 8.8; LOOP = N * SUB; fr = []; t = 0
    for f in range(30 + N + N // 2):
        for _ in range(SUB):
            w = 2 * np.pi * t / LOOP
            c = V((SIZE[0] / 2 + a.wave * np.sin(w)) * R, (SIZE[1] / 2 + a.wave * np.cos(w)) * R, BALL * R)
            wp.launch(source, n, [S.u, S.q, c, 1.3 * R, t * .07, a.seed, a.gap, a.spin, R])
            S.step(1.0, float(t), a, (0.010 * R / 16, 0, 0), .30 * a.swirl, .45 * a.swirl, W, .06, .05, a.cool, .5, soft=a.soft)
            t += 1
        if f >= 30:
            ss = 2; im = wp.zeros((PX * ss, PX * ss), dtype=wp.vec4)
            wp.launch(draw, im.shape, [S.q, im, WIDE * R / (PX * ss), wp.vec2((SIZE[0] - WIDE) / 2 * R, (BALL + 1.6) * R), a.gain, a.dens, R])
            fr.append(im.numpy().reshape(PX, ss, PX, ss, 4).mean((1, 3)))
    k = N // 2
    for i in range(k):
        x = (i + 1) / (k + 1); fr[i] = fr[N + i] * (1 - x) + fr[i] * x
    np.save(a.out, np.array(fr[:N], 'f4')); print("done", round(time.time() - t0, 1), "s")
