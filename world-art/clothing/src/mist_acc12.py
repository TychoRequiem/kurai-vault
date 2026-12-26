"""mist_acc12 2026-12-26: accessories of Mist 57, 58 and 59 (<nr>-hd-accessories.png). One new sheet, mist_acc12: painted at 2048, 1024 in the game.
build_ma12.ps1 [-Paint] [-Looks ..]      tools: sand_acc_upper.py, acc_46.py, acc_42.py. Follows CLOTHING-STANDARD.md, not the drawing, where they differ. Clearances measured with surf_mau.py.
Parts: ToggleSatchel, LunchBox (57); LacquerTube, CloakRoll (58); LinenBand, StrawCape + StrawCapR/L (arms), BailScoop (59).
Cloth and cord take the dye; straw, wood and lacquer have their own colour. c.Cl = 1: undyed, but matt as cloth."""
import sand_acc_upper as SU
from sand_acc_upper import *
A = SU.A; Q = A.Q = 'mist_acc12'; SETS.clear()
# name: width, height (1/64 stud), pixels per unit at 2048
A.SPEC = SPEC = dict(yok=(150, 50, 6.6), stw=(128, 28, 6.6), stc=(128, 28, 6.6), bch=(44, 34, 9), bfl=(46, 24, 9), sst=(150, 9, 7), tog=(48, 14, 7), crd=(96, 6, 7), crg=(96, 6, 7), knt=(24, 24, 6), lbx=(84, 22, 8), clo=(96, 30, 7), ear=(16, 22, 9), kcl=(24, 24, 6),
                     lac=(54, 84, 6.6), cap=(54, 14, 6.6), rol=(64, 66, 7), spi=(64, 12, 6.6), hbd=(128, 19, 7), ovl=(100, 11, 7), bwl=(80, 30, 8), sch=(26, 34, 8), inn=(24, 24, 7))
A.AT = A.layout(); print('sheet used to y', max(A.AT[n][1] + SPEC[n][1] * SPEC[n][2] for n in SPEC))
STRAW, WOOD, DWOOD, LACQ, IRON = '#94835f', '#6c563f', '#6f5a45', '#12161f', '#33435a'
R180 = rot_y(180); hs = lambda M, pc, pts, r, n=4: hose(M, pc, [A3(*q) for q in pts], r, n, sub=0)
def quiet(c, k=.12):
    f = c.noise; c.noise = lambda *a: f(*a) * (k if max(a) >= 2.5 else 1.)
# ---------------------------------------------------------------- paint
def straw(n, sd, rows=(), rim=0., tip=7.):
    """layered straw: strands hang down (y), dark between them, uneven tips at the lower edge. rows = heights where a layer ends on the next one; rim = braided edge at the top"""
    p, c = new(n, sd, True, .8, STRAW, 0); c.Cl = 1; w, h = c.w, c.h; r = np.random.default_rng(sd); base = c.C.copy(); xs = c.x + .5 * c.noise(40, 6)
    def layer_(end, k):
        """one layer of strands down to 'end'; returns where it covers"""
        e = np.r_[0, np.cumsum(r.uniform(1.9, 3.6, 90))]; m = e.searchsorted(w); e = e[:m + 1] * w / e[m]; q = xs % w; i = np.clip(np.searchsorted(e, q, 'right') - 1, 0, m - 1); wd = (e[1:] - e[:-1])[i]; t = (q - e[i]) / wd; L = (end - r.uniform(0, tip * .55, m))[i]; hw = .5 * np.clip((L - c.y) / (tip * .62), 0, 1) ** .55; on = sstep(.5, -.5, (np.abs(t - .5) - hw) * wd / .22) * (hw > 0)
        tone = 1 + r.uniform(-.10, .10, m)[i] * k; g = np.exp(-(np.minimum(t, 1 - t) * wd / .34) ** 2); return on, tone, g, np.sin(np.pi * np.clip(t, 0, 1)) ** .6
    ends = [h - .3] + [y for y in sorted(rows, reverse=True)]; c.C = lerp(c.C, base * .40, 1.); H_ = np.zeros_like(c.x); D_ = np.ones_like(c.x)
    for j, end in enumerate(ends):
        on, tone, g, b = layer_(end, 1.); D_ = np.where(c.y > 0, D_ * (1 - .30 * np.exp(-np.clip(c.y - end + tip * .3, 0, 99) / 2.6) * (c.y > end - tip * .5) * (1 - on) * (j > 0)), D_); col = base * tone[..., None]; c.C = lerp(c.C, col, on[..., None]); H_ = lerp(H_, .9 * b + .5 * j, on); D_ = lerp(D_, 1 - .42 * g, on)
    c.H += H_; c.D *= D_ * (1 - .22 * sstep(6, 0, c.y - rim) * (rim == 0)); f = c.noise(16, .5); c.C = np.clip(c.C * (1 + .05 * f[..., None]), 0, 1)
    if rim: m = c.rect(-9, -4, w + 9, rim); c.layer(m, STRAW, 1.6, tint=0, shadow=.75, sr=1.6); q = (c.x / 5 + c.y / rim) % 1; c.H += m * (1.1 * np.sin(np.pi * q) ** .6 + .6 * np.sin(np.pi * S01(c.y / rim))); c.D *= 1 - .42 * m * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2)
    clean(p, 1.03, .97, dirt=.04, rough=.86, pad=14, weave=0)
