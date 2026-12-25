"""Leaf 1, zip jacket (draft 1). python leaf_1.py paint glb nopic ; then half.py d1 ; look: blender look.py d1
Parts: ZipJacket, ZipSleeveR/L, SplitSkirt (hips), SplitSkirtLegR/L, SlimShortR/L, WrapSandalR/L, ToesR/L. Drawn: leaf1_shirt (net), leaf1_pants (shorts)."""
from draft import *
S = 'd1'
def paint_1():
    # jacket 384 x 98
    J, c = pnt('jkt', S, 0, 0, 384, 98, K6, 1101, True, 2.3); c.ripple(.35, 9, 5)
    for x, d in ((64, 1), (192, -1)): crease(c, x + 4 * d, 34, x + 26 * d, 50, 1.9, 2.4, .12 * d); crease(c, x + 2 * d, 40, x + 17 * d, 62, 1.5, 2.2, .14 * d); crease(c, x + 3 * d, 26, x + 15 * d, 30, 1.1, 1.8)
    for x, d in ((256, 1), (384, -1)): crease(c, x + 4 * d, 34, x + 30 * d, 52, 1.8, 2.5, .12 * d); crease(c, x + 2 * d, 42, x + 18 * d, 66, 1.4, 2.2, .1 * d)
    crease(c, 100, 77, 124, 83, 1.6, 2.2, .14); crease(c, 132, 83, 160, 76, 1.8, 2.3, .14); crease(c, 82, 66, 96, 74, 1.1, 2.); crease(c, 292, 74, 346, 77, 2.0, 2.5, .16); crease(c, 300, 84, 330, 86, 1.2, 2.0, .1); crease(c, 262, 70, 280, 78, 1.2, 2.2)
    r = np.random.default_rng(3); [c.fold((x, 92), (x + r.uniform(-3, 3), 92 - r.uniform(6, 13)), w=2., amp=.9, taper=(.45, .1)) for x in np.arange(6, 384, 17) + r.uniform(-4, 4, 23)]
    [c.seam([(x, 0), (x, 98)], .55, .5, True, 1.4) for x in (32, 224)]; c.seam([(258, 15), (320, 18), (382, 15)], .6, .5, True, 1.4, True); c.seam([(66, 20), (110, 24)], .5, .5, True, 1.4); c.seam([(190, 20), (146, 24)], .5, .5, True, 1.4); hemline(c, 91); clean(J)
    # short sleeve 256 x 50
    A, c = pnt('slv', S, 0, 1025, 256, 50, 4.0, 1102, True, 2.2); c.ripple(.35, 8, 5)
    for x, y, x1, y1 in ((20, 20, 40, 36), (76, 10, 92, 28), (108, 12, 116, 32), (128, 14, 150, 34), (166, 18, 186, 30), (200, 10, 214, 30), (236, 14, 246, 34), (52, 30, 72, 40)): crease(c, x, y, x1, y1, 1.6, 2.4, .12)
    c.seam([(-2, 5), (258, 5)], .6, .5, True, 1.5, True); c.seam([(160, 0), (160, 50)], .5, .5, True, 1.4); hemline(c, 43, 6); clean(A)
    # the whole skirt on one canvas, 384 x 86: 0-36 hips, 36-86 legs. The wrap edge lies on the left thigh and ends in the slit
    H, c = pnt('hip', S, 0, 540, 384, 86, K6, 1103, True, 2.2); c.ripple(.3, 14, 6); ov = c.poly([(64, -4), (176, -4), (178, 90), (64, 90)], .25); c.layer(ov, CLO, 1.4, keep=.9, shadow=.8, sr=2.2); c.hem(ov, 1.4, .5)
    pulls(c, 173, 12, 5, 118, 168, 66, 5, 1.5, 2.6, ov); pulls(c, 184, 12, 2, 50, 85, 34, 6, 1.1, 2.4); r = np.random.default_rng(11)
    for x in np.arange(8, 384, 23) + r.uniform(-6, 6, 17): c.fold((x, 92), (x + r.uniform(-5, 5), r.uniform(20, 46)), bend=.04, w=r.uniform(3, 4.6), amp=r.uniform(.9, 1.7), taper=(.45, .02))
    hemline(c, 80.5, 6); b = c.rect(-9, -4, 393, 11.5); c.layer(b, CLO, 1.9, shadow=.8, sr=1.8); c.hem(b, 1.2, .7); c.seam([(-2, 9.3), (386, 9.3)], .45, .45, True, 0); c.seam([(176, 0), (176, 11)], .6, .5, True, 1.4); clean(H, 1.04, .94)
    # slim shorts 256 x 40
    B, c = pnt('sho', S, 0, 1625, 256, 40, 4, 1120, True, 2.0); c.ripple(.3, 6, 6); [crease(c, x, y, x + 20, y + d, 1.2, 2.) for x, y, d in ((70, 12, 5), (102, 22, -4), (200, 16, 4), (228, 25, -4), (10, 20, 4), (140, 10, 6))]; c.seam([(32, 0), (32, 40)], .5, .5, True, 1.4); hemline(c, 35, 5); clean(B, 1.02, .92)
    # shin wraps 256 x 27, natural bandage (no tint)
    W, c = pnt('wrp', S, 1060, 1010, 128, 20, 7, 1130, False, 1.0, BONE, 0); bandage(c, 5, 4); clean(W, 1.0, .95, dirt=.06, rough=.88)
    # sandal: upper 256 x 24, cuff 256 x 10, sole 256 x 8
    V, c = pnt('upp', S, 1060, 1215, 256, 24, 3.7, 1140, True, 1.8); c.ripple(.3, 5, 6); [crease(c, x, 6, x + d, 14, 1.3, 2., .1) for x, d in ((74, 9), (118, -9), (200, 8), (248, -8))]; yb = lambda x: 23.6 - 8.6 * np.where((x > 64) & (x < 128), np.sin(np.pi * np.clip((x - 64) / 64, 0, 1)).clip(0) ** .45, 0); e = sstep(3.4, 2.6, yb(c.x) - c.y); c.layer(e, CLO, .9, shadow=.4); c.hem(e, 1., .6); clean(V, 1.03, .92, dirt=.12, rough=.74)
    V, c = pnt('cuf', S, 1060, 1322, 256, 10, 3.7, 1141, True, 1.2); c.H += 1.6 * np.sin(np.pi * S01(c.y / 10)) ** .6; c.ripple(.35, 2, 9); [c.seam([(-2, y), (258, y)], .4, .4, True, 0) for y in (2, 8)]; clean(V, 1.05, .95, rough=.74)
    V, c = pnt('sol', S, 1060, 1376, 256, 8, 3.7, 1142, True, .9, '#b4b4b4'); c.seam([(-2, 4), (258, 4)], .8, .45, False); c.H -= 1.0 * (np.abs((c.x / 6) % 1 - .5) < .14) * (c.y > 4.8); clean(V, 1., .85, dirt=.2, rough=.85)
    # collar, its inside, shoulder top, zip, metal, toe
    L, c = pnt('collar', S, 1060, 1424, 200, 27, 4.4, 1150, smooth=1.8); c.ripple(.4, 4, 9); c.H += 1.2 * np.sin(np.pi * S01(c.y / 27)); [crease(c, x, 20, x + d, 12, 1.2, 2.2) for x, d in ((60, 26), (140, -24), (100, 16))]; c.seam([(0, 23.5), (200, 23.5)], .6, .5, True, 1.4); m = c.rect(-3, -3, 210, 3.2); c.hem(m, 1.2, .8); clean(L, 1.06, .95)
    I, c = pnt('collarin', S, 1060, 1560, 200, 20, 2.8, 1151, smooth=2, col='#b8b8b8'); c.ripple(.5, 3, 7); clean(I, 1., .62)
    T, c = pnt('should', S, 16, 1275, 42, 60, 3.8, 1152, smooth=2); c.ripple(.35, 7, 6); c.seam([(21, -2), (21, 62)], .5, .5, True, 1.4); clean(T, 1.05, 1.05)
    Z, c = pnt('zip', S, 1060, 1632, 100, 7, 8, 1153, False, .8, '#8b8d90', 0); tp = c.rect(-3, 1.8, 104, 5.2); c.layer(tp, '#c9cbcc', 1.1, tint=0, metal=1, shadow=.6); q = np.abs((c.x / 1.9) % 1 - .5); c.H -= .8 * tp * sstep(.30, .42, q); c.D *= 1 - .45 * tp * sstep(.30, .42, q); c.H -= .5 * np.exp(-((c.y - 3.5) / .35) ** 2); Z.done(dirt=0, wear=.3, rough=.42)
    Q = P['metal'] = Piece(S, 1930, 1632, 12, 12, 7, 1154, smooth=1); c = Q.c; c.layer(np.ones_like(c.H), '#c4c6c8', 0, tint=0, metal=1); Q.done(dirt=.05, wear=.3)
    toe_paint(S, 220, 1275, 1155); lining(S, 24, 1860, 1156)
