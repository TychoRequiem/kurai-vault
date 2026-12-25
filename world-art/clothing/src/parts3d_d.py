"""Village pieces (own shape per village) and atlas C. HalfVest + LegWrap use atlas A, Tunic + CropVest use atlas B."""
from parts3d_b import *
import parts3d_b as pb

def paint_c(A):
    # heavy skirt: two stitched layers with a leather edge
    c = A.canvas(400, 184, 183, 61); f = np.ones_like(c.H); c.layer(f, '#a2a2a2', 0); bigfolds(c, 3, .5, -10, None, 4); c.woven(f, 2.2, .35)
    m = c.rect(-3, -3, 190, 50); c.layer(m, GREY, 2.0, shadow=.75, sr=2.4); c.woven(m, 2.2, .35); c.hem(m, 1.4, .8)
    for y0 in (43, c.h - 8): q = c.rect(-3, y0, 190, y0 + 7.5); c.layer(q, LEA, 1.0, tint=0); c.hem(q, 1.2, .8); c.seam([(-2, y0 + 1.6), (190, y0 + 1.6)], .3, .4, True, 0); c.seam([(-2, y0 + 5.9), (190, y0 + 5.9)], .3, .4, True, 0)
    for x in (-3, 177): q = c.rect(x, -3, x + 9, 90); c.layer(q, TRIM, .8); c.hem(q, 1, .5)
    for x in range(14, 176, 18): c.layer(sstep(1.7, 1.3, np.hypot(c.x - x, c.y - 46.7)), MET, .7, tint=0, metal=1)
    A.put(c, 0, 0, dirt=.5)
    # layered reeds
    c = A.canvas(400, 184, 183, 62); c.layer(np.ones_like(c.H), '#6d6552', 0); r = np.random.default_rng(3)
    for y0 in (52, 26, -4):
        ln = y0 + 34 + 5 * c.noise(.01, .6)[:1] * np.ones_like(c.y); m = (c.y > y0) * sstep(.4, -.4, c.y - ln); c.layer(m, '#b6ab8e', 1.7, shadow=.8, sr=2.2); u = c.x / 2.3 + .35 * np.sin(c.y * .10 + y0) + .25 * c.noise(6, 4); k = np.abs((u % 1) - .5) * 2
        c.H += .7 * (1 - k ** 2) * m; c.D *= 1 - (.26 * k ** 6) * m; c.D *= 1 + (.16 * c.noise(9, .8)) * m
        q = c.rect(-3, y0 + 2, 190, y0 + 5.5); c.layer(q * (y0 > -9), LEA, .8, tint=0); c.hem(q, .9, .5)
    A.put(c, 0, 194, dirt=.45)
    # fur
    c = A.canvas(512, 96, 220, 63, True); c.layer(np.ones_like(c.H), '#b9b5ab', 0); r = np.random.default_rng(8)
    for y in range(-2, 44, 5):
        for x in np.arange(0, 220, 5.5): x0 = x + r.uniform(-2, 2) + (y % 10) * .3; c.fold((x0, y + r.uniform(-1, 1)), (x0 + r.uniform(-4, 4), y + r.uniform(8, 12)), bend=r.uniform(-.2, .2), w=r.uniform(1.0, 1.7), amp=1.1, skew=2.4, taper=(.0, .0))
    c.H += .3 * c.noise(1.6, .4); A.put(c, 404, 0, dirt=.1, relief=1.2)
    # hip cloth with a woven border (plain waves of thread, no sign)
    c = A.canvas(160, 230, 64, 64); c.layer(np.ones_like(c.H), GREY, 0); c.fold((20, -5), (24, 100), w=5, amp=2.4, taper=(.1, .3)); c.fold((45, -5), (40, 100), w=5, amp=2.0, taper=(.1, .3)); c.woven(np.ones_like(c.H), 1.7, .3)
    for x in (-3, 58): q = c.rect(x, -3, x + 9, 100); c.layer(q, TRIM, .7); c.hem(q, .9, .5)
    q = c.rect(-3, c.h - 20, 70, c.h - 6); c.layer(q, '#6f6f6f', .8); c.hem(q, 1, .5); [c.seam([(x, c.h - 13 + 3 * np.sin(x / 64 * 6 * np.pi + p)) for x in np.linspace(-1, 65, 40)], .2, .5, True, 0) for p in (0, np.pi)]
    fr = c.y > c.h - 5; c.D *= 1 - .6 * (np.abs((c.x / 2) % 1 - .5) < .17) * fr; A.put(c, 404, 106, dirt=.35)
    # shoulder cloth round the upper arm + its top
    c = A.canvas(640, 190, 256, 65, True); c.layer(np.ones_like(c.H), GREY, 0); H0 = c.H.copy(); r = np.random.default_rng(12)
    for i in range(9): x = i * 256 / 9 + r.uniform(-6, 6); c.fold((x, -6), (x + r.uniform(10, 30), 84), bend=r.uniform(-.1, .1), w=r.uniform(4, 6.5), amp=3.6, skew=2, taper=(.05, .3))
    foldshade(c, H0, .17)
    c.woven(np.ones_like(c.H), 2.0, .3); q = c.rect(-9, c.h - 13, 265, c.h - 8); c.layer(q, TRIM, .5); c.hem(q, .8, .4); fr = c.y > c.h - 5; c.D *= 1 - .6 * (np.abs((c.x / 2) % 1 - .5) < .17) * fr; A.put(c, 0, 388, dirt=.4)
    c = A.canvas(170, 170, 68, 66); c.layer(np.ones_like(c.H), GREY, 0); c.fold((0, 20), (68, 34), w=5, amp=2.2); c.fold((0, 50), (68, 56), w=5, amp=1.8); c.woven(np.ones_like(c.H), 2.0, .3); A.put(c, 650, 388, dirt=0)