def paint_straw(): straw('yok', 5901, (24,), 7.); straw('stw', 5902); straw('stc', 5903)
def cordp(n, sd, col=CLO, tint=1):
    p, c = new(n, sd, True, .8, col, tint); c.Cl = 1; q = (c.x / 4.8 + c.y / 7) % 1; c.H += 1.2 * np.sin(np.pi * S01(c.y / c.h)) + .7 * np.sin(np.pi * q) ** .6; c.D *= 1 - .36 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); quiet(c); fine(p, 1.08, 1.02, twill=0, celshade=0, wear=.3, dirt=.02)
def knotp(n, sd): p, c = new(n, sd, False, 1.3); c.H += 1.7 * np.sin(np.pi * S01(c.x / 24)) + 1. * np.sin(np.pi * S01(c.y / 24)); [(c.fold((q, 0), (12 + (q - 12) * .55, 24), w=1.5, amp=1., taper=(.2, .2)), ink(c, [(q + 2, 1), (13 + (q - 12) * .55, 23)], .45, .28)) for q in (4, 12, 20)]; quiet(c); fine(p, 1.08, .96, celshade=.12, dirt=.01)
def paint_cloth():
    cordp('crd', 5910); cordp('crg', 5913, '#36455c', 0); knotp('knt', 5911); knotp('kcl', 5912)
    # satchel
    p, c = new('bch', 5920, False, 1.8); w, h = c.w, c.h; c.ripple(.10, 9, 7); m = np.minimum(np.minimum(c.x, w - c.x), h - c.y); g = sstep(1.7, 1.3, m); c.H += .9 * g; c.D *= 1 - .28 * np.exp(-((m - 2.0) / .4) ** 2); [crease(c, *q) for q in ((6, 29, 14, 24, .9, 2.), (38, 30, 31, 25, .9, 2.), (8, 17, 15, 20, .7, 2.))]; c.D *= 1 - .20 * sstep(20, 15, c.y); quiet(c, .4); fine(p, 1.02, .93, celshade=.20, dirt=.02, wear=.4)
    p, c = new('bfl', 5921, False, 1.7); w, h = c.w, c.h; c.ripple(.10, 9, 7); [crease(c, *q) for q in ((9, 3, 14, 11, .8, 2.), (37, 4, 32, 12, .8, 2.))]; o = [(2.2, -2), (2.2, h - 4.4), (4.4, h - 2.2), (w - 4.4, h - 2.2), (w - 2.2, h - 4.4), (w - 2.2, -2)]; stitches(c, o, (0,)); quiet(c, .4); fine(p, 1.07, 1.0, celshade=.16, dirt=.02, wear=.4)
    p, c = new('sst', 5922, False, 1.2); c.H += .5 * np.sin(np.pi * S01(c.y / c.h)) ** .5; [stitches(c, [(-2, y), (152, y)], (0,)) for y in (1.7, c.h - 1.7)]; quiet(c, .4); fine(p, 1.05, .97, celshade=0, dirt=.02, wear=.35)
    # pale cloth round the lunch box: x once round (0 = back, 48 = front), y 0 = under the knot
    p, c = new('clo', 5930, True, 1.8); w, h = c.w, c.h
    for x, x1, y1, a in ((3, 8, 27, 1.3), (14, 20, 24, 1.3), (27, 26, 28, 1.4), (37, 33, 20, 1.2), (48, 48, 14, 1.0), (59, 63, 20, 1.2), (69, 70, 28, 1.4), (82, 76, 24, 1.3), (93, 88, 27, 1.2)): c.fold((x, 0), (x1, y1), w=2., amp=a, taper=(.40, .05))
    quiet(c, .2); fine(p, 1.06, .97, twill=.025, celshade=.18, dirt=.015, wear=.3)
    p, c = new('ear', 5931, False, 1.4); [c.fold((8 + q * .2, 0), (8 + q, 19), w=1.5, amp=1.1, taper=(.4, .08)) for q in (-4, 0, 4)]; quiet(c, .2); fine(p, .96, 1.06, twill=.025, celshade=.14, dirt=.015)
    # rolled cloak: x round the roll, y along it
    p, c = new('rol', 5940, True, 2.0); w, h = c.w, c.h; r = np.random.default_rng(58)
    for y in (17.5, h - 17.5): [c.fold((x, y + s * 2.6), (x + r.uniform(-3, 3), y + s * r.uniform(8, 13)), w=1.5, amp=1.1, taper=(.42, .05)) for s in (1, -1) for x in np.arange(3, 64, 8.) + r.uniform(-2, 2, 8)]
    ink(c, [(40, -2), (41, h * .5), (39.5, h + 2)], .6, .6); c.D *= 1 - .16 * np.exp(-np.clip(c.x - 40, 0, 99) / 2.) * (c.x > 40); stitches(c, [(38.2, -2), (39.2, h * .5), (37.7, h + 2)], (0,)); quiet(c, .3); fine(p, 1.03, .97, twill=.015, celshade=.20, dirt=.02, wear=.3, rough=.74)
    p, c = new('spi', 5941, True, .9); [ink(c, [(-2, y), (66, y + 2.4)], .38, .62) for y in (-1.2, 1.2, 3.6, 6.0, 8.4)]; quiet(c, .3); fine(p, 1.0, .86, twill=0, celshade=0, dirt=.02)
    # head cloth, as in mist_acc_upper: x 0 = middle of the back, 128 = forehead, mirrored
    p, c = new('hbd', 5950, False, 1.8); c.ripple(.10, 11, 6); w, h = c.w, c.h; [c.fold((x, y), (x1, y1), bend=b, w=1.9, amp=a, taper=(.12, .12)) for x, y, x1, y1, b, a in ((-4, 6, 40, 9, .04, 1.2), (30, 13, 74, 8.5, -.04, 1.2), (70, 6, 134, 9, .03, 1.1), (90, 14, 134, 13, -.03, 1.0))]; [stitches(c, [(-2, y), (130, y)], (0,)) for y in (1.8, h - 1.8)]; quiet(c); fine(p, 1.05, .95, twill=.022, celshade=.16, dirt=.015, wear=.3)
    p, c = new('ovl', 5951, False, 1.5); w, h = c.w, c.h; [c.fold((x, y), (x + 40, y1), w=1.5, amp=1.1, taper=(.15, .15)) for x, y, y1 in ((-6, 4, 6.5), (28, 7.5, 5), (62, 4.5, 6.5))]; [ink(c, [(-2, y), (102, y)], .35, .28) for y in (.5, h - .5)]; quiet(c); fine(p, 1.07, .97, twill=.022, celshade=.14, dirt=.015, wear=.3)
