"""Second set of 3D parts (coat, cloak, tails, scarf, collar, sash, light armour, blank mask) and atlas B."""
from parts3d_a import *
import parts3d_a as pa

def bigfolds(c, seed, amp=.7, y0=30, y1=None, n=5):
    """a few long soft folds hanging from the shoulders and the belt"""
    r = np.random.default_rng(seed); y1 = y1 or c.h + 8; H0 = c.H.copy()
    for i in range(n): x = (i + .5 + r.uniform(-.25, .25)) * c.w / n; c.fold((x, y0 + r.uniform(-8, 14)), (x + r.uniform(-12, 12), y1), bend=r.uniform(-.05, .05), w=r.uniform(4.5, 7.5), amp=5.0 * amp, skew=2.0, taper=(.05, .35))
    foldshade(c, H0, .075)
def foldshade(c, H0, a):
    """painted shadow in the hollows, soft light on the ridges"""
    q = c.H - H0; q = q - c.blur(q, 14); c.D *= np.clip(1 + a * q, .55, 1.22)
def paint_b(A):
    def shell(y, seed, sims, front, amp=.62):
        c = A.canvas(840, 288, 384, seed, True); f = np.ones_like(c.H); c.layer(f, GREY, 0); folds.add(c, sims[0], 0, amp * 1.5, None, 20, 122, soft=4.5); folds.add(c, sims[1], 40, amp * .8, sstep(62, 92, c.y), 90, 131, soft=5); bigfolds(c, seed, amp); c.woven(f, 1.9, .16)
        for s in (0, 192): m = c.rect(s - 1, 32, s + 65, 37); c.layer(m, TRIM, .8); c.hem(m, .9, .4)
        c.seam([(258, 24), (320, 28), (382, 24)], .5, .5, True, 1.3, True); c.seam([(320, 28), (320, 132)], .6, .5, True, 1.3)
        front(c); m = c.rect(-9, 126, 393, 136); c.layer(m, TRIM, .7); c.hem(m, 1.1, .5); A.put(c, 0, y, dirt=.25, form=lerp(1.08, .88, c.y / c.h)); return c
    def coat_front(c):
        for x0, x1 in ((108, 119), (137, 148)): m = c.rect(x0, -4, x1, 136); c.layer(m, TRIM, 1.0); c.hem(m, 1.1, .5); c.seam([(x0 + 2, 0), (x0 + 2, 134)], .3, .4, True, 0); c.seam([(x1 - 2, 0), (x1 - 2, 134)], .3, .4, True, 0)
        c.seam([(68, 24), (106, 21)], .5, .5, True, 1.2); c.seam([(150, 21), (188, 24)], .5, .5, True, 1.2)
    shell(0, 41, ('toA', 'toB'), coat_front)
    def cloak_front(c):
        ed = [(118, -4), (121, 20), (136, 60), (150, 100), (156, 136)]; o = c.poly([(72, -4)] + ed + [(72, 136)], .2); c.layer(o * c.rect(72, -4, 190, 136), GREY, 1.5, keep=1, shadow=.75); d, _, _ = c.dist(ed); b = sstep(3.2, 2.6, np.abs(d + 1.2)) * c.rect(72, -4, 190, 137); c.layer(b, TRIM, .8); c.seam([(x - 4.4, y) for x, y in ed], .3, .4, True, 1.0)
        for x, y in ((117, 15), (127, 42)): c.layer(sstep(3.4, 3.0, np.hypot(c.x - x, c.y - y)), LEAD, 1.0, tint=0); c.layer(sstep(1.9, 1.5, np.hypot(c.x - x, c.y - y)), MET, .5, tint=0, metal=1)
    shell(488, 42, ('toB', 'toA'), cloak_front, 1.05)
    # shoulder
    c = A.canvas(160, 81, 74, 43); c.layer(np.ones_like(c.H), GREY, 0); c.ripple(.8, 4, 9); c.seam([(0, 19), (74, 19)], .5, .5, True, 1.3, True); m = c.rect(-3, 35, 80, 42); c.layer(m, TRIM, .8); A.put(c, 844, 0, dirt=.05)
    # tail strip, 140 px per stud: front edge on the left, then side, then back
    c = A.canvas(400, 184, 183, 44); c.layer(np.ones_like(c.H), GREY, 0); F = folds.relief('lgA', 4); from scipy.ndimage import zoom
    G = np.concatenate([F, F[::-1] * .4 + F * .6], 0)[:, 60:60 + 732]; G = zoom(G, (c.Hh / G.shape[0], c.W / G.shape[1]), order=1)[:c.Hh, :c.W]; c.H += .8 * c.blur(G, (7, 4.5)); bigfolds(c, 7, .8, -10, None, 4); c.woven(np.ones_like(c.H), 1.9, .16)
    for x0, x1 in ((-3, 7), (177, 186)): m = c.rect(x0, -3, x1, 90); c.layer(m, TRIM, .8); c.hem(m, 1, .5)
    m = c.rect(-3, c.h - 7, 190, c.h + 3); c.layer(m, TRIM, .8); c.hem(m, 1, .5); c.seam([(-2, c.h - 9), (186, c.h - 9)], .3, .4, True, 0); c.seam([(114, 0), (114, c.h)], .5, .5, True, 1.2); A.put(c, 0, 294, dirt=.5)
    # inside of tails and coats: plain dark lining
    c = A.canvas(60, 184, 27, 45); c.layer(np.ones_like(c.H), '#3a383a', 0, tint=0); c.ripple(.8, 12, 3); A.put(c, 404, 294, dirt=.2)
    for y, inn in ((294, 0), (388, 1)):
        c = A.canvas(372, 90, 256, 46 + inn); c.layer(np.ones_like(c.H), '#3a383a' if inn else GREY, 0, tint=1 - inn); c.ripple(1.3, 6, 13); folds.add(c, 'slA', 0, .35, None, 0, 60)
        m = c.rect(-3, -3, 260, 4.5); c.layer(m, TRIM, .9); c.hem(m, 1.1, .5); c.seam([(0, 7), (256, 7)], .3, .4, True, 0) if not inn else None
        for x in (3, 253): m = c.rect(x - 7, -3, x + 7, 70); c.layer(m, TRIM, .7)
        A.put(c, 468, y, dirt=0 if inn else .08, form=lerp(1, .55, c.y / c.h) if inn else None)
    # scarf roll and tail
    c = A.canvas(640, 110, 300, 48, True); c.layer(np.ones_like(c.H), GREY, 0); F = folds.relief('alA', 4); ph = c.x / c.w * 2 * np.pi
    r = np.random.default_rng(9)
    for i in range(9):                                    # loose bunched folds that run across the roll, not along it
        x = i * 300 / 9 + r.uniform(-8, 8); s_ = r.choice([-1, 1]); c.fold((x, -6), (x + s_ * r.uniform(26, 48), 60), bend=r.uniform(-.12, .12), w=r.uniform(4.5, 7), amp=3.0, skew=1.8, taper=(.12, .12))
    c.woven(np.ones_like(c.H), 2.6, .5)
    A.put(c, 0, 782, dirt=0)
    c = A.canvas(90, 240, 27, 49); c.layer(np.ones_like(c.H), GREY, 0); c.fold((7, -6), (10, 60), w=4.5, amp=2.2, taper=(.2, .3)); c.fold((21, -6), (17, 72), w=4, amp=1.8, taper=(.2, .3)); m = c.rect(-2, c.h - 17, 30, c.h - 13); c.layer(m, TRIM, .3); c.woven(np.ones_like(c.H), 1.5, .4); fr = (c.y > c.h - 8 + 1.6 * np.sin(c.x * 2.3)); c.D *= 1 - .62 * (np.abs((c.x / 2.1 + .12 * np.sin(c.y * .9)) % 1 - .5) < .17) * fr; c.H -= .5 * fr; A.put(c, 844, 84, dirt=.3)
    # small collar out / in
    c = A.canvas(512, 60, 256, 50); c.layer(np.ones_like(c.H), GREY, 0); c.ripple(1.1, 5, 11); m = c.rect(-3, -3, 260, 4); c.layer(m, TRIM, .9); c.hem(m, 1, .5); c.seam([(0, 6.5), (256, 6.5)], .3, .4, True, 0); [c.layer(c.rect(x - 6, -3, x + 6, 40), TRIM, .7) for x in (4, 252)]; A.put(c, 0, 896, dirt=0)
    c = A.canvas(512, 44, 256, 51); c.layer(np.ones_like(c.H), '#7f7f7f', 0); c.ripple(.8, 4, 8); A.put(c, 0, 960, dirt=0, form=lerp(1, .5, c.y / c.h))
    # sash, knot, hanging end
    c = A.canvas(500, 44, 384, 52, True); c.layer(np.ones_like(c.H), GREY, 0); ph = c.x / c.w * 2 * np.pi
    for i, y in enumerate((17,)): e = y + 2.2 * np.sin(ph * (2 + i) + i * 2.1); d = c.y - e; c.H += 1.8 * np.where(d > 0, np.exp(-(d / 6) ** 2), np.exp(-(d / 1.2) ** 2)); c.D *= 1 - .10 * np.exp(-((d + 1.2) / 1.6) ** 2)     # one soft turn
    r = np.random.default_rng(4)
    for i in range(16): x = i * 24 + r.uniform(-7, 7); c.fold((x, -3), (x + r.uniform(8, 22), 38), bend=r.uniform(-.1, .1), w=r.uniform(3, 5), amp=1.9, taper=(.15, .15))
    c.woven(np.ones_like(c.H), 2.0, .45); A.put(c, 516, 896, dirt=.05)
    c = A.canvas(60, 60, 18, 53); c.layer(np.ones_like(c.H), GREY, 0); c.fold((2, 4), (16, 14), w=3, amp=1.4); c.fold((3, 15), (15, 5), w=2.4, amp=1.2); c.woven(np.ones_like(c.H), 1.4, .35); c.H += 2 * np.sin(np.pi * c.x / 18) * np.sin(np.pi * np.clip(c.y / 18, 0, 1)); A.put(c, 644, 782)
    c = A.canvas(60, 100, 18, 54); c.layer(np.ones_like(c.H), GREY, 0); c.fold((5, -4), (7, 26), w=3, amp=1.4, taper=(.2, .2)); c.fold((13, -4), (11, 30), w=2.4, amp=1.1, taper=(.2, .2)); c.woven(np.ones_like(c.H), 1.3, .35); fr = c.y > c.h - 5; c.D *= 1 - .6 * (np.abs((c.x / 1.7) % 1 - .5) < .17) * fr; A.put(c, 710, 782, dirt=.3)
    # laced plate armour, front and back
    for y, sd in ((330, 55), (504, 56)):
        c = A.canvas(180, 170, 118, sd); c.layer(np.ones_like(c.H), '#2f2d2f', 0, tint=0); back = sd == 56; cx = 59
        for i, (y0, y1) in enumerate(((94, 112), (77, 95), (60, 78))):                      # three lames, lower ones tucked under
            m = c.poly([(3 + i, y0), (cx, y0 + 3.5), (115 - i, y0), (115 - i, y1), (cx, y1 + 3.5), (3 + i, y1)], .15); c.layer(m, '#777c80', 1.5, metal=1, shadow=.85, sr=2.4); c.hem(m, 1.2, .6)
            for xx in (13, 35, 83, 105): c.layer(c.rect(xx - 2.4, y0 + 4.5, xx + 2.4, y1 + 2, .8), LEA, .9, tint=0); c.layer(sstep(1.2, .9, np.hypot(c.x - xx, c.y - (y0 + y1) / 2 - 1.5)), MET, .6, tint=0, metal=1)
        m = c.poly([(3, 2), (30, -3), (88, -3), (115, 2), (113, 44), (100, 57), (cx, 66), (18, 57), (5, 44)], .15); c.layer(m, '#7e8387', 1.8, metal=1, shadow=.85, sr=2.6); c.hem(m, 2.0, 1.0)
        inn = c.poly([(9, 7), (109, 7), (107, 42), (96, 52), (cx, 60), (22, 52), (11, 42)], .3); c.H -= .7 * np.clip(inn, 0, 1)
        if back: q = c.rect(29, 12, 89, 50, 3); c.layer(q, '#878c90', 1.3, metal=1); c.hem(q, 1.4, .6)
        else: c.H += 2.4 * np.exp(-np.abs(c.x - cx) / 7) * inn; [c.fold((cx + s * 8, 47), (cx + s * 44, 40), bend=.14 * s, w=3, amp=1.4, mask=inn) for s in (1, -1)]
        for xx in (9, 109):
            for yy in (9, 41): c.layer(sstep(1.9, 1.5, np.hypot(c.x - xx, c.y - yy)), MET, .8, tint=0, metal=1)
        A.put(c, 844, y, wear=.3, dirt=.2, form=lerp(1.12, .82, (c.y / c.h * 1.4) % 1))
    # blank mask
    c = A.canvas(180, 200, 78, 57); c.layer(np.ones_like(c.H), '#d9d5ca', 0, tint=1); c.H += .03 * c.noise(1.4, 1.4); cx = 39
    for s in (-1, 1):
        e = c.poly([(cx + s * 6, 36), (cx + s * 15, 31.5), (cx + s * 25, 33), (cx + s * 23, 37.5), (cx + s * 13, 38.6)], .2); c.layer(e, '#101012', -1.4, tint=0, shadow=0); c.D *= 1 - .4 * np.clip(c.blur(e, 1.6) - e, 0, 1)
        c.fold((cx + s * 5, 30), (cx + s * 27, 27.5), bend=-.08 * s, w=1.8, amp=1.0); c.fold((cx + s * 27, 44), (cx + s * 12, 68), bend=.12 * s, w=2.4, amp=.9)
    c.fold((cx, 30), (cx, 54), w=2.2, amp=1.4, skew=1.0); c.seam([(cx - 9, 66), (cx + 9, 66)], .6, .5, False); c.paint(np.clip(c.noise(3, 3) - 1.1, 0, 1), '#8f897b', .5)
    A.put(c, 844, 678, dirt=.35, wear=.3, rough=.55)
    c = A.canvas(50, 96, 24, 71); c.layer(np.ones_like(c.H), LEAD, 0, tint=0); c.hem(c.rect(1, 1, c.w - 1, c.h - 1), 1.2, .8); [c.seam([(x, -2), (x, 60)], .4, .4, True, 0) for x in (3, c.w - 3)]; A.put(c, 786, 788, dirt=.3)     # dark leather shoulder straps of the armour