def halfvest():
    """padded vest over the left shoulder only; the edge runs down to the right armpit"""
    M = Mesh('HalfVest', 'Torso'); T = np.array([.02, .5, .97, 1.035, 1.2, 1.42, 1.64, 1.85, 2.15, 2.36, 2.58, 2.8, 2.965, 3.03, 3.5, 3.98, 4.035, 4.3, 4.65, 5.0, 5.35, 5.7, 5.965, 6.02]); side = lambda t: (t % 6 < 1) | ((t % 6 > 3) & (t % 6 < 4))
    x_, z_ = outline(T, 1, .5, 0); front = z_ < 0
    top = np.where(x_ < -.40, 1.02, np.where(front, 1.02 - (x_ + .40) * .54, np.interp(x_, [-.40, .46, 1.0], [.97, .84, .28]))); top = np.where((x_ < -.99) & (np.abs(z_) < .49), .42, top); top = np.where(x_ > .985, .27, top)
    q = lambda t: t % 6
    def off(t, j): fr = np.sin(np.pi * np.clip(q(t) - 1, 0, 2) / 2); bk = np.sin(np.pi * np.clip(q(t) - 4, 0, 2) / 2); return np.where(side(t), .018, np.where(q(t) < 3.5, .045 + .062 * fr ** .5, .040 + .045 * bk ** .5)) * (.55 if j == 0 else 1) + np.where(side(t), 0, .014 * (j % 2))
    fr_ = [0, .06, .28, .5, .72, .9, 1]; P, V = [], []
    for j, k in enumerate(fr_): y = top * (1 - k) - .78 * k; x, z = outline(T, 1, .5, off(T, j)); P.append(np.stack([x, y, z], 1)); V.append((VT - y) * VY)
    M.grid(P, T * VY, np.array(V)); x2, z2 = outline(T, 1, .5, .0); M.grid([np.stack([x2, top - .004, z2], 1), P[0]], T * VY, np.array([np.full(24, 244.), np.full(24, 250.)])); M.grid([P[-1], np.stack([x2, 0 * T - .77, z2], 1)], T * VY, [243, 249])
    s = -1; X = np.array([.40, .44, .72, .975, .99]) * s; Z = np.array([-.60, -.44, -.15, .15, .44, .585]); Y = np.array([1.005, 1.045, 1.06, 1.06, 1.045, 1.005]); G = np.zeros((5, 6, 3))
    for i in range(5): G[i, :, 0] = X[i]; G[i, :, 2] = Z * (1 if i not in (0, 4) else .985); G[i, :, 1] = Y - (.05 if i in (0, 4) else 0)
    M.grid(G, 844 + (Z + .6) / 1.19 * 160, np.array([1, 6, 40, 75, 80])); M.box((.44, .20, -.575), (.42, .33, .07), (584, 260, 128, 100), rot=rot_y(-4)); M.box((-.56, -.33, -.565), (.50, .36, .085), (716, 260, 120, 90), rot=rot_z(-4) @ rot_y(4))
    for i, x in enumerate((-.40, -.575, -.75)): z = -.585 + .012 * i; M.tube((x, .62, z), (x, .24, z - .004), .078, (516, 260, 64, 100), n=5, half=(0, 0, -1))
    return M.finish()