def wood(n, sd, col, wrap=True, a=1.):
    p, c = new(n, sd, wrap, .9, col, 0); g, g2 = c.noise(22, .8), c.noise(26, 2.4); c.C = np.clip(c.C * (1 + ((.06 * g + .05 * g2) * a)[..., None]), 0, 1); c.H += .08 * g * a; return p, c
def staves(c, xs, k=.5): [c.shade(np.exp(-((c.x - x) / .32) ** 2), 1 - k) for x in xs]
def fin(p, rough=.74, a=1.04, b=.95): clean(p, a, b, dirt=.05, rough=rough, pad=14, weave=0)
def paint_wood():
    p, c = wood('tog', 5960, '#7d6a55'); fin(p)
    # lunch box: bent wood, three layers; grain runs round (x)
    p, c = new('lbx', 5961, True, .9, WOOD, 0); w, h = c.w, c.h; g = c.noise(.7, 22); c.C = np.clip(c.C * (1 + (.06 * g + .04 * c.noise(2.4, 26))[..., None]), 0, 1); c.H += .08 * g
    for y in (7.4, 14.8): c.H += .5 * sstep(1.6, .2, np.abs(c.y - y)); c.D *= 1 - .55 * np.exp(-((c.y - y) / .34) ** 2); c.D *= 1 + .10 * np.exp(-((c.y - y - 1.2) / .5) ** 2)
    for x in (42.,): c.shade(np.exp(-((c.x - x) / .22) ** 2), .55); [(c.shade(c.rect(x - 1.5, y - .8, x + 1.5, y + .8, .2), .42)) for y in (2.5, 5.2, 9.9, 12.6, 17.3, 20.)]
    fin(p, .72, 1.05, .93)
    # scoop: staves with two bands; x round, y down
    p, c = wood('bwl', 5962, DWOOD); w, h = c.w, c.h; staves(c, np.arange(2.5, w, 5.), .55)
    for y in (6.5, 22.5): m = c.rect(-9, y - 1.8, w + 9, y + 1.8); c.layer(m, '#5d4b3b', .9, tint=0, shadow=.6); c.C = np.clip(c.C * (1 + .05 * c.noise(.6, 18)[..., None] * m[..., None]), 0, 1)
    fin(p, .78, 1.05, .92)
    p, c = wood('sch', 5963, DWOOD); c.D *= 1 - .35 * sstep(3, 0, c.y); fin(p, .74)
    p, c = new('inn', 5964, False, 1., '#4c3f33', 0); q = np.hypot(c.x - 12, c.y - 12); c.C = np.clip(c.C * (1 + .07 * c.noise(18, .9)[..., None]), 0, 1); staves(c, (4, 8, 12, 16, 20), .4); c.D *= 1 - .45 * sstep(6, 12, q); fin(p, .82, 1., 1.)
    # dark lacquer: plain, half matt, faint wear along the length
    p, c = new('lac', 5965, True, 1., LACQ, 0); g = c.noise(30, .7); c.C = np.clip(c.C * (1 + (.05 * g + .10 * np.clip(c.noise(26, 1.2) - 1.3, 0, 1))[..., None]), 0, 1); c.C = np.clip(c.C + rgb('#5a4438') * (.06 * np.clip(c.noise(24, 1.6) - 1.2, 0, 1))[..., None], 0, 1); fin(p, .56, 1.05, .97)
    p, c = new('cap', 5966, True, .9, IRON, 0); c.M[:] = .12; c.H += .08 * c.noise(4, 5); c.C = np.clip(c.C * (1 + .05 * c.noise(5, 7)[..., None]), 0, 1); p.done(weave=0, dirt=.05, wear=.3, relief=1.4, rough=.66, pad=14)
