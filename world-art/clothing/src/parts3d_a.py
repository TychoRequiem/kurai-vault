"""Core 3D parts (vest, belt + pouches, boots, arm guards, headband) and their shared atlas A."""
import numpy as np
from cloth import *
import folds
from geo import *

SS = 2; AT = 1024
class Atlas:
    def __init__(s):
        n = AT * SS; s.C = np.full((n, n, 3), .5); s.T = np.zeros((n, n)); s.N = np.zeros((n, n, 3)); s.N[..., 2] = 1; s.R = np.full((n, n), .97); s.M = np.zeros((n, n))
    def canvas(s, w, h, uw, seed, wrap=False):
        """canvas of uw template units wide that fills w x h atlas pixels"""
        k = w * SS / uw; return Canvas(uw + 1e-6, h * SS / k + 1e-6, seed, wrap, k)
    def put(s, c, x, y, rough=.97, bake=.62, tone=1.0, dirt=.18, wear=.45, relief=1.0, form=None, pad=3):
        c.light(relief=relief, dirt=dirt, wear=wear, form=form); o = np.clip((c.out * bake + c.C * np.clip(c.D, .3, 1.3)[..., None] * (1 - bake)) * tone, 0, 1)
        x, y = x * SS, y * SS; p = pad * SS; h, w = c.H.shape
        for A, B, md in ((s.C, o, 'edge'), (s.T, c.T, 'edge'), (s.N, c.N, 'edge'), (s.R, lerp(lerp(rough, .50, c.M), .80, c.L), 'edge'), (s.M, c.M, 'edge')):
            q = np.pad(B, ((p, p), (p, p)) + ((0, 0),) * (B.ndim - 2), mode=md); Y0, X0 = max(0, y - p), max(0, x - p); Y1, X1 = min(A.shape[0], y + h + p), min(A.shape[1], x + w + p)
            A[Y0:Y1, X0:X1] = q[Y0 - y + p:Y1 - y + p, X0 - x + p:X1 - x + p]
    def down(s, a): return a.reshape(AT, SS, AT, SS, -1).mean((1, 3)).squeeze()
    def save(s, stem):
        C, T, N, R, Mt = map(s.down, (s.C, s.T, s.N, s.R, s.M)); q = .72 + .45 * Mt; N = np.dstack([N[..., 0] * q, N[..., 1] * q, N[..., 2]]); N /= np.linalg.norm(N, axis=2, keepdims=True); s.c, s.t = C, T
        u = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype('u1')
        Image.fromarray(np.dstack([u(C), np.maximum(u(T), 1)]), 'RGBA').save(stem + '_color.png'); Image.fromarray(np.dstack([u(pre(C)), np.maximum(u(T), 1)]), 'RGBA').save(stem + '_color_game.png'); Image.fromarray(u(N * .5 + .5)).save(stem + '_normal.png'); Image.fromarray(u(R)).resize((512, 512), Image.LANCZOS).save(stem + '_rough.png'); Image.fromarray(u(Mt * .8)).resize((512, 512), Image.LANCZOS).save(stem + '_metal.png')
    def tinted(s, tint): t = s.t[..., None]; return s.c * (1 - t + t * rgb(tint))

GREY, TRIM = '#c4c4c4', '#8e8e8e'; LEA, LEAD, MET, WRAP, DARK = '#5a4330', '#3a2d22', '#94938e', '#cbc7bf', '#2b2a2c'
VT, VY = 1.02, 140.                              # top of the vest strip, px per stud

def quilt(c, ys, m, d=1.5):
    y0 = [-3] + list(ys) + [c.h + 3]
    for a, b in zip(y0[:-1], y0[1:]):
        f = np.clip((c.y - a) / (b - a), 0, 1); c.H += 2.2 * np.sin(np.pi * f) ** .6 * m * (c.y >= a) * (c.y < b)
    for y in ys: c.D *= 1 - .30 * np.exp(-((c.y - y) / .8) ** 2) * m
    for y in ys: c.seam([(-2, y), (c.w + 2, y)], .5, .5, True, 1.4, True)

