"""Stone 19 in HD (19-hd.png): heavy brown sleeveless jacket to the hip, open stand-up collar, three wooden toggles on cord, two flap pockets; under it one maroon cloth panel over the wearer's LEFT thigh, front and back. Everything for everyone. Sheet v19.
Parts: StoneToggleJacket (body, collar, toggles, pocket flaps; nothing moves, hem y -.68), StoneThighFront and StoneThighBack (whole panels, both round the left side, moved by bones; still top edge hidden under the jacket).
Not here: the one long maroon sleeve (right arm only), long black glove (left), trousers, shin wraps and sandals are shared pieces.
Jacket after mist_13hd.py, flaps after sand_10hd.py, panels after mist_55hd.py (built for the right side, then mirrored). Follows CLOTHING-STANDARD.md, not the drawing, where they differ."""
from hd import *
from mist_13hd import calm, dash, edgeband, collar13
from mist_18hd import turned
S, KV, KS = 'v19', 4.9, 6.6; TOP = 1.02; V = lambda y: (TOP - y) * 64
HEM = -.68; APEX, WIDE = .84, .085; TY = (.70, .37, .04)          # hem of the jacket, notch at the neck, toggles
SLIT = -.30; FLP = -.155                                          # the front opens below this; top of the pocket flaps
YU, YJ, YB = -.585, -.655, -1.80                                  # panel: still top edge, hinge just inside the hem of the jacket, hem
pk = lambda q, y: float(np.interp(-np.mean(y), [-a for a, _ in q], [b for _, b in q]))
uf_ = lambda t: 64 * (np.asarray(t, float) - .5)                  # round the body -> across the painting: middle of the front 96, of the back 288
EDGE = lambda y: WIDE * S01((np.asarray(y, float) - APEX) / (.99 - APEX)) + .062 * S01((SLIT - np.asarray(y, float)) / (SLIT - HEM)) ** 1.1          # half the opening in front
def same(h):
    """painted colour that ends up the same in the game as white cloth with dye h (as in mist_54hd.py: undoes pre() of cloth.py)"""
    import cloth as CL; li = lambda v: np.where(v > .04045, ((v + .055) / 1.055) ** 2.4, v / 12.92); f = np.array([1.0, .985, .945]); q = np.clip(li(CL.pre(rgb(CLO))) * li(rgb(h)), 0, 1); q = np.where(q > .0031308, 1.055 * q ** (1 / 2.4) - .055, 12.92 * q); q = (q / f) ** (1 / CL.GAM); l = (q * [.30, .59, .11]).sum(); q = np.clip(l + (q - l) / CL.SAT, 0, 1); return '#' + ''.join('%02x' % int(v * 255 + .5) for v in q)
