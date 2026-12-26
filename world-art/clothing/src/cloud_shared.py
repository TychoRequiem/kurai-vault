"""Shared Cloud pieces, sheet 'cloudshared' (2048 source, 1024 in the game): CloudShinGuard, CloudArmGuard, CloudStripeArm, CloudStripeSleeve, CloudAshArm, CloudAshShin, CloudCordShin, CloudPleatLeg (limb parts R and L), CloudPleatHip (torso).
CloudPleatLeg and -Hip have the shape and the bones of Sand 49 (sand_49hd.py, skirt_49.py, imported and not changed), with a pleated painting of their own. Everything else that Cloud shares exists already: table in vault-inbox/2026-12-26-helper-cloud-shared.md"""
from hd import *
import sand_49hd as s49
S = 'cloudshared'
BLK, WHI, ASH = '#2e2e33', '#bdbcb9', '#8c8d8e'          # stripes no dye touches = white #d0cfcb and light grey #9a9b9b as a dye would give them
TS = [.02, .5, .985, 1.015, 1.5, 1.985, 2.015, 2.5, 2.985, 3.015, 3.5, 3.985, 4.02]          # close to the corners, no skin between the legs
# ---------------------------------------------------------------- hard guards: one plate, two cords, small bows
ST_, SB_ = -.075, -.485; T_S = np.array([.30, .62, .955, 1.045, 1.24, 1.5, 1.76, 1.955, 2.045, 2.40, 2.72])          # shin: outside, front, inside
AT_, AB_ = .05, -.70; T_A = np.array([-.76, -.50, -.24, -.045, .045, .24, .5, .76, .955, 1.045, 1.30, 1.56, 1.80])          # arm: back, outside, front
def plate(M, n, T, ys, off, bend):
    y0, y1 = ys[0], ys[-1]; p = P[n]; md = (T[0] + T[-1]) / 2; hw = (T[-1] - T[0]) / 2; r = lambda t: np.clip((np.asarray(t, float) - md) / hw, -1, 1); ym, yh = (y0 + y1) / 2, (y0 - y1) / 2
    yf = lambda t, y: y + np.abs(r(t)) ** 2.4 * (bend[0] * float(S01((y - ym) / yh)) + bend[1] * float(S01((ym - y) / yh)))
    G = sheet(M, p, .5, .5, T, ys, off, y0, gain=.5, tuck=(0, 1), ends=(1, 1), th=.05, yf=yf, kv=(p.h - .4) / ((y0 - y1) * 64), v0=.2, uf=lambda t: (r(t) + 1) / 2 * (p.w - .4) + .2)
    e = G[0]; i = outline_in(e, .5, .5); a = e + (i - e) * np.clip(.045 / np.maximum(np.linalg.norm(i - e, axis=1, keepdims=True), .045), 0, 1); u = np.linspace(3, p.w - 3, len(T)); face(M, [a, e], p.uv(u, 0)[0], p.uv(0, np.array([1.6, .4]))[1], (0, 1, 0)); d = i - [0, .035, 0]; q = P['knt']; face(M, [d, a], q.uv(np.linspace(2, 22, len(T)), 0)[0], q.uv(0, np.array([22., 20.]))[1], (0, 1, 0))          # thickness of the plate, dark behind it
def cord(M, y, off):
    """round cord, one turn"""
    h = .024; T = np.array([.02, .25, .5, .75, .97, 1.03, 1.25, 1.5, 1.75, 1.97, 2.03, 2.5, 2.97, 3.03, 3.5, 3.97, 4.02])
    sheet(M, P['crd'], .5, .5, T, [y + h, y, y - h], lambda t, q: off(np.asarray(t, float) % 4, y) + (.030 if abs(np.mean(q) - y) < .004 else .010), y + h, gain=0, med=0., v0=.2, kv=4.6 / (2 * h * 64), uf=lambda t: np.asarray(t, float) * 31.8)
def ribbon(M, pts, n, w):
    """end of a cord: two flat sides, .014 apart"""
    a = np.array(pts); p = P['crd']; u = p.uv(np.linspace(2, 40, len(a)), 0)[0]; d = np.gradient(a, axis=0); s = np.cross(d, n); s /= np.linalg.norm(s, axis=1, keepdims=True); g = np.stack([a - s * w / 2, a + s * w / 2]); v = p.uv(0, np.array([.4, 4.6]))[1]; face(M, g + n * .014, u, v, tuple(n)); face(M, g, u, v, tuple(-n))