def paint_a(A):
    r = np.random.default_rng(5)
    # ---- vest shell
    c = A.canvas(840, 252, 384, 1, True); full = np.ones_like(c.H); c.layer(full, GREY, 0)
    ys = [30, 46, 62, 78, 94]
    back = c.rect(277, 14, 363, 88, 3); body = full * (1 - back)
    quilt(c, ys, body * (1 - c.rect(64, -4, 192, 27)))
    folds.add(c, 'toA', 0, .42, 1 - .6 * back, 40, 116); c.ripple(.35, 2.2, 1.6, body, .5)
    c.layer(back, '#cdcdcd', 1.1); c.hem(back, 1.4, .7); c.seam([(280, 17), (360, 17), (360, 85), (280, 85), (280, 17)], .5, .5, True, 0); folds.add(c, 'toB', 0, .22, back, 0, 116)
    for x in (64, 192, 256, 384): c.seam([(x + (5 if x in (64, 256) else -5), 0), (x + (5 if x in (64, 256) else -5), 118)], .7, .6, True, 1.3, True)
    over = c.poly([(100, -4), (128, -4), (131, 30), (137, 60), (137, 120), (100, 120)], .2); c.layer(over * c.rect(100, -4, 170, 120), GREY, 1.2, keep=1, shadow=.6)
    ed = [(128, -2), (131, 30), (137, 60), (137, 118)]; d, _, _ = c.dist(ed); b = sstep(4.2, 3.6, np.abs(d + 1.6)); c.layer(b, TRIM, .9); c.seam([(x - 5.4, y) for x, y in ed], .35, .4, True, 1.1)
    for y in (24, 52, 80):                      # toggles
        x = np.interp(y, [30, 60], [131, 137]); c.layer(c.rect(x - 10, y - 1.7, x + 7, y + 1.7, 1), LEAD, .9, tint=0); c.layer(c.rect(x + 3, y - 3, x + 8, y + 3, 1.2), MET, 1.3, tint=0, metal=1)
    for y0, y1 in ((-3, 4), (107, 119)): m = c.rect(-9, y0, 393, y1); c.layer(m, TRIM, 1.0); c.hem(m, 1.2, .5)
    for s in (0, 192): m = c.rect(s - 1, 32, s + 65, 40); c.layer(m, TRIM, 1.0); c.hem(m, 1, .5)
    A.put(c, 0, 0, form=lerp(1.08, .90, c.y / c.h))
    # ---- shoulder strap (lengthwise across x)
    c = A.canvas(160, 81, 74, 2); c.layer(np.ones_like(c.H), GREY, 0); quilt(c, [9, 19, 29], np.ones_like(c.H)); c.ripple(.5, 3, 4)
    for y0, y1 in ((-3, 3.5), (34, 42)): m = c.rect(-3, y0, 80, y1); c.layer(m, TRIM, .9); c.hem(m, 1, .4)
    A.put(c, 844, 0, dirt=.05)
    # ---- collar outside / inside
    c = A.canvas(512, 60, 256, 3); c.layer(np.ones_like(c.H), GREY, 0); quilt(c, [10.5, 20], np.ones_like(c.H)); c.ripple(.8, 4, 9)
    m = c.rect(-3, -3, 260, 4); c.layer(m, TRIM, 1.0); c.hem(m, 1, .5)
    for x in (5, 251): c.layer(c.rect(x - 7, -3, x + 7, 34), TRIM, .8)
    A.put(c, 0, 260, dirt=.05)
    c = A.canvas(512, 44, 256, 4); c.layer(np.ones_like(c.H), '#8a8a8a', 0); c.ripple(.8, 3, 6); m = c.rect(-3, -3, 260, 3.5); c.layer(m, TRIM, .8); c.seam([(0, 13), (256, 13)], .4); A.put(c, 0, 326, dirt=0, form=lerp(1., .5, c.y / c.h))
    # ---- scroll tube, flat pocket, slanted pocket
    c = A.canvas(64, 100, 14, 6); c.layer(np.ones_like(c.H), '#bdbdbd', 0); c.ripple(.25, 3, 1.2); m = c.rect(-3, -3, 20, 7.5); c.layer(m, GREY, .8); c.hem(m, .7, .3); c.layer(c.rect(5.2, 3, 8.8, 11, .6), LEAD, .5, tint=0); c.layer(c.rect(5.6, 8, 8.4, 9.8, .4), MET, .5, tint=0, metal=1)
    c.seam([(0, 20.4), (14, 20.4)], .3, .3, True, 0); A.put(c, 516, 260, form=.72 + .36 * np.sin(np.pi * np.clip(c.x / c.w, 0, 1)))
    def pocket(w, h, uw, flap, seed, x, y, tint=1, col=GREY, trim=TRIM, strap=True, vee=0):
        c = A.canvas(w, h, uw, seed); H = c.h; c.layer(np.ones_like(c.H), col, 0, tint=tint); c.ripple(.5 if tint else 0, 3, 3.5); c.H += 1.2 * np.sin(np.pi * np.clip(c.x / uw, 0, 1)) ** .7
        c.seam([(1.8, 0), (1.8, H - 1.8), (uw - 1.8, H - 1.8), (uw - 1.8, 0)], .5, .4, True, .0); c.layer(c.poly([(-2, -2), (uw + 2, -2), (uw + 2, flap), (uw / 2, flap + vee), (-2, flap)], .15), col, 1.2, tint=tint, shadow=.6)
        c.seam([(0, flap - 1.4), (uw / 2, flap + vee - 1.6), (uw, flap - 1.4)], .3, .35, True, 0)
        if strap: c.layer(c.rect(uw / 2 - 1.8, flap + vee - 5, uw / 2 + 1.8, flap + vee + 4.5, .6), LEAD, .7, tint=0); c.layer(c.rect(uw / 2 - 2.6, flap + vee + .2, uw / 2 + 2.6, flap + vee + 3, .5), MET, .8, tint=0, metal=1); c.layer(c.rect(uw / 2 - 1.5, flap + vee + 1, uw / 2 + 1.5, flap + vee + 2.2, .2), LEAD, .1, tint=0)
        A.put(c, x, y, dirt=.25)
    pocket(128, 100, 30, 8, 7, 584, 260, strap=False, vee=0)            # chest pocket: smooth front = symbol spot
    pocket(120, 90, 32, 8, 8, 716, 260, vee=3)
    pocket(110, 84, 33, 11, 9, 844, 166, tint=0, col=LEA, vee=2)          # belt pouch
    pocket(62, 62, 19, 7, 10, 958, 166, tint=0, col=LEA, vee=1)
    pocket(120, 140, 30, 13, 11, 768, 428, tint=0, col=LEAD, vee=3)       # thigh pouch
    # ---- blank metal plate
    c = A.canvas(176, 70, 42, 12); c.layer(np.ones_like(c.H), '#8d9092', 0, tint=0, metal=1); m = c.rect(1.4, 1.4, 40.6, c.h - 1.4, 2.4); c.layer(m, '#a3a6a7', .7, tint=0, metal=1); c.H += .04 * c.noise(.6, 1.2); c.paint(np.clip(c.noise(2, 4) - .6, 0, 1), '#83807a', .35)
    for x in (3.6, 38.4):
        for y in (3.8, c.h - 3.8): c.layer(sstep(1.25, .95, np.hypot(c.x - x, c.y - y)), '#c3c4c2', .7, tint=0, metal=1)
    A.put(c, 844, 90, wear=.7, dirt=.08, form=lerp(1.12, .9, c.y / c.h))
    # ---- belt strip + buckle
    c = A.canvas(840, 40, 400, 13, True); belt_c = np.ones_like(c.H); c.layer(belt_c, LEA, 0, tint=0); c.hem(c.rect(-9, .6, 409, c.h - .6), 1.1, .8)
    for y in (2.2, c.h - 2.2): c.seam([(-2, y), (402, y)], .4, .5, True, 0)
    for x in np.arange(6, 400, 9.1): c.layer(sstep(1.0, .75, np.hypot(c.x - x, c.y - c.h / 2)), '#241b14', -.5, tint=0, shadow=0) if (x < 170 and x > 128) else None
    A.put(c, 0, 380, dirt=.1, wear=.7)
    c = A.canvas(56, 44, 19, 14); c.layer(np.ones_like(c.H), MET, 0, tint=0, metal=1); c.layer(c.rect(3, 3, 16, c.h - 3, 1), LEAD, -1.2, tint=0); c.layer(c.rect(8.6, 1, 10.6, c.h - 1, .5), '#aaa9a4', 1, tint=0, metal=1); A.put(c, 844, 260, wear=.8, dirt=.1)
    # ---- headband cloth + tail + knot
    c = A.canvas(640, 36, 250, 15, True); c.layer(np.ones_like(c.H), GREY, 0); c.ripple(.8, 1.4, 14);
    for y in (1.6, c.h - 1.6): c.seam([(-2, y), (252, y)], .35, .4, True, 0)
    A.put(c, 0, 428, dirt=0)
    c = A.canvas(64, 200, 14, 16); c.layer(np.ones_like(c.H), GREY, 0); c.ripple(1.0, 12, 1.8); c.ripple(.3, 3, 1); c.seam([(1.1, 0), (1.1, 60)], .3, .3, True, 0); c.seam([(12.9, 0), (12.9, 60)], .3, .3, True, 0); A.put(c, 644, 428, dirt=.3)
    c = A.canvas(48, 44, 14, 17); c.layer(np.ones_like(c.H), '#b5b5b5', 0); c.ripple(1.2, 1.2, 4); A.put(c, 712, 428)
    # ---- shin wraps + open sandal: strip 640 x 180, 160 px per stud, y from .10 down to -1.02
    c = A.canvas(640, 180, 256, 18, True); c.layer(np.ones_like(c.H), DARK, 0, tint=0)
    c.wraps(-3, 44, 5, WRAP, th=1.1, tint=1); c.shade(c.rect(-9, -3, 265, 3), .72)
    m = c.rect(-9, 43, 265, 80); c.layer(m, DARK, 1.6, tint=0); c.hem(c.rect(-9, 43, 265, 47.5), 1, .5)
    c.seam([(-2, 48.5), (258, 48.5)], .4, .5, True, 1.2); c.seam([(224, 43), (224, 75)], .6, .5, True, 1.3, True)
    c.layer(c.poly([(-9, 53), (265, 53), (265, 58.5), (-9, 58.5)]), '#1d1c1f', .9, tint=0); c.layer(c.rect(26, 51.5, 34, 60, 1.2), MET, .9, tint=0, metal=1); c.layer(c.rect(28, 53.6, 32, 58, .6), '#1d1c1f', .1, tint=0)
    toe = c.rect(72, 58.5, 120, 74, 3); c.hem(1 - toe, 1.4, .9)
    A.put(c, 0, 472, dirt=.38)
    c = A.canvas(640, 26, 256, 19, True); c.layer(np.ones_like(c.H), '#33302f', 0, tint=0); c.H += .4 * c.noise(.6, 3); c.seam([(-2, 3), (258, 3)], .5, .5, True, 0); c.H -= 1.2 * (np.abs((c.x / 5) % 1 - .5) < .16) * (c.y > 6); A.put(c, 0, 656, dirt=.5)
    # ---- arm guard: strip 640 x 110 (y -.10 .. -.78)
    c = A.canvas(640, 110, 256, 20, True); c.layer(np.ones_like(c.H), LEAD, 0, tint=0); c.hem(np.ones_like(c.H) * c.rect(-9, .8, 265, c.h - .8), 1.2, .8); [c.seam([(-2, y), (258, y)], .5, .5, True, 0) for y in (2.8, 40.6)]; [c.seam([(x, 0), (x, 44)], .6, .5, True, 1.3, True) for x in (74, 118, 224)];
    g = c.rect(-9, 9, 265, 35); c.layer(g, LEAD, 1.4, tint=0); c.hem(g, 1.3, .9); c.seam([(-2, 11.6), (258, 11.6)], .3, .4, True, 0); c.seam([(-2, 32.4), (258, 32.4)], .3, .4, True, 0)
    for y in (15, 26): c.layer(c.rect(80, y, 242, y + 4, .5), '#231b15', .8, tint=0); c.layer(c.rect(157, y - 1.3, 165, y + 5.3, 1), MET, .8, tint=0, metal=1); c.layer(c.rect(159, y + .6, 163, y + 3.4, .4), '#231b15', .1, tint=0)
    A.put(c, 0, 688, dirt=.2, wear=.6)
    c = A.canvas(96, 120, 38, 21); c.layer(np.ones_like(c.H), GREY, 0); c.H += .15 * c.noise(.5, 2.5); m = c.rect(2, 2, 36, c.h - 2, 2); c.layer(m, '#cfcfcf', .8); c.hem(m, 1.2, .5)
    for y in (14, 24, 34): c.seam([(3, y), (35, y)], .9, .6, False)
    for x in (5.5, 32.5):
        for y in (5.5, c.h - 5.5): c.layer(sstep(1.3, 1, np.hypot(c.x - x, c.y - y)), MET, .7, tint=0, metal=1)
    A.put(c, 644, 640, wear=.8, dirt=.15, rough=.62)
    # ---- plain arm wraps
    c = A.canvas(640, 110, 256, 22, True); c.wraps(-3, 47, 6, WRAP, th=1.1, tint=1); A.put(c, 0, 822, dirt=.2)

