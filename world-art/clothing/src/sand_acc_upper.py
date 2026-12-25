"""sand_acc_upper 2026-12-25: shoulder, arm and head accessories of the Sand outfits 52, 49, 9, 8, 10 and 53. One sheet: painted at 2048, 1024 in the game.
build_sau.ps1 [-Paint] [-Looks ..]      tools: acc_42.py, acc_46.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ.
Arm space: the torso side is at x -.5, the shoulder joint at y .5. Everything on a shoulder belongs to the ARM and stays outside x -.5, so it turns with a raised arm, away from the head."""
import acc_42 as B
from acc_42 import *
A = B.A; Q = A.Q = 'sand_acc_upper'; SETS.clear()
# name: width, height (1/64 stud), pixels per unit at 2048
A.SPEC = SPEC = dict(pl1=(92, 48, 6.6), pl2=(88, 28, 6.6), rnd=(92, 60, 6.6), stp=(64, 9, 6.6), crd=(96, 6, 6.6), riv=(20, 20, 5), grd=(128, 48, 6.6), dcl=(128, 84, 6), bnd=(128, 15, 6.6), plt=(42, 18, 9), knt=(24, 24, 6), tlb=(16, 36, 6.6), vei=(66, 84, 6.4), cpd=(128, 48, 6.4), cpb=(128, 13, 6.6))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
DARK, CORD, METAL = '#463c38', '#7d6a55', '#8c8f8a'
def lea(p, a, b): cel(p.c, .26); p.done(weave=0, dirt=.05, wear=.35, sun=.16, relief=1.5, rough=.62, pad=14, shade=lerp(a, b, p.c.y / p.c.h))
def calm(c, a=.8): c.ripple(.20 * a, 9, 10); c.H += .025 * c.noise(1.1, 1.3); c.C = np.clip(c.C * (1 + (.030 * c.noise(9, 10))[..., None]), 0, 1)
def rivp(c, x, y, r=2.1):
    """dull rivet, painted; a low cone of the model sits on it"""
    d = np.hypot(c.x - x, c.y - y); c.D *= 1 - .42 * np.exp(-((d - r - .35) / .5) ** 2); m = sstep(r + .15, r - .2, d); c.layer(m, METAL, .5, tint=0, metal=1, shadow=.4); c.H += 1.1 * np.clip(1 - (d / r) ** 2, 0, 1) ** .5
# ---------------------------------------------------------------- paint
RIV = dict(pl1=((80, 35), (52, 37)), pl2=((78, 18),), rnd=((82, 26), (60, 44)))
def edge_(c, pts, w=2.2):
    """cut leather edge, a little darker, one line of stitches inside it"""
    d, _, _ = c.dist(pts); m = sstep(w + .3, w - .3, np.abs(d)); c.D *= 1 - .16 * m; c.H -= .5 * m; ink(c, pts, .5, .25)
def paint_plates():
    """x 0 = middle of the outside, right edge = front and back edge (mirrored); y down"""
    for n, sd in (('pl1', 5201), ('pl2', 5202), ('rnd', 5203)):
        p, c = new(n, sd, False, 1.3, HIDE); calm(c, .5); w, h = c.w, c.h; c.D *= .97 + .07 * np.exp(-((c.x - 24) / 16) ** 2); o = [(w, -4), (w, h), (-4, h)]; edge_(c, o); stitches(c, [(w - 4.2, -4), (w - 4.2, h - 4.2), (-4, h - 4.2)], (0,), 2.6, 1.5, .42)
        crease(c, w * .25, h * .35, w * .45, h * .5, .5, 2.2); [rivp(c, x, y) for x, y in RIV[n]]; lea(p, 1.05, .94)
    p, c = new('stp', 5204, False, 1.0, DARK, 0); A.hide(c, .5); c.H += .8 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (66, y)], (0,), 2.6, 1.4, .4, col='#7d6a58') for y in (1.6, c.h - 1.6)]; lea(p, 1.05, .95)
    p, c = new('crd', 5205, True, .8, CORD, 0); q = (c.x / 4.8 + c.y / 7) % 1; c.H += 1.2 * np.sin(np.pi * S01(c.y / 6)) + .7 * np.sin(np.pi * q) ** .6; c.D *= 1 - .34 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); p.done(weave=.03, dirt=.08, wear=.3, rough=.9, pad=14)
    p, c = new('riv', 5206, False, .8, METAL, 0); c.M[:] = 1; c.H += .05 * c.noise(3, 3); p.done(dirt=.08, wear=.3, pad=14)