def bow(M, at, ax, n, w=.115, tail=.17):
    """knot with two loops and two hanging ends on the side n; ax = sideways direction"""
    at, ax, n = (np.array(k, float) for k in (at, ax, n)); up = np.array([0, 1., 0]); q = lambda a, b, c: tuple(at + ax * a + up * b + n * c)
    for s_ in (1, -1):
        ribbon(M, [q(0, 0, .012), q(s_ * w * .55, .040, .040), q(s_ * w, .008, .030), q(s_ * w * .55, -.030, .014)], n, .036)
        ribbon(M, [q(s_ * .008, -.004, .026), q(s_ * .038, -tail * .5, .022), q(s_ * (.050 + .012 * (s_ > 0)), -tail * (1 if s_ > 0 else .84), .012)], n, .034)
    r = .030; g = np.array([[q(r * a * k, r * b * k, c) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1), (1, 1))] for k, c in ((1.1, .0), (1., .040), (.05, .050))]); p = P['knt']; f = np.cross(g[1, 0] - g[0, 0], g[0, 1] - g[0, 0]) @ (g[0, 0] + g[0, 1] - 2 * at) > 0
    M.grid(g, p.uv(np.linspace(1, 23, 5), 0)[0], p.uv(0, np.array([1., 12, 22]))[1], flip=not f)
def shinoff(t, y):
    """a soft ridge down the front; thin on the inside, where the other leg stands"""
    t = np.asarray(t, float) % 4; f = np.floor(t).astype(int); q = t - f; e = np.abs(q - .5) * 2; k = float(np.interp(-np.mean(y), [.04, .10, .20, .34, .44, .49], [.90, .98, 1.04, 1.00, .94, .98])); return k * np.choose(f, [.098 - .010 * e ** 2, .138 - .056 * e ** 1.6, .060 + 0 * q, .060 + 0 * q])
def shinguard(M):
    ys = [ST_, ST_ - .022, -.14, -.23, -.32, -.41, SB_ + .022, SB_]; rim = lambda t, y: shinoff(t, y) - .014 * (y in (ST_, SB_)); plate(M, 'shp', T_S, ys, rim, (-.030, .022))
    co = lambda t, y: np.where((t > .30) & (t < 2.72), shinoff(t, y) + .004, .052)
    for y in (-.150, -.410): cord(M, y, co)
    bow(M, (0, -.150, .5 + .072), (1, 0, 0), (0, 0, 1))
def armoff(t, y):
    t = np.asarray(t, float) % 4; f = np.floor(t).astype(int); q = t - f; e = np.abs(q - .5) * 2; k = float(np.interp(-np.mean(y), [-.05, .02, .12, .30, .50, .60, .70], [.052, .030, .008, 0, -.004, .002, .030])); return k + np.choose(f, [.128 - .044 * e ** 1.8, .086 + .010 * (1 - q), .050 + 0 * q, .086 + .010 * q])
def armguard(M):
    ys = [AT_, AT_ - .022, -.07, -.18, -.31, -.44, -.56, -.64, AB_ + .022, AB_]; rim = lambda t, y: armoff(t, y) - .014 * (y in (AT_, AB_)); plate(M, 'arp', T_A, ys, rim, (-.085, .030))
    co = lambda t, y: np.where((t < 1.80) | (t > 3.24), armoff(t, y) + .004, .056)
    for y in (-.13, -.585): cord(M, y, co); bow(M, (-.335, y, -.5 - .118), (1, 0, 0), (0, 0, -1), .075, .13)