# ================= geometry
def ringgrid(M, a, b, ts, rows, off, uvx, uvy, skip=None, mod=None):
    """rows: list of (y, v); off(t,y,row)"""
    P = []
    for j, (y, v) in enumerate(rows): x, z = outline(ts, a, b, off(ts, y, j)); q = np.dstack([x, np.full_like(x, y), z])[0]; P.append(mod(q, j, ts) if mod else q)
    M.grid(P, uvx(ts), [v for _, v in rows], skip=skip)

def rot_y(d): a = np.radians(d); return np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
def rot_z(d): a = np.radians(d); return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])

def vest():
    M = Mesh('Vest', 'Torso'); T = np.array([.02, .5, .97, 1.035, 1.2, 1.42, 1.64, 1.85, 2.15, 2.36, 2.58, 2.8, 2.965, 3.03, 3.5, 3.98, 4.035, 4.3, 4.65, 5.0, 5.35, 5.7, 5.965, 6.02])
    side = lambda t: (t % 6 < 1) | ((t % 6 > 3) & (t % 6 < 4))
    def off(t, y, j):
        q = t % 6; fr = np.sin(np.pi * np.clip(q - 1, 0, 2) / 2); bk = np.sin(np.pi * np.clip(q - 4, 0, 2) / 2)
        o = np.where(side(t), .018, np.where(q < 3.5, .045 + .062 * fr ** .5, .040 + .045 * bk ** .5)); return o * (1 if 0 < j < 10 else .9) + np.where(side(t), 0, [0, .0, .012, .0, .014, .0, .014, .0, .012, -.012, -.018][j])
    ys = [1.02, .80, .55, .42, .30, .17, .04, -.10, -.33, -.62, -.78]
    def mod(P, j, t):
        if j == 0: n = np.abs(P[:, 0]) < .42; f = P[:, 2] < 0; P[n & f, 1] = .90; P[n & ~f, 1] = .97
        return P
    ringgrid(M, 1, .5, T, [(y, (VT - y) * VY) for y in ys], off, lambda t: t * VY, None, skip=lambda j, i: j < 3 and side(T[i]) and side(T[i + 1]), mod=mod)
    # hem lip
    for y, v in ((-.78, 251),):
        x, z = outline(T, 1, .5, off(T, y, 10)); x2, z2 = outline(T, 1, .5, .002); M.grid([np.stack([x, 0 * x + y, z], 1), np.stack([x2, 0 * x + y + .01, z2], 1)], T * VY, [v - 8, v - 2])
    # shoulder straps
    for s in (1, -1):
        X = np.array([.40, .44, .72, .975, .99]) * s; Z = np.array([-.60, -.44, -.15, .15, .44, .585]); Y = np.array([1.005, 1.045, 1.06, 1.06, 1.045, 1.005])
        P = np.zeros((5, 6, 3))
        for i in range(5): P[i, :, 0] = X[i]; P[i, :, 2] = Z * (1 if i not in (0, 4) else .985); P[i, :, 1] = Y - (.05 if i in (0, 4) else 0)
        M.grid(P, 844 + (Z + .6) / 1.19 * 160, np.array([1, 6, 40, 75, 80]), flip=s > 0)
    # collar
    ph = np.radians(np.linspace(-162, 162, 17)); f = lambda p: (1 - np.cos(p)) / 2     # 0 = back, pi = front
    top = lambda p: 1.30 - .20 * f(p) ** 1.6; el = lambda p, rx, rz, y: np.stack([np.sin(p) * rx, y * np.ones_like(p), np.cos(p) * rz], 1)
    U = np.linspace(4, 508, 17); rows = [el(ph, .715, .675, top(ph)), el(ph, .655, .625, (top(ph) + .985) / 2), el(ph, .555, .50, .975)]
    inn = [el(ph, .682, .642, top(ph) - .004), el(ph, .52, .47, .985)]
    M.grid(rows, U, [262, 290, 318]); M.grid([rows[0], inn[0]], U, [262, 266], flip=True); M.grid(inn, U, [328, 368], flip=True)
    # pockets on the front (wearer's left = -x)
    for i, x in enumerate((-.30, -.475, -.65)): z = -.5 - .085 + .012 * i; M.tube((x, .60, z), (x, .22, z - .004), .078, (516, 260, 64, 100), n=5, half=(0, 0, -1))
    M.box((.50, .415, -.565), (.47, .37, .075), (584, 260, 128, 100), rot=rot_y(-4))
    for s in (1, -1): M.box((s * .56, -.33, -.565), (.50, .36, .085), (716, 260, 120, 90), rot=rot_z(s * 4) @ rot_y(-4 * s))
    return M.finish()

