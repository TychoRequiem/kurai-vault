"""Mist 17 in HD (17-hd.png): close sleeveless teal top with a turtleneck, a few broad soft folds, a little fuller above the waist wrap. One part: TealTop. Sheet v17: only the upper part is used, the rest is free for accessories (crossed straps, pouch, gourd).
Everything else of the look is shared or already in the game: linen waist wrap, mottled trousers, shin wrap, sandals (mistshared), LongGlove (Leaf 3, sheet d3).
Painting round the body: 0 right side, 64 front, 192 left side, 256 back, 384. Follows CLOTHING-STANDARD.md."""
from hd import *
S, KD = 'v17', 5.2; TOP = 1.045; V = lambda y: (TOP - y) * 64; YE = -.50
def calm(c, k=.12):
    """only the fine grain of the shared finish, no clouds (as in Sand 7)"""
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
def soft(c, a, b, bend, w, amp, sk=2.0):
    """one broad fold as Canvas.fold, but it dies out slowly at both ends: no round marks on the calm cloth"""
    a, b = np.array(a, float), np.array(b, float); n = np.array([-(b - a)[1], (b - a)[0]]); n /= np.hypot(*n) + 1e-9; d, t, _ = c.dist(c.bez(a, (a + b) / 2 + n * np.hypot(*(b - a)) * bend * 1.0, b)); e = np.sin(np.pi * np.clip(t, 0, 1)) ** 1.7; ww = w * (.55 + .45 * e)
    c.H += amp * e * (np.where(d > 0, np.exp(-(d / ww) ** 2), np.exp(-(d / (ww * sk)) ** 2)) - .42 * np.exp(-((d - ww * 1.9) / (ww * .9)) ** 2))
ARM = [(68.6, -6), (68.4, V(.66)), (67.4, V(.44)), (62, V(.27)), (48, V(.17)), (32, V(.14))]          # sewn edge of the armhole, front half
def paint_v17():
    T_, c = pnt('top', S, 18, 10, 384, V(YE), KD, 17001, True, 2.6); c.ripple(.05, 12, 8)
    g = lambda x0, y0, x1, y1, bend, w, amp: soft(c, (x0, V(y0)), (x1, V(y1)), bend, w, amp)
    # front: broad folds from the armpits and round the waist, as drawn; chest and upper back stay calm (the crossed straps lie there)
    for a in ((60, .60, 104, .20, .10, 3.6, 2.5), (154, .20, 197, .61, .10, 3.6, 2.4), (58, .19, 126, -.07, .09, 4.2, 3.0), (124, .00, 201, .32, .09, 4.6, 3.5), (150, -.07, 200, .10, .08, 3.0, 2.3)): g(*a)
    # back
    for a in ((251, .60, 296, .21, .10, 3.6, 2.4), (345, .22, 390, .61, .10, 3.6, 2.4), (249, .29, 318, .00, .09, 4.4, 3.2), (322, -.04, 392, .24, .09, 4.4, 3.2), (250, .06, 294, -.08, .08, 3.0, 2.2)): g(*a)
    # fuller above the waist: soft pleats that run into the wrap
    r = np.random.default_rng(17)
    for x in np.arange(8, 384, 19.2) + r.uniform(-5, 5, 20): c.fold((x, V(-.24)), (x + r.uniform(-4, 4), V(-.24) - r.uniform(12, 18)), bend=r.uniform(-.05, .05), w=r.uniform(2.0, 2.8), amp=r.uniform(.8, 1.4))
    # armholes: turned edge with two rows of stitches; inside it, under the arm, the cloth lies in shadow
    for o in (0, 192):
        L = [(x + o, y) for x, y in ARM]; R = [(64 - x + o, y) for x, y in ARM[::-1]]; q = np.array(L + R[1:]); q = np.array([np.convolve(np.pad(q[:, i], 1, mode='edge'), [.2, .6, .2], 'valid') for i in (0, 1)]).T.tolist()
        m = c.poly(q, .25); c.layer(m, CLO, 1.0, keep=.55, shadow=.5, sr=1.8); c.hem(m, 1.2, .7); ink(c, q, .45, .42); d, t, n = c.dist(q); ins = np.abs(d) * (m > .5)
        stitches(c, q, (1.7, 3.3) if d[(m > .5) & (np.abs(d) < 3)].mean() > 0 else (-1.7, -3.3)); c.D *= 1 - .16 * sstep(4.6, 5.6, ins) * (m > .5)
    # side panel seams, front and back, from the armhole into the waist
    for x, s in ((64, 1), (192, -1), (256, 1), (384, -1)):
        q = [(x + s * 3.4, V(.44) + 1), (x + s * 6.6, V(.26)), (x + s * 9.4, V(.02)), (x + s * 10.4, V(-.22)), (x + s * 9.6, V(YE))]; c.seam(q, .9, .6, False); ink(c, q, .5, .40); stitches(c, q, (-1.7 * s,))
    c.H = c.blur(c.H, .12)
    calm(c); fine(T_, 1.06, .95, twill=.022, celshade=.24, dirt=.02, wear=.38)
    # turtleneck: one soft turned-over layer, its lower edge stitched
    C, c = pnt('collar', S, 18, 580, 200, 29, KD, 17002, True, 1.8); c.H += 1.2 * np.sin(np.pi * S01(c.y / 13.6)) ** .6 * (c.y < 13.6)
    for x0, y0, x1, y1, b, a in ((74, 4.5, 104, 8.5, .08, .9), (122, 8.0, 96, 10.6, .06, .7), (16, 5, 38, 8.6, .07, .7), (178, 4.5, 158, 8.4, .07, .7)): c.fold((x0, y0), (x1, y1), bend=b, w=1.9, amp=a, taper=(0, 0), skew=2.2)
    d = c.y - 13.8; c.D *= 1 - .42 * np.exp(-(d / .8) ** 2) * 1.; c.D *= 1 - .22 * sstep(0, .8, d) * sstep(7, 1, d); stitches(c, [(-2, 11.7), (202, 11.7)], (0,)); calm(c); fine(C, 1.07, .96, twill=.022, celshade=.18, dirt=.015, wear=.3)
    I, c = pnt('collarin', S, 18, 770, 200, 20, 3.4, 17003, True, 2, '#b4b4b4'); c.ripple(.08, 4, 9); calm(c); fine(I, 1., .66, twill=.01, celshade=.1, dirt=.02)
    # over the shoulder: seam along the top, armhole edge at the outside
    H_, c = pnt('sho', S, 1110, 580, 42, 60, KD, 17004, smooth=2.2); c.ripple(.06, 8, 8); q = [(-1, 26), (43, 24)]; c.seam(q, .9, .6, False); ink(c, q, .5, .42); stitches(c, q, (1.7, 3.2))
    m = c.rect(36.6, -4, 50, 64); c.layer(m, CLO, .9, keep=.6, shadow=.45); c.hem(m, 1.1, .6); ink(c, [(36.6, -2), (36.6, 62)], .45, .40); stitches(c, [(38.3, -2), (38.3, 62)], (0,)); calm(c); fine(H_, 1.06, 1.06, twill=.026, celshade=.16, dirt=.01, wear=.3)