PAINTERS = [paint_straw, paint_cloth, paint_wood]
# ---------------------------------------------------------------- small helpers
def knot(M, k, tails, r=.034, ax=(1, 0, 0), t=.013, pc='crd'):
    lathe(M, pc, k, [(.036, .012), (.018, r), (-.018, r), (-.036, .012)], axis=ax, n=6); [hs(M, pc, [k + A3(*q) for q in s], t, 3) for s in tails]
def wind(M, c, ax, s, r, wd=.044, th=.022, n=10, pc='crd'):
    """one turn of cord round a roll that lies in the plane of the back"""
    a = vg.un(ax); w = A3(0, 0, 1); u = np.cross(w, a); q = np.linspace(0, 2 * np.pi, n + 1) + .3; SU.cord(M, pc, [c + a * s + (u * np.cos(t) + w * np.sin(t)) * r for t in q], [u * np.cos(t) + w * np.sin(t) for t in q], wd, th)
def hang(M, x, p0, z, top, zin=.10, r=.015, pc='crd'):
    """cord from p0 up over the edge of a sash and in behind it"""
    hs(M, pc, [p0, (x, top - .07, z + .012), (x, top, z - .012), (x, top - .012, z - zin)], r)
# ---------------------------------------------------------------- 59: straw cape
Y1, Y2, Y3 = .62, .30, -.02          # lower edges of the three layers
def jag(n, sd, a=.030): r = np.random.default_rng(sd); return np.where(np.arange(n) % 2, 1., -1.) * a * r.uniform(.5, 1., n)
def tier(M, pc, xs, s, y0, y1, o0, o1, sd, xf):
    """hanging layer on one side of the body (s = -1 front, 1 back): tucked under the layer above, flares out, uneven lower edge with a dark underside"""
    p = P[pc]; xs = np.asarray(xs, float); j = jag(len(xs), sd); rd = lambda o: .5 + o - .10 * np.clip((np.abs(xs) - .82) / .24, 0, 1) ** 2; G = []
    for q, dy, dd in ((0, 0, 0), (1, 1, 0), (.90, 1, -.055)): G.append(np.stack([xs * (1 + .035 * q), lerp(y0, y1, q) + j * dy, s * (rd(lerp(o0, o1, min(q * 1.0, 1))) + dd)], 1))
    X = p.uv(np.clip(xf(xs), .4, p.w - .4), 0)[0]; Y = p.uv(0, np.array([.6, p.h - .5, p.h - 5]))[1]; face(M, G[:2], X, Y[:2], (0, 0, s)); face(M, G[1:], X, Y[1:], (0, -.6, -s))