def belt():
    M = Mesh('Belt', 'Torso'); T = np.array([.03, .5, .97, 1.04, 1.4, 1.75, 2.25, 2.6, 2.96, 3.03, 3.5, 3.97, 4.04, 4.5, 5, 5.5, 5.96, 6.03])
    q = lambda t: np.where((t % 6 < 1) | ((t % 6 > 3) & (t % 6 < 4)), .036, .084 + .05 * np.sin(np.pi * ((t % 6) - np.where(t % 6 < 3, 1, 4)) / 2).clip(0) ** .5)
    ringgrid(M, 1, .5, T, [(-.752, 380), (-.758, 384), (-.952, 416), (-.958, 420)], lambda t, y, j: q(t) * (1 if j in (1, 2) else 0), lambda t: t * 140, None)
    M.box((.0, -.855, -.617), (.27, .25, .045), (844, 260, 56, 44)); R = rot_y(180)
    M.box((.47, -.85, .607), (.52, .32, .15), (844, 166, 110, 84), rot=R @ rot_y(0)); M.box((.70, -.86, -.577), (.28, .27, .115), (958, 166, 62, 62), rot=rot_y(-3))
    return M.finish()

LT = np.array([.03, .30, .70, .97, 1.03, 1.12, 1.88, 1.97, 2.03, 2.30, 2.70, 2.97, 3.03, 3.35, 3.65, 3.97, 4.03])
def legoff(t, o):
    e = np.abs((t % 1) - .5) * 2; return o * (1.0 - .25 * e ** 3)
