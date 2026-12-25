from hair import *

def ease(a, lo, hi, x, y):
    """hairline: x inside |az|<lo, y outside |az|>hi, smooth between"""
    q = np.clip((abs(a) - lo) / (hi - lo), 0, 1); return x + (y - x) * q * q * (3 - 2 * q)
def scalp(front=.86, side=1.38, nape=1.85, a=62, b=92, c=125): return lambda az: ease(az, a, b, front, side) if abs(az) < b else ease(az, b, c, side, nape)
HUG = [(0, .70), (.16, .695), (.32, .68), (.45, .645), (.56, .57), (.625, .47), (.65, .34), (.66, .18), (.66, 0), (.66, -.18), (.655, -.35), (.64, -.5)]   # close to the head
TIGHT = [(0, .635), (.16, .633), (.32, .625), (.45, .60), (.55, .54), (.615, .45), (.645, .32), (.655, .16), (.655, 0), (.655, -.18), (.65, -.35), (.64, -.5)]
MID = [(0, .80), (.14, .793), (.28, .77), (.41, .72), (.52, .645), (.61, .53), (.66, .39), (.68, .22), (.685, .03), (.685, -.15), (.675, -.33), (.65, -.5)]

def fall(h, az, x, y1, lift, w, wob=0., top=.05, under=True, seg=10, thick=.075, z=1.0):
    """long strand down the back, free of collar and vest from the shoulders on"""
    z += lift
    h.lock([(az, top, .01 + lift * .4), (az, .45, .035 + lift * .7), (az, .95, .05 + lift), (az, 1.4, .05 + lift), [x * 1.04, -.36, .82 + lift - .12 * abs(x), x * .5, .1, 1], [x * 1.03 - wob * .5, -.70, z, x * .4, 0, 1], [x + wob, (y1 - .7) / 2, z + .03, x * .4, 0, 1], [x * .92 + wob * .3, y1, z - .03, x * .4, 0, 1]],
           w, thick, seg, (.35, .8, 1, 1.02, 1.05, 1.05, .85, .06), (.35, .8, 1, 1, 1, 1, .8, .1), under)

def tail(h, spine, rad, n, w, thick=.06, seg=8, spread=None, seed=2, prof=(.5, 1, 1.1, 1, .8, .05), start=0.):
    """bundle of strands around a line: ponytails, knots' loose ends"""
    r = np.random.default_rng(seed); C = spline(spine, 14); T = unit(np.gradient(C, axis=0)); A = unit(np.cross(T, V(1, .02, .01))); B = np.cross(T, A)
    q = np.linspace(0, 1, 14); R = np.interp(q, np.linspace(0, 1, len(rad)), rad)
    for i in range(n):
        f = start + 2 * np.pi * (i + .15 * r.uniform(-1, 1)) / n; e = 1 - r.uniform(0, .16) * (i % 2); m = max(5, int(13 * e)); d = A * np.cos(f) + B * np.sin(f)
        h.lock([np.r_[C[j] + d[j] * R[j], d[j]] for j in range(0, m + 1, 2 if m > 8 else 1)], w, thick, seg, prof, (.6, 1, 1, 1, .8, .1), False)

def braid(h, spine, A=.085, R=.066, turns=3.5, seg=22, side=1, sides=6):
    C = spline(spine, seg + 1); T = unit(np.gradient(C, axis=0)); M = unit(np.stack([C[:, 0] * .35, C[:, 0] * 0, C[:, 0] * 0 + 1], 1)); M = unit(M - T * (M * T).sum(1, keepdims=True)); B = np.cross(T, M); t = np.linspace(0, 1, seg + 1)
    k = np.interp(t, (0, .15, .8, 1), (.9, 1, .85, .6))[:, None]
    for j in range(3):
        a = 2 * np.pi * (turns * t + j / 3); P = C + B * (A * np.sin(a))[:, None] * k + M * (A * .62 * np.sin(2 * a))[:, None] * k
        h.tube(P, R * k[:, 0], sides, j, 0, 1, cap=False, hint=M, flat=.85)
    return C, T

