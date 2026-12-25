"""Cel-shaded greyscale VFX flipbooks, v2.  blender -b --factory-startup --python render_v2.py [-- name ...]
Shapes = numpy distance fields; the Blender material does warp, noise/voronoi erosion,
CONSTANT ColorRamp bands and the dark outline. One render per sheet (EEVEE, ortho, transparent)."""
import sys
from pathlib import Path
import bpy
import numpy as np
from numpy import sin, cos, hypot, pi
out = Path(__file__).resolve().parents[1] / 'v2'
out.mkdir(exist_ok=True)
tau = 2 * pi
N = 512
_v = (np.arange(N) + .5) / (N / 2) - 1
x, y = np.meshgrid(_v, _v)
r = hypot(x, y)
a = np.arctan2(y, x)
def sat(z): return np.clip(z, 0, 1)
def ss(z):
    z = sat(z)
    return z * z * (3 - 2 * z)
def smax(p, q, k):
    h = sat(.5 + .5 * (p - q) / k)
    return q + (p - q) * h + k * h * (1 - h)
def rot(px, py, t): return px * cos(t) + py * sin(t), -px * sin(t) + py * cos(t)
def seg(px, py, ax, ay, bx, by, ta, tb):
    dx, dy = bx - ax, by - ay
    t = np.clip(((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    return ta + (tb - ta) * t - hypot(px - ax - dx * t, py - ay - dy * t)
def wedge(px, py, ax, ay, bx, by, ta, tb):
    dx, dy = bx - ax, by - ay
    ln = hypot(dx, dy); ux, uy = dx / ln, dy / ln
    s = (px - ax) * ux + (py - ay) * uy
    c = np.abs((px - ax) * uy - (py - ay) * ux)
    return np.minimum(ta + (tb - ta) * np.clip(s / ln, 0, 1) - c, np.minimum(s + ta * .7, ln - s + tb * .7))
def er(f, start, top=.95): return -.15 + top * sat((f - start) / (1 - start)) ** 1.2
def dia(px, py, cx, cy, sx, sy, ang):
    u, v = rot(px - cx, py - cy, ang)
    return (1 - (np.abs(u) / sx + np.abs(v) / sy)) * min(sx, sy) * .7
def lune(u, v, Lh, s1, s2):
    r1 = Lh * (1 + s1 * s1) / (2 * s1); c1 = r1 - s1 * Lh
    r2 = Lh * (1 + s2 * s2) / (2 * s2); c2 = r2 - s2 * Lh
    return np.minimum(r1 - hypot(u, v - c1), hypot(u, v - c2) - r2)
def back(g):
    g = sat(g) - 1
    return 1 + 2.6 * g ** 3 + 1.6 * g ** 2
def fin(d, heat, ero, ns, z, w, warp, ground=False):
    bd = np.minimum(1 - np.abs(x), 1 - y)
    low = y + 1
    d = np.minimum(d, np.minimum(bd - .03, low - (.012 if ground else .03)))
    wp = warp * sat(np.minimum(bd, low) * 10 - .3)
    o = np.ones_like(x)
    return d, heat * o, ero * o, ns * o, z * o, w * o, wp * o

def fire_tongues(i):
    t = i / 16; p = tau * t
    rng = np.random.default_rng(3)
    d = .43 - hypot(x, (y + .45) * 1.1)
    hc = sat((y + .5) / 1.0)
    d = np.maximum(d, np.minimum((.36 * (1 - hc) ** .8 - np.abs(x - .06 * sin(5 * hc - p) * hc)) * .85, y + .7))
    for j in range(7):
        bx = -.39 + .13 * j + rng.uniform(-.03, .03)
        ph = tau * (t + rng.uniform())
        Lm = 1.38 - 1.3 * abs(bx) + rng.uniform(-.1, .1)
        L = Lm * (.72 + .28 * sin(ph))
        w = rng.uniform(.17, .23)
        h = (y + .55) / L
        hc = sat(h)
        cx = bx + bx * .9 * hc * L + .16 * sin(p + j * 1.7) * hc * hc + .05 * sin(7 * hc * L - 2 * p + j * 2.1) * hc
        tg = np.minimum((w * (1 - hc) ** 1.05 - np.abs(x - cx)) * .85, np.minimum((h + .07) * L, (1 - h) * L * .5))
        d = smax(d, tg, .05)
    hgt = (y + .9) / 1.8
    heat = .40 + 2.9 * d - .36 * hgt
    for j in range(8):
        ph = (t + rng.uniform()) % 1
        sx = rng.uniform(-.55, .55)
        ex = sx + (sx * .5 + .1 * sin(j)) * ph; ey = -.05 + .88 * ph
        rad = rng.uniform(.05, .085) * sin(pi * ph) ** .6
        dx = x - ex; dy = y - ey
        e = rad - hypot(dx * 1.7, dy * np.where(dy > 0, .6, 1.4))
        heat = np.where(e > d, .66, heat)
        d = np.maximum(d, e)
    return fin(d, heat, -.3 + .6 * hgt, 3.2, .4 * cos(p), .4 * sin(p), .035)

def energy_core(i):
    t = i / 16; p = tau * t
    d = .30 - r
    for j in range(3):
        dl = (a - (p / 3 + j * tau / 3) - 3.0 * (r - .28) + pi) % tau - pi
        u = sat((r - .24) / .64)
        wd = .19 * (1 - u) ** .9
        arc = dl * r
        arm = (wd - np.where(arc > 0, arc * 2.4, -arc * .8)) * .8
        d = np.maximum(d, np.minimum(arm, r - .2))
    heat = .98 - 1.5 * np.maximum(r - .30, 0)
    heat = np.where((r < .30) & (hypot(x + .09, y - .09) > .25), .62, heat)
    heat = np.where(hypot(x + .13, y - .13) < .05, .62, heat)
    for j in range(2):
        dl = (a + p / 2 + j * pi + pi) % tau - pi
        arc = .08 * (1 - np.abs(dl) / 1.0) - np.abs(r - .82 - .03 * sin(2 * dl))
        heat = np.where(arc > d, .66, heat)
        d = np.maximum(d, arc)
    for j in range(3):
        an = -p / 3 + j * tau / 3 + .6
        e = dia(x, y, .64 * cos(an), .64 * sin(an), .075, .03, an + 1.2)
        heat = np.where(e > d, .9, heat)
        d = np.maximum(d, e)
    return fin(d, heat, -.3 + .62 * sat((r - .3) / .6), 3.4, .3 * cos(p), .3 * sin(p), .03)

def impact_star(i):
    f = i / 15; s = .32 + .68 * (1 - (1 - f) ** 3)
    rng = np.random.default_rng(11)
    d = np.full_like(x, -1.)
    for j in range(10):
        th = tau * (j + rng.uniform(-.2, .2)) / 10
        big = j % 2 == 0
        Lh = (rng.uniform(.40, .47) if big else rng.uniform(.22, .28)) * s
        uc = (rng.uniform(.48, .51) if big else rng.uniform(.58, .66)) * s
        u, v = rot(x, y, th)
        s1 = .62 if big else .5
        d = np.maximum(d, lune(u - uc, v + .1 * Lh, Lh, s1, s1 - (.46 if big else .36) * (1 - f) ** .45 - .03))
        an = th + .3
        rr = (.30 + .62 * f ** .55) * rng.uniform(.8, 1.05)
        d = np.maximum(d, dia(x, y, rr * cos(an), rr * sin(an), .11 * (1 - f) + .01, .05 * (1 - f) + .004, an))
    R = .46 * (1 - f * 3.2)
    if R > 0:
        u, v = rot(x, y, .35)
        d = np.maximum(d, (R - (np.sqrt(np.abs(u)) + np.sqrt(np.abs(v))) ** 2 * .5) * .5)
        d = np.maximum(d, R * .45 - r)
    heat = 1.0 - .68 * f + 3 * d
    return fin(d, heat, er(f, .3, .86), 3 / s, .4 * f, 1.7, .03)

def shock_ring(i):
    f = i / 15; R = .2 + .56 * (1 - (1 - f) ** 2.2)
    d = np.full_like(x, -1.)
    for n, off, t0, dr, spin, lo in [(3, 0, .14, 0, .5, .35), (4, .37, .075, .12, -.4, 0), (5, .71, .06, -.11, .8, 0)]:
        q = ((a + spin * f) / tau * n + off) % 1
        th = t0 * (1 - .5 * f) * np.minimum(ss(q / .05), lo + (1 - lo) * (1 - q) ** .8)
        d = np.maximum(d, th - np.abs(r - R - dr * (1 - .5 * f) * (.4 + R) - .018 * sin(3 * a + n)))
    heat = 1.0 - .68 * f + 4 * d
    return fin(d, heat, er(f, .3, .86), 1.5 / R, .3 * f, 4.1, .03)

def smoke_cel(i):
    f = i / 15; s = 1.15 * (.40 + .60 * (1 - (1 - f) ** 2.5))
    rng = np.random.default_rng(5)
    bl = [(0, .04, .34)]
    for j in range(8):
        an = tau * j / 8 + rng.uniform(-.3, .3); rr = rng.uniform(.2, .34)
        bl.append((rr * cos(an) * 1.25, rr * sin(an) * .9 - .04, rng.uniform(.19, .29)))
    for j in range(5):
        an = tau * j / 5 + rng.uniform(-.4, .4) + .5; rr = rng.uniform(.56, .64)
        bl.append((rr * cos(an), rr * sin(an) * .85, rng.uniform(.08, .14)))
    bl.sort(key=lambda b: -b[1])
    d = np.full_like(x, -1.); heat = np.full_like(x, .3)
    for cx, cy, rad in bl:
        cx *= s; cy = cy * s + .1 * f - .05; rad *= s * (1 - .12 * f)
        dj = rad - hypot(x - cx, y - cy)
        lit = hypot(x - cx + .38 * rad * .5, y - cy - .92 * rad * .5) / rad
        heat = np.where(dj > 0, np.where(lit < .78, .9, np.where(lit < 1.22, .64, .4)), heat)
        d = np.maximum(d, dj)
    heat = heat - .27 * ss((f - .4) / .6)
    return fin(d, heat, er(f, .35), 3.0 / s, .3 * f, 2.2, .03)

def lightning_bolt(i):
    k = i // 2; thin = i % 2
    rng = np.random.default_rng(100 + k)
    n = 7
    st = np.concatenate([[0], np.cumsum(rng.uniform(.5, 1.6, n - 1))])
    ys = .86 - 1.72 * st / st[-1]
    xs = np.zeros(n); sg = rng.choice([-1, 1])
    for j in range(1, n):
        xs[j] = np.clip(xs[j - 1] + sg * rng.uniform(.18, .42), -.36, .36)
        if rng.uniform() < .8 or abs(xs[j]) > .3: sg = -sg
    xs[-1] *= .4
    T = .125 * (.72 if thin else 1)
    d = np.full_like(x, -1.)
    for j in range(n - 1):
        ta = T * (1 - .35 * j / (n - 1))
        d = np.maximum(d, wedge(x, y, xs[j], ys[j], xs[j + 1], ys[j + 1], ta, ta * .42))
    for jb in rng.choice(np.arange(1, 6), 3, replace=False):
        px, py = xs[jb], ys[jb]; dr = 1 if xs[jb] >= 0 else -1
        for q, (sx, sy) in enumerate([(.22, -.1), (.04, -.2), (.2, -.06)]):
            nx = np.clip(px + dr * sx * rng.uniform(.8, 1.3), -.84, .84); ny = max(py + sy * rng.uniform(.8, 1.3), -.86)
            ta = T * .62 * (1 - q / 3.5)
            d = np.maximum(d, wedge(x, y, px, py, nx, ny, ta, ta * .45 if q < 2 else 0))
            px, py = nx, ny
    for j in range(5):
        d = np.maximum(d, dia(x, y, rng.uniform(-.8, .8), rng.uniform(-.8, .8), rng.uniform(.09, .13), .05, rng.uniform(0, pi)))
    heat = .5 + (d - .02) * 13 - (.16 if thin else 0)
    return fin(d, heat, .22 if thin else -.3, 4, k * .7, 5.5, .012)

def ground_spikes(i):
    f = i / 15
    rng = np.random.default_rng(8)
    g0 = back(f / .2)
    d = (1 - hypot(x / .74, (y + 1) / (.17 * g0 + .01))) * .15
    heat = np.full_like(x, .4)
    sp = []
    for j in range(7):
        th = -.72 + 1.44 * j / 6 + rng.uniform(-.06, .06)
        sp.append((th, 1.58 - 1.0 * abs(th) + rng.uniform(-.1, .1), rng.uniform(.15, .2)))
    sp.sort(key=lambda q: -abs(q[0]))
    for th, Lm, w in sp:
        L = Lm * back((f - .1 * abs(th) / .8) / .2) * (1 - .3 * ss((f - .42) / .58)) + .02
        dx = x - th * .34; dy = y + 1.03
        u = dx * sin(th) + dy * cos(th); v = dx * cos(th) - dy * sin(th)
        q = sat(u / L)
        v = v - .05 * L * np.abs(q - .45) * np.sign(th + .01)
        wd = w * (1 - q)
        dj = np.minimum((wd - np.abs(v)) * .95, np.minimum(u + .3, (L - u) * .3))
        hj = np.where(v < .22 * wd, .9, .62) - np.where(q < .2, .27, 0)
        hj = np.where(np.abs(v - .22 * wd) < .012, .4, hj)
        heat = np.where(dj > 0, hj, heat)
        d = np.maximum(d, dj)
        t = f * 1.1
        ex = th * .5 + sin(th * 1.3 + .2) * 1.0 * t; ey = -.95 + (1.9 + .6 * cos(th * 3)) * t - 2.3 * t * t
        e = dia(x, y, ex, ey, .075 * (1 - .6 * f), .04 * (1 - .6 * f), th * 2 + 5 * f) if f > .06 else -1
        heat = np.where(e > d, .62, heat)
        d = np.maximum(d, e)
    heat = heat - .28 * ss((f - .55) / .45)
    ero = er(f, .36, .9) + .25 * (y + 1) / 2 * ss((f - .4) / .3)
    return fin(d, heat, ero, 3.2, 0, 3, .012, True)

def wind_slash(i):
    f = (i + 1) / 16
    lead = -.9 + 4.3 * (1 - (1 - sat(f * 2.2)) ** 2.5)
    tail = -.9 + 4.3 * ss((f - .15) / 1.0) ** 1.4
    d = np.full_like(x, -1.)
    aa = (a + pi / 2 + .9) % tau - .9
    for R0, T, lag in [(.60, .30, 0), (.87, .085, .35), (.34, .075, .5), (.22, .055, .9)]:
        ld = lead - lag * (lead - tail) * .6
        q = (aa - tail) / max(ld - tail, 1e-3)
        qc = sat(q)
        th = T * (qc ** 1.6) * (1 - qc) ** .22 * 1.25 * (1 - .35 * f)
        dj = np.where((q > 0) & (q < 1), th - np.abs(r - R0 - .07 * (qc - .5)), -1)
        d = np.maximum(d, dj)
    heat = .95 - .65 * f + 5 * d
    return fin(d, heat, er(f, .45, .9), 2.8, .3 * f, 6.3, .028)

def water_splash(i):
    f = i / 15
    rng = np.random.default_rng(21)
    up = 1 - (1 - sat(f / .3)) ** 2.5; fall = ss((f - .45) / .55)
    d = (1 - hypot(x / .62, (y + 1) / (.24 * up * (1 - .5 * fall) + .02))) * .15
    heat = np.full_like(x, .64)
    sp = []
    for j in range(7):
        th = -.7 + 1.4 * j / 6 + rng.uniform(-.06, .06)
        sp.append((th, 1.25 - .6 * abs(th) / .7 + rng.uniform(-.08, .08), rng.uniform(.095, .125)))
    sp.sort(key=lambda q: -abs(q[0]))
    for th, Lm, w in sp:
        L = Lm * up * (1 - .5 * fall) + .05
        dx = x - th * .26; dy = y + 1.03
        u = dx * sin(th) + dy * cos(th); v = dx * cos(th) - dy * sin(th)
        q = sat(u / L)
        v = v - .1 * L * q * q * np.sign(th + .01)
        wd = w * (1 - .55 * q)
        dj = np.where(u < L, np.minimum(wd - np.abs(v), u + .3), w * .45 - hypot(u - L, v))
        dj = np.maximum(dj, w * .8 * (1 - .5 * fall) - hypot(u - L, v))
        if f > .2:
            tt = f - .2
            ud = Lm + .08 + .62 * tt - .3 * tt * tt
            dj = np.maximum(dj, w * .6 * (1 - .6 * fall) - hypot((u - ud) * .75, v))
            dj = np.maximum(dj, w * .3 * (1 - .6 * fall) - hypot(u - ud - .16 - .2 * tt, v + .05))
        hj = np.where(v < -.3 * wd, .9, .64) - np.where((u < .22) & (u < L), .26, 0)
        heat = np.where(dj > 0, hj, heat)
        d = np.maximum(d, dj)
    heat = heat - .2 * ss((f - .6) / .4)
    return fin(d, heat, er(f, .45), 3, .3 * f, 8, .02, True)

def jet_strip():
    X, Y = np.meshgrid((np.arange(2048) + .5) / 256, (np.arange(512) + .5) / 256 - 1)
    rng = np.random.default_rng(31)
    saw = lambda q: (-q) % 1
    c = .05 * sin(tau * X / 8 * 2)
    def streak(xk, yk, L, w, slope=0):
        tt = (xk - X) % 8
        yy = Y - yk - .03 * sin(tau * X / 8 * 3 + xk) - slope * np.where(tt < L, tt, 0)
        return np.where(tt < L, w * sat(1 - tt / L) ** .8 - np.abs(yy), w - hypot(8 - tt, yy)) * .9
    d = (.2 + .03 * sin(tau * X / 8 * 5 + 1) - np.abs(Y - c)) * .95
    for j in range(12):
        sgn = 1 if j % 2 else -1
        w = rng.uniform(.09, .15)
        d = smax(d, streak(j * 8 / 12 + rng.uniform(-.25, .25), c[0, 0] + sgn * rng.uniform(.14, .2), rng.uniform(1.3, 2.8), w, sgn * rng.uniform(.07, .14)), .03)
    heat = .44 + 3.2 * d
    for j in range(7):
        e = streak(rng.uniform(0, 8), rng.uniform(-.13, .13), rng.uniform(1.2, 2.6), rng.uniform(.018, .035))
        heat = np.where(e > 0, .66, heat)
    for j in range(12):
        sgn = 1 if j % 2 else -1
        e = streak(j * 8 / 12 + rng.uniform(-.2, .2), sgn * rng.uniform(.48, .8), rng.uniform(1.4, 3.4), rng.uniform(.04, .085))
        heat = np.where(e > d, .46 + 5 * e, heat)
        d = np.maximum(d, e)
    for j in range(10):
        ex = rng.uniform(0, 8); ey = rng.uniform(.5, .82) * rng.choice([-1, 1]); rad = rng.uniform(.03, .05)
        e = rad - hypot(((X - ex + 4) % 8 - 4) * .45, Y - ey)
        heat = np.where(e > d, .66, heat)
        d = np.maximum(d, e)
    d = np.minimum(d, .93 - np.abs(Y))
    o = np.ones_like(X)
    return d, heat, (.1 + .3 * np.abs(Y)) * o, 2.5 * o, 0 * o, 9 * o, .03 * sat((.95 - np.abs(Y)) * 8) * o

# name: (fn, voronoi mix, hk, heat noise)
SHEETS = {
    'fire_tongues': (fire_tongues, .3, 99, .10),
    'energy_core': (energy_core, .25, 99, .08),
    'impact_star': (impact_star, .5, 99, .06),
    'shock_ring': (shock_ring, .35, 99, .08),
    'jet_strip': (jet_strip, .2, 99, .08),
    'smoke_cel': (smoke_cel, .85, 99, 0),
    'lightning_bolt': (lightning_bolt, .3, 99, 0),
    'ground_spikes': (ground_spikes, .9, 99, 0),
    'wind_slash': (wind_slash, .3, 99, .08),
    'water_splash': (water_splash, .75, 99, 0),
}

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.film_transparent = True
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'PNG'
sc.render.image_settings.color_mode = 'RGBA'
sc.render.image_settings.compression = 100
sc.view_settings.view_transform = 'Standard'
sc.render.dither_intensity = 0
sc.render.filter_size = 1.0
sc.eevee.taa_render_samples = 32
bpy.ops.object.camera_add(location=(0, 0, 3))
sc.camera = bpy.context.object
sc.camera.data.type = 'ORTHO'
sc.camera.data.ortho_scale = 2
bpy.ops.mesh.primitive_plane_add()
plane = bpy.context.object
mat = bpy.data.materials.new('CelVFX')
plane.data.materials.append(mat)
mat.use_nodes = True
mat.surface_render_method = 'BLENDED'
nodes = mat.node_tree.nodes
nodes.clear()
L = mat.node_tree.links.new
def Nd(t, **kw):
    n = nodes.new('ShaderNode' + t)
    for k, v in kw.items(): setattr(n, k, v)
    return n
def put(n, vals):
    for idx, val in enumerate(vals):
        if val is None: continue
        if isinstance(val, (int, float, tuple)): n.inputs[idx].default_value = val
        else: L(val, n.inputs[idx])
    return n.outputs[0]
def M(op, *v): return put(Nd('Math', operation=op), v)
def VM(op, *v): return put(Nd('VectorMath', operation=op), v)
def comb(*v): return put(Nd('CombineXYZ'), v)
uv = Nd('TexCoord').outputs['UV']
t1 = Nd('TexImage', interpolation='Linear'); t2 = Nd('TexImage', interpolation='Closest'); t3 = Nd('TexImage', interpolation='Closest')
s2 = Nd('SeparateColor'); L(t2.outputs[0], s2.inputs[0])
s3 = Nd('SeparateColor'); L(t3.outputs[0], s3.inputs[0])
ns = M('MULTIPLY', s2.outputs[0], 16.0); zz = M('MULTIPLY_ADD', s2.outputs[1], 8.0, -4.0); ww = M('MULTIPLY_ADD', s2.outputs[2], 8.0, -4.0)
warp = M('MULTIPLY', s3.outputs[0], .2)
gridn = Nd('VectorMath', operation='MULTIPLY'); put(gridn, (uv, (4.0, 4.0, 0.0)))
loc = VM('MULTIPLY_ADD', VM('FRACTION', gridn.outputs[0]), (2.0, 2.0, 0.0), (-1.0, -1.0, 0.0))
sl = Nd('SeparateXYZ'); L(loc, sl.inputs[0])
nx = M('MULTIPLY', sl.outputs[0], ns); ny = M('MULTIPLY', sl.outputs[1], ns)
gridvec = comb(nx, ny, zz)
su = Nd('SeparateXYZ'); L(uv, su.inputs[0])
ang = M('MULTIPLY', su.outputs[0], tau)
cylvec = comb(M('MULTIPLY', M('COSINE', ang), 1.2), M('MULTIPLY', M('SINE', ang), 1.2), ny)
vecn = Nd('VectorMath', operation='ADD'); vec = vecn.outputs[0]
noise = Nd('TexNoise', noise_dimensions='4D'); L(vec, noise.inputs['Vector']); L(ww, noise.inputs['W'])
noise.inputs['Scale'].default_value = 1; noise.inputs['Detail'].default_value = 2; noise.inputs['Roughness'].default_value = .5
vor = Nd('TexVoronoi', voronoi_dimensions='4D', feature='F1'); L(vec, vor.inputs['Vector']); L(ww, vor.inputs['W'])
vor.inputs['Scale'].default_value = 1
wn = Nd('TexNoise', noise_dimensions='4D'); L(VM('ADD', vec, (11.3, 4.7, 2.1)), wn.inputs['Vector']); L(ww, wn.inputs['W'])
wn.inputs['Scale'].default_value = .7; wn.inputs['Detail'].default_value = 1
wsc = Nd('VectorMath', operation='MULTIPLY'); put(wsc, (VM('SUBTRACT', wn.outputs[1], (.5, .5, .5)), (.25, .25, 0.0)))
wo = Nd('VectorMath', operation='SCALE'); L(wsc.outputs[0], wo.inputs[0]); L(warp, wo.inputs['Scale'])
L(VM('ADD', uv, wo.outputs[0]), t1.inputs[0])
s1 = Nd('SeparateColor'); L(t1.outputs[0], s1.inputs[0])
d = M('SUBTRACT', s1.outputs[0], .5); heat = s1.outputs[1]; ero = M('MULTIPLY_ADD', s1.outputs[2], 3.0, -1.0)
mn = Nd('Math', operation='MULTIPLY'); put(mn, (noise.outputs[0], .7))
mv = Nd('Math', operation='MULTIPLY'); put(mv, (vor.outputs[0], .3))
m = M('ADD', mn.outputs[0], mv.outputs[0])
d2 = M('MINIMUM', d, M('MULTIPLY', M('SUBTRACT', m, ero), .6))
alpha = M('GREATER_THAN', d2, 0.0)
ins = M('GREATER_THAN', d2, .022)
hnn = Nd('Math', operation='MULTIPLY'); put(hnn, (M('SUBTRACT', noise.outputs[0], .5), .1))
hkn = Nd('Math', operation='MULTIPLY_ADD'); put(hkn, (d2, 99.0, .3))
hf = M('MAXIMUM', M('MINIMUM', M('ADD', heat, hnn.outputs[0]), hkn.outputs[0]), .3)
ramp = Nd('ValToRGB'); L(M('MULTIPLY', hf, ins), ramp.inputs[0])
cr = ramp.color_ramp; cr.interpolation = 'CONSTANT'
els = [cr.elements[0], cr.elements[1], cr.elements.new(.5), cr.elements.new(.75)]
for e, pos, val in zip(sorted(cr.elements, key=lambda e: e.position), (0, .25, .5, .75), (.09, .32, .64, 1)):
    pass
cr.elements[0].position = 0; cr.elements[1].position = .5; cr.elements[2].position = .75; cr.elements[3].position = 1
for e, pos, val in zip(cr.elements, (0, .25, .5, .75), (.09, .32, .64, 1)):
    e.position = pos; e.color = (val ** 2.2,) * 3 + (1,)
emit = Nd('Emission'); L(ramp.outputs[0], emit.inputs[0])
mix = Nd('MixShader'); L(alpha, mix.inputs[0]); L(Nd('BsdfTransparent').outputs[0], mix.inputs[1]); L(emit.outputs[0], mix.inputs[2])
L(mix.outputs[0], Nd('OutputMaterial').inputs[0])

def images(wd, ht, ext):
    res = []
    for n_ in t1, t2, t3:
        im = bpy.data.images.new('T', wd, ht, alpha=True, float_buffer=True)
        im.colorspace_settings.name = 'Non-Color'
        im.alpha_mode = 'NONE'
        try: im.use_half_precision = False
        except Exception: pass
        n_.image = im; n_.extension = ext
        res.append(im)
    return res
def pack(F):
    d_, h_, e_, ns_, z_, w_, wp_ = F
    o = np.ones_like(d_)
    return (np.stack([np.clip(d_ + .5, 0, 1), np.clip(h_, 0, 2), np.clip((e_ + 1) / 3, 0, 1), o], -1),
            np.stack([np.clip(ns_ / 16, 0, 1), z_ / 8 + .5, w_ / 8 + .5, o], -1),
            np.stack([wp_ * 5, 0 * o, 0 * o, o], -1))
want = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else list(SHEETS)
sq = None
for name in want:
    fn, vmix, hk, hn = SHEETS[name]
    strip = name == 'jet_strip'
    if strip:
        ims = images(2048, 512, 'REPEAT')
        A = [q.astype(np.float32) for q in pack(fn())]
        sc.render.resolution_x, sc.render.resolution_y = 1024, 256
        plane.scale = (1, .25, 1)
        gridn.inputs[1].default_value = (1, 1, 0); wsc.inputs[1].default_value = (.125, .5, 0)
        L(cylvec, vecn.inputs[0])
    else:
        ims = sq = sq or images(2048, 2048, 'EXTEND')
        for n_, im in zip((t1, t2, t3), ims): n_.image = im; n_.extension = 'EXTEND'
        A = [np.zeros((2048, 2048, 4), np.float32) for _ in range(3)]
        for i in range(16):
            row, col = 3 - i // 4, i % 4
            for dst, src in zip(A, pack(fn(i))):
                dst[row * N:row * N + N, col * N:col * N + N] = src
        sc.render.resolution_x = sc.render.resolution_y = 1024
        plane.scale = (1, 1, 1)
        gridn.inputs[1].default_value = (4, 4, 0); wsc.inputs[1].default_value = (.125, .125, 0)
        L(gridvec, vecn.inputs[0])
    for im, arr in zip(ims, A):
        im.pixels.foreach_set(arr.ravel()); im.update()
    mn.inputs[1].default_value = 1 - vmix; mv.inputs[1].default_value = vmix
    hkn.inputs[1].default_value = hk; hnn.inputs[1].default_value = hn
    sc.render.filepath = str(out / (name + '.png'))
    bpy.ops.render.render(write_still=True)
    print('DONE', name)