def boots():
    M = Mesh('Boots', 'Leg'); py = lambda y: 472 + (.10 - y) * 160; rows = []; os_ = []
    for i in range(4):
        a = -.055 - i * .148; rows += [(a, py(a)), (a - .140, py(a - .140))]; os_ += [.022 + .004 * i, .052]
    rows = [(-.05, py(-.05))] + rows; os_ = [.0] + os_
    ringgrid(M, .5, .5, LT, rows, lambda t, y, j: legoff(t, os_[j]) * np.where((t % 2) < 1, .62, 1), lambda t: np.clip(t, 0, 4) * 160, None)
    toe = lambda i: 1.1 < (LT[i] + LT[i + 1]) / 2 < 1.9
    ro = [(-.585, .050), (-.60, .078), (-.82, .070), (-.925, .062)]
    k = lambda t, o: legoff(t, o) * np.where((t % 2) < 1, .62, 1)
    ringgrid(M, .5, .5, LT, [(y, py(y)) for y, _ in ro], lambda t, y, j: k(t, ro[j][1]), lambda t: np.clip(t, 0, 4) * 160, None, skip=lambda j, i: j >= 2 and toe(i))
    # sole: a slim plate that peeks out a little in front
    def so(t, o): return k(t, o) + np.where((t % 4 > 1) & (t % 4 < 2), .055 * (o > 0), 0)
    ringgrid(M, .5, .5, LT, [(-.895, 657), (-.90, 660), (-.995, 680)], lambda t, y, j: so(t, (.0, .085, .085)[j]), lambda t: np.clip(t, 0, 4) * 160, None)
    x, z = outline(LT[:-1], .5, .5, so(LT[:-1], .085)); V = np.stack([x, 0 * x - .995, z], 1); M.add(np.vstack([V, [[0, -.995, 0]]]), np.tile([300, 676], (len(V) + 1, 1)), [(i, (i + 1) % len(V), len(V))[::-1] for i in range(len(V))])
    return M.finish()