# ---------------------------------------------------------------- women
def long_fringe():
    h = Hair(seed=3); h.cap(scalp())
    for x, w, y, wob in ((-.68, .46, -1.62, .05), (-.34, .50, -1.86, -.05), (.02, .52, -1.74, .06), (.36, .50, -1.90, .04), (.69, .46, -1.60, -.05)): fall(h, 180 - x * 112, x, y, 0, w, wob, thick=.06)
    for x, w, y, wob in ((-.52, .30, -1.40, -.06), (-.17, .36, -1.66, .05), (.21, .24, -1.42, -.05), (.52, .34, -1.72, .05)): fall(h, 180 - x * 112, x, y, .08, w, wob, .10, False, 9, .06)
    for s in (-1, 1):
        h.lock([(s * 70, .05, .01), (s * 92, .5, .05), (s * 101, 1.05, .06), (s * 103, 1.5, .08), (s * 101, 1.86, .12)], .50, .075, 7, (.35, .85, 1, .9, .1), under=True)
        h.lock([(s * 38, .08, .02), (s * 62, .5, .07), (s * 76, .98, .09), (s * 79, 1.45, .08), (s * 70, 1.86, .05)], .36, .08, 7, (.35, .9, 1.05, .9, .08), under=True)
    for az, t, w, sw, l in ((-47, 1.12, .34, -7, .05), (46, 1.14, .32, 8, .05), (-27, 1.04, .34, 5, .075), (28, 1.03, .30, -4, .08), (-6, 1.02, .30, -5, .10), (12, 1.13, .22, -5, .115)):
        h.lock([(az * .7, .06, .02), (az * .85, .45, .05 + l * .5), (az, .82, l), (az + sw * .5, .97, l * .8), (az + sw, t, l * .45)], w, .07, 7, (.4, .9, 1.05, .85, .05), (.4, .9, 1, .8, .1), under=True)
    return h

def long_loose():
    """parted in the middle, soft waves to the middle of the back"""
    h = Hair(seed=4); h.cap(scalp(front=.74, a=30, b=88))
    for x, w, y, wob in ((-.70, .46, -1.80, -.09), (-.36, .52, -2.0, .10), (0, .50, -1.92, -.10), (.36, .52, -2.02, .10), (.70, .46, -1.78, -.08)): fall(h, 180 - x * 112, x, y, 0, w, wob, thick=.06)
    for x, w, y, wob in ((-.54, .32, -1.62, .10), (-.18, .34, -1.80, -.09), (.17, .32, -1.6, .09), (.53, .32, -1.84, -.10)): fall(h, 180 - x * 112, x, y, .08, w, wob, .10, False, 10, .065)
    for s in (-1, 1):
        h.lock([(s * 100, .05, .01), (s * 104, .5, .05), (s * 105, 1.05, .06), (s * 104, 1.5, .09), (s * 101, 1.9, .14)], .50, .075, 7, (.35, .85, 1, .95, .1), under=True)
        h.lock([(s * 8, .16, .03), (s * 42, .50, .07), (s * 70, .92, .08), (s * 82, 1.35, .10), (s * 74, 1.66, .06), (s * 72, 1.95, .09)], .40, .08, 9, (.45, .95, 1.1, 1, .75, .06), under=True)
        h.lock([(s * 4, .34, .02), (s * 34, .60, .06), (s * 58, .92, .06), (s * 68, 1.30, .05), (s * 63, 1.62, .04)], .26, .07, 8, (.4, .9, 1.05, .8, .05), under=True)
        h.lock([(s * 20, .06, .03), (s * 68, .42, .09), (s * 88, .95, .10), (s * 92, 1.4, .12), (s * 92, 1.7, .09)], .34, .07, 8, (.4, .9, 1, .8, .05), under=False)
    return h

def drawn(h, a0, t0, a1, t1, w, lift=.04, end=.03, side=0., thick=.06, seg=8, prof=(.6, 1, 1.02, 1, .5), hp=(.25, 1, 1, 1, .6), n=7, under=False):
    """strand combed over the head from a0,t0 to a1,t1"""
    return h.lock(h.sk.way(a0, t0, a1, t1, n, lift, end), w, thick, seg, prof, hp, under, on=(1, 1))

def back_to(h, az1, t1, rows, lift=.03, w=.34, thick=.06, seg=8, end=.4):
    """strands drawn from the hairline to one point; rows = (azimuth, distance, lift)"""
    for i, (az, t, l, k) in enumerate(rows):
        e = 180 if az > 0 else -180 if az < 0 else 180 * (1 if i % 2 else -1); e = np.sign(e) * az1; mid = (az + e) / 2
        h.lock([(az, t, .0 + l), (az + (e - az) * .3, t + (t1 - t) * .22 + k, lift + l), (az + (e - az) * .65, t + (t1 - t) * .6 + k * .8, lift + l), (e, t1, .02 + l)], w, thick, seg, (.55, 1, 1, .85, end), (.3, 1, 1, .9, .6))