CORD, WOOD = same('#64503e'), same('#7d6a55')          # painted, not dyed
# ---------------------------------------------------------------- paint
def paint_jacket():
    H = V(HEM); J, c = split('jkt', S, [(18, 8), (1004, 8)], 384, H, KV, 19001); c.ripple(.08, 9, 6)
    # folds: from the armholes, drawn in at the waist, the skirt of the jacket fans out
    for q in ((37, V(.36), 62, V(.18), 1.0), (155, V(.36), 130, V(.18), 1.0), (229, V(.40), 262, V(.20), .9), (347, V(.40), 314, V(.20), .9)): crease(c, *q, 3.6, .11)
    for x, y, d, e, a in ((35, -.05, 34, -.05, .9), (157, -.07, -36, -.045, .9), (36, .06, 26, -.07, .6), (156, .05, -24, -.07, .6), (228, -.05, 44, -.055, 1.0), (348, -.07, -44, -.045, 1.0), (229, .07, 30, -.08, .6), (347, .06, -30, -.08, .6)): c.fold((x, V(y)), (x + d, V(y + e)), bend=.08, w=3.4, amp=a, taper=(.03, .03))
    for x, y0, d, a in ((234, -.20, -5, 1.4), (262, -.26, -2, 1.2), (314, -.26, 2, 1.2), (342, -.20, 5, 1.4), (12, -.24, 1, 1.0), (204, -.24, -1, 1.0), (80, -.38, -1, .8), (114, -.38, 2, .8)): c.fold((x, V(y0)), (x + d, H - 6), bend=.03, w=3.4, amp=a, taper=(.02, .10))
    for x in (192, .2): seamline(c, [(x, 0), (x, H)], (1.6,), .5, .7, .4)
    seamline(c, [(288, 0), (288, H)], (1.7,), .55, .8, .5)          # one seam down the middle of the back, as drawn
    for x, d in ((32, 1), (160, -1), (224, 1), (352, -1)): ink(c, [(x + 2.4 * d, -2), (x + 2.4 * d, V(.36)), (x - d, V(.26))], .5, .44); stitches(c, [(x + 4.2 * d, -2), (x + 4.2 * d, V(.34)), (x + 1.2 * d, V(.25))], (0,))          # armhole
    # pocket bags: a second layer under the flap, down to the hem stitching
    for s_ in (1, -1):
        a, b = sorted((96 + s_ * 20.5, 96 + s_ * 56)); y0, y1 = V(FLP), V(-.575); panel(c, [(a, y0), (b, y0), (b, y1 - 3), (b - 3, y1), (a + 3, y1), (a, y1 - 3)], 1.1, (1.6,), shadow=.5)
        c.D *= 1 - .40 * sstep(a - 2.5, a + .8, c.x) * sstep(b + 2.5, b - .8, c.x) * sstep(V(FLP) - 1, V(FLP) + 2, c.y) * sstep(V(FLP - .185) + 3.6, V(FLP - .185) + .2, c.y)          # shade of the flap
    edgeband(c, H - c.y, 5.8); dash(c, H - c.y - 4.4, c.x * 382.2 / 384)
    # front edges
    ed = EDGE(TOP - c.y / 64) * 64; d = np.abs(c.x - 96) - ed; m = c.x < 192; edgeband(c, np.where(m, d, 99), 5.2, m * 1., 1.0); dash(c, d - 3.9, c.y, m * 1.)
    c.D *= 1 - .80 * np.exp(-(d / .55) ** 2) * m; c.D *= 1 - .22 * np.exp(-np.maximum(d, 0) / 1.6) * m
    for y in TY:          # an eye of wound cord at both ends of each closing, and the shade under cord and toggle; those two are shapes
        v = V(y)
        for s_ in (-1, 1):
            u = 96 + s_ * 13.8; r = np.hypot(c.x - u, c.y - v); k = sstep(3.5, 3.1, r); c.layer(k, CORD, 1.1, tint=0, shadow=.6, sr=1.4); c.H += .7 * np.exp(-((r - 2.3) / .7) ** 2) * k; c.D *= 1 - .42 * np.exp(-(r / .9) ** 2) - .22 * np.exp(-((r - 1.5) / .35) ** 2) * k
        c.D *= 1 - .40 * np.exp(-((c.y - v - 2.0) / 1.5) ** 2) * sstep(12.6, 10.6, np.abs(c.x - 96)) * m; c.D *= 1 - .38 * np.exp(-((np.hypot((c.x - 97.2) / 4.4, (c.y - v - 1.4) / 7.9)) ** 4)) * m
    calm(c); fine(J, 1.03, .97, celshade=.22, dirt=.015, wear=.35)
    L, c = pnt('collar', S, 18, 1140, 200, 27, 3.6, 19007, smooth=1.6); c.ripple(.08, 4, 9); c.H += .8 * np.sin(np.pi * S01(c.y / 27)) ** .8; e = np.minimum(np.minimum(c.y, c.x), 200 - c.x); edgeband(c, e, 4.4, 1., .8); dash(c, e - 3.2, np.where(e >= c.y - .01, c.x, c.y)); seamline(c, [(0, 24.2), (200, 24.2)], (-1.8,), .6); calm(c); fine(L, 1.05, .97, dirt=.015, wear=.35)
    I, c = pnt('collarin', S, 18, 1265, 200, 20, 3.4, 19008, smooth=2, col='#b4b0a8'); c.ripple(.2, 3, 7); seamline(c, [(0, 15), (200, 15)], (1.5,), .5); calm(c); fine(I, 1., .66, twill=0, celshade=.15)
    T, c = pnt('should', S, 780, 1140, 42, 60, 3.6, 19009, smooth=2); c.ripple(.08, 7, 6); ink(c, [(37.4, -2), (37.4, 62)], .5, .40); stitches(c, [(35.6, -2), (35.6, 62)], (0,)); calm(c); fine(T, 1.02, 1.02); lining(S, 970, 1140, 19010, '#7d7974')
    F, c = pnt('pfl', S, 780, 1390, 36, 13, 8, 19012, smooth=1.4); c.ripple(.12, 6, 4); e = np.minimum(np.minimum(c.x, 36 - c.x), 13 - c.y); inset(c, np.where(e > .2, 1., 0.), 1.9); crease(c, 6, 11, 14, 6, .5, 1.8, .1); calm(c); fine(F, 1.06, 1.02, celshade=.2, dirt=.015, wear=.35)
    W, c = pnt('wod', S, 1100, 1140, 9, 22, 8, 19013, smooth=.8, col=WOOD, tint=0); c.H += .3 * c.noise(4, .5); c.C = np.clip(c.C * (1 + .12 * np.sin(c.x * 1.7 + .7 * np.sin(c.y * .4)))[..., None], 0, 1); c.D *= 1 - .30 * np.exp(-((c.y - 2.0) / .5) ** 2) - .30 * np.exp(-((c.y - 20.0) / .5) ** 2); W.done(rough=.70, dirt=.1)
    C, c = pnt('crd', S, 1210, 1140, 10, 34, 6, 19014, smooth=.8, col=CORD, tint=0); c.Cl = 1; q = (c.y / 4.2 + c.x / 10) % 1; c.H += .6 * np.sin(np.pi * q) ** .7; c.D *= 1 - .34 * np.exp(-(np.minimum(q, 1 - q) / .13) ** 2); C.done(rough=.88, dirt=.1)