APEX = .56
JKT = [(1.02, .080, .080), (.72, .130, .098), (.42, .150, .098), (.05, .118, .085), (-.20, .128, .110), (-.38, .158, .150), (-.47, .150, .145), (-.50, .118, .118)]
def zipjacket():
    M = Mesh('ZipJacket', 'Torso'); ys = [1.02, .86, .70, .56, .46, .30, .10, -.10, -.26, -.38, -.46, -.50]; warp = vneck(APEX, .30)
    bs = open_body(M, P['jkt'], JKT, ys, warp, line=2); shoulder(M); ce = stand(M, 1.40, 1.20, (.62, .64), (.70, .70), 151)
    h = lambda y: -.30 * S01((y - APEX) / (.98 - APEX)) ** .95                                  # zip: up the front, then along both edges and the collar
    strip3(M, 'zip', [on(bs, 0, y, .006) for y in np.linspace(-.49, APEX, 8)], [(0, 0, -1)] * 8, .095, .016, sub=0, rep=100)
    for s in (1, -1):
        yy = np.linspace(APEX - .01, .97, 5); p_ = [on(bs, s * -h(y), y, .008) for y in yy] + [tuple(A3(s, 1, 1) * q - A3(0, 0, .012)) for q in ce[2:]]; strip3(M, 'zip', p_, [(-s * .25, 0, -1)] * len(p_), .062, .014, sub=0, rep=100)
    z = on(bs, 0, APEX - .03, .02)[2]; pillow(M, P['metal'], A3(0, APEX - .01, z), (.085, .10, .045), n=(4, 4), gain=0); pillow(M, P['metal'], A3(0, APEX - .125, z + .005), (.045, .15, .028), n=(3, 3), gain=0)
    return M.finish(56)