def low_ponytail():
    h = Hair(Skull(MID), seed=5); h.cap(scalp(front=.70, side=1.12, nape=1.62, a=45), lift=-.03)
    hl = scalp(front=.70, side=1.12, nape=1.62, a=45)
    for x, w, l in ((0, .34, .06), (.27, .34, .045), (-.27, .34, .045), (.52, .34, .06), (-.52, .34, .06), (.74, .30, .045), (-.74, .30, .045)):
        h.lock(h.sk.comb(x, 0, -57 + 6 * abs(x), 116, 8, l, .03, 1.7), w, .06, 9, (.6, 1, 1.05, 1, .8, .4), (.2, 1, 1, 1, .7), on=(1, 1))
    for i, a in enumerate((70, -70, 90, -90, 112, -112, 136, -136, 160, -160)):
        drawn(h, a, float(hl(a)) - .02, 180 if a >= 0 else -180, 1.46, .32, .045 + .014 * (i // 2 % 2), seg=7)
    for s in (-1, 1): drawn(h, s * 98, .66, s * 180, 1.44, .34, .05, seg=7); drawn(h, s * 126, .60, s * 180, 1.44, .30, .065, seg=6)
    c = V(0, -.27, .80); h.tie(c, V(0, -.35, .9), .125, .11)
    tail(h, [[0, -.29, .84], [0, -.42, 1.0], [0, -.80, 1.09], [.02, -1.3, 1.07], [0, -1.72, 1.02]], (.05, .12, .13, .10, .03), 7, .22, seg=9)
    # loose strands at the temples and a swept forelock
    for s, a, t in ((1, 60, 1.5), (-1, 64, 1.62)): h.lock([(s * 30, .55, .05), (s * 52, .82, .08), (s * a, 1.15, .07), (s * (a + 1), t, .03)], .17, .05, 7, (.5, 1, .8, .05), under=True)
    h.lock([(18, .42, .05), (-8, .62, .11), (-30, .86, .10), (-46, 1.05, .05)], .30, .07, 7, (.4, 1, .95, .05), under=True)
    h.lock([(22, .44, .05), (32, .66, .09), (42, .90, .07), (50, 1.06, .04)], .22, .06, 6, (.4, 1, .9, .05), under=True)
    return h

def high_ponytail():
    h = Hair(Skull(MID, crown=.2), seed=6); h.cap(scalp(front=.72, side=1.16, nape=1.66, a=45), lift=-.03)
    for i, a in enumerate(np.linspace(-172, 172, 17)):   # every strand runs up to the tie
        s = np.sign(a) or 1; aa = abs(a); t0 = float(scalp(.70, 1.12, 1.62, 45)(a)); w = .32 if aa < 100 else .36
        h.lock([(a, t0, .0), (a + s * (170 - aa) * .10, t0 * .72 + .10, .04 + .012 * (i % 2)), (a + s * (172 - aa) * .42, .30 * t0 + .33, .045 + .012 * (i % 2)), (s * 176, .36, .03)], w, .06, 7, (.6, 1.05, .95, .4), (.3, 1, 1, .7))
    c, ax = V(0, .84, .56), unit(V(0, .62, .8)); h.tie(c, ax, .15, .13)
    tail(h, [[0, .88, .62], [0, 1.02, .88], [0, .80, 1.14], [.03, .25, 1.24], [.02, -.45, 1.22], [-.03, -1.10, 1.12]], (.05, .14, .18, .19, .14, .03), 8, .27, seg=10, thick=.07)
    for s in (-1, 1): h.lock([(s * 24, .52, .03), (s * 48, .74, .08), (s * 63, 1.08, .08), (s * 66, 1.45, .05), (s * 60, 1.70, .02)], .22, .06, 8, (.4, 1, .95, .7, .05), under=True)
    for az, e, t, w in ((-14, -34, 1.0, .28), (10, 26, 1.02, .28), (-3, -9, 1.08, .20)): h.lock([(az, .42, .03), (az * 1.1, .62, .10), ((az + e) / 2, .84, .09), (e, t, .04)], w, .065, 6, (.4, 1, .95, .05), under=True)
    return h

def twin_braids():
    h = Hair(Skull(MID), seed=7); h.cap(scalp(front=.80, side=1.25, nape=1.72, a=50), lift=-.03)
    for s in (-1, 1):
        for i, (a, t0, tm, l) in enumerate(((168, .10, .85, 0), (146, .08, .80, .02), (122, .06, .75, 0), (96, .06, .72, .02), (70, .08, .70, .0))):   # from the parting to the point behind the ear
            h.lock([(s * (a if a > 100 else a * .8), t0, .01 + l), (s * a, .45, .045 + l), (s * (a * .6 + 122 * .4), 1.0, .05 + l), (s * 122, 1.52, .05)], .40, .06, 7, (.45, 1, 1, .45), (.4, 1, 1, .8))
        drawn(h, s * 178, .62, s * 124, 1.52, .36, .05, .05); drawn(h, s * 177, 1.0, s * 126, 1.56, .34, .045, .05, seg=6); drawn(h, s * 176, 1.42, s * 130, 1.62, .28, .04, .04, seg=5)
        p = h.sk.at(s * 122, 1.54, .06)[0]; ax = V(s * .35, -.8, .55); h.tie(p + ax * .02, ax, .115, .10)
        C, T = braid(h, [p, [s * .74, -.50, .80], [s * .76, -.80, 1.02], [s * .70, -1.3, 1.06], [s * .62, -1.68, 1.02]], .080, .068, 3.4, 19)
        h.tie(C[-1], T[-1], .075, .08, 7)
        tail(h, [C[-1], C[-1] + V(-s * .01, -.12, 0), C[-1] + V(-s * .03, -.27, -.02)], (.03, .07, .02), 4, .11, .035, 4, seed=3 + s)
        h.lock([(s * 44, .10, .03), (s * 62, .55, .07), (s * 72, 1.0, .07), (s * 73, 1.36, .05), (s * 68, 1.66, .02)], .26, .065, 7, (.4, .95, 1, .7, .05), under=True)
    for az, t, w, sw, l in ((-40, 1.04, .32, -4, .05), (40, 1.05, .32, 5, .05), (-20, 1.01, .30, 2, .075), (21, 1.0, .30, -2, .08), (0, 1.02, .28, 0, .095)):
        h.lock([(az * .7, .08, .02), (az * .85, .45, .05 + l * .5), (az, .80, l), (az + sw, t, l * .45)], w, .065, 6, (.4, .95, 1.05, .35), (.4, .9, 1, .4), under=True)
    return h

def bob():
    h = Hair(seed=8); h.cap(scalp(side=1.45, nape=1.85))
    for i, a in enumerate((180, 146, 112, -146, -112)): h.lock([(a, .05, .01), (a, .5, .05), (a, 1.05, .08), (a, 1.5, .13), (a, 1.86, .06)], .56, .075, 8, (.3, .85, 1.0, 1.05, .55), (.3, .9, 1, 1, .5), under=True)
    for a in (163, 129, -163, -129): h.lock([(a, .08, .04), (a, .5, .09), (a + 2, 1.05, .13), (a, 1.5, .18), (a - 2, 1.80, .10)], .36, .065, 8, (.3, .85, 1, .95, .3), (.4, .9, 1, .9, .3), under=True)
    for s in (-1, 1):
        h.lock([(s * 62, .05, .02), (s * 82, .5, .08), (s * 88, 1.05, .11), (s * 86, 1.5, .15), (s * 72, 1.84, .06)], .48, .08, 8, (.35, .9, 1, 1, .35), (.4, .9, 1, .9, .3), under=True)
    # one deep side parting, the forelock crosses the forehead
    for a0, a, t, w, l in ((40, -8, .98, .34, .10), (36, -30, 1.10, .36, .085), (30, -52, 1.32, .34, .08)): h.lock([(a0, .22, .03), ((a0 * 1.4 + a) / 2.4, .48, .05 + l * .5), (a + 6, .80, l), (a - 6, t, l * .5)], w, .07, 7, (.4, .95, 1.05, .08), (.4, 1, 1, .2), under=True)
    for a0, a, t, w, l in ((44, 44, 1.10, .30, .08), (48, 60, 1.42, .30, .09)): h.lock([(a0, .22, .03), (a0 + 2, .50, .06), (a, .85, l), (a + 6, t, l * .5)], w, .07, 7, (.4, .95, 1.05, .08), (.4, 1, 1, .2), under=True)
    return h

def shoulder_side():
    h = Hair(seed=9); h.cap(scalp(front=.76, a=45, side=1.42))
    for x, w, y, wob in ((-.66, .48, -.98, -.07), (-.30, .52, -1.16, .05), (.08, .50, -1.04, -.06), (.42, .50, -1.18, .05), (.72, .44, -.96, .07)):
        a = 180 - x * 112; h.lock([(a, .05, .01), (a, .5, .05), (a, 1.05, .06), (a, 1.45, .07), [x * 1.05, -.42, .88 - .10 * abs(x), x * .5, .1, 1], [x * 1.08 + wob * .4, -.74, 1.02, x * .4, .1, 1], [x * 1.12 + wob, y, 1.14, x * .4, .5, 1]], w, .07, 9, (.3, .85, 1, 1, 1.05, .9, .08), (.4, .9, 1, 1, 1, .8, .1), under=True)
    for x, w, y, wob in ((-.48, .32, -.90, .06), (-.10, .30, -1.0, .06), (.26, .32, -.92, -.05), (.58, .30, -1.04, .04)):
        a = 180 - x * 112; h.lock([(a, .08, .03), (a, .5, .08), (a, 1.05, .12), (a, 1.45, .14), [x * 1.05, -.42, .97 - .10 * abs(x), x * .5, .1, 1], [x * 1.1 + wob, y, 1.16, x * .4, .4, 1]], w, .06, 8, (.3, .85, 1, 1, .9, .08), (.4, .9, 1, 1, .8, .1), under=False)
    for s in (-1, 1):
        h.lock([(s * 76, .05, .01), (s * 96, .5, .06), (s * 101, 1.05, .08), (s * 101, 1.5, .11), (s * 100, 1.80, .18), (s * 101, 1.98, .28)], .48, .075, 8, (.35, .85, 1, 1, .8, .08), under=True)
    P = 30   # parting on one side
    for a, t, w, l in ((8, .98, .34, .085), (-18, 1.03, .34, .10), (-42, 1.24, .36, .095), (-66, 1.90, .38, .09)): h.lock([(P, .06, .02), ((P * 1.3 + a) / 2.3, .44, .05 + l * .5), (a + 7, .80, l), (a, (t + .85) / 2, l * .95), (a - 8, t, l * .6)], w, .075, 8, (.4, .95, 1.1, .9, .07), (.4, 1, 1, .9, .2), under=True)
    for a, t, w, l in ((50, 1.12, .28, .07), (70, 1.88, .36, .09)): h.lock([(P + 6, .06, .02), (P + 14, .46, .06), (a, .85, l), (a + 6, (t + .9) / 2, l), (a + 4, t, l * .5)], w, .07, 8, (.4, .95, 1.1, .9, .07), (.4, 1, 1, .9, .2), under=True)
    return h

# ---------------------------------------------------------------- men
def short_spiky():
    h = Hair(Skull(MID), seed=10); r = h.r; h.cap(scalp(front=.74, side=1.16, nape=1.55, a=50), lift=-.03)
    def spike(a, t, da, dt, up, w, bend=.0, th=.09):   # root, then where the point goes
        h.lock([(a, max(t - .20, .02), .0), (a + da * .35, t + dt * .35, .06 + up * .35), (a + da * .75, t + dt * .75, .05 + up * .8), (a + da, t + dt, .03 + up)], w, th, 5, (.7, 1.05, .8, .04), (.5, 1, .9, .1), under=True)
    for a in (180, 150, -150, 120, -120): spike(a, 1.28, 6 * np.sign(a), .34, .06, .38)
    for a in (165, -165, 135, -135, 104, -104): spike(a, .95, 8 * np.sign(a), .40, .13, .38)
    for a in (180, 146, -146, 112, -112): spike(a, .62, 5, .38, .17, .40)
    for s in (-1, 1): spike(s * 80, .92, s * -4, .40, .05, .28); spike(s * 72, .62, s * -6, .38, .12, .34)
    def tuft(a, t, go, w, L=1., th=.085):   # on top: all lean the same way, from a common whorl
        p, n = h.sk.at(a, t, -.02); go = np.array(go) * L; q = unit(n + V(0, .4, 0))
        h.lock([np.r_[p - go * .35, q], np.r_[p + n * .075 + go * .15, q], np.r_[p + n * .10 + go * .62, unit(q - go * .6)], np.r_[p + n * .07 + go, unit(q - go * .8)]], w, th, 5, (.65, 1.05, .85, .04), (.5, 1, .95, .1), under=True)
    for a, t, go, w in ((180, .40, (-.05, .05, .34), .38), (140, .42, (.08, .04, .30), .36), (-140, .42, (-.16, .04, .28), .36), (92, .44, (.16, .10, .16), .36), (-92, .44, (-.26, .06, .12), .36),
                        (180, .16, (-.10, .20, .24), .36), (110, .22, (.06, .21, .18), .34), (-110, .22, (-.20, .18, .14), .34), (0, .12, (-.16, .24, .02), .34), (50, .30, (.02, .23, -.10), .34), (-50, .30, (-.24, .19, -.08), .34)): tuft(a, t, go, w)
    for a, da, t, up, w in ((-48, -6, .42, .10, .34), (-24, -10, .38, .13, .34), (2, -13, .40, .14, .32), (26, -10, .36, .13, .32), (48, 3, .42, .09, .34)): spike(a, .52, da, t, up, w)
    for a, go in ((-34, (-.22, .16, -.20)), (-6, (-.18, .20, -.22)), (24, (-.10, .20, -.22))): tuft(a, .36, go, .32)
    return h

def locs_tied():
    """locs, gathered behind the head, the rest down the back"""
    h = Hair(Skull(MID), seed=11); r = h.r; h.cap(scalp(front=.76, side=1.16, nape=1.62, a=50), lift=-.035)
    def loc(spec, R=.062, seg=9):
        P, N = h.pts(spec); C = spline(P, seg + 1); M = unit(spline(N, seg + 1)); k = np.where(np.arange(seg + 1) % 2, 1.1, .9) * R; k[0] *= .8; k[-1] *= .55
        h.tube(C, k, 5, None, 0, 1, hint=M)
    hl = scalp(front=.74, side=1.10, nape=1.62, a=50)
    for a in (0, 14, -14, 28, -28, 42, -42, 56, -56, 70, -70, 86, -86):   # tied half
        P = h.sk.way(a, float(hl(a)) - .03, 180 if a >= 0 else -180, 1.0, 7, .03, .05); loc(P, .070, 7)
    c = V(0, .16, .84); h.tie(c, V(0, -.25, 1), .17, .13)
    for i, (x, y, z) in enumerate(((-.30, -.95, 1.08), (-.15, -1.35, 1.12), (0, -1.12, 1.17), (.14, -1.42, 1.11), (.30, -1.02, 1.08), (.05, -1.5, 1.05))): loc([[x * .25, .16, .84], [x * .45, .16, 1.02], [x * .8, -.25, 1.14], [x, (y - .3) / 2, z + .04], [x * 1.05, y, z]], .068, 9)
    for i, x in enumerate((-.62, -.40, -.19, .02, .22, .43, .64)):   # loose half below
        a = 180 - x * 108; y = -1.05 - .22 * (i % 2) - .05 * (i % 3); loc([(a, .95, .0), (a, 1.25, .04), (a, 1.5, .06), [x * 1.05, -.45, .86 - .12 * abs(x), x * .5, 0, 1], [x * 1.05, -.72, 1.0], [x, y, 1.0]], .070, 8)
    for s in (-1, 1): loc([(s * 97, 1.0, .0), (s * 104, 1.25, .04), (s * 106, 1.6, .07), (s * 108, 1.86, .16)], .062, 6)
    loc([(30, .66, .03), (44, .86, .07), (56, 1.2, .07), (58, 1.52, .05)], .05, 6); loc([(-36, .68, .03), (-50, .92, .07), (-60, 1.3, .07), (-60, 1.66, .04)], .05, 6)
    return h

def undercut():
    h = Hair(Skull(HUG), seed=12); h.cap(scalp(front=.66, side=1.10, nape=1.42, a=50, c=140), lift=-.012, v=(.5, 1))   # shaved sides
    for i, (a, b, t, up, w) in enumerate(((78, -52, .84, .16, .40), (62, -34, .86, .20, .40), (46, -14, .80, .23, .38), (96, -76, .80, .13, .40), (116, -100, .78, .12, .40), (136, -124, .80, .11, .40), (156, -148, .86, .10, .38))):
        # from the short side over the top to the other side: straight across, so the way goes through free points
        p0, n0 = h.sk.at(a, .50, .02); p2, n2 = h.sk.at(b, .62, up); p3, n3 = h.sk.at(b, t, up * .75); top = (p0 + p2) / 2; top[1] = .74 + up * .9
        h.lock([np.r_[p0, n0], np.r_[p0 * .6 + top * .4 + V(0, .06, 0), unit(n0 + V(0, 1.5, 0))], np.r_[top, unit(V(-.1, 1, -.1))], np.r_[p2, unit(n2 + V(0, .5, 0))], np.r_[p3, n3]], w, .085, 9, (.5, .95, 1.05, 1, .10), (.3, 1, 1, .9, .2), under=True)
    for a, t, up, w in ((180, .86, .12, .42), (158, .80, .10, .36), (-158, .92, .11, .40), (-136, .86, .10, .36)): h.lock([(a, .04, .10), (a, .30, .13), (a, .58, up), (a, t, up * .45)], w, .075, 6, (.5, 1, 1, .10), (.4, 1, 1, .2), under=True)
    for a, b, t, up, w in ((70, -44, .98, .26, .26), (56, -22, .94, .29, .26), (104, -88, .98, .20, .26)):
        p0, n0 = h.sk.at(a, .40, .06); p2, n2 = h.sk.at(b, .60, up); p3, n3 = h.sk.at(b - 4, t, up * .6); top = (p0 + p2) / 2; top[1] = .76 + up * .9
        h.lock([np.r_[p0, n0], np.r_[top, unit(V(-.1, 1, -.1))], np.r_[p2, unit(n2 + V(0, .5, 0))], np.r_[p3, n3]], w, .07, 9, (.4, 1, 1, .06), (.3, 1, 1, .2), under=True)
    return h

def curls():
    h = Hair(Skull([(0, .92), (.14, .912), (.28, .88), (.42, .82), (.54, .73), (.64, .61), (.70, .46), (.73, .28), (.74, .1), (.74, -.1), (.72, -.28), (.69, -.45)]), seed=13); r = h.r; h.cap(scalp(front=.90, side=1.34, nape=1.78, a=52), lift=-.06)
    def curl(a, t, L, out, hr=.088, R=.100, turns=1.3, seg=8, dr=1):
        p, n = h.sk.at(a, t, .0); q, m = h.sk.at(a, t + L, out); C = p + (q - p) * np.linspace(0, 1, seg + 1)[:, None]; C += unit(n + m) * (.045 * np.sin(np.pi * np.linspace(0, 1, seg + 1)))[:, None]
        T = unit(q - p); A = unit(n + m); A = unit(A - T * (A @ T)); B = np.cross(T, A); f = dr * (2 * np.pi * turns * np.linspace(0, 1, seg + 1)) + r.uniform(0, 6); k = np.interp(np.linspace(0, 1, seg + 1), (0, .2, .8, 1), (.5, 1, 1, .6)) * hr
        h.tube(C + (A * np.cos(f)[:, None] + B * np.sin(f)[:, None]) * k[:, None], np.interp(np.linspace(0, 1, seg + 1), (0, .2, .8, 1), (.6, 1, .95, .3)) * R, 4, None, 0, 1, hint=A, cap=False)
    i = 0
    for t, L, out, azs in ((.02, .28, .06, (20, 140, -100)), (.34, .34, .07, range(-180, 180, 45)), (.68, .38, .08, [a for a in range(-165, 190, 30) if abs(a) > 58]), (1.04, .40, .09, [a for a in range(-180, 180, 30) if abs(a) > 72]), (1.40, .38, .09, [a for a in range(-165, 190, 30) if abs(a) > 100])):
        for a in azs: curl(a + r.uniform(-4, 4), t + r.uniform(-.03, .03), L, out, dr=1 if i % 2 else -1); i += 1
    for a, t, L in ((-46, .62, .40), (-23, .60, .36), (0, .58, .38), (22, .60, .35), (45, .62, .42), (-64, .84, .50), (65, .86, .48)): curl(a, t, L, .07, hr=.07, R=.085, dr=1 if i % 2 else -1); i += 1
    return h

def slick_back():
    h = Hair(Skull(MID, crown=.05), seed=14); h.cap(scalp(front=.66, side=1.12, nape=1.60, a=42), lift=-.03)
    hl = scalp(front=.64, side=1.10, nape=1.60, a=40)
    for i, (x, w, up, p1) in enumerate(((0, .33, .075, 130), (.25, .33, .06, 124), (-.25, .33, .06, 127), (.48, .33, .07, 130), (-.48, .33, .07, 124), (.69, .30, .05, 126), (-.69, .30, .05, 130))):
        h.lock(h.sk.comb(x, x * .92, -54 + 8 * abs(x), p1, 9, up, .10), w, .06, 11, (.7, 1, 1, 1, 1, .95, .75, .08), (.2, 1, 1, 1, 1, 1, .8, .1), on=(1, 1))
    for a, b, t1, w, up in ((66, 136, 1.76, .32, .05), (-66, -136, 1.72, .32, .05), (82, 122, 1.74, .30, .055), (-82, -122, 1.76, .30, .055), (96, 112, 1.62, .26, .05), (-96, -112, 1.66, .26, .05)):
        drawn(h, a, float(hl(a)) - .02, b, t1, w, up, .09, seg=7, prof=(.7, 1, 1, .95, .7, .08), hp=(.25, 1, 1, 1, .8, .1))
    for s in (-1, 1): drawn(h, s * 84, .62, s * 128, 1.60, .34, .052, .08, seg=7, prof=(.6, 1, 1, .95, .7, .08), hp=(.25, 1, 1, 1, .8, .1)); drawn(h, s * 78, .86, s * 124, 1.66, .28, .06, .08, seg=7, prof=(.6, 1, 1, .95, .7, .08), hp=(.25, 1, 1, 1, .8, .1))
    for x, p0, p1, w in ((.12, -48, 96, .17), (-.36, -46, 104, .18), (.37, -44, 88, .17), (-.60, -40, 98, .16)):
        h.lock(h.sk.comb(x, x * .95, p0, p1, 8, .095, .05), w, .05, 9, (.4, 1, 1, 1, .9, .06), (.2, 1, 1, 1, .8, .1), on=(1, 1))
    h.lock([(-14, .60, .06), (-24, .72, .14), (-32, .92, .10), (-34, 1.06, .05)], .13, .045, 6, (.4, 1, .8, .05), under=True)   # one strand that got away
    return h

# ---------------------------------------------------------------- older people
def old_topknot():
    h = Hair(Skull(HUG, crown=.1), seed=15); hl = lambda a: ease(a, 20, 70, .44, .92) if abs(a) < 70 else ease(a, 70, 130, .92, 1.50)
    h.cap(hl, lift=-.022, nt=5)
    for i, a in enumerate(np.linspace(-170, 170, 19)):   # thin strands, scalp shows between them
        s = np.sign(a) or 1; t0 = float(hl(a)); h.lock([(a, t0 - .02, -.02), (a + s * (178 - abs(a)) * .10, t0 * .72 + .05, .025 + .01 * (i % 2)), (a + s * (178 - abs(a)) * .35, t0 * .3 + .12, .03), (s * 178, .14, .03)], .24 if i % 3 else .18, .035, 6, (.9, 1, .9, .35), (.1, 1, 1, .8))
    c = V(0, .74, .20); h.tie(c, V(0, 1, .35), .085, .08)
    tail(h, [[0, .77, .21], [0, .90, .26], [0, 1.02, .24], [0, 1.0, .12], [0, .88, .06]], (.04, .09, .10, .09, .03), 6, .15, .05, 7)
    for s, a, t in ((1, 76, 1.42), (-1, 80, 1.34), (1, 88, 1.50), (-1, 92, 1.52)): h.lock([(s * a, .80, .01), (s * a, 1.05, .04), (s * (a - 4), t, .035)], .10, .03, 5, (.6, 1, .05), under=True)
    for a, t in ((168, 1.70), (-160, 1.66), (150, 1.62), (-178, 1.74)): h.lock([(a, 1.30, .01), (a, 1.52, .03), (a * .98, t, .06)], .13, .03, 4, (.6, 1, .05), under=True)
    return h

def old_receding():
    h = Hair(Skull(TIGHT), seed=16); hi = lambda a: ease(a, 52, 100, .92, .56) if abs(a) < 100 else ease(a, 100, 150, .56, .42)
    lo = lambda a: .92 if abs(a) < 52 else ease(a, 52, 82, .92, 1.16) if abs(a) < 82 else ease(a, 82, 140, 1.16, 1.58)
    h.cap(lo, start=hi, lift=-.014, na=30, nt=3)
    for i, a in enumerate(range(62, 299, 17)):
        t0 = float(hi((a + 180) % 360 - 180)); t1 = float(lo((a + 180) % 360 - 180)); s = 1 if a < 180 else -1; w = .30 if i % 2 else .26; l = .02 * (i % 2)
        h.lock([(a, t0 - .01, -.01), (a + s * 5, t0 + (t1 - t0) * .35, .045 + l), (a + s * 9, t0 + (t1 - t0) * .75, .06 + l), (a + s * 12, t1 + .06 + .05 * (i % 3 == 0), .05 + l)], w, .06, 5, (.5, 1, 1, .10), (.2, 1, 1, .2), under=True)
    for i, a in enumerate(range(70, 291, 24)):
        t0 = float(hi((a + 180) % 360 - 180)); s = 1 if a < 180 else -1; h.lock([(a, t0 - .02, .0), (a + s * 8, t0 + .16, .07), (a + s * 14, t0 + .36, .085)], .22, .05, 4, (.4, 1, .08), (.2, 1, .2), under=True)
    for a, b, k in ((82, -70, 0), (98, -92, 1), (114, -112, 0)):   # three thin strands combed over
        p0, n0 = h.sk.at(a, .56, .02); p1, n1 = h.sk.at(b, .52, .01); mid = (p0 + p1) / 2; mid[1] = .615
        q0 = p0 * .62 + mid * .38; q0[1] = .612; q1 = p1 * .62 + mid * .38; q1[1] = .61
        h.lock([np.r_[p0, n0], np.r_[q0, 0, 1, 0], np.r_[mid, 0, 1, 0], np.r_[q1, 0, 1, 0], np.r_[p1, n1]], .14, .022, 8, (.6, 1, .9, .7, .06), (.3, 1, 1, 1, .2))
    return h

ORDER = ['long_loose', 'long_fringe', 'low_ponytail', 'high_ponytail', 'twin_braids', 'bob', 'shoulder_side', 'short_spiky', 'locs_tied', 'undercut', 'curls', 'slick_back', 'old_topknot', 'old_receding']
ALL = {k: globals()[k] for k in ORDER}