# ================= geometry
def shellmesh(name, y, hem, gap, fo, bo, collar=None, flare=.0, ys=None):
    """cloth body shell; gap = (tL, tR) strip range left open in front"""
    M = Mesh(name, 'Torso'); side = lambda t: (t % 6 < 1) | ((t % 6 > 3) & (t % 6 < 4))
    ys_ = ys; a, b = gap if gap else (2.0, 2.0); T = np.array([.02, .5, .97, 1.035, 1.25, 1.5, min(1.72, a - .06), a, b, max(2.28, b + .06), 2.5, 2.75, 2.965, 3.03, 3.5, 3.98, 4.035, 4.3, 4.65, 5.0, 5.35, 5.7, 5.965, 6.02]); g = 7
    ys = ys_ or [1.02, .80, .55, .42, .1, -.25, -.65, hem]
    def off(t, yy, j):
        q = t % 6; fr = np.sin(np.pi * np.clip(q - 1, 0, 2) / 2).clip(0) ** .5; bk = np.sin(np.pi * np.clip(q - 4, 0, 2) / 2).clip(0) ** .5
        return np.where(side(t), .016 + .012 * (yy < -.2), np.where(q < 3.5, .035 + fo * fr, .035 + bo * bk) + flare * max(0, (.3 - yy) / 1.3))
    def mod(P, j, t):
        if j == 0: n = np.abs(P[:, 0]) < .42; P[n & (P[:, 2] < 0), 1] = .90; P[n & (P[:, 2] > 0), 1] = .97
        return P
    ringgrid(M, 1, .5, T, [(v, y + (VT - v) * VY) for v in ys], off, lambda t: t * VY, None, skip=lambda j, i: (j < 3 and side(T[i]) and side(T[i + 1])) or (i == g), mod=mod)
    x, z = outline(T, 1, .5, off(T, hem, len(ys) - 1)); x2, z2 = outline(T, 1, .5, .002); M.grid([np.stack([x, 0 * x + hem, z], 1), np.stack([x2, 0 * x + hem + .01, z2], 1)], T * VY, [y + (VT - hem) * VY - 6, y + (VT - hem) * VY], skip=lambda j, i: i == g)
    if gap:                                           # thickness of the open front edges
        for t, fl in ((a, True), (b, False)):
            P = []
            for v in ys: o = off(np.array([t]), v, 1); x, z = outline([t], 1, .5, o); P.append([[x[0], .90 if v == 1.02 else v, z[0]], [x[0], .90 if v == 1.02 else v, -.502]])
            M.grid(P, [t * VY, t * VY + (6 if fl else -6)], [y + (VT - v) * VY for v in ys], flip=not fl)
    for s in (1, -1):
        X = np.array([.40, .44, .72, .975, .99]) * s; Z = np.array([-.585, -.44, -.15, .15, .44, .57]); Y = np.array([1.005, 1.035, 1.045, 1.045, 1.035, 1.005]); P = np.zeros((5, 6, 3))
        for i in range(5): P[i, :, 0] = X[i]; P[i, :, 2] = Z * (1 if i not in (0, 4) else .985); P[i, :, 1] = Y - (.04 if i in (0, 4) else 0)
        M.grid(P, 844 + (Z + .6) / 1.19 * 160, np.array([1, 6, 40, 75, 80]), flip=s > 0)
    if collar: collar(M)
    return M.finish()