SL = 126.4          # the slit of the guard starts here; 128 = middle of the closing, 0 = the other side of the arm
LACE = (9.5, 19.5, 29.5, 39.5)
def paint_guard():
    p, c = new('grd', 5210, False, 1.6, HIDE); calm(c, 1.1); w, h = c.w, c.h; m = c.rect(SL, -5, 140, h + 5, 0, .3); c.layer(m, '#2f2826', -.4, tint=0, shadow=0)
    f = c.rect(SL - 9, -5, SL, h + 5, 0, .3); c.layer(f, HIDE, .9, keep=.7, shadow=.45); stitches(c, [(SL - 8, -2), (SL - 8, h + 2)], (0,), 2.6, 1.4, .42)
    for y in (3., h - 3.): stitches(c, [(-2, y), (SL - 9, y)], (0,), 2.6, 1.4, .42)
    for y in LACE: q = np.hypot(c.x - SL + 4, c.y - y); g = sstep(1.5, 1.2, q); c.H -= .9 * g; c.shade(g, .25); c.D *= 1 - .3 * np.exp(-((q - 1.8) / .4) ** 2)
    crease(c, 84, 20, 60, 26, .8, 2.2); crease(c, 30, 30, 52, 34, .8, 2.2); lea(p, 1.05, .92)
def paint_cloths():
    # head cloth: x 0 = middle of the back, 128 = forehead; y 0 crown, 34 = under the band, 84 = hem at the back. Mirrored
    p, c = new('dcl', 5220, False, 2.6); c.ripple(.26, 10, 9); w, h = c.w, c.h
    for x, x1, a in ((4, 5, 1.3), (17, 20, 1.6), (31, 35, 1.5), (46, 50, 1.6), (61, 66, 1.3), (75, 79, 1.1)): c.fold((x, 36), (x1, 80), w=2.6, amp=a, taper=(.30, .06))
    for x, x1 in ((22, 34), (58, 66), (98, 92)): c.fold((x, 33), (x1, 13), w=2.4, amp=1.0, taper=(.35, .04))
    stitches(c, [(-2, h - 3), (130, h - 3)], (0,)); fine(p, 1.04, .94, celshade=.22)
    # hanging cloth of 9: full width, y 0 = under the headband
    p, c = new('vei', 5221, False, 2.4); c.ripple(.24, 11, 8); w, h = c.w, c.h
    for x, x1, y1, a in ((26, 9, 78, 1.5), (30, 22, 74, 1.3), (35, 40, 80, 1.4), (40, 56, 76, 1.5)): c.fold((x, 0), (x1, y1), w=2.5, amp=a, taper=(.42, .05))
    stitches(c, [(2.6, -2), (2.6, h - 3), (w - 2.6, h - 3), (w - 2.6, -2)], (0,)); fine(p, 1.0, .97, celshade=.22)
    # dark band, always dark
    p, c = new('bnd', 5222, False, 1.4, DARK, 0); r = np.random.default_rng(52); [c.fold((x, r.uniform(3, 12)), (x + r.uniform(24, 44), r.uniform(3, 12)), w=1.2, amp=.9, taper=(.25, .08)) for x in np.arange(-6, 124, 20.)]; [stitches(c, [(-2, y), (130, y)], (0,), 2.6, 1.4, .4, col='#6b5c54') for y in (1.6, 13.4)]; fine(p, 1.05, .93, celshade=.16)
    p, c = new('knt', 5223, False, 1.4, DARK, 0); c.H += 1.8 * np.sin(np.pi * S01(c.x / 24)) + 1. * np.sin(np.pi * S01(c.y / 24)); [c.fold((q, 0), (12 + (q - 12) * .5, 24), w=1.4, amp=.9, taper=(.2, .2)) for q in (6, 17)]; fine(p, 1.08, .92, celshade=.12)
    p, c = new('tlb', 5224, False, 1.5, DARK, 0); [c.fold((8 + q * .3, 0), (8 + q, 32), w=1.8, amp=1.1, taper=(.4, .1)) for q in (-4, 3)]; fine(p, .97, 1.05, celshade=.18)
    # plate: x across, six rivets
    p, c = new('plt', 5225, False, .9, METAL, 0); w, h = c.w, c.h; c.M[:] = 1; c.H += .04 * c.noise(6, 4); c.C = np.clip(c.C * (1 + (.05 * c.noise(7, 9))[..., None]), 0, 1); d = np.minimum(np.minimum(c.x, w - c.x), np.minimum(c.y, h - c.y)); c.D *= 1 - .22 * np.exp(-((d - 1.5) / .4) ** 2)
    for x in (4.2, w - 4.2):
        for y in (4.3, 9, 13.7): q = np.hypot(c.x - x, c.y - y); c.D *= 1 - .45 * np.exp(-((q - 1.25) / .3) ** 2); c.H += .9 * np.clip(1 - (q / 1.15) ** 2, 0, 1) ** .5
    p.done(dirt=.04, wear=.3, pad=14, sun=.12)