SKO = lambda y: float(np.interp(np.mean(y), [-1.76, -.62, -.60, -.44], [.268, .142, .140, .135]))          # distance from the body by height on the torso: one straight slope over hips and legs
HMED = lambda: float(P['hip'].rel([20.], [40.])[0]); HG = .6
def hips():
    M = Mesh('SplitSkirt', 'Torso'); T = [.02, .5, .97, 1.03, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.74, 2.79, 2.97, 3.03, 3.5, 3.97, 4.03, 4.25, 4.5, 4.75, 5.0, 5.25, 5.5, 5.75, 5.97, 6.02]
    sheet(M, P['hip'], 1, .5, T, [-.44, -.452, -.525, -.605, -.625, -.72, -.86, -1.0], lambda t, y: 0 * t + SKO(y), -.44, gain=HG, tuck=(1, 0), med=HMED())
    # KuraiCloth4: a hidden layer that stays with the hips: it fills the opening when a leg swings
    T2 = [.02, .5, .97, 1.03, 1.5, 2.0, 2.5, 2.70, 2.97, 3.03, 3.5, 3.97, 4.03, 4.5, 5.0, 5.5, 5.97, 6.02]
    sheet(M, P['hip'], 1, .5, T2, [-.95, -1.10, -1.25, -1.40, -1.52, -1.55], lambda t, y: 0 * t + SKO(y) - .062, -.44, gain=.3, line=6, th=.02, lp=P['lin'], med=HMED(), skip=lambda y, t: y < -1.2 and 2.65 < t < 3.0); return M.finish(56)