def standcollar(M, back, front, r0, r1, uvo, uvi, half=162, n=17):
    ph = np.radians(np.linspace(-half, half, n)); f = lambda p: (1 - np.cos(p)) / 2; top = lambda p: back - (back - front) * f(p) ** 1.6; el = lambda p, rx, rz, y: np.stack([np.sin(p) * rx, y * np.ones_like(p), np.cos(p) * rz], 1)
    U = np.linspace(uvo[0] + 4, uvo[0] + uvo[2] - 4, n); a, b, h = uvo[1], uvi[1], uvo[3]; rows = [el(ph, r1, r1 - .04, top(ph)), el(ph, (r0 + r1) / 2 + .01, (r0 + r1) / 2 - .03, (top(ph) + .985) / 2), el(ph, r0, r0 - .055, .975)]
    inn = [el(ph, r1 - .033, r1 - .073, top(ph) - .004), el(ph, r0 - .03, r0 - .085, .985)]
    M.grid(rows, U, [a + 2, a + h / 2, a + h - 2]); M.grid([rows[0], inn[0]], U, [a + 2, a + 6], flip=True); M.grid(inn, U, [b + 2, b + uvi[3] - 4], flip=True)
    for e, fl in ((0, False), (-1, True)): M.grid([[rows[0][e], inn[0][e]], [rows[2][e], inn[1][e]]], [U[e], U[e] + (5 if e == 0 else -5)], [a + 2, a + h - 2], flip=not fl)