def paint_cap():
    """x 0 = middle of the back, 128 = forehead; y 0 = crown. Six panels. Mirrored"""
    p, c = new('cpd', 5230, False, 2.2); c.ripple(.24, 8, 8); h = c.h; [seamline(c, [(x, 5), (x, h + 4)], (1.6,), .5, .7, .34) for x in (21.3, 64, 106.7)]; q = ((c.x + 21.3) % 42.7) / 42.7; c.H += .6 * np.sin(np.pi * q) ** .7; crease(c, 78, 40, 90, 33, .8, 2.3); crease(c, 34, 42, 46, 36, .8, 2.3); fine(p, 1.05, .95, celshade=.18)
    p, c = new('cpb', 5231, False, 1.4); c.ripple(.20, 9, 4); c.H += .7 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (2., c.h - 2.)]; fine(p, 1.05, .97, celshade=.14)
PAINTERS = [paint_plates, paint_guard, paint_cloths, paint_cap]
# ---------------------------------------------------------------- shoulders
def plate(M, pc, rows, e, bow=None, cols=9, th=.036, pw=1.):
    """stiff plate bent round the outside of the shoulder. rows: y, distance from the arm, size towards the neck, size front/back, how far the front and back edge lie higher (rounds the lower contour), place on the painting. e = how far round it goes (.5 = the corner)"""
    k = np.array([0, .24, .43, .57] if cols == 9 else [0, .20, .36, .46, .54, .66] if cols == 13 else [0, .43, .57]); r = np.r_[k, (.57 + e) / 2 + .02, e]; R = np.r_[-r[:0:-1], r]; xi = 1 - e; s = np.abs(R) / e; G = []
    for y, o, sx, sz, up, _ in rows: x, z = outline((R + .5) % 4, .5, .5, o * (1.05 - .15 * (np.abs((R + .5) % 1 - .5) * 2) ** 3)); G.append(np.stack([xi + (x - xi) * sx, y + up * s ** 2.4, z * sz], 1))
    G = np.array(G); du, dv = np.gradient(G, axis=1), np.gradient(G, axis=0); N = np.cross(du, dv); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9; m = len(R) // 2; N *= np.sign(N[-2, m, 0]); I = G - th * N; p = P[pc]; X = s * (p.w - .4) * pw; V = np.array([q[5] for q in rows]); x = p.uv(X, 0)[0]; face(M, G, x, p.uv(0, V)[1], 'c')
    ey = p.uv(0, np.array([p.h - .3, p.h - 1.6]))[1]; face(M, [G[-1], I[-1]], x, ey, (0, -1, 0)); face(M, [I[-1], I[-2]], x, p.uv(0, np.array([p.h - 1.6, p.h - 5.]))[1], (-1, 0, 0) if False else -N[-1, m] - A3(0, .3, 0))
    for j in (0, -1): face(M, [G[:, j], I[:, j]], p.uv(np.clip(V, .5, p.w), 0)[0], ey, (-1, 0, 0))
    if len(rows) > 4: face(M, np.stack([I[:4, 0], I[:4, -1]], 1), P['stp'].uv(np.array([4., 60.]), 0)[0], P['stp'].uv(0, np.array([2.5, 3.5, 5, 6.5]))[1], (-1, 0, 0))          # closes the end at the neck
    def at(px, py, f):
        """point and direction at a place on the painting (f = -1 front, 1 back)"""
        q = f * -1 * px / (p.w - .4) / pw * e; return [np.array([np.interp(q, R, [np.interp(py, V, K[:, j, i]) for j in range(len(R))]) for i in range(3)]) for K in (G, N)]
    return at