def guard():
    """symmetric front/back so one mesh serves both arms (turn it 180 degrees)"""
    M = Mesh('ArmGuard', 'Arm'); py = lambda y: 688 + (-.10 - y) * 160; k = lambda t, o: legoff(t, o) * np.where((t % 4 > 2) & (t % 4 < 3), .55, 1)
    ro = [(-.10, 0), (-.11, .03), (-.225, .045), (-.235, .075), (-.63, .066), (-.64, .040), (-.76, .036), (-.775, 0)]
    ringgrid(M, .5, .5, LT, [(y, py(y)) for y, _ in ro], lambda t, y, j: k(t, ro[j][1]), lambda t: np.clip(t, 0, 4) * 160, None)
    M.box((.565, -.43, 0), (.60, .50, .055), (644, 640, 96, 120), rot=rot_y(-90), taper=.88); return M.finish()

def wrap():
    M = Mesh('ArmWrap', 'Arm'); py = lambda y: 822 + (-.10 - y) * 160; rows, o = [(-.10, py(-.10))], [0.]
    for i in range(5): a = -.105 - i * .134; rows += [(a, py(a)), (a - .128, py(a - .128))]; o += [.018, .044]
    ringgrid(M, .5, .5, LT, rows, lambda t, y, j: legoff(t, o[j]) * np.where((t % 4 > 2) & (t % 4 < 3), .5, 1), lambda t: np.clip(t, 0, 4) * 160, None); return M.finish()