def collar(): M = Mesh('Collar', 'Torso'); standcollar(M, 1.27, 1.09, .56, .70, (0, 896, 512, 60), (0, 960, 512, 44)); return M.finish()
def coat(): return shellmesh('Coat', 0, -1.0, (1.80, 2.20), .055, .05, lambda M: standcollar(M, 1.25, 1.04, .56, .70, (0, 896, 512, 60), (0, 960, 512, 44), half=140), .03)
def cloak(): return shellmesh('Cloak', 488, -1.0, None, .075, .07, lambda M: standcollar(M, 1.50, 1.24, .575, .78, (468, 294, 372, 90), (468, 388, 372, 90), half=158, n=19), .04)
def tail(s):
    """rides on one leg, so a long coat never cuts through a running leg"""
    M = Mesh('CoatTail' + ('R' if s > 0 else 'L'), 'Right Leg' if s > 0 else 'Left Leg')
    # path from the front opening round the outside to the middle of the back (right leg; mirrored for the left)
    pts = lambda o: np.array([(-.12, -.5 - o * .9), (.15, -.5 - o), (.47, -.505 - o * .9), (.505 + o * .6, -.47), (.5 + o * .7, 0), (.505 + o * .6, .47), (.47, .505 + o * .9), (0, .5 + o * 1.15), (-.38, .5 + o * 1.1), (-.51, .5 + o * 1.02)])
    L = np.array([0, .27, .59, .66, 1.13, 1.60, 1.67, 2.14, 2.54, 2.72]) / 2.72 * 396 + 2; ys = [1.0, .70, .30, -.05, -.30]; os_ = [.05, .062, .09, .125, .155]; G = []
    for y, o in zip(ys, os_): p = pts(o); G.append(np.stack([p[:, 0] * s, 0 * p[:, 0] + y, p[:, 1]], 1))
    G = np.array(G); G[-1, 1::2, 1] += .015; V = [294 + (1.0 - y) * 140 for y in ys]
    M.grid(G, L, V, flip=s > 0); c = np.array([0, 0, 0]); IN = G.copy(); IN[..., 0] -= .02 * np.sign(IN[..., 0]) * (np.abs(IN[..., 0]) > .44); IN[..., 2] -= .02 * np.sign(IN[..., 2])
    M.grid(IN[1:], 404 + (L - 2) / 396 * 58, V[1:], flip=s < 0); return M.finish()