def stud(M, c, n, r=.036, h=.020):
    """low cone of six faces"""
    p = P['riv']; n = vg.un(n); a = vg.un(np.cross(n, (0, 1, 0))); b = np.cross(a, n); t = np.linspace(0, 2 * np.pi, 7); G = [c + r * (np.cos(t)[:, None] * a + np.sin(t)[:, None] * b) - n * .004, np.repeat((c + n * h)[None], 7, 0)]; q = np.array([6., .3]); X, Y = p.uv(10 + q[:, None] * np.cos(t), 10 + q[:, None] * np.sin(t)); V = np.vstack([G[0][:-1], G[1][:1]]); U_ = np.stack([np.r_[X[0][:-1], X[1][0]], np.r_[Y[0][:-1], Y[1][0]]], 1); F = np.array([(i, (i + 1) % 6, 6) for i in range(6)]); g = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); M.add(V, U_, F if (g @ n).sum() > 0 else F[:, ::-1])
def studs(M, at, pc): [stud(M, *at(x, y, f)) for x, y in RIV[pc] for f in (1, -1)]
def inner(M, y, o, h=.12):
    """leather strap under the arm, holds the plates"""
    sheet(M, Half(P['stp']), .5, .5, [1.60, 1.97, 2.03, 2.97, 3.03, 3.40], [y, y - h], limb_off([(y, o), (y - h, o)], .55), y, gain=0, kv=9 / (h * 64), uf=lambda t: 32 + (np.clip(np.abs(np.asarray(t, float) - 2.5), 0, 1) * 62 + .5))
def layerplates(M):
    """Sand 52: four stiff plates, each lies over the next one"""
    a = plate(M, 'pl1', [(1.195, .10, .52, .0, 0, 1), (1.178, .105, .82, .58, 0, 14), (1.095, .135, .985, .95, 0, 23), (.94, .172, 1, 1, 0, 32), (.755, .206, 1, 1, .02, 47.6)], 1.42); studs(M, a, 'pl1')
    for rows, e, nc in (([(.80, .128, 1, 1, 0, .4), (.67, .160, 1, 1, .01, 14), (.545, .192, 1, 1, .02, 27.6)], 1.36, 9), ([(.59, .118, 1, 1, 0, .4), (.46, .150, 1, 1, .01, 14), (.335, .182, 1, 1, .02, 27.6)], 1.28, 7), ([(.38, .112, 1, 1, 0, .4), (.25, .142, 1, 1, .01, 14), (.125, .172, 1, 1, .02, 27.6)], 1.20, 7)): studs(M, plate(M, 'pl2', rows, e, cols=nc), 'pl2')
def twinplates(M):
    """Sand 49: two plates with a round lower edge, tied over the shoulder with cord"""
    a = plate(M, 'pl1', [(1.175, .085, .52, .0, 0, 1), (1.158, .09, .82, .58, 0, 14), (1.08, .118, .985, .95, 0, 23), (.92, .152, 1, 1, .05, 32), (.665, .190, 1, 1, .17, 47.6)], 1.40); studs(M, a, 'pl1')
    b = plate(M, 'pl2', [(.76, .108, 1, 1, .02, .4), (.58, .142, 1, 1, .08, 14), (.375, .178, 1, 1, .19, 27.6)], 1.28); studs(M, b, 'pl2')
    for z in (.15, -.15): cord(M, 'crd', [(-.14, 1.145, z), (-.22, 1.172, z), (-.41, 1.174, z), (-.475, 1.105, z), (-.53, 1.045, z)], [(.2, 1, 0), (0, 1, 0), (-.2, 1, 0), (-.8, .6, 0), (-1, .1, 0)], .055, .028)