def tunic(): return shellmesh('Tunic', 488, -.80, None, .065, .055, lambda M: standcollar(M, 1.16, 1.04, .56, .66, (0, 896, 512, 60), (0, 960, 512, 44)), .02, ys=[1.02, .80, .55, .42, .05, -.40, -.80])
def cropvest(): return shellmesh('CropVest', 488, -.72, None, .075, .06, lambda M: standcollar(M, 1.52, 1.34, .58, .75, (468, 294, 372, 90), (468, 388, 372, 90), half=164, n=19), .05, ys=[1.02, .80, .55, .42, .05, -.35, -.72])
def legwrap():
    M = Mesh('LegWrap', 'Leg'); py = lambda y: 824 + (.47 - y) * 160; rows, o = [(.47, py(.47))], [0.]
    for i in range(4): a = .465 - i * .128; rows += [(a, py(a)), (a - .122, py(a - .122))]; o += [.016, .042]
    ringgrid(M, .5, .5, LT, rows, lambda t, y, j: legoff(t, o[j]) * np.where((t % 2) < 1, .62, 1), lambda t: np.clip(t, 0, 4) * 160, None); return M.finish()
def panel(name, s, ys, os_, v0, jag=0, V=None):
    """layered cloth that rides on one leg"""
    M = Mesh(name + ('R' if s > 0 else 'L'), 'Right Leg' if s > 0 else 'Left Leg')
    pts = lambda o: np.array([(-.40, -.5 - o * 1.1), (-.10, -.5 - o * 1.05), (.18, -.5 - o), (.47, -.505 - o * .9), (.505 + o * .6, -.47), (.5 + o * .7, 0), (.505 + o * .6, .47), (.47, .505 + o * .9), (.18, .5 + o * 1.1), (-.10, .5 + o * 1.1), (-.40, .5 + o * 1.05)])
    L = np.array([0, .30, .58, .87, .92, 1.40, 1.88, 1.93, 2.22, 2.50, 2.80]) / 2.80 * 396 + 2; G = []
    for y, o in zip(ys, os_): p = pts(o); G.append(np.stack([p[:, 0] * s, 0 * p[:, 0] + y, p[:, 1]], 1))
    G = np.array(G); G[-1, 1::2, 1] += jag; V = V or [v0 + 1 + (1.0 - y) * 140 for y in ys]; M.grid(G, L, V, flip=s > 0); IN = G.copy(); IN[..., 0] -= .02 * np.sign(IN[..., 0]) * (np.abs(IN[..., 0]) > .44); IN[..., 2] -= .02 * np.sign(IN[..., 2]); M.grid(IN[1:], L, np.array(V[1:]) * 0 + v0 + 4, flip=s < 0); return M.finish()