def scarf():
    M = Mesh('Scarf', 'Torso'); p = np.linspace(0, 2 * np.pi, 21); f = (1 - np.cos(p)) / 2; G = []
    for i, q in enumerate(np.radians([155, 105, 50, 0, -50, -85])):          # inner top -> over -> outer -> under
        r = .66 + .105 * np.cos(q) + .014 * np.sin(3 * p + i * 1.3); y = 1.135 - .045 * f + .145 * np.sin(q) + .018 * np.sin(2 * p + i); G.append(np.stack([np.sin(p) * r * 1.04, y, np.cos(p) * r - .01], 1))
    M.grid(G, p / 2 / np.pi * 640, np.linspace(784, 890, 6))
    for x0, L, k in ((.20, 1.25, 0), (.42, .95, 1)):
        y = np.linspace(1.06, 1.06 - L, 6); q = (1.06 - y) / L; z = .665 + .05 * np.sin(q * 3) + .05 * q - .04 * k; w = .30 + .05 * q; l = np.stack([x0 + w / 2 + .05 * q, y, z - .01], 1); m = np.stack([x0 + .05 * q + 0 * y, y, z + .035], 1); r = np.stack([x0 - w / 2 + .03 * q, y, z], 1); P = np.stack([r, m, l], 1)
        M.grid(P, [844, 889, 934], 84 + q * 238); M.grid(P - [0, 0, .014], [844, 889, 934], 84 + q * 238, flip=True)
    return M.finish()