def roundcap(M):
    """Sand 9: one round cap per shoulder, two rivets in front and behind"""
    a = plate(M, 'rnd', [(1.175, .085, .50, .0, 0, 1), (1.155, .09, .82, .60, 0, 14), (1.07, .120, .985, .95, .0, 23), (.90, .152, 1, 1, .03, 32), (.68, .172, 1, 1, .10, 45), (.47, .172, 1, 1, .27, 59.6)], 1.40, cols=13); studs(M, a, 'rnd')
def cord(M, pc, pts, nr, wd, th=.02):
    """cheap cord that lies on something: a ridge of two faces"""
    p = P[pc]; q = np.asarray(pts, float); m = np.asarray(nr, float); m = m / np.linalg.norm(m, axis=1, keepdims=True); d = np.gradient(q, axis=0); a = np.cross(d, m); a /= np.linalg.norm(a, axis=1, keepdims=True); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))] * 64 + 1; G = np.array([q + a * wd / 2 - m * .006, q + m * th, q - a * wd / 2 - m * .006])
    for i in range(len(q) - 1): face(M, G[:, i:i + 2], p.uv(s[i:i + 2], 0)[0], p.uv(0, np.array([.5, p.h / 2, p.h - .5]))[1], m[i] + m[i + 1])
# ---------------------------------------------------------------- forearm
TC = 1.30          # the closing: in front, a little to the outside
def laceguard():
    """Sand 8: leather round the right forearm, laced"""
    M = Mesh('LaceGuardR', 'Right Arm'); T = np.array([TC, 1.5, 1.74, 1.97, 2.03, 2.5, 2.97, 3.03, TC + 2, 3.6, 3.97, 4.03, 4.5, 4.97, 5.03, TC + 4]); uf = lambda t: 128 - np.abs((np.asarray(t, float) - TC + 2) % 4 - 2) * 64 * -1 * -1; o = [(-.085, .070), (-.10, .094), (-.17, .100), (-.50, .092), (-.76, .084), (-.80, .080), (-.815, .058)]; f = limb_off(o, .75)
    top = -.040; KV = 47.6 / (.775 * 64); sheet(M, P['grd'], .5, .5, T, [y for y, _ in o], f, top, gain=.8, kv=KV, tuck=(1, 1), uf=lambda t: np.clip(uf(t), .3, 127.7), med=MED(P['grd']), yf=lambda t, y: np.full(len(t), y, float) + .045 * S01((y + .30) / .2) * np.cos((np.asarray(t) - TC) * np.pi / 2))
    def on_(t, y): t = np.asarray(t); q = f(t, y); x, z = outline(np.atleast_1d(t % 4), .5, .5, np.atleast_1d(q)); return A3(x[0], y, z[0])
    ys = [top - v / 64 / KV for v in LACE]; n = (0, 0, -1); h = 4.2 / 64; up = A3(0, 0, -.016)
    yy = lambda y: y
    for i in range(3):
        for s in (1, -1): a, b = on_(TC - s * h, yy(ys[i])) + up, on_(TC + s * h, yy(ys[i + 1])) + up; m = (a + b) / 2 + A3(0, 0, -.012 - .006 * s); cord(M, 'crd', [a, m, b], [n] * 3, .058, .030)
    a, b = (on_(TC - s * h, yy(ys[0])) + up for s in (1, -1)); cord(M, 'crd', [a, (a + b) / 2 + A3(0, 0, -.01), b], [n] * 3, .058, .030)
    a, b = (on_(TC - s * h, ys[-1]) + up for s in (1, -1)); k = (a + b) / 2 + A3(0, 0, -.022); cord(M, 'crd', [a, k, b], [n] * 3, .058, .030); pillow(M, P['crd'], k + A3(0, 0, -.0), (.075, .070, .045), E3, (2, 2), 0.)
    for s, L in ((1, .15), (-1, .20)): cord(M, 'crd', [k + A3(s * .012, -.02, -.030), k + A3(s * .040, -.02 - L * .5, -.026), k + A3(s * .050, -.02 - L, -.004)], [n] * 3, .050, .028)
    return M.finish(58)