def skirt(s): return panel('Skirt', s, [1.0, .665, .655, .36, -.02], [.055, .125, .085, .10, .135], 0)
def reeds(s): return panel('Reeds', s, [1.0, .72, .71, .46, .22], [.055, .14, .105, .15, .19], 194, .05)
def fur():
    M = Mesh('FurCollar', 'Torso'); p = np.linspace(0, 2 * np.pi, 25); f = (1 - np.cos(p)) / 2; G = []; r_ = np.random.default_rng(5)
    for i, q in enumerate(np.radians([160, 110, 60, 15, -30, -80])):
        j = r_.uniform(-.035, .035, 25) * (1 if 0 < i < 5 else 0); j[-1] = j[0]; r = .685 + .17 * np.cos(q) + j; y = 1.13 - .03 * f + .175 * np.sin(q) + j * .8; G.append(np.stack([np.sin(p) * r * 1.05, y, np.cos(p) * r - .01], 1))
    M.grid(G, 404 + p / 2 / np.pi * 512, np.linspace(3, 92, 6)); return M.finish()
def hipcloth():
    M = Mesh('HipCloth', 'Left Leg')
    for sg, L in ((-1, 1.18), (1, 1.05)):
        ys = np.array([1.0, .74, .42, 1.0 - L]); o = np.array([.06, .10, .125, .15]); X = np.array([-.42, -.14, .14, .42]) * -sg - .02
        G = np.array([np.stack([X * (1 + .05 * i), 0 * X + y + (.02 * np.cos(X * 9) if i == 3 else 0), sg * (.5 + e + .025 * np.cos(X * 8 + 1))], 1) for i, (y, e) in enumerate(zip(ys, o))]); V = 106 + (1 - ys) / L * 229; M.grid(G, [404, 457, 510, 563], V); M.grid(G - [0, 0, sg * .016], [404, 457, 510, 563], V, flip=True)
    return M.finish()
def shouldercloth():
    M = Mesh('ShoulderCloth', 'Right Arm'); T = np.array([.03, .30, .70, .97, 1.03, 1.35, 1.65, 1.97, 2.03, 2.5, 2.97, 3.03, 3.35, 3.65, 3.97, 4.03]); t4 = T % 4; inner = (t4 > 2) & (t4 < 3)
    low = np.where(inner, .62, np.interp(t4, [0, .5, 1, 2, 3, 4], [.02, -.10, .02, .42, .42, .02])); low = low + .025 * np.cos(T * 9) * ~inner; P, V = [], []
    for k, o in ((0, .035), (.35, .06), (.7, .095), (1, .135)): y = 1.035 * (1 - k) + low * k; x, z = outline(T, .5, .5, legoff(T, o) * np.where(inner, .25, 1)); P.append(np.stack([x, y, z], 1)); V.append(388 + (1.035 - y) * 160)
    M.grid(P, np.clip(T, 0, 4) * 160, np.array(V)); g = np.array([-.53, -.2, .2, .53]); X, Z = np.meshgrid(g, g); M.grid(np.dstack([X, 1.035 + .035 * (1 - (X / .53) ** 2) * (1 - (Z / .53) ** 2), Z]), 650 + (g + .53) / 1.06 * 170, 388 + (g + .53) / 1.06 * 170, flip=True)
    return M.finish()
BUILD_C = dict(HalfVest=halfvest, Tunic=tunic, CropVest=cropvest, LegWrap=legwrap, SkirtR=lambda: skirt(1), SkirtL=lambda: skirt(-1), ReedsR=lambda: reeds(1), ReedsL=lambda: reeds(-1), FurCollar=fur, HipCloth=hipcloth, ShoulderCloth=shouldercloth)
TEX_C = dict(HalfVest='a', LegWrap='a', Tunic='b', CropVest='b')
if __name__ == '__main__':
    import os, sys; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = Atlas()
    from parts3d_e import paint_c2
    if 'geo' not in sys.argv: paint_c(A); paint_c2(A); A.save(ROOT + '/models/kurai_cloth_c')
    ms = {n: f() for n, f in BUILD_C.items()}; print({n: m.tris for n, m in ms.items()}); glb(list(ms.values()), ROOT + '/models/kurai_cloth_d.glb')