def sash():
    M = Mesh('Sash', 'Torso'); T = np.array([.03, .5, .97, 1.04, 1.4, 1.75, 2.25, 2.6, 2.96, 3.03, 3.5, 3.97, 4.04, 4.5, 5, 5.5, 5.96, 6.03]); q = lambda t: np.where((t % 6 < 1) | ((t % 6 > 3) & (t % 6 < 4)), .034, .086 + .045 * np.sin(np.pi * ((t % 6) - np.where(t % 6 < 3, 1, 4)) / 2).clip(0) ** .5)
    ringgrid(M, 1, .5, T, [(-.655, 896), (-.665, 899), (-.80, 918), (-.965, 936), (-.975, 939)], lambda t, y, j: q(t) * (0, 1, 1.12, 1, 0)[j], lambda t: 516 + t * 83, None)
    M.box((-.58, -.80, -.60), (.24, .22, .10), (644, 782, 60, 60), rot=rot_z(12), taper=.72)
    for x, a, L in ((-.66, 9, .30), (-.50, -7, .24)): M.box((x, -.80 - L / 2 - .02, -.61), (.17, L, .03), (710, 782, 60, 100), rot=rot_z(a), taper=.97)
    return M.finish()
def armor():
    M = Mesh('ChestArmor', 'Torso')
    for sg, y0, u in ((-1, 330, 1), (1, 504, 1)):
        X = np.array([-.94, -.90, -.6, -.3, 0, .3, .6, .90, .94]); rows, V = [], []; H = 1.62; o = lambda e: .5 + e + .05 * np.cos(X * 1.45)
        top = np.where(np.abs(X) < .4, .90 if sg < 0 else .97, .99)
        for i in range(5):
            ya, yb = .98 - i * H / 5, .98 - (i + 1) * H / 5 + .006
            for y, e in ((ya, .030), (yb, .056)): yy = np.minimum(y, top) if i == 0 and y == ya else 0 * X + y; z = o(e); z = np.where(np.abs(X) > .93, .5, z); rows.append(np.stack([X * (1 - .06 * (i > 2)), yy, sg * z], 1)); V.append(y0 + (.98 - y) / H * 170)
        U = 844 + (X * sg + .94) / 1.88 * 180 if sg > 0 else 844 + (.94 - X) / 1.88 * 180
        M.grid(rows, U, V, flip=sg < 0 and False or sg > 0 and False or (sg < 0)); z = np.where(np.abs(X) > .93, .5, o(.056)); M.grid([rows[-1], np.stack([rows[-1][:, 0], rows[-1][:, 1] + .01, 0 * X + sg * .5], 1)], U, [y0 + 165, y0 + 169], flip=sg < 0)
    for s in (1, -1):
        X = np.array([.42, .46, .80, .84]) * s; Z = np.array([-.55, -.40, 0, .40, .55]); Y = np.array([.99, 1.045, 1.055, 1.045, .99]); P = np.zeros((4, 5, 3))
        for i in range(4): P[i, :, 0] = X[i]; P[i, :, 2] = Z; P[i, :, 1] = Y - (.045 if i in (0, 3) else 0)
        M.grid(P, 788 + (Z + .6) / 1.19 * 46, [790, 794, 876, 882], flip=s > 0)
        for y in (.18, -.25): M.box((s * 1.0, y, 0), (.96, .11, .022), (516, 899, 100, 14), rot=rot_y(-90 * s), taper=.98)
    return M.finish()