def strawcape():
    """three layers of straw over chest and back, open in front, tied with a cord at the neck. The arms have their own caps (StrawCap), so nothing cuts through a raised arm"""
    M = Mesh('StrawCape', 'Torso'); p = P['yok']; an = np.array([15, 35, 56.5, 60, 90, 120, 123.5, 143, 162]); a = np.radians(np.r_[an, 180, 360 - an[::-1]]); n = len(a); d = np.minimum(np.degrees(a), 360 - np.degrees(a)); sx, sz = np.sin(a), -np.cos(a); f = (1 + np.cos(a)) / 2          # 0 = nose, f = 1 in front
    side = (d > 58) & (d < 122); rx, rz = 1.055, .705; k = 1 / np.maximum(np.abs(sx) / rx, np.abs(sz) / rz); ox, oz = sx * k, sz * k; j = jag(n, 7); G = []
    ny = lerp(1.185, 1.085, f ** 1.2) - .03 * np.sin(a) ** 2; nr = lerp(.790, .775, f) + .055 * np.sin(a) ** 2
    ring = lambda r, y: np.stack([sx * r, 0 * a + y, sz * (r - .02)], 1); G = [ring(nr - .035, ny - .055), ring(nr, ny), ring(nr + .075, ny - .035)]
    ey = np.where(side, 1.075, 1.035); G.append(np.stack([ox * .965, ey, oz * np.where(side, 1, .93)], 1)); G.append(np.stack([ox * np.where(side, 1.0, 1.0), np.where(side, 1.045, .90), oz], 1))
    G.append(np.stack([ox * np.where(side, 1.015, 1.015), np.where(side, .98, Y1) + j * ~side, oz * np.where(side, 1, 1.07)], 1)); G.append(G[-1] * [1, 1, np.nan] if False else np.stack([ox, G[-1][:, 1] + .03, oz * np.where(side, 1, .99)], 1)); G = np.array(G)
    S = np.where(d <= 58, 4 + (np.abs(ox) - .19) * 61, np.where(d >= 122, 75 + ox * 64, 101)); X = p.uv(np.clip(S, .5, 149.5), 0)[0]; Y = p.uv(0, np.array([.5, 3.5, 7.4, 20, 30, 49.5, 45]))[1]; face(M, G[:6], X, Y[:6], 'c') if False else vg.flat(M, G[:6], X, Y[:6], (0, 0, 1)); face(M, G[5:, d <= 58][:, :3], X[d <= 58][:3], Y[5:], (0, -.6, 1)); face(M, G[5:, d <= 58][:, 3:], X[d <= 58][3:], Y[5:], (0, -.6, 1)); face(M, G[5:, d >= 122], X[d >= 122], Y[5:], (0, -.6, -1))
    xb = np.linspace(-1.02, 1.02, 12); xf = np.array([.20, .41, .62, .83, 1.02])
    for i, (pc, y0, y1, o0, o1) in enumerate((('stw', .74, Y2, .150, .245), ('stw', .42, Y3, .165, .275))):
        tier(M, pc, xb, 1, y0, y1, o0, o1, 11 + i, lambda x: 64 + (x if i else -x) * 61)
        for s in (1, -1): tier(M, pc, (xf + .035 * i * (1 - (xf - .2) / .82)) * s, -1, y0, y1, o0, o1, 21 + i + s, lambda x: 64 + (x if i else -x) * 61)
    k = A3(0, .985, -.800); r0 = A3(.185, 1.045, -.745)          # tie: two cords from the edges, a bow, two ends
    for s in (1, -1):
        hs(M, 'crd', [r0 * [s, 1, 1] + A3(s * .05, .01, .05), r0 * [s, 1, 1] + A3(0, 0, -.02), k + A3(s * .02, 0, 0)], .020, 3); hs(M, 'crd', [k, k + A3(s * .085, .035, -.030), k + A3(s * .150, -.035, -.035), k + A3(s * .105, -.095, -.030), k + A3(s * .01, -.01, -.005)], .019, 3)
        hs(M, 'crd', [k, k + A3(s * .035, -.10, -.030), k + A3(s * .050, -.27 - .03 * s, -.020)], .019, 3); lathe(M, 'crd', k + A3(s * .050, -.29 - .03 * s, -.020), [(.030, .012), (.012, .030), (-.020, .026), (-.026, .004)], n=5)
    lathe(M, 'crd', k, [(.045, .014), (.022, .046), (-.022, .046), (-.045, .014)], axis=(1, 0, 0), n=6); return M.finish(50)