# ---------------------------------------------------------------- striped wraps
def tube(n, y0, y1, ys, off, v0=0., kv=1.): return lambda M: sheet(M, Half(P[n]), .5, .5, TS, [y0, *ys, y1], limb_off(off, .9), y0, gain=.8, tuck=(1, 1), v0=v0, kv=kv)
SLT, SLB, BA = .62, -.72, 9.53          # long sleeve; height of one band
FT = SLB + 5 * BA / 64          # forearm: the lowest five bands
FA = ([FT - .014, -.12, -.26, -.42, -.56, SLB + .014], [(FT, .034), (FT - .014, .046), (-.35, .048), (SLB + .014, .046), (SLB, .034)])
stripearm = tube('stc', FT, SLB, *FA, 4 * BA)
stripesleeve = tube('stc', SLT, SLB, [SLT - .014, .46, .30, .12, -.06, -.24, -.42, -.58, SLB + .014], [(SLT, .032), (SLT - .014, .046), (.1, .052), (-.35, .046), (SLB + .014, .044), (SLB, .034)])
asharm = tube('sta', FT, SLB, *FA)
ashshin = tube('sta', .06, -.535, [-.06, -.18, -.30, -.42], [(.06, .036), (-.10, .042), (-.30, .042), (-.44, .040), (-.535, .034)], 0., 5 * BA / 38.1)
CT_ = -.150          # cord shin: starts just above the hem of the balloon trousers (-.212); a higher one shows as a white spot between the legs
cordshin = tube('cor', CT_, -.535, [CT_ - .012, -.22, -.29, -.36, -.43, -.49], [(CT_, .034), (CT_ - .012, .042), (-.30, .045), (-.535, .036)])
# ---------------------------------------------------------------- pleated trousers
def pleathip(): M = s49.duskhip(); M.name = 'CloudPleatHip'; return M
PX = (.13, .33, .53, .74, .93)          # pleats, distance from the middle of the body
# ---------------------------------------------------------------- paint
def steel(c, p, sd, a, b):
    """hard and smooth: broad soft light, a turned rim, a few hair scratches; dyed"""
    w, h = c.w, c.h; e = np.minimum(np.minimum(c.x, w - c.x), np.minimum(c.y, h - c.y)); c.H += .05 * c.noise(9, 7); m = sstep(2.5, 2.1, e); c.H += .9 * m; c.D *= 1 - .34 * np.exp(-((e - 2.7) / .5) ** 2); c.D *= 1 + .10 * m
    r = np.random.default_rng(sd); c.C = np.clip(c.C * (1 + (.010 * c.noise(11, 8) + .008 * c.noise(1.6, 1.2))[..., None]), 0, 1); c.M = np.maximum(c.M, .10)
    for x, y in zip(r.uniform(6, w - 14, 12), r.uniform(5, h - 5, 12)): d, _, _ = c.dist([(x, y), (x + r.uniform(3, 9), y + r.uniform(-4, 2))]); c.D *= 1 + .14 * np.exp(-(d / .2) ** 2)
    p.done(weave=0, dirt=0, wear=.05, sun=0, relief=1.3, rough=.42, pad=14, shade=lerp(a, b, c.y / h))
def bands(c, col, n):
    """odd bands in a second colour that no dye touches; the two cloths are sewn together"""
    h = c.h / n; wv = c.y + .30 * np.sin(c.x / 128 * np.pi * 2 + 1) + .10 * c.noise(8, 8); s_ = np.zeros_like(c.H)
    for i in range(1, n, 2): s_ = np.maximum(s_, sstep(i * h - .22, i * h + .22, wv) * sstep((i + 1) * h + .22, (i + 1) * h - .22, wv))
    c.Cl = s_; c.C = lerp(c.C, rgb(col), s_[..., None]); c.T = c.T * (1 - s_)
    for i in range(1, n): d = wv - i * h; c.H -= .45 * np.exp(-(d / .5) ** 2); c.D *= 1 - .30 * np.exp(-(d / .40) ** 2)
def kpleat(c, x, d, y0, a=1.5):
    """pressed pleat down to the hem: the upper layer ends at x and looks towards d"""
    z = (c.x - x) * d; m = sstep(y0 - 2, y0 + 3, c.y); c.H += a * m * np.where(z < 0, np.exp(np.minimum(z, 0) / 7.), np.exp(-(z / .5) ** 2)); c.D *= 1 - .50 * m * np.exp(-((z - .3) / .55) ** 2); c.D *= 1 - .24 * m * np.where(z > 0, np.exp(-np.maximum(z, 0) / 3.4), 0); c.D *= 1 + .07 * m * np.where(z < 0, np.exp(-((z + 1.6) / 1.3) ** 2), 0)
