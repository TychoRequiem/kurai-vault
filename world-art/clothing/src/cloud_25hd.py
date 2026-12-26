"""Cloud 25 in HD (25-hd.png): short white vest that runs diagonally over ONE shoulder (the wearer's RIGHT), its broad strap tied with a black cord in front and behind; it ends over the upper edge of the wound sash. Nothing moves. Everything for everyone. Sheet v25 (2048 x 1024).
Parts: CloudSlantVest (body, strap, cords). Under it StoneHighNeck of Stone 21 (black). All else is shared (helper-cloud-shared).
After stone_22hd.py (paint, files) and stone_21hd.py (strap over the shoulder). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from scipy.interpolate import PchipInterpolator
from mist_13hd import calm, dash
from mist_18hd import turned, line_, seam_
from mist_17hd import soft
from stone_19hd import same, uf_
S, KV = 'v25', 5.0; SIZE = (2048, 1024); TOP, HEM = 1.02, -.115; V = lambda y: (TOP - y) * 64
CORD = same('#2b2b2e')          # painted, not dyed
F_ = lambda t: float(uf_(t))
# the upper edge, t round the body (1 = right corner in front, 3 = left corner in front, 4 and 6 behind): armhole, strap, long slant
ET = [(.5, .30), (.96, .30), (1.04, .315), (1.12, .37), (1.18, .48), (1.215, .62), (1.24, .755), (1.62, .755), (1.70, .715), (2.0, .605), (2.5, .465), (2.96, .355), (3.04, .335), (3.5, .30), (3.96, .315), (4.04, .325), (4.5, .385), (5.0, .455), (5.35, .555), (5.46, .625), (5.50, .640), (5.86, .640), (5.885, .52), (5.93, .39), (5.97, .315), (6.04, .30), (6.5, .30)]
EDGE = lambda t: np.interp((np.asarray(t, float) - .5) % 6 + .5, [a for a, _ in ET], [b for _, b in ET])
# ---------------------------------------------------------------- paint
def paint_vest():
    H = V(HEM); J, c = split('vst', S, [(18, 8), (1044, 8)], 384, H, KV, 25001); c.ripple(.06, 9, 6)
    # soft folds: from the slant and the armpits, and gathered over the sash
    for a in ((F_(1.10), .20, F_(1.42), .02, .9), (F_(2.92), .22, F_(2.52), .06, .7), (F_(2.94), .08, F_(2.62), -.02, .5), (F_(1.06), .06, F_(1.34), -.04, .7), (F_(4.10), .20, F_(4.52), .05, 1.0), (F_(5.92), .20, F_(5.55), .04, .9), (F_(4.08), .06, F_(4.40), -.03, .7), (F_(5.94), .04, F_(5.66), -.04, .7), (F_(1.44), .60, F_(1.62), .38, .7), (F_(5.68), .52, F_(5.52), .32, .7)): soft(c, (a[0], V(a[1])), (a[2], V(a[3])), .10, 3.6, 1.5 * a[4])
    t = np.linspace(.2, 6.8, 400); e, q = line_(c, [(F_(u), V(float(EDGE(u)))) for u in t], c.y > V(EDGE(c.x / 64 + .5)))
    for x in (F_(1.50), F_(2.62)): seam_(c, [(x, V(.60)), (x - .5, H)], (1.6,), .5, .7, .36)          # two long seams in front, one down the back
    seam_(c, [(F_(5.0), V(.50)), (F_(5.0), H)], (1.7, -1.7), .5, .7, .40)
    for x in (192, .2): seamline(c, [(x, V(.34)), (x, H)], (1.6,), .5, .7, .36)
    turned(c, e, 4.4, q); turned(c, H - c.y, 6.2, c.x * 382.2 / 384, 1., 1.6)
    calm(c, .12); fine(J, 1.03, .97, celshade=.22, dirt=.01, wear=.30)
    B, c = pnt('stp', S, 18, 420, LS, 24, KV, 25002, smooth=1.6); c.ripple(.10, 3, 10); [turned(c, d, 3.6, c.x) for d in (c.y, 24 - c.y)]
    for x in (CF, LS - CB):          # drawn in under the cord
        d = c.x - x; c.H -= .9 * np.exp(-(d / 2.0) ** 2); c.D *= 1 - .34 * np.exp(-(d / 3.0) ** 2)
        for y, k in ((7, 1), (12, -1), (17, 1)): soft(c, (x - 9, y + k), (x + 9, y - k), .1, 1.7, .5)
    calm(c, .12); fine(B, 1.05, 1.03, celshade=.18, dirt=.01, wear=.30)
    C, c = pnt('crd', S, 18, 580, 10, 90, 6, 25003, smooth=.8, col=CORD, tint=0); c.Cl = 1 + 0 * c.H; q = ((c.x + c.y * .9) / 5.0) % 1; c.H += .6 * np.sin(np.pi * q) ** .7; c.D *= 1 - .34 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); C.done(rough=.86, dirt=.03)
    lining(S, 120, 580, 25004, '#a09d97')
# ---------------------------------------------------------------- body
iv = lambda Y, A: (lambda y: np.interp(-np.asarray(y, float), [-q for q in Y], A))
FR = iv([1.02, .74, .40, .16, .0, -.06, HEM], [.108, .104, .110, .126, .152, .160, .152]); BK = iv([1.02, .74, .40, .16, .0, -.06, HEM], [.106, .100, .104, .118, .142, .150, .143]); SD = iv([.40, .20, .04, -.06, HEM], [.042, .050, .074, .092, .088])
def off_(t, y):
    """distance from the body at each point (heights differ per column)"""
    q = np.asarray(t, float) % 6; m = lambda a: np.sin(np.pi * np.clip(a, 0, 2) / 2).clip(0) ** .5; return np.where(side6(q), SD(y), np.where(q < 3.5, FR(y) * (.74 + .26 * m(q - 1)), BK(y) * (.74 + .26 * m(q - 4))))
KQ = [0, .05, .22, .42, .62, .78, .90, .985, 1.]
def body():
    M = Mesh('CloudSlantVest', 'Torso'); p = P['vst']; yf = lambda t, k: (lambda e: e + (HEM - e) * k)(EDGE(t))
    for T in ([.5, .97, 1.03, 1.10, 1.17, 1.215, 1.24, 1.45, 1.65, 1.85, 2.1, 2.4, 2.7, 2.97, 3.03, 3.4999], [3.5, 3.97, 4.03, 4.3, 4.6, 4.9, 5.2, 5.36, 5.48, 5.68, 5.86, 5.89, 5.93, 5.97, 6.03, 6.4999]):
        sheet(M, p, 1, .5, T, KQ, lambda t, k: off_(t, yf(t, k)), TOP, gain=lambda k: .75, th=.034, line=3, tuck=(1, 0), uf=uf_, med=MED(p), yf=yf, lp=P['lin'])
    strap(M); [tie(M, b) for b in (0, 1)]; return M.finish(56)
# ---------------------------------------------------------------- strap: from chest over the shoulder to the back; (x middle, y, z, half width)
SP = [(.572, .675, -.5 - .118, .186), (.578, .745, -.5 - .125, .178), (.630, .86, -.5 - .124, .176), (.700, .975, -.5 - .124, .172), (.735, 1.030, -.5 - .085, .170), (.770, 1.054, -.42, .168), (.795, 1.064, -.18, .166), (.800, 1.066, .10, .166), (.785, 1.056, .40, .167), (.765, 1.030, .5 + .078, .168), (.752, .975, .5 + .116, .170), (.725, .86, .5 + .114, .174), (.692, .72, .5 + .114, .177), (.682, .635, .5 + .119, .178), (.680, .565, .5 + .111, .186)]
SA = np.array(SP, float); SL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(SA[:, :3], axis=0), axis=1))]; LS = float(SL[-1] * 64); CF, CB = float(SL[1] * 64), float((SL[-1] - SL[-2]) * 64)          # places of the cords along it
def strap(M):
    p = P['stp']; s = np.unique(np.r_[np.linspace(0, SL[-1], 21), SL[1], SL[1] - .035, SL[1] + .035, SL[-2], SL[-2] - .035, SL[-2] + .035]); a = np.stack([PchipInterpolator(SL, SA[:, i])(s) for i in range(4)], 1); t = np.gradient(a[:, :3], s, axis=0); t[:, 0] = 0; n = np.stack([0 * s, -t[:, 2], t[:, 1]], 1); n /= np.linalg.norm(n, axis=1, keepdims=True); n = np.where((n[:, 1] < -.01)[:, None], -n, n)
    n = np.where((np.abs(a[:, 1]) < .97)[:, None], np.stack([0 * s, 0 * s, np.sign(a[:, 2])], 1), n); pin = np.maximum(np.exp(-((s - SL[1]) / .045) ** 2), np.exp(-((s - SL[-2]) / .045) ** 2)); G = []
    for q, h in ((-1, -.048), (-.96, -.004), (-.5, .006), (0, .008), (.5, .006), (.96, -.004), (1, -.048)): r = p.rel(s * 64, np.full(len(s), 12 - 11.6 * q)) - MED(p); G.append(a[:, :3] + np.stack([q * a[:, 3] * (1 - .10 * pin), 0 * s, 0 * s], 1) + n * (h - .012 * pin + .7 * r * (abs(q) < 1))[:, None])
    X = p.uv(s * 64, 0)[0]; Y = p.uv(0, np.array([24, 23.2, 18, 12, 6, .8, 0]))[1]; m = len(s) // 2; G = np.array(G); fl = np.cross(G[3, m + 1] - G[3, m], G[4, m] - G[3, m]) @ n[m] < 0; M.grid(G, X, Y, flip=not fl)
    for i, d in ((0, 1), (-1, 1)): e = G[:, i]; face(M, np.stack([e, e - n[i] * .05 * (np.array([0, 1, 1, 1, 1, 1, 0]))[:, None]], 1), np.stack([np.full(7, X[i]), np.full(7, X[i] + (4 if i == 0 else -4))], 1), Y, (0, -1, 0))
def tube(M, pts, r=.019, n=5, sm=2, piece='crd'):
    """round cord along points; pts are rounded off first"""
    p = P[piece]; a = np.array(pts, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(a, axis=0), axis=1))]; k = (len(a) - 1) * sm + 1; s = np.interp(np.linspace(0, len(a) - 1, k), range(len(a)), L); q = np.stack([PchipInterpolator(L, a[:, i])(s) for i in range(3)], 1) if len(a) > 2 else np.stack([np.interp(s, L, a[:, i]) for i in range(3)], 1)
    t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); u = np.cross(t[0], A3(.31, .42, .85)); G = []; an = np.linspace(0, 2 * np.pi, n + 1)
    for i in range(k): u = u - t[i] * (u @ t[i]); u /= np.linalg.norm(u); w = np.cross(t[i], u); G.append(q[i] + r * (np.cos(an)[:, None] * u + np.sin(an)[:, None] * w))
    f = p.w / (2 * np.pi * r * 64); v = np.minimum(s * 64 * f, p.h - 1) + .5; G = [q[0] + (G[0] - q[0]) * .1] + G + [q[-1] + (G[-1] - q[-1]) * .1]; v = np.r_[v[0], v, v[-1]]; X = p.uv(np.linspace(0, p.w, n + 1), 0)[0]; G = np.array(G); nn = np.cross(G[2, 1] - G[1, 1], G[1, 2] - G[1, 1]); M.grid(G, X, p.uv(0, v)[1], flip=(nn @ (G[1, 1] - q[0])) > 0)
def tie(M, back):
    """cord round the strap, a flat knot with two loops and two ends"""
    x, y, z, w = SA[-2 if back else 1]; w *= .93; s = 1 if back else -1; k = x + .055; Z = lambda u: z + s * u; e = [(x - w - .006, y + .004, Z(-.045)), (x - w - .008, y + .003, Z(.004)), (x - w * .6, y, Z(.024)), (x, y - .003, Z(.026)), (x + w * .6, y, Z(.024)), (x + w + .008, y + .004, Z(.004)), (x + w + .006, y + .005, Z(-.045))]; tube(M, e, .025, 5, 1)
    yk = y - .004; tube(M, [(k - .006, yk + .046, Z(.026)), (k - .002, yk + .022, Z(.050)), (k + .002, yk - .022, Z(.050)), (k + .006, yk - .046, Z(.026))], .034, 6, 1)
    for a, b, l in ((1, .75, .205), (-1, .55, .185)): d = A3(a * b, -1, 0); d /= np.linalg.norm(d); o = A3(-d[1], d[0], 0) * a; q = lambda u, v, h: tuple(A3(k, yk, 0) + d * u + o * v + A3(0, 0, Z(h))); tube(M, [q(.005, .0, .044), q(l * .42, .044, .046), q(l * .88, .044, .034), q(l, .004, .028), q(l * .82, -.034, .028), q(l * .4, -.022, .038), q(.005, -.004, .040)], .0195, 5, 1)
    for a, l in ((.060, .37), (-.026, .31)): tube(M, [(k + a * .2, yk - .01, Z(.036)), (k + a * .8, yk - .11, Z(.034)), (k + a, yk - .21, Z(.026)), (k + a * 1.05, yk - l, Z(.024))], .0195, 5, 1)
B25 = dict(CloudSlantVest=(body, S))
def white(s, k=.70):
    """the painted cloth is warm (as linen) and turns white dye yellow: takes most of that cast out of the dyed part of the game map, brightness stays"""
    f = f'{R}/models/hq_{s}_color_game.png'; a = np.array(Image.open(f)).astype(float); m = (a[..., 3:] / 255) * k; l = a[..., :3].max(-1, keepdims=True) * .985; a[..., :3] = a[..., :3] * (1 - m) + l * m; Image.fromarray(np.clip(a + .5, 0, 255).astype('u1'), 'RGBA').save(f)
if __name__ == '__main__':
    ms = run('cloud25', {S: SIZE}, [paint_vest], B25, []); import geo; geo.glb(list(ms.values()), f'{R}/models/hq_{S}.glb', atlas=np.array(SIZE, float)); 'paint' in sys.argv and white(S); print('sum', sum(len(m.F) for m in ms.values()))