def headband(r=.625):
    PF = True; M = Mesh('Headband', 'Head'); p = np.linspace(0, 2 * np.pi, 21); C = lambda rr, y: np.stack([np.sin(p) * rr, np.full_like(p, y), np.cos(p) * rr], 1); U = p / 2 / np.pi * 640     # starts at the back
    M.grid([C(r - .03, .115), C(r + .012, .10), C(r + .018, 0), C(r + .008, -.095), C(r - .03, -.105)][::1], U, [428, 432, 446, 460, 464])
    a = np.radians(np.linspace(-29, 29, 7)); rr = r + .052; F = lambda q, y, k=1.: np.stack([-np.sin(a * k) * -1 * q, np.full_like(a, y), -np.cos(a * k) * q], 1)
    X = np.linspace(844, 1020, 7); G = [F(r + .01, .122, .99), F(rr, .108, .97), F(rr, -.108, .97), F(r + .01, -.122, .99)]
    M.grid(G, X[::-1], [90, 94, 156, 160], flip=PF);
    for s in (1, -1): e = 0 if s < 0 else -1; q = np.stack([G[i][e] for i in range(4)]); M.add(q, [(X[3], 92), (X[3], 95), (X[3], 155), (X[3], 159)], [(0, 1, 2), (0, 2, 3)] if s > 0 else [(0, 2, 1), (0, 3, 2)])
    M.box((0, 0, r - .0), (.17, .17, .085), (712, 428, 48, 44), rot=rot_y(180), taper=.7)
    for s, L, w in ((1, .74, .15), (-1, .58, .145)):                      # tails, both sides visible
        y = np.linspace(0, -L, 5); x = s * (.05 + .11 * (y / -L) ** .8); z = r + .055 + .07 * np.sin(y / -L * 2.4) + .015 * s; w_ = w * np.linspace(.62, 1.05, 5)
        l, q = np.stack([x + w_ / 2, y, z], 1), np.stack([x - w_ / 2, y - .02 * s, z + .015], 1); P = np.stack([l, q], 1); v = 428 + (y / -L) * 198
        M.grid(P, [644, 708], v, flip=True); M.grid(P - [0, 0, .012], [644, 708], v)
    return M.finish()