def paint_shared():
    F_ = dict(celshade=.20, dirt=.0, wear=.35); h = (1 - s49.HEM) * 64; A, c = split('leg', S, [(18, 8), (850, 8)], 256, h, 6.2, 9701, 2.0); c.ripple(.10, 11, 6)
    for x in PX: kpleat(c, 128 - 64 * x, -1, -4); kpleat(c, 192 + 64 * x, 1, -4)
    for x, d in ((12, -1), (32, -1), (52, 1)): kpleat(c, x, d, 10, 1.2)
    for x, y0, d, a, w in ((22, 30, -2, 1.1, 4.2), (43, 40, 2, 1.2, 4.0), (84, 50, -2, 1.2, 4.2), (110, 46, 2, 1.1, 3.8), (212, 50, -2, 1.1, 3.8), (236, 44, 2, 1.2, 4.2)): s49.soft(c, x, y0, h + 22, d, a, w)
    e = np.minimum(np.abs(c.x - 126), np.abs(c.x - 194)); on_ = (c.x < 160) * sstep(152, 128, c.x) + (c.x >= 160) * sstep(168, 192, c.x); on_ = np.clip(on_, 0, 1) * sstep(12, 40, c.y); c.D *= 1 - .30 * on_ * np.exp(-(e / 5.0) ** 2); c.D *= 1 - .42 * sstep(127, 130, c.x) * sstep(193, 190, c.x) * sstep(8, 30, c.y); [c.shade(c.poly(q, .5), .68) for q in ([(129, 14), (129, h + 4), (114, h + 4), (122, 46)], [(191, 14), (191, h + 4), (206, h + 4), (198, 46)])]          # inside of the legs in shadow: two legs, not a skirt
    s49.turned(c, h - c.y, 5.0, c.x, st=1.4); s49.calm(c); fine(A, 1.10, 1.02, **F_)
    h = (s49.HT + 1 + s49.RH * np.sin(s49.HA[-1])) * 64; X, c = pnt('hip', S, 18, 612, 384, h, 4.3, 9702, True, 1.8); c.ripple(.10, 9, 6)
    for x in PX:
        for s_ in (1, -1): kpleat(c, 128 - 64 * x * s_, -s_, -4, 1.3); kpleat(c, 320 + 64 * x * s_, s_, -4, 1.3)
    s49.calm(c); fine(X, 1.10, 1.10, **F_); lining(S, 1700, 620, 9703, '#8a8684')
    B_, c = pnt('stc', S, 18, 900, 128, 9 * BA, 6.1, 9704, False, 2.0); c.ripple(.24, 9, 7); bands(c, WHI, 9)
    for q in ((112, 58, 86, 65), (110, 72, 84, 77), (18, 60, 44, 66), (120, 24, 98, 33), (16, 74, 40, 80), (8, 26, 28, 35)): crease(c, *q, 1.1, 2.6, .10)
    s49.calm(c, .5); fine(B_, 1.04, .96, celshade=.18, wear=.3, dirt=.02)
    N, c = pnt('sta', S, 830, 900, 128, 5 * BA, 6.1, 9705, False, 2.0); c.ripple(.24, 9, 7); bands(c, ASH, 7)
    for q in ((112, 15, 86, 22), (110, 32, 84, 37), (18, 16, 42, 23), (14, 34, 38, 40)): crease(c, *q, 1.1, 2.6, .10)
    s49.calm(c, .5); fine(N, 1.04, .96, celshade=.18, wear=.3, dirt=.02)
    w = (T_S[-1] - T_S[0]) * 64; p, c = pnt('shp', S, 830, 1220, w, (ST_ - SB_) * 64, 6.0, 9706, False, 1.2); u = c.x / 64 + T_S[0] + .10 * (c.y / c.h - .5); c.D *= .90 + .20 * sstep(1.60, 1.42, u) * sstep(1.02, 1.22, u) + .06 * np.exp(-((u - .55) / .16) ** 2) - .06 * np.exp(-((u - 1.98) / .10) ** 2); steel(c, p, 3, 1.05, .95)
    w = (T_A[-1] - T_A[0]) * 64; p, c = pnt('arp', S, 18, 1460, w, (AT_ - AB_) * 64, 6.0, 9707, False, 1.2); u = c.x / 64 + T_A[0] + .10 * (c.y / c.h - .5); c.D *= .90 + .20 * sstep(.58, .42, u) * sstep(.06, .24, u) + .10 * sstep(1.50, 1.36, u) * sstep(1.06, 1.20, u) + .08 * np.exp(-((u + .45) / .14) ** 2); steel(c, p, 5, 1.05, .95)
    W_, c = pnt('cor', S, 18, 1770, 128, (CT_ + .535) * 64, 7.0, 9710, False, 1.0, CLO, 1); bandage(c, 5, 31, 3.0); c.D = lerp(1., c.D, .55); s49.calm(c, .3)
    for q in (1, -1): f = 11.6 + q * 6.2 * np.cos(np.pi * c.x / 128); sl = np.sqrt(1 + (6.2 * np.pi / 128 * np.sin(np.pi * c.x / 128)) ** 2); e = np.abs(c.y - f) / sl; m = sstep(1.05, .80, e); c.layer(m, BLK, .9, tint=0, shadow=.6, sr=1.0); c.H += .5 * np.exp(-(e / .7) ** 2)          # one black cord, crossed once
    fine(W_, 1.04, .98, twill=.018, celshade=.10, wear=.20, dirt=.02)
    p, c = pnt('crd', S, 1080, 1460, 128, 5, 6.0, 9708, True, .8, BLK, 0); c.Cl = 1; q = (c.x / 4.92 + c.y / 6) % 1; c.H += 1.2 * np.sin(np.pi * S01(c.y / 5)) + .6 * np.sin(np.pi * q) ** .6; c.D *= 1 - .34 * np.exp(-(np.minimum(q, 1 - q) / .12) ** 2); fine(p, 1.15, 1.05, twill=0, celshade=0, wear=.3, dirt=.0)
    p, c = pnt('knt', S, 1080, 1530, 24, 24, 6.0, 9709, False, 1.2, BLK, 0); c.Cl = 1; c.H += 1.6 * np.sin(np.pi * S01(c.x / 24)); [ink(c, [(q + 2, 1), (13 + (q - 12) * .6, 23)], .5, .35) for q in (5, 13, 20)]; fine(p, 1.15, 1.0, celshade=.1, dirt=0)