def strawcap(M):
    """two layers of straw over the upper arm; belongs to the ARM and stays outside x -.5: turns away from the head with a raised arm"""
    p = P['stc']; k = np.array([0, .24, .43, .57, .80, 1.05, 1.30]); R = np.r_[-k[:0:-1], k] ; e = 1.47; R = R / k[-1] * e; n = len(R); s = np.abs(R) / e; T = (R + .5) % 4; ro = lambda o: outline(T, .5, .5, o * (1.04 - .20 * (np.abs(T % 1 - .5) * 2) ** 3)); q = lambda x, y, z: np.stack([np.maximum(x, -.525), y + 0 * x, z], 1)
    def low(y0, y1, o0, o1, sd, top=()):
        j = jag(n, sd); G = list(top); V = [.6 + 1.5 * i for i in range(len(top))]
        for t, v, dy, dd in ((0, .22, 0, 0), (1, .985, 1, 0), (.90, .82, 1, -.055)): x, z = ro(lerp(o0, o1, min(t, 1)) + dd); G.append(q(x, lerp(y0, y1, t) + j * dy, z)); V.append(v * p.h)
        e_ = np.stack(ro(lerp(o0, o1, .6)), 1); l = np.r_[0, np.cumsum(np.hypot(*np.diff(e_, axis=0).T))] * 61; X = p.uv(np.clip(2 + np.abs(l - l[n // 2]), .4, p.w - .4), 0)[0]; Y = p.uv(0, np.array(V))[1]; face(M, G[:-1], X, Y[:-1], (1, .2, 0)); face(M, G[-2:], X, Y[-2:], (-1, -.8, 0))
    x, z = ro(.115); xi = -.525; c0 = lambda kx, kz, y: (lambda u: q(u, y - .085 * np.exp(-((u - xi) / .10) ** 2), z * kz))(xi + (x - xi) * kx)
    low(1.02, Y1, .150, .215, 31, (c0(.30, .0, 1.120), c0(.62, .56, 1.118), c0(.94, .93, 1.085))); low(.74, Y2, .135, .240, 32)
# ---------------------------------------------------------------- 59: head cloth
def linenband():
    """linen folded round the head, two turns that cross on the forehead, knotted at the back, two short ends; hair stays free above it. As TiedBand of 16, broader and without a plate"""
    M = Mesh('LinenBand', 'Head'); p = P['hbd']; a = HA_; X = np.clip(np.abs(a) / np.pi * 128, .3, 127.7); G = []; rows = [(.500, -.034, .4), (.488, .016, 1.6), (.415, .032, 6), (.300, .032, 12.5), (.212, .018, 17.3), (.200, -.034, 18.6)]
    for y, o, v in rows: r = .642 + o + (p.rel(X, np.full(len(a), v)) - MED(p)) * .7 * (1 < v < 18); G.append(np.stack([np.sin(a) * r, y - .035 * (1 + np.cos(a)) / 2, np.cos(a) * r + .01], 1))
    vg.flat(M, np.array(G), p.uv(X, 0)[0], p.uv(0, np.array([q[2] for q in rows]))[1], (0, 0, 1)); at = lambda t, r, y: A3(-np.sin(t) * r, y, -np.cos(t) * r + .01)
    for s, u, v in ((1, .440, .275), (-1, .270, .425)): t = np.linspace(-.75, 2.75, 10) * s; h = np.linspace(0, 1, 10); A.st(M, 'ovl', [at(q, .680 + .010 * np.sin(np.pi * f), lerp(u, v - .02, S01(f * 1.15))) for q, f in zip(t, h)], [at(q, 1, 0) for q in t], [.02, .12, .135, .135, .13, .12], .016 if s > 0 else .020, ends=False)
    k = A3(0, .325, .676); pillow(M, P['kcl'], k, (.18, .21, .105), R180, (3, 3), .6)
    for s, L in ((1, .37), (-1, .31)): A.st(M, 'ear', [k + A3(s * .02, -.03, .050), k + A3(s * .085, -.13, .072), k + A3(s * .150, -L * .72, .070), k + A3(s * .185, -L, .060)], [(s * .1, .2, 1)] + [(s * .15, 0, 1)] * 3, [.085, .150, .175, .150], .018)
    return M.finish(55)
HA_ = np.r_[-np.pi, -2.7, -2.3, -1.9, -1.45, -1.0, -.5, 0, .5, 1.0, 1.45, 1.9, 2.3, 2.7, np.pi]
# ---------------------------------------------------------------- 59: scoop
def bailscoop():
    """wooden scoop with staves, hangs from the sash on a cord at the back, wearer's right; open side out, handle up"""
    M = Mesh('BailScoop', 'Torso'); th = np.radians(48); d = A3(np.sin(th), np.cos(th), 0); u = A3(np.cos(th), -np.sin(th), 0); w = A3(0, 0, 1); z0 = .5 + .170; c = A3(.42, -.305, z0); n = 16; t = np.linspace(0, 2 * np.pi, n + 1); L, W, D = .205, .140, .225
    ring = lambda k, z, r=0.: c + (np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .8 * (L * k + r))[:, None] * d + (np.sign(np.sin(t)) * np.abs(np.sin(t)) ** .8 * (W * k + r))[:, None] * u + w * z; p = P['bwl']; X = p.uv(np.clip(t / 2 / np.pi * p.w, .2, p.w - .2), 0)[0]
    vg.flat(M, [ring(1, D, -.022), ring(1, D), ring(.955, D * .5), ring(.90, .012), ring(.86, 0)], X, p.uv(0, np.array([.3, 2, 14, 28, 29.6]))[1], ring(1, D)[n // 2] - c); q = P['inn']; ix = lambda k: q.uv(12 + 11.4 * k * np.cos(t), 12 + 11.4 * k * np.sin(t)); a = [ix(1.), ix(.80), ix(.02)]
    face(M, [ring(1, D, -.022), ring(.92, .035, -.022), ring(.02, .030)], np.array([v[0] for v in a]), np.array([v[1] for v in a]), (0, 0, 1)); h0 = c + d * (L - .01) + w * (D - .055); lathe(M, 'sch', h0, [(.272, .004), (.268, .026), (.235, .034), (.0, .028), (-.012, .036)], axis=d, n=8)
    e = h0 + d * .235; hs(M, 'crd', [e + w * .030, e + A3(.035, .055, .010), e + A3(-.02, .10, -.03), (e[0] - .06, -.030, .5 + .135), (e[0] - .06, -.050, .5 + .06)], .015); hs(M, 'crd', [e + w * .030, e + A3(-.045, .035, .015), (e[0] - .10, -.020, .5 + .140), (e[0] - .10, -.045, .5 + .06)], .015); return M.finish(48)
# ---------------------------------------------------------------- 57: satchel and lunch box
def togglesatchel():
    """cloth bag at the back on the wearer's left, wooden toggle through a cord loop; cloth strap over the right shoulder. All above y -.50"""
    M = Mesh('ToggleSatchel', 'Torso'); z = .5 + .185; W, H, D = .68, .52, .175; c = A3(-.44, -.225, z); pillow(M, P['bch'], c, (W, H, D), R180, (5, 5), .5, edge=.86)
    fu = np.array([0, .04, .20, .5, .80, .96, 1.]); ed = np.array([.88, .97, 1., 1.01, 1., .97, .88]); fh = .315; top = c + A3(0, H / 2 + .012, 0); v = [(0, .015), (.07, D + .002), (.35, D + .024), (.75, D + .028), (1., D + .022)]
    G = np.array([[top + A3((a - .5) * (W + .026), -max(0, k - .05) * e * fh, d - .018 * (abs(a - .5) == .5)) for a, e in zip(fu, ed)] for k, d in v]); n = np.broadcast_to(A3(0, .15, 1.), G.shape); A.shell(M, 'bfl', G, np.repeat((fu * 45.4 + .3)[None], len(v), 0), np.array([k for k, _ in v])[:, None] * ed[None] * 23.0 + .4, n, .020)
    t = c + A3(0, -.075, D + .058); lathe(M, 'tog', t, [(.120, .012), (.110, .034), (-.110, .034), (-.120, .012)], axis=(1, .06, 0), n=7)
    for s in (1, -1): SU.cord(M, 'crd', [t + A3(s * .014, .085, -.030), t + A3(s * .020, .030, .012), t + A3(s * .020, 0, .024), t + A3(s * .020, -.030, .012), t + A3(s * .012, -.095, -.050)], [(0, .2, 1), (0, .5, 1), (0, 0, 1), (0, -.5, 1), (0, 0, 1)], .030, .014)
    zf = .5 + .150; x1 = .925; wd = .130; b = c + A3(W / 2 - .04, H / 2 - .06, .06)
    A.st(M, 'sst', [c + A3(-W / 2 + .02, .10, .07), (-.93, -.020, .5 + .165), (-1.095, -.010, .625), (-1.125, 0, .40), (-1.125, .005, -.40), (-1.095, .010, -.625), (-.94, .06, -(.5 + .165)), (-.45, .335, -zf - .005), (.40, .805, -zf + .005), (.80, .985, -.655), (.875, 1.070, -.625), (x1, 1.100, -.50), (x1, 1.105, 0), (x1, 1.100, .50), (.875, 1.070, .615), (.80, .985, .645), (.42, .56, .5 + .145), b],
         [(-.8, 0, .6), (-.3, 0, 1), (-.7, 0, .7), (-1, 0, .1), (-1, 0, -.1), (-.7, 0, -.7), (-.3, 0, -1), (0, 0, -1), (0, .05, -1), (0, .2, -1), (0, .7, -.7), (0, 1, -.1), (0, 1, 0), (0, 1, .1), (0, .7, .7), (0, .2, 1), (0, .05, 1), (.3, .2, 1)], wd, .022, ends=False); return M.finish(50)
def lunchbox():
    """round wooden box of three layers in a pale cloth, knotted on top; hangs from the sash at the back, wearer's right"""
    M = Mesh('LunchBox', 'Torso'); r = .205; c = A3(.50, -.345, .5 + .180 + r); n = 16; t = np.linspace(0, 2 * np.pi, n + 1); lathe(M, 'lbx', c, [(.140, r - .012), (.138, r), (-.132, r), (-.142, r - .014), (-.143, .004)], n=14, v0=0, v1=26); p = P['clo']; f = np.cos(t)          # t 0 = front (away from the body)
    dr = .5 - .5 * np.cos(2 * t); low = lerp(.092, -.118, dr ** 1.1); ring = lambda q, y: np.stack([c[0] + np.sin(t) * q, c[1] + y, c[2] + np.cos(t) * q], 1); X = p.uv(np.clip(((t / 2 / np.pi + .5) % 1) * p.w, .3, p.w - .3), 0)[0]; X[n // 2:] = p.uv(np.clip((t[n // 2:] / 2 / np.pi - .5) * p.w, .3, p.w - .3), 0)[0]
    wv = 1 + .05 * np.cos(8 * t); G = [ring(.03, .235 + 0 * t), ring(.085 * wv, .200 + 0 * t), ring((r - .02) * wv, .168 + .010 * np.cos(8 * t)), ring(r + .020, .128 + 0 * t), ring(r + .024, (.128 + low) / 2), ring(r + .022, low), ring(r + .004, low + .004)]; Y = p.uv(0, np.array([.4, 3, 11, 15, 21, 28, 29.6]))[1]
    k = n // 2; [face(M, np.array(G)[:, s], X[s] if i == 0 else np.r_[p.uv(.3, 0)[0], X[s][1:]], Y, (1 if i == 0 else -1, .4, 0)) for i, s in enumerate((slice(0, k + 1), slice(k, n + 1)))]
    q = c + A3(0, .238, 0); pillow(M, P['kcl'], q + A3(0, 0, -.045), (.115, .115, .100), R180, (3, 3), .5, edge=.8)
    for s in (1, -1): A.st(M, 'ear', [q + A3(s * .03, -.005, 0), q + A3(s * .10, .035, .012), q + A3(s * .19, .030, .030), q + A3(s * .27, -.040, .050)], [(0, 1, .4)] * 2 + [(s * .3, 1, .5), (s * .6, .8, .6)], [.06, .125, .115, .015], .016)
    for s in (1, -1): hs(M, 'crd', [q + A3(s * .035, -.02, -.03), (c[0] + s * .045, -.105, .5 + .200), (c[0] + s * .045, -.075, .5 + .160), (c[0] + s * .045, -.095, .5 + .08)], .015)
    return M.finish(50)
# ---------------------------------------------------------------- 58: scroll tube and rolled cloak
TUB_ = [(.56, .110), (.555, .115), (-.555, .115), (-.56, .110)]
def lacquertube():
    """plain dark lacquered scroll tube across the back, two turns of cord at both ends; the cord goes over the right shoulder and under the left arm"""
    M = Mesh('LacquerTube', 'Torso'); ax = vg.un(A3(.80, .60, 0)); c = A3(.0, .43, .5 + .160 + .120); lathe(M, 'lac', c, TUB_, axis=ax, n=12)
    for s in (1, -1):
        lathe(M, 'cap', c, [(.612, .004), (.612, .078), (.590, .126), (.500, .126), (.488, .114)], axis=ax * s, n=12); [wind(M, c, ax, s * q, .117) for q in (.385, .425)]; knot(M, c + ax * s * .405 + A3(0, .02, .140), [[(.01, 0, 0), (.035, -.06, .010), (.045, -.13, -.004)], [(-.01, 0, 0), (-.030, -.05, .010), (-.034, -.105, .0)]])
    a, b = c + ax * .405, c - ax * .405; x = .60; hs(M, 'crd', [a + A3(.03, .09, .02), (x, .93, .665), (x + .02, 1.05, .60), (x + .02, 1.092, .44), (x + .02, 1.092, -.44), (x, 1.02, -.655), (.46, .81, -.685), (.05, .565, -.705), (-.45, .325, -.705), (-.93, .06, -.665), (-1.110, .0, -.50), (-1.110, .0, .50), (-.92, .055, .665), b + A3(-.05, -.08, .0)], .024); return M.finish(50)
def cloakroll():
    """rolled cloak of oiled cloth, two double cords; lies on the sash at the back, on the wearer's left"""
    M = Mesh('CloakRoll', 'Torso'); r, L = .150, .505; ax = vg.un(A3(1, .05, 0)); c = A3(-.40, -.325, .5 + .140 + r); g = .275; lathe(M, 'rol', c, [(L - .012, r * .84), (L, r * .97), (g + .09, r * 1.03), (g, r * .92), (g - .09, r * 1.03), (0, r * 1.05), (-g + .09, r * 1.03), (-g, r * .92), (-g - .09, r * 1.03), (-L, r * .97), (-L + .012, r * .84)], axis=ax, n=13)
    q = P['spi']; t = np.linspace(0, 2 * np.pi, 12); u = np.cross(A3(0, 0, 1), ax)
    for s in (1, -1): face(M, [c + ax * s * (L - .010 + h) + (np.cos(t)[:, None] * u + np.sin(t)[:, None] * A3(0, 0, 1)) * k * r for h, k in ((0, .90), (.010, .74), (-.014, .42), (0, .03))], q.uv(.4 + t / 2 / np.pi * 63, 0)[0], q.uv(0, np.array([.4, 3.4, 8, 11.6]))[1], ax * s)
    for s in (1, -1):
        [wind(M, c, ax, s * g + q, r * .94 + .004, pc='crg') for q in (-.022, .022)]; knot(M, c + ax * s * g + A3(0, .03, r * .92 + .030), [[(.01, 0, 0), (.045, -.06, .016), (.055, -.14, .004)], [(-.01, 0, 0), (-.030, -.055, .016), (-.036, -.120, .008)]], pc='crg'); x = c[0] + s * g; [hang(M, x + q, c + ax * s * g + A3(q, r * .93, -.02), .5 + .165, -.055, .09, pc='crg') for q in (0,)]
    return M.finish(48)
BB = dict(StrawCape=(strawcape, Q), **two(Q, 'StrawCap', 'Arm', strawcap, cr=50), LinenBand=(linenband, Q), BailScoop=(bailscoop, Q), ToggleSatchel=(togglesatchel, Q), LunchBox=(lunchbox, Q), LacquerTube=(lacquertube, Q), CloakRoll=(cloakroll, Q))
if __name__ == '__main__': run('mist_acc12', {Q: (2048, 2048)}, PAINTERS, BB, [])