FA, BA = .40, 4.70; UF = lambda t: 64 * (np.asarray(t, float) - FA); UK = lambda t: 64 * (np.asarray(t, float) - BA); Y2 = lambda y: (YU + .02 - np.asarray(y, float)) * 64          # panels: t -> across, y -> down
EX = lambda y: np.interp(-np.asarray(y, float), [.58, 1.0, -YB], [.06, .085, .125])          # x of the open edge, from the middle outwards: it stays off the other leg
def paint_panels():
    """right-hand side; the shapes are mirrored to the left"""
    H = float(Y2(YB))
    def fold_(c, x, y0, y1, d, a, w=3.0): q = S01((c.y - Y2(y0)) / (Y2(y1) - Y2(y0))); z = c.x - x - d * q - .8 * np.sin(q * 5 + x); c.H += a * np.sin(np.pi * q ** .7) ** 1.2 * np.exp(-(z / w) ** 2)
    for n, x0, back, seed in (('tpf', 18, 0, 19021), ('tpb', 810, 1, 19022)):
        A, c = pnt(n, S, x0, 580, 117, H, KS, seed, smooth=2.4); c.ripple(.08, 9, 6); y = YU + .02 - c.y / 64; s = -1 if back else 1; W0 = float(UK(6.50)) if back else 0.          # s: which way the side lies
        ed = (UK(5 + EX(y)) if back else UF(2 - EX(y))); e = (c.x - ed) if back else (ed - c.x); sd = (W0 - c.x) if back else c.x; X = lambda a: float(UK(5 + a)) if back else float(UF(2 - a))          # X: x on the body -> across the strip
        turned(c, H - c.y, 6.4, c.x); turned(c, e, 4.8, c.y); turned(c, sd, 4.4, c.y)
        for a, y0, y1, d, k in ((.86, -.62, -1.72, -5 * s, 1.4), (.50, -.70, -1.55, -3 * s, .9), (.24, -.62, -1.60, 3 * s, 1.1), (1.20, -.60, -1.70, -4 * s, 1.2)): fold_(c, X(a), y0, y1, d, k)
        for a, y0, d in ((.80, -.60, 5), (.30, -.60, -3)): m = c.poly([(X(a) - .8, Y2(y0)), (X(a) + .8, Y2(y0)), (X(a) - d * s + 3, H + 4), (X(a) - d * s - 4, H + 4)], .6); c.shade(m, .90)          # two long flat folds, as drawn
        c.D *= 1 - .34 * sstep(Y2(-.74), Y2(-.665), c.y)          # shade of the hem of the jacket
        c.H = c.blur(c.H, .12); calm(c, .2); fine(A, 1.05, .97, celshade=.30, dirt=.015, wear=.40)