B = dict(**two(S, 'CloudShinGuard', 'Leg', shinguard, cr=50), **two(S, 'CloudArmGuard', 'Arm', armguard, cr=50), **two(S, 'CloudStripeArm', 'Arm', stripearm), **two(S, 'CloudStripeSleeve', 'Arm', stripesleeve), **two(S, 'CloudAshArm', 'Arm', asharm), **two(S, 'CloudAshShin', 'Leg', ashshin), **two(S, 'CloudCordShin', 'Leg', cordshin),
         CloudPleatHip=(pleathip, S), **two(S, 'CloudPleatLeg', 'Leg', s49.leg))
def write(ms):
    """the two trouser legs apart, with the bones of Sand 49 (same names WR_ and WL_, same places)"""
    import json, geo, skirt_07 as S7, skirt_49 as K
    PAN = dict(CloudPleatLegR=('WR', 'Right Leg'), CloudPleatLegL=('WL', 'Left Leg')); geo.glb([m for n, m in ms.items() if n not in PAN], f'{R}/models/hq_{S}.glb', atlas=np.array((2048, 2048), float)); out = []; Y0, LONG = K.dims()
    for n, (p, limb) in PAN.items():
        S7.bones, S7.weights = (lambda _, p=p: K.bones(p)), K.weights; q = S7.glb(ms[n], f'{R}/models/hq_{S}_{n.lower()}.glb', 0)
        for b in q['bones']: b['limb'] = b.pop('torso')
        q.update(prefix=p, limb=limb, columns=2, sides=[-1, 1], rows=K.N, tail=round(LONG / K.N, 4)); out.append(q)
    json.dump(out, open(f'{R}/models/cloudshared_bones.json', 'w'), indent=1); print('bones', [(q['part'], q['tris'], len(q['bones'])) for q in out])
if __name__ == '__main__': write(run('cloudshared', {S: (2048, 2048)}, [paint_shared], B, []))