# ---------------------------------------------------------------- head
HC = np.r_[-np.pi, -2.62, -2.25, -1.93, -1.5, -1.05, -.68, -.34, 0, .34, .68, 1.05, 1.5, 1.93, 2.25, 2.62, np.pi]
def crown(M, pc, rows, a=HC, gain=.6):
    """closed cloth over the skull. rows: height, radius, place on the painting"""
    p = P[pc]; X = np.clip(np.abs(a) / np.pi * p.w, .3, p.w - .3); G = []
    for y, r, v in rows: e = (p.rel(X, np.full(len(a), v)) - MED(p)) * min(1, v / 24) * gain; G.append(np.stack([np.sin(a) * (r + e), 0 * a + y, np.cos(a) * (r + e) + .01], 1))
    G = np.array(G); vg.flat(M, G, p.uv(X, 0)[0], p.uv(0, np.array([q[2] for q in rows]))[1], (0, 0, 1)); return G
def hoop(M, pc, y0, y1, r, a=HC, d=.022, tilt=None):
    """band round the head with a rounded edge; tilt(a) = how much higher it sits"""
    p = P[pc]; X = np.clip(np.abs(a) / np.pi * p.w, .3, p.w - .3); t = tilt(np.abs(a)) if tilt else 0 * a; h = y0 - y1; G = np.array([np.stack([np.sin(a) * (r + o), y + t, np.cos(a) * (r + o) + .01], 1) for y, o in ((y0, -.030), (y0 - .012, d), (y1 + .012, d), (y1, -.030))]); vg.flat(M, G, p.uv(X, 0)[0], p.uv(0, np.array([.4, 1.4, p.h - 1.4, p.h - .4]))[1], (0, 0, 1))
BY0, BY1 = .515, .285          # band of the head cloth
def desertcloth():
    """Sand 10: linen over the head, dark band, open round the face, short at the neck. The hanging part does not move: it stops at the shoulders and clear of the back"""
    M = Mesh('DesertCloth', 'Head'); crown(M, 'dcl', [(.745, .02, .3), (.735, .24, 8), (.705, .44, 15), (.635, .585, 22), (.52, .664, 28), (.42, .672, 33)])
    hoop(M, 'bnd', BY0, BY1, .686); p = P['dcl']; a = np.array([-1.98, -1.72, -1.42, -1.10, -.78, -.46, -.15, .15, .46, .78, 1.10, 1.42, 1.72, 1.98]); b = np.abs(a); X = np.clip(b / np.pi * 128, .3, 127); low = np.interp(b, [0, .5, .8, 1.1, 1.42, 1.98], [-.58, -.52, -.37, -.27, -.25, -.27]); wv = np.where(np.arange(14) % 2 == 0, 1., -1.) * np.where(np.arange(14) < 7, 1, -1); G = []
    for q, r, w in ((0, .672, 0), (.22, .712, .004), (.55, .778, .012), (.97, .812, .026), (1., .806, .026)):
        y = lerp(.34, low, q); e = (p.rel(X, np.full(len(a), 34 + q * 49)) - MED(p)) * .5 * (0 < q < 1); rr = r + w * wv + e + .020 * q * np.exp(-(b / .6) ** 2); G.append(np.stack([np.sin(a) * rr, y, np.cos(a) * rr + .01], 1))
    G = np.array(G); I = G - np.stack([np.sin(a), 0 * a, np.cos(a)], 1) * .024; V = np.array([34, 45, 61, 82, 83.6]); x, y = p.uv(X, 0)[0], p.uv(0, V)[1]; c = G.shape[1] // 2; vg.flat(M, G, x, y, (0, 0, 1)); J = I[[1, 2, 4]]; g = np.cross(J[1, c] - J[1, c - 1], J[1, c] - J[0, c]); M.grid(J, x, y[[1, 2, 4]], flip=bool(g @ A3(0, 0, -1) > 0) != vg.FL)
    face(M, [G[-1], I[-1]], x, p.uv(0, np.array([83.6, 82]))[1], (0, -1, 0)); [face(M, np.stack([G[:, j], I[:, j]], 1), p.uv(np.array([X[j], X[j] - 2]), 0)[0], y, (0, 0, -1)) for j in (0, -1)]
    k = A3(0, .395, .725); pillow(M, P['knt'], k, (.20, .20, .10), rot_y(180), (3, 3), .6)
    for s, L in ((1, .42), (-1, .36)): A.st(M, 'tlb', [k + A3(s * .03, -.02, .055), k + A3(s * .09, -.14, .075), k + A3(s * .15, -.14 - L * .5, .092), k + A3(s * .19, -.14 - L, .105)], [(s * .1, .2, 1), (s * .15, 0, 1), (s * .15, 0, 1), (s * .15, 0, 1)], [.085, .165, .175, .10], .022)
    return M.finish(58)
