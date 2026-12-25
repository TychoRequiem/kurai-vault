"""Civilian pieces: robes, apron, sleeves, loose trousers, shawl, head cloth, straw sandals. All on the free half of atlas C."""
from parts3d_d import *

def paint_c2(A):
    # robe cloth, hem band at the bottom, front overlap
    c = A.canvas(400, 262, 183, 81); f = np.ones_like(c.H); c.layer(f, GREY, 0); bigfolds(c, 21, .55, -10, None, 5); c.woven(f, 1.8, .2)
    q = c.rect(-3, c.h - 9, 190, c.h + 3); c.layer(q, TRIM, .8); c.hem(q, 1, .5); c.seam([(-2, c.h - 11.5), (190, c.h - 11.5)], .4, .5, True, 0)
    for x in (-3, 176): q = c.rect(x, -3, x + 10, 200); c.layer(q, TRIM, .8); c.hem(q, 1, .5)
    A.put(c, 0, 592, dirt=.45)
    # sleeve / trouser cloth, cuff at the bottom
    c = A.canvas(512, 216, 256, 82, True); f = np.ones_like(c.H); c.layer(f, GREY, 0); bigfolds(c, 22, .5, -10, None, 8); c.woven(f, 1.8, .2)
    q = c.rect(-9, c.h - 13, 265, c.h - 3); c.layer(q, TRIM, .8); c.hem(q, 1, .5); A.put(c, 410, 592, dirt=.35)
    # shawl: soft knit with fringe
    c = A.canvas(512, 120, 220, 83, True); f = np.ones_like(c.H); c.layer(f, GREY, 0); H0 = c.H.copy(); r = np.random.default_rng(5)
    for i in range(10): x = i * 22 + r.uniform(-5, 5); c.fold((x, -6), (x + r.uniform(8, 26), 60), bend=r.uniform(-.1, .1), w=r.uniform(4, 6), amp=2.8, skew=1.8, taper=(.1, .2))
    foldshade(c, H0, .10); c.woven(f, 2.8, .45); q = c.rect(-9, c.h - 15, 265, c.h - 11); c.layer(q, TRIM, .3); fr = c.y > c.h - 7; c.D *= 1 - .6 * (np.abs((c.x / 2.2) % 1 - .5) < .17) * fr; A.put(c, 410, 818, dirt=.25)
    # apron: two halves side by side, pocket, tie at the waist
    c = A.canvas(256, 156, 128, 84); f = np.ones_like(c.H); c.layer(f, '#a6a6a4', 0); H0 = c.H.copy(); [c.fold((x, -5), (x + 3, 90), w=6, amp=2.2, taper=(.05, .3)) for x in (18, 50, 80, 112)]; foldshade(c, H0, .09); c.woven(f, 1.5, .22)
    q = c.rect(-3, -3, 131, 8); c.layer(q, TRIM, .8); c.hem(q, 1, .5); q = c.rect(-3, c.h - 5, 131, c.h + 3); c.layer(q, '#a6a6a4', .6); c.hem(q, 1, .5)
    q = c.rect(74, 22, 116, 52); c.layer(q, '#a6a6a4', 1.2, shadow=.6); c.hem(q, 1.2, .7); A.put(c, 0, 862, dirt=.55)
    # twisted head cloth
    c = A.canvas(400, 70, 200, 85, True); c.layer(np.ones_like(c.H), GREY, 0); H0 = c.H.copy()
    for i in range(18): x = i * 200 / 18; c.fold((x, -4), (x + 24, 40), w=4, amp=2.4, skew=1.8, taper=(.05, .05))
    foldshade(c, H0, .12); c.woven(np.ones_like(c.H), 1.5, .2); A.put(c, 580, 112, dirt=.2)
    # plaited straw
    c = A.canvas(130, 130, 65, 86); c.layer(np.ones_like(c.H), '#8d7c54', 0, tint=0); c.woven(np.ones_like(c.H), 4.2, 1.0); c.D *= 1 + .12 * c.noise(1.2, .5); A.put(c, 580, 196, dirt=.35)
    c = A.canvas(256, 22, 128, 87, True); c.layer(np.ones_like(c.H), '#83724c', 0, tint=0); c.D *= 1 - .30 * (np.abs((c.x / 3.2 + c.y / 5) % 1 - .5) < .14); q = c.rect(-9, 4.6, 140, 6.4); c.D *= 1 - .4 * q; A.put(c, 720, 200, dirt=.3)
    # shawl end
    c = A.canvas(84, 150, 36, 88); c.layer(np.ones_like(c.H), GREY, 0); H0 = c.H.copy(); c.fold((11, -5), (13, 80), w=4.5, amp=2.4, taper=(.1, .2)); c.fold((26, -5), (23, 80), w=4, amp=2, taper=(.1, .2)); foldshade(c, H0, .10); c.woven(np.ones_like(c.H), 2.8, .45); fr = c.y > c.h - 7; c.D *= 1 - .6 * (np.abs((c.x / 2.2) % 1 - .5) < .17) * fr; A.put(c, 932, 592, dirt=.25)

