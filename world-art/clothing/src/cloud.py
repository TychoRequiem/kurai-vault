"""Cloud: pale cloth, one-shoulder vests, warm mountain layers. Women: Summit Kimono with wide sleeves. Men: One-Shoulder Vest with wool roll. Both: Hakama. python cloud.py [paint] [glb] [look numbers]"""
from hq6 import *
GRB, SLT, WOO = '#566475', '#3e434c', '#d8d2c4'
def swirl(c, y0, amp, per, col, w=1.5, m=None, ph=0):
    """embroidered line of rolling banks of cloud"""
    q = (c.x / per + ph) % 1; y = y0 - amp * np.abs(np.sin(np.pi * q)) ** .6; d = np.abs(c.y - y) / np.sqrt(1 + (amp * np.pi / per * np.cos(np.pi * q)) ** 2 * .35); t = sstep(w, w * .45, d) * (1 if m is None else m); tw = .5 + .5 * np.sin((c.x + c.y) * 3.2); c.layer(t, col, .7, tint=0, shadow=.35, keep=.6); c.H += .25 * tw * t; c.D *= 1 - .18 * t * (1 - tw)
def knit(c, m, p=5.2, amp=1.3):
    """thick ribbed wool"""
    n = round(c.w / p); u = (c.x * n / c.w) % 1; v = (c.y / 3.4 + np.abs(u - .5) * 1.3) % 1; h = np.sin(np.pi * u) ** .5 * (.62 + .38 * np.sin(np.pi * v)); c.H += amp * h * m; c.D *= 1 - .38 * m * np.exp(-(np.minimum(u, 1 - u) / .10) ** 2)
def paint_C():
    B, c = paint('kim', 'cloud', 0, 0, 384, 110, K6, 601, True, 2.6); folds.add(c, 'toB', 0, .8, None, 0, 110); c.ripple(.35, 8, 3); sides(c, 110, (32, 224))
    inn = c.poly([(98, -4), (158, -4), (131, 44)], .3); c.layer(inn, SLT, .4, tint=0, shadow=.4); knit(c, inn, 4.4, .7)
    ov = c.poly([(200, -4), (154, -4), (128, 40), (94, 112), (200, 112)], .3); c.layer(ov, GREY, 2.0, keep=1, shadow=.85, sr=3); pulls(c, 96, 92, 8, -96, 6, 74, 5, 2.0, 5, ov); pulls(c, 172, 4, 4, 60, 125, 36, 6, 1.5, 4, ov); pulls(c, 320, 96, 5, -170, -118, 48, 8, 1.7, 5); pulls(c, 320, 96, 5, -62, -10, 48, 9, 1.7, 5)
    patchsq(c, 320, 46, 60, 56); bk = c.rect(228, 78, 392, 112) + c.rect(-9, 78, 28, 112); [swirl(c, y, 9, 26, GRB, 1.4, np.clip(bk, 0, 1), p) for y, p in ((94, 0), (101, .5))]; hemband(c, 101, 9, GRB, 0, 1); finish(B, .14, .8, 1.10, .86, .05)
    V, c = paint('oneq', 'cloud', 0, 592, 384, 110, K6, 602, True, 2.3); quilt(c, [-6 + i * 15.5 for i in range(8)], 2.8); c.ripple(.35, 4, 5); [pucker(c, -6 + i * 15.5, .8) for i in range(8)]; sides(c, 110, (32, 224)); [c.seam([(x, 0), (x, 110)], .6, .5, True, 1.2, True) for x in (96, 160, 288, 352)]
    e = [(66, 40), (110, 26), (150, 8), (176, -6)]; dk = c.poly([(20, -4), (176, -4), (150, 8), (110, 26), (66, 40), (20, 44)], .3) + c.poly([(-9, -4), (40, -4), (40, 44), (-9, 44)], .3) + c.poly([(384, 44), (384, -4), (270, -4), (300, 14), (344, 34)], .3); dk = np.clip(dk, 0, 1); base_ = c.H.copy(); c.layer(dk, SLT, -2.2, tint=0, shadow=0); knit(c, dk, 5, 1.0)
    trim(c, [(-9, 46), (30, 45)] + e, 8, GRB, -3, 2.2, lines=1); trim(c, [(266, -6), (300, 14), (344, 34), (394, 46)], 8, GRB, -3, 2.2, lines=1)
    for x, y in ((118, 52), (118, 78)): q = c.rect(x - 14, y - 3.6, x + 14, y + 3.6, 1.4); c.layer(q, LEA, 1.8, tint=0, shadow=.8); c.hem(q, 1, .6); buckle2d(c, x, y, 9, 9)
    patchsq(c, 306, 66, 52, 46, '#dadada'); hemband(c, 100, 10, SLT, 0, 1); finish(V, .16, .9, 1.12, .85, .05)
    H, c = paint('hak', 'cloud', 0, 1184, 176, 108, K6, 603, False, 2.0); per = 176 / 7; u = (c.x / per) % 1; c.H += 5.2 * np.where(u < .86, (u / .86) ** .8, (1 - u) / .14); c.D *= 1 - .55 * np.exp(-((u - .95) / .06) ** 2) ; c.D *= 1 - .16 * sstep(.35, 0, u); c.ripple(.4, 20, 5); [c.fold((x, 104), (x + 3, 50), w=3.6, amp=1.2, taper=(.4, .05)) for x in np.arange(12, 176, 25)]; hemband(c, 100, 10, D2, 1, 2); finish(H, .35, .7, 1.08, .84, .05)
    A, c = paint('ksl2', 'cloud', 978, 1184, 256, 92, 4, 604, True, 2.6); c.ripple(.5, 10, 4); r = np.random.default_rng(3); [c.fold((i * 23 + r.uniform(-6, 6), 80), (i * 23 + r.uniform(-9, 9), r.uniform(10, 50)), bend=.08, w=5, amp=2.2, taper=(.45, .1)) for i in range(11)]; [c.seam([(x, 0), (x, 80)], .7, .5, True, 1.3, True) for x in (32, 160)]; [swirl(c, y, 9, 25.6, GRB, 1.4, None, p) for y, p in ((73, 0), (79.5, .5))]; hemband(c, 80, 14, GRB, 0, 2); finish(A, .12, .8, 1.10, .86, .05)
    W, c = paint('wool', 'cloud', 1240, 1572, 144, 18, 4, 605, True, 1.4, WOO); c.layer(np.ones_like(c.H), WOO, 0, tint=0); knit(c, np.ones_like(c.H), 6, 1.6); c.H += .3 * c.noise(.6, .6); W.done(weave=.08, dirt=.12, sun=.2)
    small('cloud', 610, GRB, WOO, GREY, SLT)