# ---------------------------------------------------------------- jacket
DP = [(1.02, .112, .112), (.72, .130, .118), (.40, .134, .118), (.14, .116, .104), (-.08, .090, .086), (-.30, .084, .084), (-.68, .092, .092)]          # a little waist, as drawn
SQ = [(1.0, .052), (.62, .060), (.20, .054), (-.10, .046), (-.30, .060), (-.60, .120), (HEM, .130)]
FL = [(-.14, 0.), (-.36, .030), (-.60, .078), (HEM, .092)]        # the skirt of the jacket stands off, at the corners too: the panel hangs under it
full = surf(DP, .040); bs = lambda t, y: np.where(side6(np.asarray(t, float) % 6), pk(SQ, y), full(t, y) + pk(FL, y)); GN = .85
TF = np.array([.5, .97, 1.03, 1.17, 1.34, 1.52, 1.70, 1.86, 1.9999])
YS = [1.02, .945, .84, .70, .54, .36, .18, .02, -.13, -.28, -.42, -.54, -.62, HEM + .012, HEM]
def warp(T, y): v = float(EDGE(y)); T = np.asarray(T, float); return np.where(T > 1.03, 1.03 + (T - 1.03) * (2 - v - 1.03) / .97, T)
def jacket():
    M = Mesh('StoneToggleJacket', 'Torso'); p = P['jkt']
    for at, w, e in ((lambda T: T, 1, 1), (lambda T: 4 - T, 1, 1), (lambda T: 3 + T, 0, 0), (lambda T: 7 - T, 0, 0)): sheet(M, p, 1, .5, TF, YS, bs, TOP, lambda T_, y, at=at, w=w: at(warp(T_, y) if w else T_), GN, .034, 6, tuck=(1, 0), ends=(0, e), uf=uf_, med=MED(p), lp=P['lin'])
    X = np.array([.075, .10, .30, .54, .72, .88, .960, 1.000, 1.014]); H_ = np.array([-.03, 0, .004, .008, .010, .008, .002, -.008, -.036]); s_ = P['should']; W = np.array([0, .10, .28, .5, .72, .90, 1.])
    for q in (1, -1):
        G = []
        for x, h in zip(X, H_): o = lambda y, b=0: float(full(np.array([(5 + min(x, .97)) if b else (2 - min(x, .97))]), y)[0]) + .5; f, b = o(1.0), o(1.0, 1); G.append([(x * q, y + (h if 0 < i < 6 else min(h, 0) * .4), z) for i, (y, z) in enumerate(((.975, -f + .050), (1.016, -f + .020), (1.030, -f + .075), (1.038, 0), (1.030, b - .075), (1.016, b - .020), (.975, b - .050)))])
        G = np.array(G); a_, b_ = s_.uv(np.repeat((X / 1.014 * 40.5)[:, None], 7, 1), np.repeat((W * 60)[None], len(X), 0)); face(M, G, a_, b_, (0, 1, 0))
    Y = np.array([.985, 1.035]); O = np.stack([np.stack([np.linspace(.10, -.10, 5), np.full(5, y), np.full(5, z)], 1) for y, z in ((.975, float(full(np.array([5.0]), 1.0)[0]) + .45), (1.03, .54), (1.036, .30))]); a_, b_ = s_.uv(np.linspace(4, 12, 5), 0)[0], s_.uv(0, np.array([50., 40., 30.]))[1]; face(M, O, a_, b_, (0, 1, .3))          # behind the neck the shoulders meet
    collar13(M, back=1.345, front=1.215, r0=(.595, .600), r1=(.690, .690), half=(165., 172.))
    for y in TY:
        z = lambda x, u: on(bs, x, y, u)[2]
        for d in (.018, -.018): rod(M, P['crd'], (.200, y + d * .7, z(.2, .020)), (-.200, y + d * .7, z(-.2, .020)), .020, 5, None, 0, 1)          # two strands
        rod(M, P['wod'], (.010, y + .098, z(0, .058)), (-.010, y - .098, z(0, .058)), .038, 7, None, .30, 3)
    for s_ in (1, -1):          # flaps: sewn on along the top, a thick double layer
        x = s_ * .598; y = FLP - .095; a, b = on(bs, x, y + .08, 0)[2], on(bs, x, y - .08, 0)[2]; tilt = np.degrees(np.arctan2(a - b, .16)); xa, xb = on(bs, x - .2, y, 0)[2], on(bs, x + .2, y, 0)[2]; yaw = np.degrees(np.arctan2(xa - xb, .4)); pillow(M, P['pfl'], A3(*on(bs, x, y, -.012)), (.600, .205, .062), rot_y(yaw) @ rot_x(-tilt), (5, 3), .6, edge=.80, bend=.012)
    return M.finish(56)