def clothplate():
    """forehead plate that lies on the band of the head cloth; part of its own: with it for shinobi, without it for townspeople"""
    M = Mesh('DesertPlate', 'Head'); n = 9; q = np.linspace(-1, 1, n) * .50; p = P['plt']; yc = (BY0 + BY1) / 2; h = .118; r = .714; Y = [h, h - .006, h - .018, -h + .018, -h + .006, -h]; O = [-.02, .012, .020, .020, .012, -.02]
    s = np.r_[0, .004, np.linspace(.03, .97, 5), .996, 1.]; q = (s - .5) * 2 * .48; e = np.r_[-.032, -.008, np.zeros(5), -.008, -.032]; G = np.array([np.stack([-np.sin(q) * (r + o + e), 0 * q + yc + y, -np.cos(q) * (r + o + e) + .01], 1) for y, o in zip(Y, O)]); face(M, G, p.uv(np.clip(s * p.w, .4, p.w - .4), 0)[0], p.uv(0, np.array([.4, .8, 1.5, 16.5, 17.2, 17.6]))[1], (0, 0, -1)); return M.finish(50)
def napecloth():
    """Sand 9: linen that hangs from under the headband, over long hair. Hair stays on; the top is tucked into the hair"""
    M = Mesh('NapeCloth', 'Head'); p = P['vei']; n = 11; u = np.linspace(-1, 1, n); G = []; R = [(.345, .70, .24, 0, .4, 0), (.27, .925, .29, .008, 5, 0), (.12, .975, .33, .014, 16, 0), (-.12, 1.05, .39, .022, 32, 0), (-.36, 1.19, .45, .028, 48, .01), (-.60, 1.29, .49, .032, 66, .03), (-.82, 1.325, .51, .034, 82, .08), (-.83, 1.32, .51, .034, 83.6, .08)]
    for y, z, hw, w, v, pt in R: e = (p.rel(33 + u * 32, np.full(n, v)) - MED(p)) * .6 * (v > 3); G.append(np.stack([u * hw, y - pt * (1 - np.abs(u)) + .0 * u, z - .09 * hw / .5 * np.abs(u) ** 2.4 + w * np.cos(u * np.pi * 2.5) + e], 1))
    G = np.array(G); I = G - A3(0, 0, .026); x, y = p.uv(33 + u * 32.4, 0)[0], p.uv(0, np.array([r[4] for r in R]))[1]; face(M, G, x, y, (0, 0, 1)); k = [1, 3, 4, 5, 7]; face(M, I[k], x, y[k], (0, 0, -1)); face(M, [G[-1], I[-1]], x, y[[-1, -2]], (0, -1, 0))
    for j, s in ((0, -1), (-1, 1)): face(M, np.stack([G[1:, j], I[1:, j]], 1), p.uv(np.array([33 + u[j] * 32.4, 33 + u[j] * 30]), 0)[0], y[1:], (s, 0, 0))
    return M.finish(58)
def linencap():
    """Sand 53: small cap of six panels with a stitched band"""
    M = Mesh('LinenCap', 'Head'); a = np.linspace(-np.pi, np.pi, 19); t = lambda b: .13 * (1 - np.cos(b)) / 2 - .02; crown(M, 'cpd', [(.800, .02, .3), (.790, .22, 9), (.755, .42, 17), (.680, .575, 26), (.560, .655, 35), (.40, .682, 47)], a, .7); hoop(M, 'cpb', .400, .205, .680, a, .020, t); return M.finish(60)
BB = dict(**two(Q, 'LayerPlates', 'Arm', layerplates, cr=70), **two(Q, 'TwinPlates', 'Arm', twinplates, cr=70), **two(Q, 'RoundCap', 'Arm', roundcap, cr=75), LaceGuardR=(laceguard, Q), DesertCloth=(desertcloth, Q), DesertPlate=(clothplate, Q), NapeCloth=(napecloth, Q), LinenCap=(linencap, Q))
if __name__ == '__main__': run('sand_acc_upper', {Q: (2048, 2048)}, PAINTERS, BB, [])