# ---------------------------------------------------------------- shapes
SH = [(1.02, .054, .054), (.74, .066, .060), (.42, .066, .056), (.24, .064, .054), (.12, .076, .068), (.04, .088, .080), (-.04, .080, .072), (-.10, .062, .056), (-.16, .048, .044), (-.40, .040, .036), (-.50, .022, .022)]; sb = surf(SH, .022); SI = [(-.50, .018), (-.40, .026), (-.14, .030), (.00, .044), (.20, .022), (1.02, .018)]
def top_(t, y):
    """distance from the body: falls back towards the arms, so nothing stands beside them"""
    y = float(np.mean(y)); t = np.asarray(t, float); e = .030 + .06 * np.abs(np.sin(np.pi * (t - 1))) ** .6 + .05 * (np.abs(t % 3 - 2) < .5); return np.where(side6(t % 6), np.interp(y, *zip(*SI)), np.minimum(sb(t, y), e))
def shoulder_(M, s_, prof, X, H_, y0, qs):
    """smooth piece over the shoulder, from front to back (as Sand 11)"""
    W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in qs:
        G = []
        for x, h in zip(X, H_): o = lambda b: float(prof(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), 1.0)[0]) + .5 - .05 * (x > .99); f, b = o(0), o(1); G.append([(x * q, y0 + y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((-.055, -f + .040), (-.014, -f + .006), (0, -f + .075), (.008, 0), (0, b - .075), (-.014, b - .006), (-.055, b - .040)))])
        G = np.array(G); a, b = s_.uv(np.repeat((S01((X - X[1]) / (X[-2] - X[1])) * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a, b, (0, 1, 0))
def tealtop():
    M = Mesh('TealTop', 'Torso'); p = P['top']; T = [.02, .5, .97, 1.03, 1.13, 1.3, 1.5, 1.75, 2.0, 2.25, 2.5, 2.7, 2.87, 2.97, 3.03, 3.5, 3.97, 4.03, 4.13, 4.35, 4.65, 5.0, 5.35, 5.65, 5.87, 5.97, 6.02]
    sheet(M, p, 1, .5, T, [1.02, .90, .72, .52, .36, .22, .11, .03, -.05, -.13, -.30, -.49], top_, TOP, None, lambda y: .75 * float(S01((np.mean(y) + .50) / .12)), tuck=(1, 0), mod=neckmod(1.012, 1.012), med=MED(p))
    X = np.array([.150, .175, .36, .54, .72, .88, .960, 1.000, 1.012]); shoulder_(M, P['sho'], top_, X, np.array([-.03, 0, .003, .005, .006, .005, .001, -.010, -.040]), 1.022, (1, -1))
    c, ci = P['collar'], P['collarin']; n = 25; q = np.array([0, .06, .22, .42, .49, .75, 1.]); cu = np.linspace(0, 200, n); a = np.linspace(-np.pi, np.pi, n); top = 1.262 - .058 * ((1 - np.cos(a)) / 2) ** 1.4          # a = 0 at the back
    rg = lambda k, d, dy=0: np.stack([np.sin(a) * (lerp(.655, .600, k ** .8) - d), lerp(top + dy, .985, k), np.cos(a) * (float(np.interp(k, [0, .49, .75, 1.], [.650, .632, .610, .588])) - d)], 1); O = [rg(k, -b) for k, b in zip(q, (.004, .017, .024, .015, 0, 0, 0))]; I = [rg(k, .042) for k in (0, .4, 1.)]
    X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 29)[1]); M.grid([O[0], rg(0, .018, .012), I[0]], X, c.uv(0, np.array([0, .8, 1.6]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + np.array([0, .4, 1.]) * 18)[1], flip=True); return M.finish(56)
B17 = dict(TealTop=(tealtop, S))
if __name__ == '__main__': run('mist17', {S: (2048, 2048)}, [paint_v17], B17, [])
