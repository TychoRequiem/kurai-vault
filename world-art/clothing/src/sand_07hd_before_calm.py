"""Sand 7 in HD (7-hd.png): long sleeveless dress with a small stand-up collar, split at both sides; long bandages. Everything for everyone. Sheet v07 (the lower third is free for the accessories).
Parts: SandDress (body, hips and a round shell under the hip joint), SandTailR/L (front and back panel, go with the legs), LongWrapR/L. Reused: BaggyHip, BaggyLegR/L (43, l43), OpenSandalR/L + BareToesR/L (4, l4), drawn sleeveless shirt of 3.
Body and panels read ONE painting in four strips; each strip ends at the middle of a side or at the middle of front / back, so no sheet of cloth crosses a strip. Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
S, K7 = 'v07', 4.9; TOP = 1.02; V = lambda y: (TOP - y) * 64
HEMY = -.12; YB = HEMY - 2; SLIT = -.62          # hem on the leg, the same on the torso, top of the slits
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
OQ = [(-.55, .086), (-.80, .100), (-1.0, .116), (-1.4, .152), (YB, .216)]; O_ = lambda y: pk(OQ, y)          # distance from the body, from the waist down
DP = [(1.02, .058, .058), (.72, .112, .092), (.42, .124, .094), (.05, .102, .086), (-.25, .088, .082), (-.45, .080, .078), (-.60, .086, .086)]
EQ = [(SLIT, .50), (-.70, .64), (-.78, .78), (-.85, .90), (-.92, 1.008), (-1.0, 1.05), (-1.3, 1.08), (YB, 1.13)]; E_ = lambda y: pk(EQ, y)          # edge of the slit along the outline: .5 = middle of the side, 1 = corner
CH, YK = .555, .74          # seam over the chest, yoke on the back
# ---------------------------------------------------------------- paint
def dash(c, d, q, m):
    """row of stitches where d = 0, along q"""
    g = np.exp(-(d / .34) ** 2) * sstep(.36, .28, np.abs(q / 3.9 % 1 - .5)) * m; z = np.exp(-(d / .85) ** 2) * m; c.H += .38 * g - .20 * z; c.D *= (1 - .20 * z * (1 - g)) * (1 + .26 * g)
def softfold(c, x, y0, y1, d, a):
    """long hanging fold that begins and ends without a mark"""
    q = S01((c.y - V(y0)) / (V(y1) - V(y0))); g = np.sin(np.pi * q ** .75) ** 1.2; z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * g * np.exp(-(z / 3.0) ** 2)
def paint_v07():
    """across: u = 64 * (t - .5), t along the outline of the torso. 32 / 160 = front corners, 96 = middle of the front, 224 / 352 = back corners, 288 = middle of the back"""
    H = V(YB); J, c = split('sdr', S, [(18, 8), (523, 8), (1028, 8), (1533, 8)], 384, H, K7, 7001); c.ripple(.34, 9, 6)
    for q in ((37, V(.40), 58, V(.24), 1.4), (155, V(.40), 134, V(.24), 1.4), (36, V(-.18), 60, V(-.30), 1.2), (156, V(-.20), 130, V(-.32), 1.2), (229, V(.42), 256, V(.24), 1.4), (347, V(.42), 320, V(.24), 1.4), (230, V(-.20), 258, V(-.32), 1.2), (346, V(-.20), 318, V(-.32), 1.2)): crease(c, *q, 2.8, .11)
    for x, y0, y1, d, a in ((48, -.70, -1.75, -3, 1.4), (74, -.55, -1.95, -3, 1.5), (112, -.80, -2.0, 3, 1.3), (142, -.60, -1.85, 4, 1.5), (238, -.62, -1.9, -3, 1.4), (264, -.85, -2.0, -2, 1.3), (312, -.85, -2.0, 2, 1.3), (338, -.62, -1.9, 3, 1.4)): softfold(c, x, y0, y1, d, a)          # few, long and soft
    for x, y0, d in ((82, -1.25, 1), (126, -.95, -1), (270, -1.2, 1), (330, -1.05, -1)): m = c.poly([(x, V(y0)), (x + 8 * d, H + 4), (x - 2 * d, H + 4)], .6); c.shade(m, .86)          # long flat shadow, as drawn
    c.D *= 1 - .13 * np.exp(-((c.y - V(-.47)) / 9) ** 2)          # waist
    # yoke of the back, seam over the chest, side seams of the bust, middle of the back
    m = c.rect(224, -4, 352, V(YK)); c.layer(m, CLO, 1.0, keep=1, shadow=.6, sr=2.0); c.hem(m, 1.1, .6); ink(c, [(224, V(YK)), (352, V(YK))], .5, .45); stitches(c, [(224, V(YK)), (352, V(YK))], (-1.7,))
    seamline(c, [(288, V(YK)), (288, H)], (1.8,), .5, .8, .42); seamline(c, [(32, V(.49)), (62, V(CH - .012)), (96, V(CH)), (130, V(CH - .012)), (160, V(.49))], (-1.7,), .5, .8, .42)
    for x, d in ((58, 1), (134, -1)): seamline(c, [(x, V(CH - .012)), (x + d, V(.20)), (x + 3 * d, V(-.44))], (1.6 * d,), .45, .6, .34)
    # closing: one half lies over the other, one flat hook
    m = c.poly([(89.6, -4), (120, -4), (120, V(CH) - .4), (89.6, V(CH) - .4)], .25) * sstep(112, 100, c.x); c.layer(m, CLO, 1.0, keep=.8, shadow=.6, sr=1.7) ; ink(c, [(89.6, V(.86)), (89.6, V(CH))], .45, .48); stitches(c, [(89.6, V(.84)), (89.6, V(CH) - 1.5)], (-1.7,))
    v = V(.735); m = c.rect(87.6, v - .8, 93.4, v + .8, .2); c.layer(m, '#6c6e6b', .8, tint=0, shadow=.6, sr=1.0, metal=1); c.shade(sstep(.7, .4, np.hypot(c.x - 92.3, c.y - v)), .55)          # one flat hook: a row of them looked like a zip
    # bound armholes, only as far as the arm hides the side
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): a = c.poly([(x - d, -4), (x + 3.4 * d, -4), (x + 3.4 * d, V(.34)), (x - d, V(.26))], .25); c.layer(a, CLO, .8, keep=.7, shadow=.45); c.hem(a, 1., .6); ink(c, [(x + 3.4 * d, 0), (x + 3.4 * d, V(.34)), (x - d, V(.26))], .4, .34); stitches(c, [(x + 2.2 * d, 0), (x + 2.2 * d, V(.36))], (0,))
    # turned edges of the slits and the hem
    q = c.x % 192; w = np.minimum(q, 192 - q); e = w - np.interp(c.y, [V(a) for a, _ in EQ], [(b - .5) * 64 for _, b in EQ]); on_ = sstep(V(SLIT) - 1, V(SLIT) + 5, c.y)
    seamline(c, [(192, V(.26)), (192, V(SLIT))], (1.6,), .5, .7, .4); seamline(c, [(.2, V(.26)), (.2, V(SLIT))], (-1.6,), .5, .7, .4)
    m = sstep(5.8, 5.4, e) * on_; c.layer(m, CLO, .9, keep=.7, shadow=.55, sr=1.7); c.D *= 1 - .34 * np.exp(-((e - 5.9) / .45) ** 2) * on_; dash(c, e - 4.4, c.y, on_)
    h = H - c.y; m = sstep(6.4, 6.0, h); c.layer(m, CLO, 1.0, keep=.6, shadow=.58, sr=1.8); c.D *= 1 - .38 * np.exp(-((h - 6.5) / .45) ** 2); dash(c, h - 5.0, c.x, 1.)
    for s_ in (1, -1):          # a short bar holds the top of every slit
        for x0 in (0, 192): x = (x0 + s_ * 5.4) % 384; m = c.rect(x - 4.2, V(SLIT) + 1.2, x + 4.2, V(SLIT) + 2.9, .25); c.layer(m, CLO, .8, keep=.3, shadow=.6, sr=1.1); c.shade(m, .90)
    fine(J, 1.04, .94, celshade=.30)
    B, c = pnt('bdl', S, 18, 1040, 128, 66, 6.0, 7002, False, 1.0, CLO, 1); bandage(c, 7, 17, 5.0); fine(B, 1.04, .98, twill=.018, celshade=.10, wear=.30, dirt=.03)
    L, c = pnt('collar', S, 820, 1040, 200, 27, 3.95, 7003, smooth=1.6); c.ripple(.30, 4, 9); c.H += 1.0 * np.sin(np.pi * S01(c.y / 27)) ** .8; m = c.rect(-3, -3, 210, 4.4); c.layer(m, CLO, .8, keep=.6, shadow=.5); c.hem(m, 1.0, .7); ink(c, [(0, 4.4), (200, 4.4)], .5, .4); stitches(c, [(0, 7.4), (200, 7.4)], (0,)); seamline(c, [(0, 23), (200, 23)], (-1.8,), .6); [stitches(c, [(x, 6), (x, 23)], (0,)) for x in (4.6, 195.4)]; fine(L, 1.06, .96)
    I, c = pnt('collarin', S, 820, 1190, 200, 20, 3.2, 7004, smooth=2, col='#b4b0a8'); c.ripple(.5, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 1650, 1040, 42, 60, 3.0, 7005, smooth=2); c.ripple(.3, 7, 6); stitches(c, [(39.4, 0), (39.4, 60)], (0,)); ink(c, [(37.6, 0), (37.6, 60)], .45, .34); fine(T, 1.05, 1.05); lining(S, 1840, 1040, 7006, '#8f8b84')
# ---------------------------------------------------------------- dress
R0 = .5 + O_(-1.0); PHI = np.radians([5, 12, 24, 38, 56]); ph = lambda y: max(0., (-1.0 - y) / R0)          # round shell about the axis of the legs, as the apron of 44: no edge at the hip, no gap in a step
full = surf(DP, .040); low = lambda y: float(S01((-.42 - np.mean(y)) / .18)); bs = lambda t, y: lerp(full(t, max(np.mean(y), -.6)), O_(max(np.mean(y), -1.0)) + 0 * np.asarray(t, float), low(y)); GN = lambda y: .425 + .425 * float(S01((np.mean(y) + .5) / .5))
real = lambda y: -1.0 - R0 * np.sin(ph(y)) if y < -1.0 else y
def edge(T, y, col=(.5, .97, 1.03)):
    """columns from the slit to the middle: the first one follows the edge, the corner keeps its two columns as long as the edge has not passed it"""
    e = E_(real(y)); a, b = max(.97, e + .025), max(1.03, e + .055); return np.where(T <= col[0], e, np.where(T <= col[1], a, np.where(T <= col[2], b, b + (T - col[2]) / (2 - col[2]) * (2 - b))))
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 2.0])
def onesurface(M, dy):
    """same normals on both sides of the join at the hip; lower down the shell keeps its own, for when a leg swings back"""
    y = M.V[:, 1] + dy; k = (O_(-1.12) - O_(-.88)) / .24
    for i in range(len(y)):
        if (-1.20 if dy else -1.06) < y[i] < -.84 and M.N[i, 2] * M.V[i, 2] > 0 and abs(M.N[i, 2]) > .45 and abs(M.V[i, 2]) > R0 - .045: h = np.hypot(M.N[i, 0], M.N[i, 2]); q = np.array([M.N[i, 0] / h, k, M.N[i, 2] / h]); M.N[i] = q / np.linalg.norm(q)
    return M
sides = lambda t, y: np.where(side6(np.asarray(t, float) % 6), float(np.interp(-np.mean(y), [-.60, 0, .40, .62, 1.0], [.016, .040, .062, .062, .052])), bs(t, y))          # thin beside the arm; close to the hip at the slits
def sanddress():
    M = Mesh('SandDress', 'Torso'); p = P['sdr']; up = [1.02, .945, .86, .74, .58, .42, .40, .20, 0, -.20, -.36, -.50]; ys = up + [SLIT, -.70, -.78, -.85, -.92, -1.0] + [-1.0 - R0 * a for a in PHI]; vn = vneck(.80, .17); nm = neckmod(1.0, .985)
    def mod(Q, y, t):
        a = ph(y)
        if a: Q = Q.copy(); Q[:, 2] *= np.cos(a); return Q
        Q = nm(Q, y, t); return lean(Q) if y > .97 else Q
    yf = lambda t, y: np.full(len(t), real(y), float); fw = lambda T, y: vn(T, y) if y > .5 else edge(T, y)
    for at, w in ((lambda T: T, fw), (lambda T: 4 - T, fw), (lambda T: 3 + T, edge), (lambda T: 7 - T, edge)):          # front right, front left, back left, back right: each from the slit to the middle
        strip_(M, p, at, w, ys, sides, mod, yf)
    X = np.array([.34, .365, .52, .70, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])          # shoulder: one smooth piece from front to back
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = lean(G); a_, b_ = s_.uv(np.repeat(((X - .34) / .706 * 42)[:, None], 7, 1), np.repeat((W * 60)[None], 8, 0)); face(M, G, a_, b_, (0, 1, 0))
    collar7(M); return onesurface(M.finish(56), 0)
def lean(Q):
    """round the neck: the upper edge of front and back goes in, under the collar"""
    Q = np.array(Q, float); x, z = np.abs(Q[..., 0]), np.abs(Q[..., 2]); lim = lerp(np.sqrt(np.clip(.592 ** 2 - x ** 2, .04, 9)), np.maximum(z, .3), S01((x - .33) / .19)); k = Q[..., 1] > .97; Q[..., 2] = np.where(k, np.sign(Q[..., 2]) * np.minimum(z, lim), Q[..., 2]); return Q
def collar7(M, back=1.235, front=1.170, r0=(.655, .668), r1=(.680, .684), n=17, base=.90, th=.040, half=(161., 171.5)):
    """as stand() of draft.py, but the front edges run on in the line of the neck opening: half = angle at the top and at the foot"""
    c, ci = P['collar'], P['collarin']; q = np.array([0, .10, .35, .65, 1.]); cu = np.linspace(2, 198, n); rl = lambda k: c.rel(cu, np.full(n, k * 27)) * .7 - MED(c) * .7; pa = lambda k: np.radians(np.linspace(-1, 1, n) * lerp(half[0], half[1], k))
    def ring_(k, d, dy=0): a = pa(k); top = back - (back - front) * ((1 - np.cos(a)) / 2) ** 1.6; return np.stack([np.sin(a) * (lerp(r1[0], r0[0], k ** .8) - d), lerp(top + dy, base, k), np.cos(a) * (lerp(r1[1], r0[1], k ** .8) - d)], 1)
    O = [ring_(k, -rl(k)) for k in q]; I = [ring_(k, th) for k in q]; X = c.uv(cu, 0)[0]; M.grid(O, X, c.uv(0, q * 27)[1]); M.grid([O[0], ring_(0, th * .5, .012), I[0]], X, c.uv(0, np.array([0, 1.4, 2.8]))[1], flip=True); M.grid(I, ci.uv(cu, 0)[0], ci.uv(0, 1 + q * 18)[1], flip=True)
    for a, d in ((0, -1), (-1, 1)): w = pa(.5)[a]; face(M, np.stack([[o[a] for o in O], [i[a] for i in I]], 1), c.uv(np.array([2., 5.]) if a == 0 else np.array([198., 195.]), 0)[0], c.uv(0, q * 27)[1], A3(np.cos(w) * d, 0, -np.sin(w) * d))
def strip_(M, p, at, w, ys, arm, mod, yf):
    """one quarter of the dress. sheet() with its columns turned to the right place of the outline"""
    wp = lambda T, y: at(w(T, y)); T = TF.copy(); T[-1] = 1.9999          # stays on its own side of the middle
    sheet(M, p, 1, .5, T, ys, arm, TOP, wp, GN, .034, 12, tuck=(1, 0), ends=(-1, 0), mod=mod, yf=yf, lp=P['lin'], uf=lambda t: 64 * (np.asarray(t, float) - .5), med=MED(p))
TL_ = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
def tail_(M, left=False):
    """front and back panel of one side; they go with their own leg. Top of the panels just inside the round shell of the body"""
    p = P['sdr']; ys = [1.03, 1.0, .95, .90, .74, .54, .32, .10, HEMY + .02, HEMY]; off = lambda t, y: 0 * np.asarray(t, float) + (.03 if y > 1.01 else O_(y - 2) - (.014 if y > .97 else .007 if y > .92 else 0)); gn = lambda y: .425 + .2 * float(S01((.90 - y) / .5))
    for back in (0, 1):
        at = (lambda t: 5 - np.asarray(t, float)) if back else (lambda t: np.asarray(t, float))          # 5 - t: the same edge, seen on the back of the leg
        uf = {(0, False): lambda t: 64 * (t - .5), (0, True): lambda t: 64 * (3.5 - t), (1, False): lambda t: 64 * (t + 1.5), (1, True): lambda t: 64 * (7.5 - t)}[(back, left)]; T = np.r_[TL_, 2.05] if left else TL_
        def wp(T_, y, at=at): q = edge(np.minimum(T_, 1.9999), y - 2); return at(np.where(T_ > 2.01, 2.05, q))
        def over(Q, y, t, at=at, back=back):          # a narrow strip behind the other half closes the line in the middle
            k = np.abs(np.asarray(t) - at(2.05)) < .001; Q = Q.copy(); Q[k, 0] = -.56; Q[k, 2] = (1 if back else -1) * (.5 + float(off(0, y)) - .017); return Q
        sheet(M, p, .5, .5, T, ys, off, 1.0, wp, gn, .034, 9, ends=(1, 1), uf=lambda t, uf=uf: uf(np.asarray(t, float)), v0=V(-1.0), med=MED(p), lp=P['lin'], mod=over if left else None)
longwrap = lambda M: wrapped(M, P['bdl'], [(.20, .046), (.05, .052), (-.35, .044), (-.80, .052)], .20, -.82, 14)
B7 = dict(SandDress=(sanddress, S), **{k: ((lambda f=f: onesurface(f(), -2)), S) for k, (f, _) in two(S, 'SandTail', 'Leg', tail_, lambda M: tail_(M, True)).items()}, **two(S, 'LongWrap', 'Arm', longwrap))
if __name__ == '__main__': run('sand07', {S: (2048, 2048)}, [paint_v07], B7, [])