def thigh():
    M = Mesh('ThighPouch', 'Right Leg'); py = lambda y: 688 + (-.10 - y) * 160
    for y0 in (.60, .30): ringgrid(M, .5, .5, LT, [(y0, 396), (y0 - .004, 398), (y0 - .10, 414), (y0 - .104, 416)], lambda t, y, j: legoff(t, .028 if j in (1, 2) else 0) * np.where((t % 4 > 2) & (t % 4 < 3), .5, 1), lambda t: t * 140, None)
    M.box((.515, .42, 0), (.40, .50, .12), (768, 428, 120, 140), rot=rot_y(-90), taper=.9); return M.finish()

BUILD = dict(Vest=vest, Belt=belt, Boots=boots, ArmGuard=guard, ArmWrap=wrap, Headband=headband, ThighPouch=thigh)
def place(m, tex):
    """preview copies on the body"""
    out = []; b = m.preview(tex); v, n, uv, f, tx, l = b; T = lambda d: (v @ rot_y(d).T, n @ rot_y(d).T)
    if l == 'Leg': return [(v, n, uv, f, tx, 'Right Leg'), (v, n, uv, f, tx, 'Left Leg')]
    if l == 'Arm': return [(v, n, uv, f, tx, 'Right Arm'), (*T(180), uv, f, tx, 'Left Arm')]
    if l == 'Head': return [(v + [0, .16, 0], n, uv, f, tx, 'Head')]
    return [b]

if __name__ == '__main__':
    import os, sys; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = Atlas()
    if 'geo' in sys.argv and os.path.exists(ROOT + '/models/kurai_cloth_a_color.png'):
        im = np.asarray(Image.open(ROOT + '/models/kurai_cloth_a_color.png'), float) / 255; A.c, A.t = im[..., :3], im[..., 3]
    else: paint_a(A); A.save(ROOT + '/models/kurai_cloth_a')
    ms = {n: f() for n, f in BUILD.items()}; print({n: m.tris for n, m in ms.items()}, 'fighter', sum(ms[n].tris * k for n, k in dict(Vest=1, Belt=1, Boots=2, ArmGuard=2, Headband=1).items()))
    from preview import sheet, RUN
    tx = A.tinted('#7c8a63'); tris = sum((place(ms[n], tx) for n in ('Vest', 'Belt', 'Boots', 'ArmGuard', 'Headband', 'ThighPouch')), [])
    sheet(ROOT + '/templates/fighter_leaf_shirt.png', ROOT + '/templates/fighter_leaf_pants.png', ROOT + '/checks/fighter3d.jpg', tris=tris)
    glb(list(ms.values()), ROOT + '/models/kurai_cloth_a.glb')