def mask():
    M = Mesh('Mask', 'Head'); a = np.radians(np.linspace(-68, 68, 11)); ys = np.array([.44, .36, .22, .08, -.06, -.20, -.34, -.45]); G = []; half = np.array([.62, .82, .97, 1.0, .97, .86, .66, .38])
    for y, h in zip(ys, half): q = a * h; r = .655 + .012 * np.cos(q * 2) - .05 * max(0, (-y - .25)) - .06 * max(0, y - .28); nose = .035 * np.exp(-(q / .16) ** 2) * np.exp(-((y + .02) / .14) ** 2); G.append(np.stack([np.sin(q) * r, 0 * q + y, -np.cos(q) * (r + nose)], 1))
    G = np.array(G); U = lambda k: 934 - np.sin(a * half[k]) / np.sin(a[-1]) * 88; UV = np.array([U(k) for k in range(8)]); V = 678 + (.46 - ys) / .92 * 200
    M.grid(G, UV, V, flip=True); rim = np.vstack([G[0], G[1:-1, -1], G[-1][::-1], G[1:-1, 0][::-1], G[0][:1]]); inr = rim * [.95, .97, .93]; uu = np.linspace(850, 1018, len(rim)); M.grid([rim, inr], uu, [682, 688], flip=False); return M.finish()
BUILD_B = dict(Collar=collar, Coat=coat, Cloak=cloak, CoatTailR=lambda: tail(1), CoatTailL=lambda: tail(-1), Scarf=scarf, Sash=sash, ChestArmor=armor, Mask=mask)

if __name__ == '__main__':
    import os, sys; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = Atlas()
    if 'geo' in sys.argv: im = np.asarray(Image.open(ROOT + '/models/kurai_cloth_b_color.png'), float) / 255; A.c, A.t = im[..., :3], im[..., 3]
    else: paint_b(A); A.save(ROOT + '/models/kurai_cloth_b')
    ms = {n: f() for n, f in BUILD_B.items()}; print({n: m.tris for n, m in ms.items()})
    from preview import sheet; S, P = ROOT + '/templates/fighter_leaf_shirt.png', ROOT + '/templates/fighter_leaf_pants.png'
    for i, (names, col) in enumerate(((('Coat', 'CoatTailR', 'CoatTailL', 'Scarf', 'Sash'), '#b09a76'), (('Cloak', 'CoatTailR', 'CoatTailL', 'Collar'), '#6a666e'), (('ChestArmor', 'Mask', 'Collar', 'Sash'), '#9aa0a4'))):
        tx = A.tinted(col); sheet(S, P, ROOT + f'/checks/b{i}.jpg', tris=sum((place(ms[n], tx) for n in names), []), size=(560, 780), views=(('f', 24, None), ('b', 200, None), ('run', -40, __import__('preview').RUN)))
    glb(list(ms.values()), ROOT + '/models/kurai_cloth_b.glb')