VB = 592 + 260
def robe(n, s, ys, os_): return panel(n, s, ys, os_, 592, 0, V=[max(594, VB - (y - ys[-1]) * 140) for y in ys])
def apron(s):
    M = Mesh('Apron' + ('R' if s > 0 else 'L'), 'Right Leg' if s > 0 else 'Left Leg'); X = np.array([-.5, -.18, .16, .43, .515]) * s; ys, o = [1.0, .62, .22, -.10], [.10, .145, .185, .22]
    G = np.array([np.stack([X * np.array([1, 1, 1, 1, 1 + e * .5]), 0 * X + y, np.array([-.5 - e, -.5 - e, -.5 - e, -.5 - e * .96, -.36])], 1) for y, e in zip(ys, o)])
    U = (128 + np.array([0, 40, 82, 116, 126]) * (1 if s < 0 else -1)); V = 863 + (1 - np.array(ys)) * 139; M.grid(G, U, V, flip=s < 0); M.grid(G + [0, 0, .016], U, V, flip=s > 0); return M.finish()
AT_ = np.array([.03, .35, .65, .97, 1.03, 1.35, 1.65, 1.97, 2.03, 2.97, 3.03, 3.35, 3.65, 3.97, 4.03])
def tubecloth(name, limb, rows, inner):
    M = Mesh(name, limb); ringgrid(M, .5, .5, AT_, [(y, v) for y, o, v in rows], lambda t, y, j: legoff(t, rows[j][1]) * np.where(inner(t % 4), .30, 1), lambda t: 410 + np.clip(t, 0, 4) * 128, None); return M.finish()
arm_in = lambda t: (t > 2) & (t < 3)
leg_in = lambda t: (t % 2) < 1
def widesleeve(): return tubecloth('WideSleeve', 'Arm', [(1.03, .025, 594), (.55, .06, 654), (.05, .115, 722), (-.40, .19, 786), (-.47, .195, 804), (-.45, .165, 806), (-.10, .02, 780)], arm_in)
def tiedsleeve(): return tubecloth('TiedSleeve', 'Arm', [(1.03, .025, 640), (.62, .075, 700), (.30, .125, 770), (.20, .105, 804), (.21, .01, 806)], arm_in)
def loose(): return tubecloth('LooseLeg', 'Leg', [(.99, .02, 594), (.45, .075, 670), (-.05, .115, 740), (-.34, .12, 784), (-.45, .055, 804), (-.45, .0, 806)], leg_in)
def shorts(): return tubecloth('Shorts', 'Leg', [(.99, .02, 670), (.55, .08, 730), (.14, .125, 786), (.06, .125, 804), (.08, .0, 806)], leg_in)
def zori():
    M = Mesh('StrawSandal', 'Leg'); T = np.array([.06, .94, 1.06, 1.94, 2.06, 2.94, 3.06, 3.94, 4.06]); ringgrid(M, .5, .5, T, [(-.925, 202), (-.93, 205), (-1.03, 220)], lambda t, y, j: (.0, .055, .05)[j] + 0 * t, lambda t: 720 + np.clip(t, 0, 4) * 64, None)
    g = np.array([-.55, .55]); X, Z = np.meshgrid(g, g); M.grid(np.dstack([X, 0 * X - 1.03, Z]), [582, 708], [198, 324]); return M.finish()