# ---------------------------------------------------------------- panels
OQ = [(YU, .076), (YJ, .082), (-.80, .100), (-1.0, .124), (-1.4, .164), (YB, .204)]; O_ = lambda y: pk(OQ, y)          # distance from the body, front and back
SQP = [(YU, .080), (YJ, .088), (-.80, .108), (-1.0, .134), (-1.4, .190), (YB, .250)]; SD = lambda y: pk(SQP, y)          # the left side
def wf(T, y): e = 2 - float(EX(np.mean(y))); T = np.asarray(T, float); return np.where(T > 1.03, 1.03 + (T - 1.03) / .97 * (e - 1.03), T)
def wb(T, y): e = 5 + float(EX(np.mean(y))); T = np.asarray(T, float); return np.where(T < 5.97, 5.97 - (5.97 - T) / .97 * (5.97 - e), T)
T1, T2 = np.array([.41, .70, .97, 1.03, 1.27, 1.52, 1.76, 2.0]), np.array([5.0, 5.24, 5.48, 5.73, 5.97, 6.03, 6.30, 6.49])
YP = [YU, YJ] + list(np.linspace(YJ, YB, 11)[1:])
def thigh(name, back):
    """one whole panel from the open edge round the side, 7 columns by 11 rows, one closed skin: outside, turned edge, lining. The front lies over the back in the middle of the side"""
    M = Mesh(name, 'Torso'); p = P['tpb' if back else 'tpf']; mid = 6.5 if back else .5
    def off(t, y):
        t = np.asarray(t, float); past = ((t - (mid - .06)) if back else (mid + .06 - t)).clip(0) / .16; g = float(S01((YJ - np.mean(y)) / .30)); return np.where(side6(t % 6), SD(y) + (-.026 - .020 * g if back else .012 + .010 * g) * past.clip(0, 1), O_(y))
    sheet(M, p, 1, .5, T2 if back else T1, YP, off, YU + .02, wb if back else wf, lambda y: .60 * float(S01((YJ - np.mean(y)) / .40)), .026, 12, ends=(1, 1), uf=UK if back else UF, med=MED(p), lp=P['lin']); return mirror(M, name, 'Torso').finish(56)
SPEC = dict(StoneThighFront=dict(pre='STF', x=(-.25, -.80), hinge=YJ, step=.286, rows=4, hem=YB, back=0), StoneThighBack=dict(pre='STB', x=(-.25, -.80), hinge=YJ, step=.286, rows=4, hem=YB, back=1))
B19 = dict(StoneToggleJacket=(jacket, S), StoneThighFront=(lambda: thigh('StoneThighFront', 0), S), StoneThighBack=(lambda: thigh('StoneThighBack', 1), S))
# ---------------------------------------------------------------- drawn shirt: maroon, a round neck, one long sleeve (right arm only)
def shirt19():
    t, l = Canvas(384, 128, 5, True), Canvas(256, 128, 6, True); T_ = Template(); q = np.abs((t.x % 192) - 96); y0 = 9 + 0 * t.x; y0 = np.where(t.x < 192, 9 + 9 * S01(1 - (np.abs(t.x - 128) / 30) ** 2).clip(0) ** .5, 9.); m = sstep(-.3, .3, t.y - np.where(np.minimum(np.abs(t.x - 128), np.abs(t.x - 320)) < 34, y0, -9)); t.layer(m, '#e2e2e2', 0); t.ripple(.4, 9, 6, m)
    h = 1.78 * 64; m = l.rect(-9, -9, 270, h); l.layer(m, '#e2e2e2', 0); l.ripple(.4, 9, 6, m); m = l.rect(-9, h - 7, 270, h); l.hem(m, .8, .5)
    for c in (t, l): c.light(relief=.8, wear=0, dirt=0, weave=0, brush=.01)
    T_.torso(t.image()); T_.limb(l.image(), 'R'); T_.save(f'{R}/templates/stone19_shirt.png')
if __name__ == '__main__':
    if 'cloth' in sys.argv: shirt19()
    ms = run('stone19', {S: (2048, 2048)}, [paint_jacket, paint_panels], B19, [])
    import json, geo, moving_4344 as M4; D = [M4.skinned(ms[n], s, O_, f'{R}/models/hq_{S}_{n.lower()}.glb') for n, s in SPEC.items()]
    for d in D: d['prefix'] = d['pre']
    json.dump(D, open(f'{R}/models/stone19_bones.json', 'w'), indent=1)
    geo.glb([m for n, m in ms.items() if n not in SPEC], f'{R}/models/hq_{S}.glb', atlas=np.array((2048, 2048), float)); np.savez(f'{R}/models/stone19_mesh.npz', **{f'{n}_{k}': getattr(ms[n], k) for n in SPEC for k in 'V N UV F'.split()}); print('sum', sum(len(m.F) for m in ms.values()), 'bones', sum(len(d['bones']) for d in D))
