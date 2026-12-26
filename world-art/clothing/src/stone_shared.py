"""Shared Stone pieces, sheet 'stoneshared' (2048 x 1024 source, 1024 x 512 in the game): StoneBalloonLeg (full trousers gathered below the knee, ends y -.212) and StoneBalloonLong (to the ankle, ends y -.402), R and L.
Hip = SandGatherHip of 'sandshared'. Both lengths read one painting. Everything else that Stone shares exists already: table in vault-inbox/2026-12-26-helper-stone-shared.md"""
from hd import *
import sand_shared as ss, sand_07hd as s7
S = 'stoneshared'
from scipy.interpolate import PchipInterpolator
TB = [.02, .5, .97, 1.03, 1.27, 1.5, 1.74, 1.97, 2.03, 2.5, 2.97, 3.03, 3.26, 3.5, 3.74, 3.97]
def shape(end):
    """distance from the leg by height; end = lower edge of the balloon. Top as SandGatherLeg, so SandGatherHip fits over it"""
    q = np.array([1.0, .80, .50, .20, -.02, -.17, -.27, -.325, -.35]); y = 1 - (1 - q) * (1 - end) / 1.35
    mk = lambda v: PchipInterpolator(y[::-1], v[::-1]); O = mk([.030, .050, .104, .180, .238, .252, .208, .116, .064]); F = mk([.030, .052, .098, .160, .206, .220, .186, .110, .064]); I = mk([.015, .025, .034, .040, .044, .046, .044, .040, .036])
    def off(t, yy):
        t = np.asarray(t, float) % 4; yy = float(np.mean(yy)); f = np.floor(t).astype(int); q = t - f; e = np.abs(q - .5) * 2; s = float(S01((.95 - yy) / .6)); r = 1 - .10 * e ** 3 - .22 * s * e ** 3
        k = np.where(f == 1, q, np.where(f == 3, 1 - q, 0.)); n = 1 - .84 * s * S01((k - .40) / .60) ** 1.5          # in front and behind it falls in towards the other leg: two balloons, not one skirt
        return np.choose(f, [O(yy), F(yy), I(yy), F(yy)]) * r * n
    return off, y
def balloon(end):
    def f(M):
        p = P['bal']; off, y = shape(end); G = limb2(M, p, TB, list(y), off, 1.0, gain=.95, tuck=(0, 1), kv=1.40 / (1 - end)); capring(M, p, G[0]); a = end + .02
        sheet(M, P['blc'], .5, .5, TB + [4.02], [a, a - .012, a - .070, a - .082], limb_off([(a, .058), (a - .012, .078), (a - .070, .076), (a - .082, .058)], .6), a, gain=.7, tuck=(1, 1), kv=7 / (.082 * 64))
    return f
def paint_shared():
    """across: 0-128 outer side and front, 128-256 inner side and back; 32 / 160 = middle of the outer / inner side"""
    r = np.random.default_rng(61); A, c = split('bal', S, [(18, 8), (850, 8)], 256, 90, 6.2, 9601, 2.8); c.ripple(.30, 12, 7)
    for x0, y0, x1, y1, a, w in ((66, 14, 98, 76, 2.1, 4.6), (118, 34, 104, 80, 1.5, 3.4), (48, 20, 54, 78, 1.7, 4.4), (20, 36, 10, 78, 1.4, 3.6), (252, 14, 220, 76, 2.1, 4.6), (200, 36, 212, 80, 1.5, 3.4), (146, 36, 150, 74, 1.1, 3.4), (176, 34, 170, 74, 1.1, 3.4)): c.fold((x0, y0), (x1, y1), w=w, amp=a, bend=.07 * np.sign(x1 - x0))          # long soft folds, from the outside of the hip to the inside of the knee
    for q in ((22, 66, 42, 74), (116, 64, 94, 74), (238, 64, 216, 74)): crease(c, *q, 1.2, 3.0, .10)
    for x, d in ((8, 6), (27, -5), (46, 7), (68, -7), (88, 6), (106, -6), (124, 5), (140, -5), (158, 6), (178, -6), (199, 7), (220, -6), (240, 5)): c.fold((x, 90), (x + d, 90 - r.uniform(14, 25)), w=2.7, amp=1.9, bend=.05 * np.sign(d), taper=(.42, .04))
    gather(c, 90, 9, 40, 43, 1.3); [seamline(c, [(x, 0), (x, 90)], (1.6, 3.1)) for x in (32, 160)]; c.D *= 1 - .42 * sstep(12, 46, c.y) * (np.exp(-((c.x - 131) / 7.5) ** 2) + np.exp(-((c.x - 189) / 7.5) ** 2)); s7.calm(c, .35); fine(A, 1.05, .92)          # shadow where the legs meet
    F, c = pnt('blc', S, 18, 620, 256, 7, 7.2, 9602, True, 1.2); q = np.random.default_rng(3); c.H += .7 * np.sin(np.pi * S01(c.y / 7)) ** .5; [c.fold((x + q.uniform(-1, 1), -1), (x + q.uniform(-1.4, 1.4), 8), w=1.3, amp=1.1 * q.uniform(.6, 1.2), taper=(.3, .3)) for x in np.arange(0, 256, 5.2)]; stitches(c, [(-2, 5.2), (258, 5.2)], (0,)); fine(F, 1.04, .9, twill=.012)
B = dict(**two(S, 'StoneBalloonLeg', 'Leg', balloon(-.15)), **two(S, 'StoneBalloonLong', 'Leg', balloon(-.34)))
if __name__ == '__main__': run('stoneshared', {S: (2048, 1024)}, [paint_shared], B, [])