def shawl():
    M = Mesh('Shawl', 'Torso'); T = np.array([.03, .5, .97, 1.03, 1.25, 1.5, 1.75, 2, 2.25, 2.5, 2.75, 2.97, 3.03, 3.5, 3.97, 4.03, 4.25, 4.5, 4.75, 5, 5.25, 5.5, 5.75, 5.97, 6.03]); q = T % 6; sd = (q < 1) | ((q > 3) & (q < 4))
    fr = np.sin(np.pi * np.clip(q - 1, 0, 2) / 2) * (q < 3.01); bk = np.sin(np.pi * np.clip(q - 4, 0, 2) / 2) * (q > 3.9); wav = .02 * np.cos(T * 7); P = []
    x, z = outline(T, 1, .5, 0); u = np.stack([x, z * 2], 1); u /= np.linalg.norm(u, axis=1)[:, None]
    P.append(np.stack([u[:, 0] * .60, 0 * x + 1.17 - .05 * fr, u[:, 1] * .58], 1)); P.append(np.stack([u[:, 0] * .74, 0 * x + 1.235 - .05 * fr, u[:, 1] * .66], 1))
    for y, o in ((1.055, .035), (.80, .10), (None, .125)):
        yy = np.where(sd, .50, .46 - .26 * fr - .20 * bk + wav) if y is None else np.where(sd, max(y, .7), y) + 0 * x; xx, zz = outline(T, 1, .5, np.where(sd, .015, o)); P.append(np.stack([xx, yy, zz], 1))
    M.grid(P, 410 + np.clip(T, 0, 6) / 6 * 512, [820, 834, 862, 896, 936])
    for x0, x1, y1, e in ((-.02, -.30, -.42, .655), (.05, .30, -.26, .64)):
        X = np.linspace(min(x0, x1), max(x0, x1), 3); G = [np.stack([X * k, 0 * X + y, 0 * X - e - b], 1) for y, k, b in ((.42, .8, 0), (.05, 1, .02), (y1, 1.06, .01))]; M.grid(G, [934, 974, 1014], [594, 670, 740], flip=True); M.grid(np.array(G) + [0, 0, .015], [934, 974, 1014], [594, 670, 740])
    return M.finish()
def headcloth(r=.625):
    M = Mesh('HeadCloth', 'Head'); p = np.linspace(0, 2 * np.pi, 21); C = lambda rr, y: np.stack([np.sin(p) * rr, np.full_like(p, y), np.cos(p) * rr], 1)
    M.grid([C(r - .04, .15), C(r + .04, .125), C(r + .08, .01), C(r + .05, -.095), C(r - .03, -.115)], 580 + p / 2 / np.pi * 400, [113, 122, 146, 170, 181])
    uv = (590, 118, 60, 56); M.box((-.27, .01, -.68), (.19, .19, .13), uv, rot=rot_z(12)); M.box((-.41, .11, -.645), (.24, .10, .05), uv, rot=rot_z(-38) @ rot_y(18)); M.box((-.40, -.09, -.645), (.22, .10, .05), uv, rot=rot_z(34) @ rot_y(18)); return M.finish()
RK, RL, RH = ([1.0, .62, .18, -.25], [.06, .095, .13, .165]), ([1.0, .5, 0, -.45, -.84], [.045, .07, .09, .11, .135]), ([1.0, .78, .52], [.05, .085, .115])
BUILD_E = dict(RobeKneeR=lambda: robe('RobeKnee', 1, *RK), RobeKneeL=lambda: robe('RobeKnee', -1, *RK), RobeLongR=lambda: robe('RobeLong', 1, *RL), RobeLongL=lambda: robe('RobeLong', -1, *RL), RobeHipR=lambda: robe('RobeHip', 1, *RH), RobeHipL=lambda: robe('RobeHip', -1, *RH),
    ApronR=lambda: apron(1), ApronL=lambda: apron(-1), WideSleeve=widesleeve, TiedSleeve=tiedsleeve, LooseLeg=loose, Shorts=shorts, StrawSandal=zori, Shawl=shawl, HeadCloth=headcloth)
if __name__ == '__main__':
    import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ms = {n: f() for n, f in BUILD_E.items()}; print({n: m.tris for n, m in ms.items()}); glb(list(ms.values()), ROOT + '/models/kurai_cloth_e.glb')