def kimono2():
    M = Mesh('SummitKimono', 'Torso'); bs = body3(M, 'kim', WAIST, PY6); tops(M, x1=1.10, lift=.015); lapel(M, bs, 'lap', 1, .42, .24, .0, .24, .004, .04, .08); lapel(M, bs, 'lap', -1, .42, -.60, .54, .27, .03, .06, .09); return M.finish(56)
PY6 = [0, 5, 12, 20, 28, 36, 45, 55, 65, 76, 87, 100, 102, 109.4]
def widesleeve():
    def mod(Q, y, t): Q[:, 1] -= .10 * np.clip((1 - np.mean(y)) / 1.5, 0, 1) ** 2.2 * sstep(-.5, .4, Q[:, 2]); return Q
    return armcloth('SummitSleeve', 'ksl2', 1.52, [(0, .020), (.12, .045), (.45, .10), (.8, .175), (1, .215)], mod, inner=.5)
def onevest():
    M = Mesh('SummitVest', 'Torso'); bs = body3(M, 'oneq', [(1.02, .10, .10), (.4, .14, .12), (-.4, .12, .11), (-1.1, .13, .125)], [0, 5, 10, 17, 25, 33, 40, 48, 56, 64, 71, 79, 87, 95, 102, 109.4], neck=(.95, .985)); tops(M, (-1,), x1=1.12, lift=.05); tops(M, (1,), lift=-.012); p = P['wool']; n = 27; a = np.linspace(0, 2 * np.pi, n); f = (1 - np.cos(a)) / 2; x = a / 2 / np.pi * 288
    for y0, r0, k in ((1.09, .70, .135), (1.27, .655, .115)):
        G = []; vv = np.linspace(.5, 17.5, 8)
        for v, q in zip(vv, np.radians([175, 135, 95, 55, 15, -25, -65, -100])): e = p.rel(x, np.full(n, v)) * .8; G.append(np.stack([np.sin(a) * (r0 + (k + e) * np.cos(q)) * 1.05, y0 - .05 * f + (k + e) * np.sin(q), np.cos(a) * (r0 + (k + e) * np.cos(q))], 1))
        M.grid(G, np.array(p.uv(np.abs((x / 142 + 1) % 2 - 1) * 142 + 1, 0)[0]), p.uv(0, vv)[1])
    return M.finish(56)
def hakama(s): M = leg('Hakama', s); legcloth(M, s, 'hak', [(0, .055), (.25, .085), (.7, .165), (1, .215)], 1.70, lambda f: 1 - .03 * np.sin(np.pi * f), rows=9, gain=1.1); return M.finish(48)
def obibelt(): M = Mesh('SummitObi', 'Torso'); ring(M, 'obi', -.38, .60, obi_o(0)); ring(M, 'lap', -.56, .20, obi_o(.045)); ring(M, 'cord', -.63, .075, obi_o(.10)); pillow(M, P['obi'], A3(0, -.62, .80), (.62, .50, .22), rot_y(180), (6, 5), .8, edge=.6); hang(M, -.02, -.80, .62, .30, .78, 1, -.02); return M.finish(56)
BC = dict(SummitKimono=(kimono2, 'cloud'), SummitSleeve=(widesleeve, 'cloud'), SummitVest=(onevest, 'cloud'), HakamaR=(lambda: hakama(1), 'cloud'), HakamaL=(lambda: hakama(-1), 'cloud'), SummitObi=(obibelt, 'cloud'))
C1, C2, C3 = '#c4c6c6', '#8c97a4', '#4e5560'
LOOKS = [(('training', 'guard'), dict(SummitKimono=C1, SummitSleeve=C1, HakamaR=C3, HakamaL=C3, SummitObi='#6b7786', Sandal='#4a4a4a', Headband='#3c4048')),
         (('fighter_storm', 'training'), dict(SummitVest=C2, SleeveLong='#c9c6be', LongLeg='#6a6e76', SummitObi='#4e5560', Sandal='#4a4a4a', ArmWrap='#dcd8cc', Headband='#3c4048'))]
if __name__ == '__main__': run('cloud', dict(cloud=(2048, 2048)), [paint_C], BC, LOOKS)