def skirtleg(M, left, slit, edge0, edge1, spread0, spread1, over, fl=.035):
    """two panels round the right leg: s = way round it (0 front middle, 1 front corner, 2 back corner, 3 back middle). slit = where it starts.
    The painting is the one of the hips, read at the same place"""
    p = P['hip']; ys = [1.035, 1.0, .84, .68, .54, .40, .29, .24]; med = HMED(); off = lambda k: (lambda t, y: 0 * t + (SKO(y - 2) if y <= 1 else .04) + k * S01((1.0 - y) / .1) * S01((1.7 - t) / .4)); w = lambda y: S01((slit - y) / (slit - .24))
    A = np.array([0, .25, .5, .75, .97, 1.03, 1.25, 1.45]); A = np.unique(np.r_[A[A < edge0 - .06], edge0]); B = np.array([0, .25, .5, .75, .97, 1.03, 1.25, 1.5, 1.75, 1.97, 2.03, 2.25, 2.5, 2.75, 3.0]); B = np.unique(np.r_[edge1, B[B > edge1 + .06]])
    uf = (lambda t: (4 - t) * 64) if left else (lambda t: np.where(t < -.001, t * 64 + 384, t * 64))
    for Q, e, sp, k in ((A, -1, spread0, over), (B, 0, spread1, 0.)):
        def warp(T_, y, e=e, sp=sp): T_ = T_.copy(); T_[e] += sp * w(y); n = -2 if e else 1; T_[n] += sp * .5 * w(y); return T_
        T = 2 - Q; T[np.isclose(Q, 0)] = 1.9999; T[np.isclose(Q, 3)] = -.9999; te = T[e]
        flare = lambda t, y, k=k, te=te, sp=sp: off(k)(t, y) + fl * w(y) * np.exp(-((t - te - sp * w(y)) / .16) ** 2)
        G_ = [(T, warp, (0, 1) if e else (1, 0))] if e or left else [(np.r_[T[T > 0], .0001, -.0001], warp, (1, 0)), (np.r_[-.0011, T[T < 0]], None, (0, 0))]          # right leg: the canvas ends at the back corner
        for T_, wp, en in G_: sheet(M, p, .5, .5, T_, ys, flare, 1.0, wp, HG, .032, 8, lp=P['lin'], v0=35.84, uf=uf, ends=en, med=med)
def skirtR(M): skirtleg(M, False, .66, 1.45, 1.34, -.02, -.03, .010, .0)          # KuraiCloth4: the slit on the right stays nearly closed, no loose strip
def skirtL(M): skirtleg(M, True, .96, .78, .62, .13, -.27, .026)
def shorts(M): legtop(M, P['sho'], sheet(M, P['sho'], .5, .5, LQ, [1.0, .80, .52, .30, .12, -.01, -.03], limb_off([(1.0, .030), (.16, .034), (-.03, .042)], .5), 1.0, gain=.6, tuck=(0, 1), kv=.60)[0], 8)
def wrapsandal(M): wrapped(M, P['wrp'], [(-.30, .034), (-.60, .040)], -.30, -.60, 11); sandal(M, P['upp'], P['cuf'], P['sol'])
zipsleeve = lambda M: sleeve_(M, P['slv'], [(1.0, .030), (.90, .060), (.62, .082), (.30, .132), (.25, .135)], [1.0, .93, .80, .64, .48, .35, .29, .25], T=LT)
B1 = dict(ZipJacket=(zipjacket, S), SplitSkirt=(hips, S), **two(S, 'ZipSleeve', 'Arm', zipsleeve), **two(S, 'SplitSkirtLeg', 'Leg', skirtR, skirtL), **two(S, 'SlimShort', 'Leg', shorts), ShortHip=(lambda: hipshell('ShortHip', P['sho'], o=.030), S), **two(S, 'WrapSandal', 'Leg', wrapsandal), **two(S, 'Toes', 'Leg', lambda M: toes(M, P['toe'])))

def net_shirt(t, l):
    m = t.rect(-9, -9, 400, 44); net(t, m); k = t.rect(-9, 42, 400, 140); t.layer(k, '#7c7c80', 1, shadow=.2); t.hem(k, 1.2, .5); t.ripple(.5, 6, 6, k)
    m = l.rect(-9, -9, 270, 91); net(l, m); k = l.rect(-9, 86, 270, 92); l.layer(k, '#7c7c80', 1, shadow=.3); l.hem(k, 1, .6)
def short_pants(t, l):
    t.layer(t.rect(-9, 90, 400, 140), '#d8d8d8', 0); k = l.rect(-9, -9, 270, 65); l.layer(k, '#d8d8d8', 1, shadow=.35); l.hem(k, 1.2, .6); l.ripple(.5, 6, 7, k)
if __name__ == '__main__':
    if 'cloth' in sys.argv: drawn_cloth('leaf1', net_shirt, short_pants)
    run('leaf1', {S: (2048, 2048)}, [paint_1], B1, [])
